"""
Core package - Infrastructure and configuration.

This package contains core application infrastructure:
- config: Application configuration
- database: Database connection management
"""

from .config import config, Config, DevelopmentConfig, ProductionConfig
from .database import Database

__all__ = ['config', 'Config', 'DevelopmentConfig', 'ProductionConfig', 'Database']

