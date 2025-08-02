"""
MCP Client Service - Model Context Protocol Client
=================================================

This module contains the MCPClientService class, which serves as a client interface
for the Model Context Protocol (MCP) server tools. In the current implementation,
it acts as a facade over the underlying services rather than communicating with
a separate MCP server.

The MCP Client Service provides:
- Exercise data retrieval with formatted responses
- Recipe data retrieval with formatted responses
- Workout plan generation using AI
- Consistent response formatting for frontend display

Architecture:
- Facade Pattern: Simplifies complex service interactions
- Adapter Pattern: Adapts service responses to MCP format
- Error Handling: Graceful error management and logging

Current Implementation:
- Direct service calls (ExerciseService, RecipeService, AIService)
- Formatted response generation for frontend consumption
- Image/GIF URL inclusion for visual content

Future MCP Implementation:
- WebSocket/HTTP communication with MCP server
- Tool discovery and registration
- Standardized MCP protocol compliance

Dependencies:
- ExerciseService: For exercise data from RapidAPI
- RecipeService: For recipe data from Spoonacular
- AIService: For AI-generated content

Author: AI Assistant
Date: 2025
"""

import logging
from typing import Dict, Any
from app.services.exercise_service import ExerciseService
from app.services.recipe_service import RecipeService
from app.services.ai_service import AIService
from app.services.weather_service import WeatherService

# Set up logging for this module
logger = logging.getLogger(__name__)

