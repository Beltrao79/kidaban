from google_auth_oauthlib.flow import InstalledAppFlow

# O mesmo escopo usado no script principal
SCOPES = ['https://www.googleapis.com/auth/drive.metadata.readonly']

def main():
    print("Iniciando autenticação...")
    # Certifique-se de que o credentials.json está na mesma pasta
    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json', SCOPES)
    
    # Isso vai abrir o navegador no seu PC
    creds = flow.run_local_server(port=0)
    
    # Salva o token.json
    with open('token.json', 'w') as token:
        token.write(creds.to_json())
        
    print("\nSucesso! O arquivo 'token.json' foi criado.")
    print("Agora faça o upload deste arquivo para a mesma pasta do script no seu servidor SSH.")

if __name__ == '__main__':
    main()