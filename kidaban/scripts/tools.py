import psycopg
import os

PG_DB_NAME = os.environ.get("POSTGRES_DB")
PG_USER = os.environ.get("POSTGRES_USER")
PG_PASSWORD = os.environ.get("POSTGRES_PASSWORD")
PG_HOST = "localhost"
PG_PORT = 5432

def _query_pg_database(query: str, db_name: str, user: str, password: str, host: str = 'localhost', port: int = 5432) -> list:
    """
    Connects to a PostgreSQL database and executes a given SQL query.

    Args:
        query: The SQL query to execute.
        db_name: The name of the PostgreSQL database.
        user: The username for database access.
        password: The password for database access.
        host: The database host (default: 'localhost').
        port: The database port (default: 5432).

    Returns:
        A list of tuples representing the query results.
    """
    conn = None
    try:
        conn = psycopg.connect(
            dbname=db_name,
            user=user,
            password=password,
            host=host,
            port=port
        )
        cur = conn.cursor()
        cur.execute(query)
        if cur.description:  # Check if the query returns results (e.g., SELECT statements)
            results = cur.fetchall()
            return results
        else:  # For non-SELECT statements (e.g., INSERT, UPDATE, DELETE)
            conn.commit()
            return []
    except Exception as e:
        print(f"Error querying PostgreSQL: {e}")
        return []
    finally:
        if conn:
            conn.close()

def get_all_titles() -> list:
    """
    ADK Tool that queries a PostgreSQL database.
    """

    query = "select content from items;"

    return _query_pg_database(query, PG_DB_NAME, PG_USER, PG_PASSWORD, PG_HOST, PG_PORT)