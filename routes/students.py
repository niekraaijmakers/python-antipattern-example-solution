"""
Student routes/controllers.
Handles all student-related HTTP endpoints.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash

# Create blueprint
students_bp = Blueprint('students', __name__, url_prefix='/students')


def init_student_routes(student_service):
    """Initialize student routes with service dependency."""
    
    @students_bp.route('/')
    def list_students():
        """Display list of students."""
        search = request.args.get('search', '').strip()
        major = request.args.get('major', '').strip()
        
        students = student_service.get_all_students(search=search, major=major)
        majors = student_service.get_all_majors()
        
        return render_template(
            'students/overview.html',
            students=students,
            majors=majors,
            search=search,
            selected_major=major
        )
    
    @students_bp.route('/create', methods=['POST'])
    def create_student():
        """Handle student creation."""
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        age = request.form.get('age', '').strip()
        major = request.form.get('major', '').strip()
        gpa = request.form.get('gpa', '').strip()
        
        success, message, student_id = student_service.create_student(
            name, email, age, major, gpa
        )
        
        if success:
            flash(message, 'success')
        else:
            flash(message, 'error')
        
        return redirect(url_for('students.list_students'))
    
    @students_bp.route('/<int:student_id>/delete', methods=['POST'])
    def delete_student(student_id):
        """Handle student deletion."""
        success, message = student_service.delete_student(student_id)
        
        if success:
            flash(message, 'success')
        else:
            flash(message, 'error')
        
        return redirect(url_for('students.list_students'))
    
    return students_bp

