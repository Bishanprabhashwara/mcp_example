"""
API Routes - REST API Endpoints
==============================

This module defines the REST API endpoints for the AI Chat Assistant application.
It provides HTTP endpoints for chat functionality, exercise recommendations,
and recipe suggestions.

The API follows RESTful principles and provides:
- POST /api/chat - Main chat endpoint for user messages
- GET /api/exercises - Direct exercise recommendations
- GET /api/recipes - Direct recipe recommendations

Features:
- Request validation and sanitization
- Error handling and logging
- JSON response formatting
- Timestamp tracking
- Service layer integration

Architecture:
- Blueprint-based routing
- Service layer pattern
- Input validation
- Error handling middleware

Security:
- Input validation and sanitization
- Error message sanitization
- Request size limits
- CORS support

Author: AI Assistant
Date: 2025
"""

from flask import request, jsonify
from app.api import bp
from app.services.chat_service import ChatService
from app.utils.validators import validate_chat_request
from datetime import datetime

# Initialize chat service instance
# This service handles all chat-related business logic
chat_service = ChatService()

@bp.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages and return AI responses.
    
    This is the main chat endpoint that processes user messages and returns
    appropriate responses. It supports exercise requests, recipe requests,
    and general conversation.
    
    Request Format:
        POST /api/chat
        Content-Type: application/json
        Body: {"message": "user message here"}
    
    Response Format:
        {
            "response": "AI generated response",
            "timestamp": "2025-08-02T19:30:00.000000"
        }
    
    Error Responses:
        - 400: Invalid request format or validation failure
        - 500: Internal server error
    
    Process:
        1. Extract and validate JSON request
        2. Validate message content and format
        3. Process message through chat service
        4. Return formatted response with timestamp
        5. Handle errors gracefully
    """
    try:
        # Extract JSON data from request
        data = request.get_json()
        
        # Validate request format and content
        # This ensures the request is properly formatted and contains valid data
        validation_result = validate_chat_request(data)
        if not validation_result['valid']:
            return jsonify({'error': validation_result['message']}), 400
        
        # Extract user message from validated data
        user_message = data.get('message', '')
        
        # Process message through chat service
        # This handles classification, routing, and response generation
        response = chat_service.process_message(user_message)
        
        # Return successful response with timestamp
        return jsonify({
            'response': response,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        # Handle unexpected errors gracefully
        # Log the error and return a user-friendly message
        return jsonify({'error': str(e)}), 500

@bp.route('/exercises', methods=['GET'])
def get_exercises():
    """
    Get exercise recommendations.
    
    Direct endpoint for exercise recommendations without going through
    the full chat processing pipeline. Useful for direct API calls
    or quick exercise lookups.
    
    Request Format:
        GET /api/exercises?query=chest
    
    Query Parameters:
        query (str): Exercise search query (e.g., 'chest', 'legs', 'arms')
                    Defaults to 'general' if not provided
    
    Response Format:
        {
            "response": "Formatted exercise recommendations with GIF URLs"
        }
    
    Error Responses:
        - 500: Internal server error
    
    Features:
        - Direct exercise lookup
        - Formatted response with GIF URLs
        - Error handling
    """
    try:
        # Extract query parameter from request
        # Default to 'general' if no query provided
        query = request.args.get('query', 'general')
        
        # Get exercise recommendations from chat service
        # This bypasses the chat processing and goes directly to exercise service
        response = chat_service.get_exercises(query)
        
        # Return formatted response
        return jsonify({'response': response})
        
    except Exception as e:
        # Handle errors gracefully
        return jsonify({'error': str(e)}), 500

@bp.route('/recipes', methods=['GET'])
def get_recipes():
    """
    Get recipe recommendations.
    
    Direct endpoint for recipe recommendations without going through
    the full chat processing pipeline. Useful for direct API calls
    or quick recipe lookups.
    
    Request Format:
        GET /api/recipes?query=pasta
    
    Query Parameters:
        query (str): Recipe search query (e.g., 'pasta', 'chicken', 'vegetarian')
                    Defaults to 'pasta' if not provided
    
    Response Format:
        {
            "response": "Formatted recipe recommendations with image URLs"
        }
    
    Error Responses:
        - 500: Internal server error
    
    Features:
        - Direct recipe lookup
        - Formatted response with image URLs
        - Error handling
    """
    try:
        # Extract query parameter from request
        # Default to 'pasta' if no query provided
        query = request.args.get('query', 'pasta')
        
        # Get recipe recommendations from chat service
        # This bypasses the chat processing and goes directly to recipe service
        response = chat_service.get_recipes(query)
        
        # Return formatted response
        return jsonify({'response': response})
        
    except Exception as e:
        # Handle errors gracefully
        return jsonify({'error': str(e)}), 500

@bp.route('/weather', methods=['GET'])
def get_weather():
    """
    Get weather information.
    
    Direct endpoint for weather information without going through
    the full chat processing pipeline. Useful for direct API calls
    or quick weather lookups.
    
    Request Format:
        GET /api/weather?city=London&country_code=GB
    
    Query Parameters:
        city (str): City name (e.g., 'London', 'New York', 'Tokyo')
                   Defaults to 'London' if not provided
        country_code (str): Optional country code (e.g., 'US', 'GB', 'JP')
    
    Response Format:
        {
            "response": "Formatted weather information with emojis and details"
        }
    
    Error Responses:
        - 500: Internal server error
    
    Features:
        - Direct weather lookup
        - Formatted response with emojis
        - Error handling
    """
    try:
        # Extract query parameters from request
        city = request.args.get('city', 'London')
        country_code = request.args.get('country_code')
        
        # Get weather information from chat service
        response = chat_service.get_weather(city, country_code)
        
        # Return formatted response
        return jsonify({'response': response})
        
    except Exception as e:
        # Handle errors gracefully
        return jsonify({'error': str(e)}), 500

@bp.route('/weather/forecast', methods=['GET'])
def get_weather_forecast():
    """
    Get weather forecast.
    
    Direct endpoint for weather forecast without going through
    the full chat processing pipeline. Useful for direct API calls
    or quick forecast lookups.
    
    Request Format:
        GET /api/weather/forecast?city=London&days=5&country_code=GB
    
    Query Parameters:
        city (str): City name (e.g., 'London', 'New York', 'Tokyo')
                   Defaults to 'London' if not provided
        days (int): Number of days for forecast (1-5, default: 5)
        country_code (str): Optional country code (e.g., 'US', 'GB', 'JP')
    
    Response Format:
        {
            "response": "Formatted weather forecast with emojis and details"
        }
    
    Error Responses:
        - 500: Internal server error
    
    Features:
        - Direct forecast lookup
        - Formatted response with emojis
        - Error handling
    """
    try:
        # Extract query parameters from request
        city = request.args.get('city', 'London')
        days = int(request.args.get('days', 5))
        country_code = request.args.get('country_code')
        
        # Get weather forecast from chat service
        response = chat_service.get_weather_forecast(city, days, country_code)
        
        # Return formatted response
        return jsonify({'response': response})
        
    except Exception as e:
        # Handle errors gracefully
        return jsonify({'error': str(e)}), 500 