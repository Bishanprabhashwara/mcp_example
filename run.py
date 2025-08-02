#!/usr/bin/env python3
"""
AI Chat Assistant - Main Application Entry Point
===============================================

This file serves as the main entry point for the AI Chat Assistant application.
It initializes the Flask application and starts the development server.

The application provides:
- Exercise recommendations with animated GIFs
- Recipe suggestions with food photos  
- General fitness and nutrition advice
- Interactive chat interface

Architecture:
- Flask web framework for the backend
- MCP (Model Context Protocol) for AI tool integration
- External APIs: RapidAPI ExerciseDB, Spoonacular, Google Gemini
- Clean Architecture with service layer pattern

Author: AI Assistant
Date: 2025
"""

import os
import sys
from app import create_app

def main():
    """
    Main application entry point.
    
    This function:
    1. Reads configuration from environment variables
    2. Creates the Flask application instance using the factory pattern
    3. Starts the development server with debug mode enabled
    4. Handles graceful shutdown on Ctrl+C
    
    Environment Variables:
        FLASK_CONFIG: Configuration environment (development/production/testing)
                      Defaults to 'development' if not set
    
    Server Configuration:
        Host: 0.0.0.0 (accessible from any network interface)
        Port: 5000 (standard Flask development port)
        Debug: Enabled based on app configuration
    """
    # Get configuration from environment variable, default to development
    config_name = os.environ.get('FLASK_CONFIG', 'development')
    
    # Create application instance using the factory pattern
    # This allows for different configurations (dev, prod, test)
    app = create_app(config_name)
    
    # Display startup information to the user
    print("🤖 Starting AI Chat Assistant...")
    print(f"📱 Configuration: {config_name}")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Start the Flask development server
        # debug=True enables auto-reload on code changes
        # host='0.0.0.0' makes the server accessible from other devices on the network
        # port=5000 is the standard Flask development port
        app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        # Handle graceful shutdown when user presses Ctrl+C
        print("\n👋 Goodbye! Server stopped.")
    except Exception as e:
        # Handle any other errors during startup
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    # Only run the main function if this file is executed directly
    # (not when imported as a module)
    main() 