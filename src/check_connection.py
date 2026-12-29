from pathlib import Path

import psycopg
from dotenv import load_dotenv


# ============================================================
# 1. LOAD ENVIRONMENT VARIABLES
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", override=True)


# ============================================================
# 2. TEST DATABASE CONNECTION
# ============================================================

def check_connection() -> None:

    try:
        with psycopg.connect(connect_timeout=5) as connection:

            with connection.cursor() as cursor:

                cursor.execute("""
                    SELECT
                        current_database(),
                        current_user,
                        current_setting('server_version'),
                        current_setting('TimeZone'),
                        current_setting('server_encoding');
                """)

                database, user, version, timezone, encoding = cursor.fetchone()

                print("\nDatabase connection successful!")
                print(f"Database: {database}")
                print(f"User: {user}")
                print(f"PostgreSQL version: {version}")
                print(f"Time zone: {timezone}")
                print(f"Encoding: {encoding}")

    except psycopg.Error as error:
        print(f"Database connection failed: {error}")
        raise SystemExit(1) from error


# ============================================================
# 3. MAIN
# ============================================================

if __name__ == "__main__":
    check_connection()