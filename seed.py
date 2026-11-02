"""Seed the local database with the demonstration dataset.

Usage
-----
    python seed.py
"""

from app import create_app
from app.seed_data import seed_database


if __name__ == "__main__":
    app = create_app("development")
    with app.app_context():
        result = seed_database()
    print(
        f"Seeded {result['students']} students, {result['courses']} courses "
        f"and {result['grades']} grades."
    )
