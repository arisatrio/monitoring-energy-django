
from django.shortcuts import render, get_object_or_404, redirect
from .models import ActualWeather
from django.urls import reverse
from django.contrib import messages
import pandas as pd
from django.http import HttpResponseRedirect
from datetime import datetime

def actual_weather_list(request):
    weathers = ActualWeather.objects.all().order_by('-timestamp')
    return render(request, 'actual_weather/index.html', {'weathers': weathers})

def actual_weather_create(request):
    if request.method == 'POST':
        timestamp = request.POST.get('timestamp')
        location_name = request.POST.get('location_name')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        is_prediction = request.POST.get('is_prediction') == 'on'
        temperature = request.POST.get('temperature')
        humidity = request.POST.get('humidity')
        pressure = request.POST.get('pressure')
        weather_description = request.POST.get('weather_description')
        wind_speed = request.POST.get('wind_speed')
        
        ActualWeather.objects.create(
            timestamp=timestamp,
            location_name=location_name,
            latitude=latitude,
            longitude=longitude,
            is_prediction=is_prediction,
            temperature=temperature,
            humidity=humidity,
            pressure=pressure,
            weather_description=weather_description,
            wind_speed=wind_speed
        )
        return redirect(reverse('actual_weather_list'))
    return render(request, 'actual_weather/create.html')

def actual_weather_update(request, pk):
    weather = get_object_or_404(ActualWeather, pk=pk)
    if request.method == 'POST':
        weather.timestamp = request.POST.get('timestamp')
        weather.location_name = request.POST.get('location_name')
        weather.latitude = request.POST.get('latitude')
        weather.longitude = request.POST.get('longitude')
        weather.is_prediction = request.POST.get('is_prediction') == 'on'
        weather.temperature = request.POST.get('temperature')
        weather.humidity = request.POST.get('humidity')
        weather.pressure = request.POST.get('pressure')
        weather.weather_description = request.POST.get('weather_description')
        weather.wind_speed = request.POST.get('wind_speed')
        weather.save()
        return redirect(reverse('actual_weather_list'))
    return render(request, 'actual_weather/update.html', {'weather': weather})

def actual_weather_delete(request, pk):
    weather = get_object_or_404(ActualWeather, pk=pk)
    if request.method == 'POST':
        weather.delete()
        return redirect(reverse('actual_weather_list'))
    return render(request, 'actual_weather/delete.html', {'weather': weather})

def import_excel(request):
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        
        try:
            # Read Excel file
            df = pd.read_excel(excel_file)
            
            # Expected columns mapping
            column_mapping = {
                'Timestamp': 'timestamp',
                'Location Name': 'location_name',
                'Latitude': 'latitude',
                'Longitude': 'longitude',
                'Is Prediction (TRUE/FALSE)': 'is_prediction',
                'Temperature (°C)': 'temperature',
                'Humidity (%)': 'humidity',
                'Pressure (hPa)': 'pressure',
                'Weather Description': 'weather_description',
                'Wind Speed (m/s)': 'wind_speed',
                'Created At': 'created_at'
            }
            
            # Rename columns to match model fields
            df = df.rename(columns=column_mapping)
            
            # Data processing and validation
            imported_count = 0
            errors = []
            
            for index, row in df.iterrows():
                try:
                    # Convert timestamp
                    if 'timestamp' in row:
                        if pd.isna(row['timestamp']):
                            continue
                        timestamp = pd.to_datetime(row['timestamp'])
                    else:
                        continue
                    
                    # Convert is_prediction boolean
                    is_prediction = False
                    if 'is_prediction' in row and not pd.isna(row['is_prediction']):
                        is_prediction_val = str(row['is_prediction']).upper()
                        is_prediction = is_prediction_val in ['TRUE', '1', 'YES', 'Y']
                    
                    # Create weather record
                    weather = ActualWeather(
                        timestamp=timestamp,
                        location_name=row.get('location_name', ''),
                        latitude=float(row.get('latitude', 0)),
                        longitude=float(row.get('longitude', 0)),
                        is_prediction=is_prediction,
                        temperature=float(row.get('temperature', 0)),
                        humidity=float(row.get('humidity', 0)),
                        pressure=float(row.get('pressure', 0)),
                        weather_description=row.get('weather_description', ''),
                        wind_speed=float(row.get('wind_speed', 0))
                    )
                    weather.save()
                    imported_count += 1
                    
                except Exception as e:
                    errors.append(f"Row {index + 2}: {str(e)}")
            
            if imported_count > 0:
                messages.success(request, f'Successfully imported {imported_count} weather records.')
            if errors:
                messages.warning(request, f'Errors occurred: {"; ".join(errors[:5])}')
                
        except Exception as e:
            messages.error(request, f'Error processing file: {str(e)}')
        
        return redirect('actual_weather_list')
    
    return render(request, 'actual_weather/import_excel.html')
