"""
Models package - Data models and entities.

This package contains all data model classes:
- Student: Student entity model
- Grade: Grade entity model
"""

from .student import Student
from .grade import Grade

__all__ = ['Student', 'Grade']

