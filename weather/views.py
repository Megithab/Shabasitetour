from django.shortcuts import render
from .services import WeatherService
from django.contrib.auth.decorators import login_required

@login_required
def weather_dashboard(request):
    weather_data = None
    city = request.GET.get('city', 'Addis Ababa')
    
    if city:
        weather_data = WeatherService.get_weather(city)
    
    ethiopian_cities = [
        'Addis Ababa', 'Lalibela', 'Gondar', 'Axum', 'Bahir Dar',
        'Harar', 'Dire Dawa', 'Jinka', 'Arba Minch', 'Hawassa'
    ]
    
    return render(request, 'weather/dashboard.html', {
        'weather': weather_data,
        'city': city,
        'cities': ethiopian_cities
    })