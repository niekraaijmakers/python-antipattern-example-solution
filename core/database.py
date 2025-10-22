"""
Database connection and initialization.
Separating database logic provides better maintainability and testability.
"""
import sqlite3
from contextlib import contextmanager

class Database:
    """Database connection manager."""
    
    def __init__(self, db_path):
        self.db_path = db_path
    
    @contextmanager
    def get_connection(self):
        """
        Context manager for database connections.
        Ensures connections are properly closed even if errors occur.
        """
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
        finally:
            conn.close()
    
    def initialize(self):
        """Initialize database with tables and sample data."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create tables
            cursor.execute('DROP TABLE IF EXISTS students')
            cursor.execute('DROP TABLE IF EXISTS grades')
            
            cursor.execute('''
                CREATE TABLE students (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    age INTEGER,
                    major TEXT,
                    gpa REAL
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE grades (
                    id INTEGER PRIMARY KEY,
                    student_id INTEGER NOT NULL,
                    course TEXT NOT NULL,
                    grade TEXT NOT NULL,
                    semester TEXT NOT NULL,
                    credits INTEGER NOT NULL,
                    FOREIGN KEY (student_id) REFERENCES students(id)
                )
            ''')
            
            # Insert sample data
            students = [
                (1, "Alice Johnson", "alice@email.com", 20, "Computer Science", 3.8),
                (2, "Bob Smith", "bob@email.com", 22, "Mathematics", 3.5),
                (3, "Charlie Brown", "charlie@email.com", 21, "Physics", 3.9),
                (4, "Diana Prince", "diana@email.com", 19, "Engineering", 3.7),
                (5, "Edward Norton", "edward@email.com", 23, "Computer Science", 3.2),
                (6, "Fiona Apple", "fiona@email.com", 20, "Biology", 3.6),
                (7, "George Lucas", "george@email.com", 22, "Film Studies", 3.4),
                (8, "Hannah Montana", "hannah@email.com", 21, "Music", 3.9),
                (9, "Ian McKellen", "ian@email.com", 24, "Theater", 3.1),
                (10, "Julia Roberts", "julia@email.com", 20, "Chemistry", 3.8)
            ]
            
            cursor.executemany('INSERT INTO students VALUES (?,?,?,?,?,?)', students)
            
            grades = [
                (1, 1, "Introduction to Programming", "A", "Fall 2024", 4),
                (2, 1, "Data Structures", "A-", "Fall 2024", 4),
                (3, 1, "Web Development", "B+", "Spring 2024", 3),
                (4, 2, "Calculus I", "B", "Fall 2024", 4),
                (5, 2, "Linear Algebra", "A-", "Fall 2024", 3),
                (6, 3, "Quantum Mechanics", "A", "Fall 2024", 4),
                (7, 3, "Classical Mechanics", "A", "Spring 2024", 4),
                (8, 4, "Thermodynamics", "B+", "Fall 2024", 3),
                (9, 4, "Circuit Design", "A-", "Fall 2024", 4),
                (10, 5, "Operating Systems", "C+", "Fall 2024", 4),
                (11, 5, "Computer Networks", "B", "Spring 2024", 3),
                (12, 6, "Molecular Biology", "A-", "Fall 2024", 4),
                (13, 6, "Genetics", "A", "Spring 2024", 4),
                (14, 7, "Film History", "B+", "Fall 2024", 3),
                (15, 7, "Screenwriting", "B", "Spring 2024", 3),
                (16, 8, "Music Theory", "A", "Fall 2024", 4),
                (17, 8, "Performance Art", "A", "Fall 2024", 2),
                (18, 9, "Shakespeare Studies", "C", "Fall 2024", 3),
                (19, 9, "Modern Drama", "B-", "Spring 2024", 3),
                (20, 10, "Organic Chemistry", "A-", "Fall 2024", 4),
                (21, 10, "Analytical Chemistry", "A", "Spring 2024", 3)
            ]
            
            cursor.executemany('INSERT INTO grades VALUES (?,?,?,?,?,?)', grades)
            
            conn.commit()

