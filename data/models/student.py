"""
Student model.
Represents a student entity in the system.
"""


class Student:
    """Student model representing a student entity."""
    
    def __init__(self, id=None, name=None, email=None, age=None, major=None, gpa=None):
        self.id = id
        self.name = name
        self.email = email
        self.age = age
        self.major = major
        self.gpa = gpa
    
    def to_dict(self):
        """Convert student object to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'age': self.age,
            'major': self.major,
            'gpa': self.gpa
        }
    
    @classmethod
    def from_tuple(cls, data):
        """Create Student object from database tuple."""
        if not data:
            return None
        return cls(
            id=data[0],
            name=data[1],
            email=data[2],
            age=data[3],
            major=data[4],
            gpa=data[5]
        )

