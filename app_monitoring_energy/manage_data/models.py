
from django.db import models

class ActualWeather(models.Model):
    timestamp = models.DateTimeField(null=True, blank=True)
    location_name = models.CharField(max_length=255, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    is_prediction = models.BooleanField(default=False)
    temperature = models.FloatField(null=True, blank=True)
    humidity = models.FloatField(null=True, blank=True)
    pressure = models.FloatField(null=True, blank=True)
    weather_description = models.CharField(max_length=255, blank=True)
    wind_speed = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.location_name} - {self.timestamp} - {self.temperature}°C"
