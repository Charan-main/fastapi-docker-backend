import mysql.connector
import os
import time

def get_connection(retries=10, delay=3):
    for attempt in range(retries):
        try:

            return mysql.connector.connect(
                host = os.getenv("DB_HOST"),
                user = os.getenv("DB_USER"),
                password = os.getenv("DB_PASSWORD"),
                database = os.getenv("DB_DATABASE")
            )
        except mysql.connector.Error:
            print(f"DB not ready, retrying ({attempt + 1}/{retries})...")
            time.sleep(delay)
    raise Exception("Could not connect to database after retries")

