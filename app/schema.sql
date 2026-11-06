-- Student Management System - relational schema (SQLite)
-- Created for Practical Work No. 8 (Agile methods / Git / GitHub / ClickUp)

CREATE TABLE IF NOT EXISTS students (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    student_number  TEXT    NOT NULL UNIQUE,
    first_name      TEXT    NOT NULL,
    last_name       TEXT    NOT NULL,
    email           TEXT    NOT NULL UNIQUE,
    program         TEXT    NOT NULL,
    enrollment_year INTEGER NOT NULL CHECK (enrollment_year BETWEEN 2000 AND 2100),
    date_of_birth   TEXT,
    phone           TEXT,
    status          TEXT    NOT NULL DEFAULT 'Active'
                            CHECK (status IN ('Active', 'Suspended', 'Graduated')),
    created_at      TEXT    NOT NULL DEFAULT (datetime('now')),
    updated_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_students_name  ON students (last_name, first_name);
CREATE INDEX IF NOT EXISTS idx_students_email ON students (email);

CREATE TABLE IF NOT EXISTS courses (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    code       TEXT    NOT NULL UNIQUE,
    title      TEXT    NOT NULL,
    credits    INTEGER NOT NULL CHECK (credits BETWEEN 1 AND 10),
    teacher    TEXT    NOT NULL,
    semester   TEXT    NOT NULL CHECK (semester IN ('S1', 'S2', 'S3', 'S4', 'S5', 'S6')),
    created_at TEXT    NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS grades (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students (id) ON DELETE CASCADE,
    course_id  INTEGER NOT NULL REFERENCES courses (id)  ON DELETE CASCADE,
    exam_type  TEXT    NOT NULL CHECK (exam_type IN ('CC', 'TP', 'Exam')),
    score      REAL    NOT NULL CHECK (score BETWEEN 0 AND 20),
    created_at TEXT    NOT NULL DEFAULT (datetime('now')),
    UNIQUE (student_id, course_id, exam_type)
);

CREATE INDEX IF NOT EXISTS idx_grades_student ON grades (student_id);
CREATE INDEX IF NOT EXISTS idx_grades_course  ON grades (course_id);
