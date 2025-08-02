import asyncio
import json
import logging
import sys
import os
from typing import Any, Dict, List, Optional
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
)

# Add the app directory to the Python path to import services
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from services.exercise_service import ExerciseService
from services.recipe_service import RecipeService
from services.ai_service import AIService
from services.weather_service import WeatherService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create MCP server instance
server = Server("chat-assistant")

# Initialize services
exercise_service = ExerciseService()
recipe_service = RecipeService()
ai_service = AIService()
weather_service = WeatherService()

@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    """List available tools for the chat assistant."""
    tools = [
        Tool(
            name="get_exercises",
            description="Get exercise recommendations based on body part or fitness goals",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Exercise query (e.g., 'chest', 'legs', 'cardio')"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="get_recipes",
            description="Get recipe recommendations based on ingredients or cuisine type",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Recipe query (e.g., 'pasta', 'chicken', 'vegetarian')"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="get_workout_plan",
            description="Generate a personalized workout plan",
            inputSchema={
                "type": "object",
                "properties": {
                    "fitness_level": {
                        "type": "string",
                        "enum": ["beginner", "intermediate", "advanced"],
                        "description": "User's fitness level"
                    },
                    "goals": {
                        "type": "string",
                        "description": "Fitness goals (e.g., 'weight loss', 'muscle gain', 'endurance')"
                    },
                    "duration": {
                        "type": "string",
                        "description": "Workout duration preference (e.g., '30 minutes', '1 hour')"
                    }
                },
                "required": ["fitness_level", "goals"]
            }
        ),
        Tool(
            name="get_weather",
            description="Get current weather information for a city",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name (e.g., 'London', 'New York', 'Tokyo')"
                    },
                    "country_code": {
                        "type": "string",
                        "description": "Optional country code (e.g., 'US', 'GB', 'JP')"
                    }
                },
                "required": ["city"]
            }
        ),
        Tool(
            name="get_weather_forecast",
            description="Get weather forecast for a city",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name (e.g., 'London', 'New York', 'Tokyo')"
                    },
                    "days": {
                        "type": "integer",
                        "description": "Number of days for forecast (1-5)",
                        "minimum": 1,
                        "maximum": 5
                    },
                    "country_code": {
                        "type": "string",
                        "description": "Optional country code (e.g., 'US', 'GB', 'JP')"
                    }
                },
                "required": ["city"]
            }
        )
    ]
    return ListToolsResult(tools=tools)

@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    """Handle tool calls for exercises, recipes, and workout plans."""
    try:
        if name == "get_exercises":
            return await handle_get_exercises(arguments)
        elif name == "get_recipes":
            return await handle_get_recipes(arguments)
        elif name == "get_workout_plan":
            return await handle_get_workout_plan(arguments)
        elif name == "get_weather":
            return await handle_get_weather(arguments)
        elif name == "get_weather_forecast":
            return await handle_get_weather_forecast(arguments)
        else:
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Unknown tool: {name}"
                    )
                ]
            )
    except Exception as e:
        logger.error(f"Error in tool call {name}: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error executing tool {name}: {str(e)}"
                )
            ]
        )

