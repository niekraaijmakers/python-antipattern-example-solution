"""
Grade routes/controllers.
Handles all grade-related HTTP endpoints.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash

# Create blueprint
grades_bp = Blueprint('grades', __name__, url_prefix='/grades')


def init_grade_routes(grade_service):
    """Initialize grade routes with service dependency."""
    
    @grades_bp.route('/')
    def list_grades():
        """Display list of grades."""
        student_filter = request.args.get('student', '').strip()
        course_filter = request.args.get('course', '').strip()
        semester_filter = request.args.get('semester', '').strip()
        
        grades = grade_service.get_all_grades(
            student_filter=student_filter,
            course_filter=course_filter,
            semester_filter=semester_filter
        )
        students = grade_service.get_all_students()
        semesters = grade_service.get_all_semesters()
        courses = grade_service.get_all_courses()
        
        return render_template(
            'grades/overview.html',
            grades=grades,
            students=students,
            semesters=semesters,
            courses=courses,
            student_filter=student_filter,
            course_filter=course_filter,
            semester_filter=semester_filter
        )
    
    @grades_bp.route('/create', methods=['POST'])
    def create_grade():
        """Handle grade creation."""
        student_id = request.form.get('student_id', '').strip()
        course = request.form.get('course', '').strip()
        grade = request.form.get('grade', '').strip()
        semester = request.form.get('semester', '').strip()
        credits = request.form.get('credits', '').strip()
        
        success, message, grade_id = grade_service.create_grade(
            student_id, course, grade, semester, credits
        )
        
        if success:
            flash(message, 'success')
        else:
            flash(message, 'error')
        
        return redirect(url_for('grades.list_grades'))
    
    @grades_bp.route('/<int:grade_id>/delete', methods=['POST'])
    def delete_grade(grade_id):
        """Handle grade deletion."""
        success, message = grade_service.delete_grade(grade_id)
        
        if success:
            flash(message, 'success')
        else:
            flash(message, 'error')
        
        return redirect(url_for('grades.list_grades'))
    
    return grades_bp

