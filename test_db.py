
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

try:
    conn = psycopg.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

    with conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT current_user, current_database();"
            )
            print("Database connection successful!")
            print(cur.fetchone())

    conn.close()

except Exception as e:
    print("Database connection failed!")
    print(e)
