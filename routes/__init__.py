"""
Routes package for the application.
Organizing routes by blueprint improves maintainability and scalability.
"""
from routes.main import init_main_routes
from routes.students import init_student_routes
from routes.grades import init_grade_routes


def init_routes(app, student_service, grade_service):
    """
    Initialize all routes with their services.
    
    This function:
    1. Initializes each blueprint with its required services
    2. Registers all blueprints with the Flask app
    
    Args:
        app: Flask application instance
        student_service: StudentService instance
        grade_service: GradeService instance
    """
    # Initialize blueprints
    main_bp = init_main_routes()
    students_bp = init_student_routes(student_service)
    grades_bp = init_grade_routes(grade_service)
    
    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(students_bp)
    app.register_blueprint(grades_bp)


# Export for backwards compatibility
__all__ = ['init_routes']

