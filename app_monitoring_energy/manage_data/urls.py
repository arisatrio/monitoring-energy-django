from django.urls import path
from . import views

urlpatterns = [
    path('actual_weather/', views.actual_weather_list, name='actual_weather_list'),
    path('actual_weather/create/', views.actual_weather_create, name='actual_weather_create'),
    path('actual_weather/update/<int:pk>/', views.actual_weather_update, name='actual_weather_update'),
    path('actual_weather/delete/<int:pk>/', views.actual_weather_delete, name='actual_weather_delete'),
    path('actual_weather/import/', views.import_excel, name='import_excel'),
]
