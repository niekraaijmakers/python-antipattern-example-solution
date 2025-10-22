"""
Student Service - Business logic for student operations.
This service handles all student-related business logic and data access.
"""
from data.models.student import Student


class StudentService:
    """Service class for student-related operations."""
    
    def __init__(self, database):
        self.db = database
    
    def get_all_students(self, search=None, major=None):
        """
        Get all students with optional filtering.
        
        Args:
            search: Optional search term for student name
            major: Optional major filter
            
        Returns:
            List of Student objects
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            
            if search:
                cursor.execute(
                    "SELECT * FROM students WHERE name LIKE ? ORDER BY name",
                    (f'%{search}%',)
                )
            elif major:
                cursor.execute(
                    "SELECT * FROM students WHERE major = ? ORDER BY name",
                    (major,)
                )
            else:
                cursor.execute("SELECT * FROM students ORDER BY name")
            
            return [Student.from_tuple(row) for row in cursor.fetchall()]
    
    def get_student_by_id(self, student_id):
        """Get a single student by ID."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
            return Student.from_tuple(cursor.fetchone())
    
    def get_all_majors(self):
        """Get list of all unique majors."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT major FROM students ORDER BY major")
            return [row[0] for row in cursor.fetchall()]
    
    def create_student(self, name, email, age, major, gpa):
        """
        Create a new student.
        
        Returns:
            Tuple of (success: bool, message: str, student_id: int or None)
        """
        # Validation
        errors = []
        if not name or len(name) < 2:
            errors.append("Name must be at least 2 characters")
        if not email or '@' not in email:
            errors.append("Invalid email address")
        if age is not None:
            try:
                age = int(age)
                if age < 16 or age > 100:
                    errors.append("Age must be between 16 and 100")
            except ValueError:
                errors.append("Age must be a number")
        if gpa is not None:
            try:
                gpa = float(gpa)
                if gpa < 0 or gpa > 4.0:
                    errors.append("GPA must be between 0 and 4.0")
            except ValueError:
                errors.append("GPA must be a number")
        
        if errors:
            return False, "; ".join(errors), None
        
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO students (name, email, age, major, gpa) VALUES (?, ?, ?, ?, ?)",
                    (name, email, age, major, gpa)
                )
                conn.commit()
                return True, "Student created successfully", cursor.lastrowid
        except Exception as e:
            return False, f"Database error: {str(e)}", None
    
    def delete_student(self, student_id):
        """
        Delete a student and all associated grades.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                
                # Check if student exists
                cursor.execute("SELECT id FROM students WHERE id = ?", (student_id,))
                if not cursor.fetchone():
                    return False, "Student not found"
                
                # Delete associated grades first (foreign key constraint)
                cursor.execute("DELETE FROM grades WHERE student_id = ?", (student_id,))
                
                # Delete student
                cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
                conn.commit()
                
                return True, "Student deleted successfully"
        except Exception as e:
            return False, f"Error deleting student: {str(e)}"

