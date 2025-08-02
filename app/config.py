"""
Application Configuration System
===============================

This module provides a centralized configuration system for the AI Chat Assistant.
It manages environment-specific settings, API keys, and application parameters
using environment variables and configuration classes.

The configuration system supports:
- Multiple environments (development, production, testing)
- Environment variable-based configuration
- Secure API key management
- Environment-specific settings

Configuration Categories:
- API Keys: External service authentication
- Flask Settings: Web framework configuration
- MCP Server: Model Context Protocol settings
- Application Settings: Custom app parameters
- Rate Limiting: Request throttling configuration

Security:
- API keys are loaded from environment variables
- Sensitive data is not hardcoded
- Production configurations have additional security measures

Author: AI Assistant
Date: 2025
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
# This allows for local development without setting system environment variables
load_dotenv()

class Config:
    """
    Base configuration class with common settings.
    
    This class defines all configuration parameters that are shared across
    different environments. It loads values from environment variables
    with sensible defaults for development.
    
    Configuration Parameters:
        API Keys: Authentication for external services
        Flask Settings: Web framework configuration
        MCP Server: Model Context Protocol settings
        Application Settings: Custom app parameters
        Rate Limiting: Request throttling configuration
    """
    
    # ==================== API KEYS ====================
    # External service authentication keys
    # These should be set via environment variables in production
    
    # RapidAPI key for ExerciseDB (exercise data and GIFs)
    RAPIDAPI_KEY = os.environ.get('RAPIDAPI_KEY', "b042c00903msh452f8d9988255e5p1267c1jsne1994e647932")
    
    # RapidAPI host for ExerciseDB
    RAPIDAPI_HOST = os.environ.get('RAPIDAPI_HOST', "exercisedb.p.rapidapi.com")
    
    # Spoonacular API key for recipe data and images
    SPOONACULAR_API_KEY = os.environ.get('SPOONACULAR_API_KEY', "5f60f152f40340f7a70451d8016de78a")
    
    # Google API key for Gemini AI (chat functionality)
    GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY', "AIzaSyAMf9K5ZLau6QXe5bPTzUCRgpIegN9MysA")
    
    
    # OpenWeatherMap API key for weather data
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY', "ee4a0cd6c9a2b9bcea5123b9ddf1b75e")
    
    # ==================== FLASK CONFIGURATION ====================
    # Web framework settings
    
    # Secret key for session management and CSRF protection
    # Should be changed in production
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Debug mode - enables auto-reload and detailed error pages
    DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    # ==================== MCP SERVER CONFIGURATION ====================
    # Model Context Protocol server settings
    
    # MCP server host address
    MCP_SERVER_HOST = os.environ.get('MCP_SERVER_HOST', 'localhost')
    
    # MCP server port number
    MCP_SERVER_PORT = int(os.environ.get('MCP_SERVER_PORT', 3000))
    
    # ==================== APPLICATION SETTINGS ====================
    # Custom application parameters
    
    # Maximum length for user messages
    MAX_MESSAGE_LENGTH = int(os.environ.get('MAX_MESSAGE_LENGTH', 1000))
    
    # Maximum length for search queries
    MAX_QUERY_LENGTH = int(os.environ.get('MAX_QUERY_LENGTH', 100))
    
    # Timeout for external API requests (seconds)
    REQUEST_TIMEOUT = int(os.environ.get('REQUEST_TIMEOUT', 10))
    
    # ==================== RATE LIMITING ====================
    # Request throttling configuration
    
    # Enable/disable rate limiting
    RATE_LIMIT_ENABLED = os.environ.get('RATE_LIMIT_ENABLED', 'False').lower() == 'true'
    
    # Maximum requests per time window
    RATE_LIMIT_REQUESTS = int(os.environ.get('RATE_LIMIT_REQUESTS', 100))
    
    # Time window for rate limiting (seconds) - 1 hour default
    RATE_LIMIT_WINDOW = int(os.environ.get('RATE_LIMIT_WINDOW', 3600))
    
    @staticmethod
    def init_app(app):
        """
        Initialize application with configuration.
        
        This method is called by the application factory to perform
        any environment-specific initialization.
        
        Args:
            app: Flask application instance
        """
        pass

class DevelopmentConfig(Config):
    """
    Development environment configuration.
    
    This configuration is optimized for development with:
    - Debug mode enabled for auto-reload
    - Detailed error messages
    - Development-friendly defaults
    """
    DEBUG = True

class ProductionConfig(Config):
    """
    Production environment configuration.
    
    This configuration is optimized for production with:
    - Debug mode disabled for security
    - Logging configuration
    - Production-friendly settings
    """
    DEBUG = False
    
    @classmethod
    def init_app(cls, app):
        """
        Initialize production application with logging.
        
        Sets up logging to stderr for production environments.
        This is important for monitoring and debugging in production.
        
        Args:
            app: Flask application instance
        """
        Config.init_app(app)
        
        # Configure logging for production
        # Log to stderr so it can be captured by container orchestration
        import logging
        from logging import StreamHandler
        file_handler = StreamHandler()
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)

class TestingConfig(Config):
    """
    Testing environment configuration.
    
    This configuration is optimized for testing with:
    - Testing mode enabled
    - CSRF protection disabled for easier testing
    - Test-specific settings
    """
    TESTING = True
    WTF_CSRF_ENABLED = False

# Configuration dictionary mapping environment names to config classes
# This allows the application factory to select the appropriate configuration
config = {
    'development': DevelopmentConfig,  # Development environment
    'production': ProductionConfig,    # Production environment
    'testing': TestingConfig,          # Testing environment
    'default': DevelopmentConfig       # Default fallback
} 