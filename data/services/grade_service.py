"""
Grade Service - Business logic for grade operations.
This service handles all grade-related business logic and data access.
"""
from data.models.grade import Grade


class GradeService:
    """Service class for grade-related operations."""
    
    def __init__(self, database):
        self.db = database
    
    def get_all_grades(self, student_filter=None, course_filter=None, semester_filter=None):
        """
        Get all grades with optional filtering.
        
        Returns:
            List of Grade objects with student names
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            
            query = """
                SELECT g.id, g.student_id, s.name, g.course, g.grade, g.semester, g.credits 
                FROM grades g 
                JOIN students s ON g.student_id = s.id 
                WHERE 1=1
            """
            params = []
            
            if student_filter:
                query += " AND s.name LIKE ?"
                params.append(f'%{student_filter}%')
            if course_filter:
                query += " AND g.course LIKE ?"
                params.append(f'%{course_filter}%')
            if semester_filter:
                query += " AND g.semester = ?"
                params.append(semester_filter)
            
            query += " ORDER BY g.semester DESC, s.name"
            
            cursor.execute(query, params)
            return [Grade.from_tuple(row) for row in cursor.fetchall()]
    
    def get_all_students(self):
        """Get all students for dropdown."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name FROM students ORDER BY name")
            return cursor.fetchall()
    
    def get_all_semesters(self):
        """Get list of all unique semesters."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT semester FROM grades ORDER BY semester")
            return [row[0] for row in cursor.fetchall()]
    
    def get_all_courses(self):
        """Get list of all unique courses."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT course FROM grades ORDER BY course")
            return [row[0] for row in cursor.fetchall()]
    
    def create_grade(self, student_id, course, grade, semester, credits):
        """
        Create a new grade entry.
        
        Returns:
            Tuple of (success: bool, message: str, grade_id: int or None)
        """
        # Validation
        errors = []
        if not student_id:
            errors.append("Student is required")
        if not course or len(course) < 2:
            errors.append("Course name must be at least 2 characters")
        if not grade:
            errors.append("Grade is required")
        
        valid_grades = ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D', 'F']
        if grade and grade not in valid_grades:
            errors.append("Invalid grade")
        
        if not semester:
            errors.append("Semester is required")
        
        if credits:
            try:
                credits = int(credits)
                if credits < 1 or credits > 6:
                    errors.append("Credits must be between 1 and 6")
            except ValueError:
                errors.append("Credits must be a number")
        else:
            credits = 3  # Default value
        
        if errors:
            return False, "; ".join(errors), None
        
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                
                # Verify student exists
                cursor.execute("SELECT id FROM students WHERE id = ?", (student_id,))
                if not cursor.fetchone():
                    return False, "Student not found", None
                
                cursor.execute(
                    "INSERT INTO grades (student_id, course, grade, semester, credits) VALUES (?, ?, ?, ?, ?)",
                    (student_id, course, grade, semester, credits)
                )
                conn.commit()
                return True, "Grade added successfully", cursor.lastrowid
        except Exception as e:
            return False, f"Database error: {str(e)}", None
    
    def delete_grade(self, grade_id):
        """
        Delete a grade entry.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                
                # Check if grade exists
                cursor.execute("SELECT id FROM grades WHERE id = ?", (grade_id,))
                if not cursor.fetchone():
                    return False, "Grade not found"
                
                cursor.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
                conn.commit()
                
                return True, "Grade deleted successfully"
        except Exception as e:
            return False, f"Error deleting grade: {str(e)}"

