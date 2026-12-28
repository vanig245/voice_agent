import os
import psycopg
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

with psycopg.connect(os.environ["POSTGRES_URL"]) as conn:
    print("Postgres OK:", conn.execute("SELECT 1").fetchone())

print("Mongo OK:", MongoClient(os.environ["MONGO_URL"]).admin.command("ping"))