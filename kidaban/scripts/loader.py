import os
import json
import psycopg
from ollama import Client
from time import sleep
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from deep_translator import GoogleTranslator


ollama_host = os.environ.get("OLLAMA_HOST")
ollama = Client(host=ollama_host)
translate = GoogleTranslator(source="en", target="pt")
SCOPES = ['https://www.googleapis.com/auth/drive.metadata.readonly']


def credentials() -> None:
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Salva as credenciais para a próxima execução
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return creds

def get_files(creds) -> list:
    try:
        service = build('drive', 'v3', credentials=creds)

        # PASSO 1: Encontrar o ID da pasta "GEMINI_TEXTOS"
        # Pesquisa por uma pasta com o nome exato e que não esteja na lixeira
        query_folder = "mimeType = 'application/vnd.google-apps.folder' and name = 'GEMINI_TEXTOS' and trashed = false"
        results = service.files().list(q=query_folder, spaces='drive', fields='files(id, name)').execute()
        folders = results.get('files', [])

        if not folders:
            print('Nenhuma pasta chamada "GEMINI_TEXTOS" encontrada.')
            return
        
        # Assume que é a primeira pasta encontrada (caso haja duplicatas)
        folder_id = folders[0]['id']
        print(f'Pasta encontrada: {folders[0]["name"]} (ID: {folder_id})\n')

        # PASSO 2: Listar arquivos dentro dessa pasta
        # Pesquisa por arquivos cujo 'parents' contém o ID da pasta encontrada
        query_files = f"'{folder_id}' in parents and trashed = false"
        
        print(f"Arquivos na pasta 'GEMINI_TEXTOS':")
        print("-" * 50)
        
        # Paginação para garantir que liste todos os arquivos, mesmo que sejam muitos
        page_token = None
        files = []
        while True:
            response = service.files().list(
                q=query_files,
                spaces='drive',
                fields='nextPageToken, files(id, name, mimeType)',
                pageToken=page_token
            ).execute()
            
            files.append(response.get('files', []))
            
            page_token = response.get('nextPageToken', None)
            if page_token is None:
                return files

    except HttpError as error:
        print(f'Ocorreu um erro na API: {error}')

def setup_model(model_name: str = "nomic-embed-text"):
    """Pull the embedding model via Ollama."""
    try:
        # Check if the model exists
        ollama.embed(model=model_name, input="test")
        print(f"Model {model_name} is already available.")
        return True
    except Exception as e:
        if e.status_code == 404:
            # Model doesn't exist, attempt to pull it
            print(f"Pulling model {model_name}...")
            ollama.pull(model_name)
            return True
        else:
            print(f"Unexpected error: {e.error}")
            return False

def get_embedding_ollama(text: str):
    """Generate embedding using Ollama API."""
    response = ollama.embed(model="nomic-embed-text", input=text)
    return response["embeddings"][0]

def load_files_to_db(files: list):
    """Load books with embeddings into PostgreSQL."""

    # Wait for the database to be ready
    sleep(5)

    # Pull a embedding model from Ollama
    if not setup_model():
        exit(1)

    # Connect to the database
    conn = psycopg.connect(os.getenv("DATABASE_URL"))
    cur = conn.cursor()

    # Fetch data from the Open Library
    print(files[0])

    for page in files:
        for file in page:

            file_name = translate.translate(text=file.get("name"))
            embedding = get_embedding_ollama(file_name)

            cur.execute(
                """
                INSERT INTO items (title, content, file_data, embedding)
                VALUES (%s, %s, %s, %s)
                """,
                (file.get("name"), file_name, json.dumps(file), embedding),
            )

    # Commit and close
    conn.commit()
    cur.close()
    conn.close()


if __name__ == "__main__":
    try:

        creds = credentials()
        files = get_files(creds)
        load_files_to_db(files)

        print("Successfully loaded")
    except Exception as e:
        print(f"Error loading: {e}")
        raise(e)