import requests
from typing import Dict, Any, Optional
from app.config import Config

class WeatherService:
    """Service for handling weather-related operations."""
    
    def __init__(self):
        # You would add your weather API key to config.py
        self.api_key = Config.WEATHER_API_KEY  # You'll need to add this to config
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    def get_weather(self, city: str, country_code: Optional[str] = None) -> Dict[str, Any]:
        """Get current weather for a city."""
        try:
            # Build location string
            location = city
            if country_code:
                location = f"{city},{country_code}"
            
            url = f"{self.base_url}/weather"
            params = {
                "q": location,
                "appid": self.api_key,
                "units": "metric"  # Use metric units
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._format_weather_data(data)
            else:
                print(f"Error fetching weather: {response.status_code}")
                return {"error": f"Failed to fetch weather data: {response.status_code}"}
                
        except requests.RequestException as e:
            print(f"Request error fetching weather: {e}")
            return {"error": f"Network error: {str(e)}"}
        except Exception as e:
            print(f"Error fetching weather: {e}")
            return {"error": f"Unexpected error: {str(e)}"}
    
    def get_forecast(self, city: str, days: int = 5, country_code: Optional[str] = None) -> Dict[str, Any]:
        """Get weather forecast for a city."""
        try:
            # Build location string
            location = city
            if country_code:
                location = f"{city},{country_code}"
            
            url = f"{self.base_url}/forecast"
            params = {
                "q": location,
                "appid": self.api_key,
                "units": "metric",
                "cnt": days * 8  # 8 forecasts per day (every 3 hours)
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._format_forecast_data(data, days)
            else:
                print(f"Error fetching forecast: {response.status_code}")
                return {"error": f"Failed to fetch forecast data: {response.status_code}"}
                
        except requests.RequestException as e:
            print(f"Request error fetching forecast: {e}")
            return {"error": f"Network error: {str(e)}"}
        except Exception as e:
            print(f"Error fetching forecast: {e}")
            return {"error": f"Unexpected error: {str(e)}"}
    
    def _format_weather_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Format weather data for response."""
        return {
            "city": data.get("name"),
            "country": data.get("sys", {}).get("country"),
            "temperature": data.get("main", {}).get("temp"),
            "feels_like": data.get("main", {}).get("feels_like"),
            "humidity": data.get("main", {}).get("humidity"),
            "pressure": data.get("main", {}).get("pressure"),
            "description": data.get("weather", [{}])[0].get("description"),
            "wind_speed": data.get("wind", {}).get("speed"),
            "wind_direction": data.get("wind", {}).get("deg")
        }
    
    def _format_forecast_data(self, data: Dict[str, Any], days: int) -> Dict[str, Any]:
        """Format forecast data for response."""
        city = data.get("city", {}).get("name")
        country = data.get("city", {}).get("country")
        
        # Group forecasts by day
        daily_forecasts = {}
        for item in data.get("list", []):
            date = item.get("dt_txt", "").split(" ")[0]
            if date not in daily_forecasts:
                daily_forecasts[date] = []
            daily_forecasts[date].append(item)
        
        # Take only the requested number of days
        forecast_days = list(daily_forecasts.keys())[:days]
        
        formatted_forecast = []
        for day in forecast_days:
            day_data = daily_forecasts[day]
            # Calculate daily averages
            temps = [item.get("main", {}).get("temp") for item in day_data]
            avg_temp = sum(temps) / len(temps) if temps else 0
            
            formatted_forecast.append({
                "date": day,
                "average_temperature": round(avg_temp, 1),
                "description": day_data[0].get("weather", [{}])[0].get("description")
            })
        
        return {
            "city": city,
            "country": country,
            "forecast": formatted_forecast
        } 