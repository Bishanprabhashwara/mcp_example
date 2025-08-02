#!/usr/bin/env python3
"""
Direct test of the weather service to verify it works independently.
This bypasses the MCP server and AI service to test the weather API directly.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from services.weather_service import WeatherService

def test_weather_service():
    """Test the weather service directly."""
    print("Testing Weather Service Directly...")
    print("=" * 50)
    
    # Initialize the weather service
    weather_service = WeatherService()
    
    # Test current weather for Colombo
    print("Testing current weather for Colombo...")
    try:
        weather_data = weather_service.get_weather('Colombo')
        
        if "error" in weather_data:
            print(f"❌ Error: {weather_data['error']}")
        else:
            print("✅ Weather data retrieved successfully!")
            print(f"City: {weather_data['city']}, {weather_data['country']}")
            print(f"Temperature: {weather_data['temperature']}°C")
            print(f"Feels like: {weather_data['feels_like']}°C")
            print(f"Humidity: {weather_data['humidity']}%")
            print(f"Conditions: {weather_data['description']}")
            print(f"Wind: {weather_data['wind_speed']} m/s")
            print(f"Pressure: {weather_data['pressure']} hPa")
        
    except Exception as e:
        print(f"❌ Exception occurred: {e}")
    
    print("\n" + "=" * 50)
    
    # Test weather forecast for Colombo
    print("Testing 3-day forecast for Colombo...")
    try:
        forecast_data = weather_service.get_forecast('Colombo', 3)
        
        if "error" in forecast_data:
            print(f"❌ Error: {forecast_data['error']}")
        else:
            print("✅ Forecast data retrieved successfully!")
            print(f"City: {forecast_data['city']}, {forecast_data['country']}")
            print("Forecast:")
            for day in forecast_data['forecast']:
                print(f"  {day['date']}: {day['average_temperature']}°C - {day['description']}")
        
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    test_weather_service() 