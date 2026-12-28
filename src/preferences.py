
import json

from contextlib import closing
from datetime import datetime, timezone
from src.database import get_connection


# Initialize preferences table
def initialize_preferences():

    with closing(get_connection()) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS preferences (
                user_id TEXT PRIMARY KEY,
                favorite_genres TEXT NOT NULL,
                favorite_artists TEXT NOT NULL,
                preferred_languages TEXT NOT NULL,
                updated_at TEXT NOT NULL,

                FOREIGN KEY (user_id)
                REFERENCES profiles(user_id)
                ON DELETE CASCADE
            )
        """)

        conn.commit()


# Save or update preferences
def save_preferences(
    profile_name,
    genres,
    artists,
    languages
):

    with closing(get_connection()) as conn:

        user = conn.execute("""
            SELECT user_id FROM profiles
            WHERE profile_name = ?
        """, (profile_name,)).fetchone()

        if user is None:
            raise ValueError("Profile not found")

        user_id = user[0]

        updated_at = datetime.now(
            timezone.utc
        ).isoformat()

        conn.execute("""
            INSERT INTO preferences (
                user_id,
                favorite_genres,
                favorite_artists,
                preferred_languages,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?)

            ON CONFLICT(user_id) DO UPDATE SET
                favorite_genres = excluded.favorite_genres,
                favorite_artists = excluded.favorite_artists,
                preferred_languages = excluded.preferred_languages,
                updated_at = excluded.updated_at

        """, (
            user_id,
            json.dumps(genres),
            json.dumps(artists),
            json.dumps(languages),
            updated_at
        ))

        conn.commit()

    return True


# Retrieve user preferences
def get_preferences(profile_name):

    with closing(get_connection()) as conn:

        row = conn.execute("""
            SELECT
                preferences.favorite_genres,
                preferences.favorite_artists,
                preferences.preferred_languages,
                preferences.updated_at

            FROM preferences

            JOIN profiles
            ON preferences.user_id = profiles.user_id

            WHERE profiles.profile_name = ?

        """, (profile_name,)).fetchone()

    if row is None:
        return None

    return {
        "profile_name": profile_name,
        "favorite_genres": json.loads(row[0]),
        "favorite_artists": json.loads(row[1]),
        "preferred_languages": json.loads(row[2]),
        "updated_at": row[3]
    }


# Delete user preferences
def delete_preferences(profile_name):

    with closing(get_connection()) as conn:

        cursor = conn.execute("""
            DELETE FROM preferences

            WHERE user_id = (
                SELECT user_id FROM profiles
                WHERE profile_name = ?
            )
        """, (profile_name,))

        conn.commit()

        return cursor.rowcount > 0
