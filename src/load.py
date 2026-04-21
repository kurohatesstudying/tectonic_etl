import os
import psycopg2
from psycopg2.extras import execute_batch
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_earthquakes(clean_data):
    """Connects to Postgres and safely UPSERTs our list of tuples."""
    logging.info("Initializing database connection...")

    # 1. Read the Sticky Notes (Environment Variables injected by Docker)
    db_user = os.getenv("POSTGRES_USER", "kuro")
    db_pass = os.getenv("POSTGRES_PASSWORD")
    db_name = os.getenv("POSTGRES_DB", "earthquake_db")
    db_host = os.getenv(
        "DB_HOST", "db"
    )  # 'db' is the name of the Postgres service in docker-compose.yml

    if not db_pass:
        raise ValueError("💀 POSTGRES_PASSWORD environment variable is missing!")

    conn = None
    try:
        # 2. Establish the connection
        conn = psycopg2.connect(
            dbname=db_name, user=db_user, password=db_pass, host=db_host
        )
        cur = conn.cursor()

        # 3. The UPSERT Query (Our Bouncer's Rules)
        # EXCLUDED refers to the NEW data we are trying to insert that caused the conflict.
        upsert_query = """
            INSERT INTO earthquakes (id, magnitude, place, time, updated, url)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO UPDATE SET
                magnitude = EXCLUDED.magnitude,
                updated = EXCLUDED.updated;
        """

        # 4. Batch Execution (Fast and memory efficient!)
        execute_batch(cur, upsert_query, clean_data)

        # 5. Commit the transaction
        conn.commit()
        logging.info(
            f"✅ Successfully loaded/updated {len(clean_data)} earthquakes in the database."
        )

    except Exception as e:
        logging.error(f"❌ Database error: {e}")
        if conn:
            conn.rollback()  # Cancel the transaction if it failed halfway
        raise
    finally:
        # 6. Always clean up your toys
        if conn:
            cur.close()
            conn.close()
            logging.info("Database connection closed.")
