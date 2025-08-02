"""
Flask Application Factory
========================

This module implements the Application Factory pattern for creating Flask applications.
It provides a centralized way to create and configure the Flask app with different
configurations for development, production, and testing environments.

The factory pattern allows for:
- Multiple configuration environments
- Lazy loading of extensions and blueprints
- Easy testing with different configurations
- Clean separation of concerns

Architecture:
- Application Factory Pattern
- Blueprint-based modular routing
- Configuration-based initialization
- Extension management

Dependencies:
- Flask: Web framework
- Flask-CORS: Cross-origin resource sharing
- Custom blueprints: api, main
- Configuration system

Author: AI Assistant
Date: 2025
"""

from flask import Flask
from flask_cors import CORS
from app.config import config

def create_app(config_name='development'):
    """
    Application factory function for creating Flask applications.
    
    This function implements the Factory Pattern to create Flask app instances
    with different configurations. It's the central point for app initialization.
    
    Args:
        config_name (str): Configuration environment name ('development', 'production', 'testing')
                          Defaults to 'development'
    
    Returns:
        Flask: Configured Flask application instance
    
    Process:
        1. Create Flask app instance
        2. Load configuration from config object
        3. Initialize Flask extensions (CORS)
        4. Register blueprints for modular routing
        5. Return configured app
    
    Blueprints:
        - api_bp: REST API endpoints (/api/*)
        - main_bp: Main web interface (/)
    
    Extensions:
        - CORS: Enables cross-origin requests for frontend-backend communication
    """
    # Create Flask application instance
    # __name__ tells Flask where to look for templates, static files, etc.
    app = Flask(__name__)
    
    # Load configuration from config object based on environment
    # This sets up database URLs, secret keys, debug settings, etc.
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Initialize Flask extensions
    # CORS allows the frontend to make requests to the backend from different origins
    # This is essential for the chat interface to communicate with the API
    CORS(app)
    
    # Register blueprints for modular routing
    # Blueprints allow us to organize routes into logical groups
    
    # API blueprint: Handles all REST API endpoints (/api/*)
    # This includes chat, exercises, recipes, and other API functionality
    from app.api import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Main blueprint: Handles the main web interface (/)
    # This serves the HTML chat interface
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)
    
    return app 