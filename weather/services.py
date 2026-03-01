import requests
from django.conf import settings


class WeatherService:
    API_KEY = getattr(settings, 'OPENWEATHER_API_KEY', '')
    BASE_URL = "https://api.openweathermap.org/data/2.5"
    
    @classmethod
    def get_weather(cls, city_name):
        """Fetch current weather for a city"""
        if not cls.API_KEY:
            return None
            
        url = f"{cls.BASE_URL}/weather"
        params = {
            'q': f"{city_name},ET",  # ET = Ethiopia
            'appid': cls.API_KEY,
            'units': 'metric'
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'city': data['name'],
                    'temperature': round(data['main']['temp']),
                    'feels_like': round(data['main']['feels_like']),
                    'humidity': data['main']['humidity'],
                    'description': data['weather'][0]['description'],
                    'icon': data['weather'][0]['icon'],
                    'wind_speed': data['wind']['speed'],
                }
            return None
        except:
            return None