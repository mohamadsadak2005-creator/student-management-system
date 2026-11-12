"""Demonstration dataset used for the sprint review and the screenshots.

The data is deterministic so that every team member obtains the same screens
when running ``flask seed``.
"""

from __future__ import annotations

from .database import reset_db
from .services import courses as course_service
from .services import grades as grade_service
from .services import students as student_service


STUDENTS = [
    ("Amine", "Benali", "amine.benali@univ-biskra.dz", "Software Engineering", 2023, "2002-04-18", "0550 11 22 33"),
    ("Sara", "Merabet", "sara.merabet@univ-biskra.dz", "Software Engineering", 2023, "2002-09-02", "0550 44 55 66"),
    ("Yacine", "Khelifi", "yacine.khelifi@univ-biskra.dz", "Computer Science", 2023, "2001-12-11", "0661 22 33 44"),
    ("Nour", "Boudjema", "nour.boudjema@univ-biskra.dz", "Information Systems", 2023, "2002-01-25", "0770 88 99 00"),
    ("Imane", "Zerrouki", "imane.zerrouki@univ-biskra.dz", "Artificial Intelligence", 2024, "2003-06-30", "0555 10 20 30"),
    ("Karim", "Haddad", "karim.haddad@univ-biskra.dz", "Computer Science", 2024, "2003-02-14", "0662 31 41 51"),
    ("Lina", "Bouchareb", "lina.bouchareb@univ-biskra.dz", "Networks & Security", 2024, "2003-08-07", "0771 61 71 81"),
    ("Mehdi", "Saadi", "mehdi.saadi@univ-biskra.dz", "Software Engineering", 2024, "2003-11-19", "0556 91 01 11"),
    ("Rania", "Meziane", "rania.meziane@univ-biskra.dz", "Information Systems", 2025, "2004-03-23", "0663 12 13 14"),
    ("Ilyes", "Belaid", "ilyes.belaid@univ-biskra.dz", "Artificial Intelligence", 2025, "2004-07-15", "0772 15 16 17"),
    ("Meriem", "Cherif", "meriem.cherif@univ-biskra.dz", "Computer Science", 2025, "2004-10-05", "0557 18 19 20"),
    ("Oussama", "Guerroudj", "oussama.guerroudj@univ-biskra.dz", "Networks & Security", 2022, "2000-05-28", "0664 21 22 23"),
]

COURSES = [
    ("CS101", "Algorithms and Data Structures", "Dr. H. Ouaar", "S1", 6),
    ("CS102", "Object-Oriented Programming", "Dr. A. Slimani", "S1", 5),
    ("SE201", "Agile Management Methods", "Dr. H. Ouaar", "S2", 4),
    ("DB301", "Database Systems", "Dr. M. Laid", "S2", 5),
    ("AI401", "Introduction to Machine Learning", "Dr. S. Boukhlifa", "S3", 4),
    ("NW302", "Computer Networks", "Dr. R. Adjali", "S3", 4),
]

#: (student index, course index, exam type, score)
GRADES = [
    (0, 0, "CC", 15.5), (0, 0, "TP", 17.0), (0, 0, "Exam", 14.5),
    (0, 2, "CC", 16.0), (0, 2, "TP", 18.0), (0, 2, "Exam", 15.0),
    (0, 3, "CC", 14.0), (0, 3, "Exam", 13.5),
    (1, 0, "CC", 13.0), (1, 0, "TP", 15.0), (1, 0, "Exam", 12.5),
    (1, 2, "CC", 14.5), (1, 2, "TP", 16.5), (1, 2, "Exam", 13.0),
    (1, 1, "CC", 12.0), (1, 1, "Exam", 11.5),
    (2, 0, "CC", 9.5), (2, 0, "TP", 12.0), (2, 0, "Exam", 8.5),
    (2, 1, "CC", 10.0), (2, 1, "TP", 11.0), (2, 1, "Exam", 9.0),
    (2, 4, "CC", 11.5), (2, 4, "Exam", 10.5),
    (3, 2, "CC", 15.0), (3, 2, "TP", 16.0), (3, 2, "Exam", 14.0),
    (3, 3, "CC", 13.5), (3, 3, "TP", 14.5), (3, 3, "Exam", 12.0),
    (4, 2, "CC", 17.0), (4, 2, "TP", 18.5), (4, 2, "Exam", 16.0),
    (4, 4, "CC", 16.5), (4, 4, "TP", 17.5), (4, 4, "Exam", 15.5),
    (5, 0, "CC", 8.0), (5, 0, "TP", 9.5), (5, 0, "Exam", 7.0),
    (5, 1, "CC", 9.0), (5, 1, "TP", 10.0), (5, 1, "Exam", 8.0),
    (6, 5, "CC", 14.0), (6, 5, "TP", 15.5), (6, 5, "Exam", 13.5),
    (7, 0, "CC", 12.5), (7, 0, "TP", 13.0), (7, 0, "Exam", 11.0),
    (7, 2, "CC", 13.0), (7, 2, "TP", 14.0), (7, 2, "Exam", 12.5),
    (8, 3, "CC", 16.0), (8, 3, "TP", 17.0), (8, 3, "Exam", 14.0),
    (9, 4, "CC", 15.0), (9, 4, "TP", 16.5), (9, 4, "Exam", 14.5),
    (10, 0, "CC", 11.0), (10, 0, "TP", 12.5), (10, 0, "Exam", 10.0),
    (10, 1, "CC", 12.0), (10, 1, "Exam", 11.0),
    (11, 5, "CC", 10.5), (11, 5, "TP", 11.5), (11, 5, "Exam", 9.5),
]


def seed_database() -> dict:
    """Reset the database and insert the demonstration dataset."""
    reset_db()

    student_ids = []
    for first, last, email, program, year, birth, phone in STUDENTS:
        student_ids.append(
            student_service.create_student(
                {
                    "first_name": first,
                    "last_name": last,
                    "email": email,
                    "program": program,
                    "enrollment_year": year,
                    "date_of_birth": birth,
                    "phone": phone,
                    "status": "Active",
                }
            )
        )

    course_ids = []
    for code, title, teacher, semester, credits in COURSES:
        course_ids.append(
            course_service.create_course(
                {
                    "code": code,
                    "title": title,
                    "teacher": teacher,
                    "semester": semester,
                    "credits": credits,
                }
            )
        )

    for student_index, course_index, exam_type, score in GRADES:
        grade_service.create_grade(
            {
                "student_id": student_ids[student_index],
                "course_id": course_ids[course_index],
                "exam_type": exam_type,
                "score": score,
            }
        )

    return {"students": len(student_ids), "courses": len(course_ids), "grades": len(GRADES)}