async def handle_get_exercises(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle exercise recommendations."""
    query = arguments.get("query", "general")
    
    try:
        # Call the actual exercise service
        exercises = exercise_service.get_exercises(query)
        
        if exercises:
            response_text = f"Here are some exercises for '{query}':\n\n"
            for i, exercise in enumerate(exercises, 1):
                response_text += f"{i}. **{exercise['name']}**\n"
                response_text += f"   - Body Part: {exercise['bodyPart']}\n"
                response_text += f"   - Target: {exercise['target']}\n"
                response_text += f"   - Equipment: {exercise['equipment']}\n"
                if exercise.get('gifUrl'):
                    response_text += f"   - Demo: {exercise['gifUrl']}\n"
                response_text += "\n"
        else:
            response_text = f"I couldn't find specific exercises for '{query}'. Try asking for exercises for a specific body part like 'chest', 'legs', or 'arms'."
        
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=response_text
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error getting exercises: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error fetching exercises: {str(e)}"
                )
            ]
        )

async def handle_get_recipes(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle recipe recommendations."""
    query = arguments.get("query", "pasta")
    
    try:
        # Call the actual recipe service
        recipes = recipe_service.get_recipes(query)
        
        if recipes:
            response_text = f"Here are some recipes for '{query}':\n\n"
            for i, recipe in enumerate(recipes, 1):
                response_text += f"{i}. **{recipe['title']}**\n"
                response_text += f"   - Ready in: {recipe['readyInMinutes']} minutes\n"
                response_text += f"   - Servings: {recipe['servings']}\n"
                if recipe.get('summary'):
                    response_text += f"   - {recipe['summary'][:200]}...\n"
                if recipe.get('ingredients'):
                    response_text += f"   - Key ingredients: {', '.join(recipe['ingredients'][:3])}\n"
                response_text += "\n"
        else:
            response_text = f"I couldn't find recipes for '{query}'. Try asking for specific dishes like 'pasta', 'chicken', or 'vegetarian'."
        
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=response_text
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error getting recipes: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error fetching recipes: {str(e)}"
                )
            ]
        )

async def handle_get_workout_plan(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle workout plan generation."""
    fitness_level = arguments.get("fitness_level", "beginner")
    goals = arguments.get("goals", "general fitness")
    duration = arguments.get("duration", "30 minutes")
    
    try:
        # Use the AI service to generate a personalized workout plan
        prompt = f"""Generate a personalized workout plan for a {fitness_level} level person with {goals} goals. 
        The workout should be approximately {duration} long. Include warm-up, main exercises, and cool-down sections.
        Make it specific and actionable."""
        
        workout_plan = ai_service.generate_response(prompt, "")
        
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=workout_plan
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error generating workout plan: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error generating workout plan: {str(e)}"
                )
            ]
        )

async def handle_get_weather(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle weather information requests."""
    city = arguments.get("city", "")
    country_code = arguments.get("country_code")
    
    try:
        # Call the weather service
        weather_data = weather_service.get_weather(city, country_code)
        
        if "error" in weather_data:
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Error getting weather for {city}: {weather_data['error']}"
                    )
                ]
            )
        
        # Format the response
        response_text = f"**Current Weather in {weather_data['city']}, {weather_data['country']}**\n\n"
        response_text += f"🌡️ Temperature: {weather_data['temperature']}°C\n"
        response_text += f"🌡️ Feels like: {weather_data['feels_like']}°C\n"
        response_text += f"💧 Humidity: {weather_data['humidity']}%\n"
        response_text += f"🌪️ Wind: {weather_data['wind_speed']} m/s"
        if weather_data.get('wind_direction'):
            response_text += f" at {weather_data['wind_direction']}°"
        response_text += f"\n☁️ Conditions: {weather_data['description'].title()}\n"
        response_text += f"📊 Pressure: {weather_data['pressure']} hPa"
        
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=response_text
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error getting weather: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error fetching weather data: {str(e)}"
                )
            ]
        )

async def handle_get_weather_forecast(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle weather forecast requests."""
    city = arguments.get("city", "")
    days = arguments.get("days", 5)
    country_code = arguments.get("country_code")
    
    try:
        # Call the weather service
        forecast_data = weather_service.get_forecast(city, days, country_code)
        
        if "error" in forecast_data:
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Error getting forecast for {city}: {forecast_data['error']}"
                    )
                ]
            )
        
        # Format the response
        response_text = f"**{days}-Day Weather Forecast for {forecast_data['city']}, {forecast_data['country']}**\n\n"
        
        for day in forecast_data['forecast']:
            response_text += f"📅 **{day['date']}**\n"
            response_text += f"🌡️ Average Temperature: {day['average_temperature']}°C\n"
            response_text += f"☁️ Conditions: {day['description'].title()}\n\n"
        
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=response_text
                )
            ]
        )
    except Exception as e:
        logger.error(f"Error getting weather forecast: {e}")
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error fetching weather forecast: {str(e)}"
                )
            ]
        )

async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="chat-assistant",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities=None,
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main()) 