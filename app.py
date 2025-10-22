"""
Main application file.
This is the entry point for the Flask application.
"""
import os
from flask import Flask
from core import config, Database
from data.services.student_service import StudentService
from data.services.grade_service import GradeService
from routes import init_routes


def create_app(config_name='development'):
    """
    Application factory pattern.
    This allows creating multiple app instances with different configurations.
    """
    # Configure Flask to use web/ directory for HTML templates, CSS, and JS
    app = Flask(__name__,
                template_folder='web/html',
                static_folder='web')
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize database
    db = Database(app.config['DATABASE_PATH'])
    if not os.path.exists(app.config['DATABASE_PATH']):
        db.initialize()
    
    # Initialize services
    student_service = StudentService(db)
    grade_service = GradeService(db)
    
    # Initialize routes
    init_routes(app, student_service, grade_service)
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)

