
import sqlite3
import uuid

from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing

from src.encryption import (
    encrypt_embedding,
    decrypt_embedding
)


# Database location
ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "voiceid.db"


# Create database connection
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Initialize database
def initialize_database():

    with closing(get_connection()) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS profiles (
                user_id TEXT PRIMARY KEY,
                profile_name TEXT UNIQUE NOT NULL,
                embedding BLOB NOT NULL,
                nonce BLOB NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        conn.commit()


# Save new profile
def save_profile(profile_name, embedding):

    user_id = str(uuid.uuid4())

    encrypted_data, nonce = encrypt_embedding(
        embedding
    )

    created_at = datetime.now(
        timezone.utc
    ).isoformat()

    with closing(get_connection()) as conn:

        conn.execute("""
            INSERT INTO profiles (
                user_id,
                profile_name,
                embedding,
                nonce,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            user_id,
            profile_name,
            encrypted_data,
            nonce,
            created_at
        ))

        conn.commit()

    return user_id


# Load all profiles
def load_profiles():

    profiles = {}

    with closing(get_connection()) as conn:

        rows = conn.execute("""
            SELECT profile_name, embedding, nonce
            FROM profiles
        """).fetchall()

    for profile_name, encrypted_data, nonce in rows:

        embedding = decrypt_embedding(
            encrypted_data,
            nonce
        )

        profiles[profile_name] = embedding

    return profiles


# List profile names
def list_profiles():

    with closing(get_connection()) as conn:

        rows = conn.execute("""
            SELECT profile_name
            FROM profiles
            ORDER BY profile_name
        """).fetchall()

    return [row[0] for row in rows]


# Delete profile
def delete_profile(profile_name):

    with closing(get_connection()) as conn:

        cursor = conn.execute("""
            DELETE FROM profiles
            WHERE profile_name = ?
        """, (profile_name,))

        conn.commit()

        return cursor.rowcount > 0