class MCPClientService:
    """
    Service for communicating with the MCP server tools.
    
    This class acts as a client interface for Model Context Protocol tools.
    Currently, it implements a hybrid approach where it directly calls
    the underlying services while maintaining the MCP interface structure.
    
    The service provides three main functionalities:
    1. Exercise retrieval with GIF demonstrations
    2. Recipe retrieval with food images
    3. Workout plan generation using AI
    
    Response Format:
    - Structured text with markdown formatting
    - Image/GIF URLs for visual content
    - Consistent formatting for frontend parsing
    
    Attributes:
        exercise_service (ExerciseService): Service for exercise data
        recipe_service (RecipeService): Service for recipe data
        ai_service (AIService): Service for AI-generated content
    """
    
    def __init__(self):
        """
        Initialize the MCP client service with required dependencies.
        
        Currently uses direct service calls instead of MCP server communication.
        This allows for immediate functionality while maintaining the MCP interface
        for future implementation.
        """
        # Initialize service dependencies
        # In a full MCP implementation, these would be replaced with MCP server communication
        self.exercise_service = ExerciseService()  # For exercise data and GIFs
        self.recipe_service = RecipeService()      # For recipe data and images
        self.ai_service = AIService()              # For AI-generated content
        self.weather_service = WeatherService()    # For weather data
    
    def get_exercises(self, query: str) -> str:
        """
        Get exercises via MCP server tools.
        
        Retrieves exercise data from the exercise service and formats it
        for frontend display. Includes exercise details and GIF URLs for
        visual demonstrations.
        
        Args:
            query (str): Exercise search query (e.g., 'chest', 'legs', 'arms')
        
        Returns:
            str: Formatted exercise recommendations with GIF URLs
        
        Format:
            - Exercise name in bold
            - Body part, target muscle, equipment
            - Demo GIF URL for visual demonstration
            - Numbered list format for easy reading
        """
        try:
            # Get exercise data from the exercise service
            exercises = self.exercise_service.get_exercises(query)
            
            if exercises:
                # Format the response for frontend display
                response_text = f"Here are some exercises for '{query}':\n\n"
                
                # Format each exercise with details and GIF URL
                for i, exercise in enumerate(exercises, 1):
                    response_text += f"{i}. **{exercise['name']}**\n"
                    response_text += f"   - Body Part: {exercise['bodyPart']}\n"
                    response_text += f"   - Target: {exercise['target']}\n"
                    response_text += f"   - Equipment: {exercise['equipment']}\n"
                    
                    # Include GIF URL if available for visual demonstration
                    if exercise.get('gifUrl'):
                        response_text += f"   - Demo GIF: {exercise['gifUrl']}\n"
                    
                    response_text += "\n"
                
                return response_text
            else:
                # Provide helpful guidance when no exercises are found
                return f"I couldn't find specific exercises for '{query}'. Try asking for exercises for a specific body part like 'chest', 'legs', or 'arms'."
        except Exception as e:
            # Log error and return user-friendly error message
            logger.error(f"Error getting exercises: {e}")
            return f"Error fetching exercises: {str(e)}"
    
    def get_recipes(self, query: str) -> str:
        """
        Get recipes via MCP server tools.
        
        Retrieves recipe data from the recipe service and formats it
        for frontend display. Includes recipe details and image URLs
        for visual content.
        
        Args:
            query (str): Recipe search query (e.g., 'pasta', 'chicken', 'vegetarian')
        
        Returns:
            str: Formatted recipe recommendations with image URLs
        
        Format:
            - Recipe title in bold
            - Food image URL for visual appeal
            - Cooking time and servings
            - Recipe summary and key ingredients
            - Numbered list format for easy reading
        """
        try:
            # Get recipe data from the recipe service
            recipes = self.recipe_service.get_recipes(query)
            
            if recipes:
                # Format the response for frontend display
                response_text = f"Here are some recipes for '{query}':\n\n"
                
                # Format each recipe with details and image URL
                for i, recipe in enumerate(recipes, 1):
                    response_text += f"{i}. **{recipe['title']}**\n"
                    
                    # Include image URL if available for visual appeal
                    if recipe.get('image'):
                        response_text += f"   - Image: {recipe['image']}\n"
                    
                    response_text += f"   - Ready in: {recipe['readyInMinutes']} minutes\n"
                    response_text += f"   - Servings: {recipe['servings']}\n"
                    
                    # Include recipe summary if available
                    if recipe.get('summary'):
                        response_text += f"   - {recipe['summary'][:200]}...\n"
                    
                    # Include key ingredients if available
                    if recipe.get('ingredients'):
                        response_text += f"   - Key ingredients: {', '.join(recipe['ingredients'][:3])}\n"
                    
                    response_text += "\n"
                
                return response_text
            else:
                # Provide helpful guidance when no recipes are found
                return f"I couldn't find recipes for '{query}'. Try asking for specific dishes like 'pasta', 'chicken', or 'vegetarian'."
        except Exception as e:
            # Log error and return user-friendly error message
            logger.error(f"Error getting recipes: {e}")
            return f"Error fetching recipes: {str(e)}"
    
    def get_workout_plan(self, fitness_level: str, goals: str, duration: str = "30 minutes") -> str:
        """
        Get workout plan via MCP server tools.
        
        Generates a personalized workout plan using the AI service.
        Creates a detailed, actionable workout plan based on user
        fitness level, goals, and desired duration.
        
        Args:
            fitness_level (str): User's fitness level (beginner, intermediate, advanced)
            goals (str): User's fitness goals (strength, cardio, flexibility, etc.)
            duration (str): Desired workout duration (default: "30 minutes")
        
        Returns:
            str: AI-generated personalized workout plan
        
        Format:
            - Structured workout plan with sections
            - Warm-up, main exercises, and cool-down
            - Specific exercises with instructions
            - Duration and intensity recommendations
        """
        try:
            # Create a detailed prompt for the AI service
            prompt = f"""Generate a personalized workout plan for a {fitness_level} level person with {goals} goals. 
            The workout should be approximately {duration} long. Include warm-up, main exercises, and cool-down sections.
            Make it specific and actionable."""
            
            # Generate workout plan using AI service
            return self.ai_service.generate_response(prompt, "")
        except Exception as e:
            # Log error and return user-friendly error message
            logger.error(f"Error generating workout plan: {e}")
            return f"Error generating workout plan: {str(e)}"
    
    def get_weather(self, city: str, country_code: str = None) -> str:
        """
        Get weather information via MCP server tools.
        
        Retrieves current weather data from the weather service and formats it
        for frontend display. Includes temperature, humidity, wind, and conditions.
        
        Args:
            city (str): City name (e.g., 'London', 'New York', 'Tokyo')
            country_code (str): Optional country code (e.g., 'US', 'GB', 'JP')
        
        Returns:
            str: Formatted weather information with emojis and details
        
        Format:
            - City and country in bold
            - Temperature, feels like, humidity, wind, conditions
            - Emoji indicators for visual appeal
            - Clean, readable structure
        """
        try:
            # Get weather data from the weather service
            weather_data = self.weather_service.get_weather(city, country_code)
            
            if "error" in weather_data:
                return f"Error getting weather for {city}: {weather_data['error']}"
            
            # Format the response for frontend display
            response_text = f"**Current Weather in {weather_data['city']}, {weather_data['country']}**\n\n"
            response_text += f"🌡️ Temperature: {weather_data['temperature']}°C\n"
            response_text += f"🌡️ Feels like: {weather_data['feels_like']}°C\n"
            response_text += f"💧 Humidity: {weather_data['humidity']}%\n"
            response_text += f"🌪️ Wind: {weather_data['wind_speed']} m/s"
            if weather_data.get('wind_direction'):
                response_text += f" at {weather_data['wind_direction']}°"
            response_text += f"\n☁️ Conditions: {weather_data['description'].title()}\n"
            response_text += f"📊 Pressure: {weather_data['pressure']} hPa"
            
            return response_text
        except Exception as e:
            # Log error and return user-friendly error message
            logger.error(f"Error getting weather: {e}")
            return f"Error fetching weather data: {str(e)}"
    
    def get_weather_forecast(self, city: str, days: int = 5, country_code: str = None) -> str:
        """
        Get weather forecast via MCP server tools.
        
        Retrieves weather forecast data from the weather service and formats it
        for frontend display. Includes multi-day forecast with temperatures and conditions.
        
        Args:
            city (str): City name (e.g., 'London', 'New York', 'Tokyo')
            days (int): Number of days for forecast (1-5, default: 5)
            country_code (str): Optional country code (e.g., 'US', 'GB', 'JP')
        
        Returns:
            str: Formatted weather forecast with emojis and details
        
        Format:
            - City and country in bold
            - Daily forecast with date, temperature, conditions
            - Emoji indicators for visual appeal
            - Clean, readable structure
        """
        try:
            # Get forecast data from the weather service
            forecast_data = self.weather_service.get_forecast(city, days, country_code)
            
            if "error" in forecast_data:
                return f"Error getting forecast for {city}: {forecast_data['error']}"
            
            # Format the response for frontend display
            response_text = f"**{days}-Day Weather Forecast for {forecast_data['city']}, {forecast_data['country']}**\n\n"
            
            for day in forecast_data['forecast']:
                response_text += f"📅 **{day['date']}**\n"
                response_text += f"🌡️ Average Temperature: {day['average_temperature']}°C\n"
                response_text += f"☁️ Conditions: {day['description'].title()}\n\n"
            
            return response_text
        except Exception as e:
            # Log error and return user-friendly error message
            logger.error(f"Error getting weather forecast: {e}")
            return f"Error fetching weather forecast: {str(e)}" 