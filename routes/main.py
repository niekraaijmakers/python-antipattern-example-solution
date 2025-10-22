"""
Main routes for the application.
"""
from flask import Blueprint, render_template

# Create blueprint
main_bp = Blueprint('main', __name__)


def init_main_routes():
    """Initialize main routes."""
    
    @main_bp.route('/')
    def index():
        """Home page route."""
        return render_template('index.html')
    
    return main_bp

