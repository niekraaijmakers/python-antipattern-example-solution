"""
Grade model.
Represents a grade entity in the system.
"""


class Grade:
    """Grade model representing a grade entity."""
    
    def __init__(self, id=None, student_id=None, course=None, grade=None, 
                 semester=None, credits=None, student_name=None):
        self.id = id
        self.student_id = student_id
        self.course = course
        self.grade = grade
        self.semester = semester
        self.credits = credits
        self.student_name = student_name  # For joined queries
    
    def to_dict(self):
        """Convert grade object to dictionary."""
        result = {
            'id': self.id,
            'student_id': self.student_id,
            'course': self.course,
            'grade': self.grade,
            'semester': self.semester,
            'credits': self.credits
        }
        if self.student_name:
            result['student_name'] = self.student_name
        return result
    
    @classmethod
    def from_tuple(cls, data):
        """Create Grade object from database tuple."""
        if not data:
            return None
        # Handle both simple and joined query results
        if len(data) == 6:
            return cls(
                id=data[0],
                student_id=data[1],
                course=data[2],
                grade=data[3],
                semester=data[4],
                credits=data[5]
            )
        else:  # Joined with student name
            return cls(
                id=data[0],
                student_id=data[1],
                course=data[3],
                grade=data[4],
                semester=data[5],
                credits=data[6],
                student_name=data[2]
            )

