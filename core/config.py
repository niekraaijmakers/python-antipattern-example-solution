"""
Configuration settings for the application.
Separating configuration from code is a best practice.
"""
import os

class Config:
    """Base configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'students.db')
    
class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True
    
class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
    
# Dictionary to easily select configuration
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

