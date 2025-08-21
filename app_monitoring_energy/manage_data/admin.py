
from django.contrib import admin
from .models import ActualWeather

@admin.register(ActualWeather)
class ActualWeatherAdmin(admin.ModelAdmin):
    list_display = ("timestamp", "location_name", "temperature", "humidity", "wind_speed", "is_prediction")
    list_filter = ("is_prediction", "location_name")
    search_fields = ("location_name", "weather_description")
