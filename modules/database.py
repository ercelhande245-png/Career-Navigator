
import sqlite3
from pathlib import Path
from uuid import uuid4


# =====================================
# DATABASE LOCATION
# =====================================

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATA_DIR / "career_navigator.db"


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# =====================================
# CREATE / UPDATE DATABASE TABLE
# =====================================

def initialize_database():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS student_profiles (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            profile_id TEXT UNIQUE NOT NULL,
            name TEXT,
            education_level TEXT,
            degree_or_stream TEXT,
            academic_year TEXT,
            interests TEXT,
            skills TEXT,
            study_hours TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # Safely add new columns without deleting existing profiles.

    existing_columns = {
        column["name"]
        for column in connection.execute(
            "PRAGMA table_info(student_profiles)"
        ).fetchall()
    }

    new_columns = {
        "class10_pathway": "TEXT",
        "subject_combination": "TEXT"
    }

    for column_name, column_type in new_columns.items():

        if column_name not in existing_columns:

            connection.execute(
                f"ALTER TABLE student_profiles "
                f"ADD COLUMN {column_name} {column_type}"
            )

    connection.commit()
    connection.close()


# =====================================
# PROFILE VALUE CONVERSION
# =====================================

def convert_to_list(value):

    if isinstance(value, list):
        return value

    if isinstance(value, str):
        return [
            item.strip()
            for item in value.split(",")
            if item.strip()
        ]

    return []


# =====================================
# SAVE STUDENT PROFILE
# =====================================

def save_profile(profile):

    connection = get_connection()

    profile_id = "ACN-" + uuid4().hex[:8].upper()

    connection.execute("""
        INSERT INTO student_profiles (

            profile_id,
            name,
            education_level,
            degree_or_stream,
            academic_year,
            interests,
            skills,
            study_hours,
            class10_pathway,
            subject_combination

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

    """, (

        profile_id,
        profile.get("name", ""),
        profile.get("education_level", ""),
        profile.get("degree_or_stream", ""),
        profile.get("academic_year", ""),
        ", ".join(convert_to_list(profile.get("interests", []))),
        ", ".join(convert_to_list(profile.get("skills", []))),
        profile.get("study_hours", ""),
        profile.get("class10_pathway", ""),
        profile.get("subject_combination", "")

    ))

    connection.commit()
    connection.close()

    return profile_id


# =====================================
# RETRIEVE STUDENT PROFILE
# =====================================

def get_profile(profile_id):

    connection = get_connection()

    result = connection.execute("""
        SELECT *
        FROM student_profiles
        WHERE profile_id = ?
    """, (profile_id.strip().upper(),)).fetchone()

    connection.close()

    return dict(result) if result else None


# =====================================
# UPDATE STUDENT PROFILE
# =====================================

def update_profile(profile_id, profile):

    connection = get_connection()

    cursor = connection.execute("""
        UPDATE student_profiles

        SET
            name = ?,
            education_level = ?,
            degree_or_stream = ?,
            academic_year = ?,
            interests = ?,
            skills = ?,
            study_hours = ?,
            class10_pathway = ?,
            subject_combination = ?

        WHERE profile_id = ?

    """, (

        profile.get("name", ""),
        profile.get("education_level", ""),
        profile.get("degree_or_stream", ""),
        profile.get("academic_year", ""),
        ", ".join(convert_to_list(profile.get("interests", []))),
        ", ".join(convert_to_list(profile.get("skills", []))),
        profile.get("study_hours", ""),
        profile.get("class10_pathway", ""),
        profile.get("subject_combination", ""),
        profile_id.strip().upper()

    ))

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated
