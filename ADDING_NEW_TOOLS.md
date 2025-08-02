# Adding New Tools to Your MCP Project

This guide explains how to add new tools to your Model Context Protocol (MCP) project. The project follows a modular architecture where each tool is implemented as a service.

## Overview

Your MCP project has the following structure for tools:
- **Services**: Business logic in `app/services/`
- **MCP Server**: Tool registration and handling in `mcp_server.py`
- **Configuration**: API keys and settings in `app/config.py`

## Step-by-Step Process

### 1. Create a New Service

Create a new Python file in `app/services/` directory. Follow the naming convention: `{feature}_service.py`

**Example**: `app/services/weather_service.py`

```python
import requests
from typing import Dict, Any, Optional
from app.config import Config

class WeatherService:
    """Service for handling weather-related operations."""
    
    def __init__(self):
        self.api_key = Config.WEATHER_API_KEY
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    def get_weather(self, city: str, country_code: Optional[str] = None) -> Dict[str, Any]:
        """Get current weather for a city."""
        # Implementation here
        pass
```

**Key Points**:
- Import `Config` from `app.config` for API keys
- Use proper type hints
- Include error handling
- Return structured data

### 2. Add API Keys to Configuration

Add your API key to `app/config.py`:

```python
# Add this to the Config class
WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY', "your_default_key_here")
```

**Security Best Practices**:
- Use environment variables for production
- Never commit real API keys to version control
- Use `.env` files for local development

### 3. Update MCP Server

#### 3.1 Import the Service

Add the import at the top of `mcp_server.py`:

```python
from services.weather_service import WeatherService
```

#### 3.2 Initialize the Service

Add service initialization:

```python
weather_service = WeatherService()
```

#### 3.3 Register the Tool

Add the tool definition in the `handle_list_tools()` function:

```python
Tool(
    name="get_weather",
    description="Get current weather information for a city",
    inputSchema={
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "City name (e.g., 'London', 'New York')"
            },
            "country_code": {
                "type": "string",
                "description": "Optional country code (e.g., 'US', 'GB')"
            }
        },
        "required": ["city"]
    }
)
```

#### 3.4 Add Tool Handler

Add the tool call handling in `handle_call_tool()`:

```python
elif name == "get_weather":
    return await handle_get_weather(arguments)
```

#### 3.5 Implement Handler Function

Create the handler function:

```python
async def handle_get_weather(arguments: Dict[str, Any]) -> CallToolResult:
    """Handle weather information requests."""
    city = arguments.get("city", "")
    country_code = arguments.get("country_code")
    
    try:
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
        
        # Format response
        response_text = f"**Current Weather in {weather_data['city']}**\n\n"
        response_text += f"🌡️ Temperature: {weather_data['temperature']}°C\n"
        # ... more formatting
        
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
```

## Tool Schema Guidelines

### Input Schema Structure

```json
{
    "type": "object",
    "properties": {
        "parameter_name": {
            "type": "string|integer|boolean|array",
            "description": "Clear description of the parameter",
            "enum": ["option1", "option2"],  // For limited choices
            "minimum": 1,  // For numbers
            "maximum": 10,
            "default": "default_value"
        }
    },
    "required": ["required_parameter1", "required_parameter2"]
}
```

### Common Parameter Types

- **String**: Text input, URLs, names
- **Integer**: Numbers, counts, IDs
- **Boolean**: True/false flags
- **Array**: Lists of items
- **Enum**: Limited choice options

## Best Practices

### 1. Error Handling
- Always wrap API calls in try-catch blocks
- Return meaningful error messages
- Log errors for debugging

### 2. Response Formatting
- Use consistent formatting across tools
- Include emojis for visual appeal
- Structure data clearly

### 3. API Integration
- Use timeouts for external API calls
- Handle rate limiting
- Validate input parameters

### 4. Documentation
- Write clear docstrings
- Include examples in tool descriptions
- Document required vs optional parameters

## Testing Your New Tool

1. **Start the MCP server**:
   ```bash
   python mcp_server.py
   ```

2. **Test with a client** that supports MCP tools

3. **Verify the tool appears** in the tool list

4. **Test the tool functionality** with various inputs

## Example: Complete Weather Tool

See the implemented weather tool in:
- `app/services/weather_service.py`
- Updated `mcp_server.py`
- Updated `app/config.py`

This example shows a complete implementation with:
- Current weather data
- Weather forecasts
- Error handling
- Proper response formatting

## Troubleshooting

### Common Issues

1. **Import Errors**: Check file paths and imports
2. **API Key Issues**: Verify environment variables
3. **Tool Not Appearing**: Check tool registration in `handle_list_tools()`
4. **Handler Not Found**: Verify tool name matches in `handle_call_tool()`

### Debug Tips

- Check server logs for error messages
- Verify API responses with curl or Postman
- Test service methods independently
- Use print statements for debugging

## Next Steps

After adding your tool:

1. **Test thoroughly** with various inputs
2. **Add to documentation** if needed
3. **Consider rate limiting** for external APIs
4. **Monitor usage** in production
5. **Add unit tests** for the service

This modular approach makes it easy to add new tools while maintaining clean, maintainable code. 