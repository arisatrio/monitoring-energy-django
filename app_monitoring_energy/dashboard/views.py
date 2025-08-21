from django.shortcuts import render
from datetime import datetime, timedelta

from manage_data.models import ActualWeather

def index(request):
    # Dummy data for weather and events; replace with real queries as needed
    weather = {
        'temperature': 32.5,
        'humidity': 60,
        'irradiance': 800,
        'wind_speed': 3.2,
    }
    recent_events = [
        {'date': '2025-08-17', 'type': 'Maintenance', 'details': 'Panel cleaning'},
        {'date': '2025-08-16', 'type': 'Alert', 'details': 'Low output detected'},
        {'date': '2025-08-15', 'type': 'Normal', 'details': 'All systems operational'},
    ]
    # 7-day weather forecast example data with predicted energy
    today = datetime.now()
    weather_forecast_7days = [
        {
            'forecast': f'{f}',
            'temperature': 30 + i % 3,
            'date': today + timedelta(days=i),
            'predicted_energy': 90 + i * 2  # Example: 90, 92, 94, ...
        }
        for i, f in enumerate(['Sunny', 'Cloudy', 'Rainy', 'Sunny', 'Cloudy', 'Rainy', 'Sunny'])
    ]
    # Get latest 10 actual weather records
    latest_weather = ActualWeather.objects.order_by('-timestamp')[:10]
    return render(request, 'dashboard/index.html', {
        'weather': weather,
        'recent_events': recent_events,
        'latest_weather': latest_weather,
        'weather_forecast_7days': weather_forecast_7days,
    })

def alternative_dashboard(request):
    # Calculate needle coordinates for gauge (if needed)
    import math
    try:
        angle_deg = float(prediction_accuracy) * 1.8  # 0-100% maps to 0-180 degrees
        angle_rad = math.radians(angle_deg)
        gauge_needle_x2 = 90 + 80 * math.sin(angle_rad)
        gauge_needle_y2 = 100 - 80 * math.cos(angle_rad)
    except Exception:
        gauge_needle_x2 = 90
        gauge_needle_y2 = 20
    # Calculate SVG stroke-dashoffset for gauge (semi-circle, arc length = 251.33)
    try:
        prediction_accuracy_gauge_offset = 251.33 - (float(prediction_accuracy) * 2.5133)
    except Exception:
        prediction_accuracy_gauge_offset = 0
    # Dummy data for demonstration; replace with real queries as needed
    total_energy = 12345.6
    current_power = 12.3
    panel_efficiency = 85.2
    co2_saved = 789.1
    cost_saving = '1,400,000'
    # Format cost_saving for display with M/B suffix
    try:
        cost_saving_num = float(str(cost_saving).replace(',', '').replace('IDR', '').strip())
        if cost_saving_num >= 1_000_000_000:
            cost_saving_display = f"IDR {cost_saving_num/1_000_000_000:.2f}B"
        elif cost_saving_num >= 1_000_000:
            cost_saving_display = f"IDR {cost_saving_num/1_000_000:.2f}M"
        else:
            cost_saving_display = f"IDR {cost_saving_num:,.0f}"
    except Exception:
        cost_saving_display = cost_saving
    today_generation = 145.6
    predicted_output = 13.1
    prediction_accuracy = 96.5
    # Calculate SVG stroke-dashoffset for circular progress bar (full circle = 301.59)
    try:
        prediction_accuracy_val = float(prediction_accuracy)
        prediction_accuracy_offset = 301.59 - (prediction_accuracy_val * 3.0159)
    except Exception:
        prediction_accuracy_offset = 0
    # Determine label, class, and icon for prediction accuracy
    if prediction_accuracy >= 90:
        prediction_accuracy_label = "Excellent"
        prediction_accuracy_label_class = "text-success"
        prediction_accuracy_label_icon = "mdi mdi-thumb-up"
    elif prediction_accuracy >= 75:
        prediction_accuracy_label = "Good"
        prediction_accuracy_label_class = "text-primary"
        prediction_accuracy_label_icon = "mdi mdi-thumb-up-outline"
    else:
        prediction_accuracy_label = "Needs Improvement"
        prediction_accuracy_label_class = "text-warning"
        prediction_accuracy_label_icon = "mdi mdi-alert"
    weather = {
        'temperature': 32.5,
        'humidity': 60,
        'irradiance': 800,
        'wind_speed': 3.2,
        'forecast': 'Sunny',
    }
    # Chart data for last 7 days (energy generation)
    chart_labels = [(datetime.now() - timedelta(days=i)).strftime('%a') for i in range(6, -1, -1)]
    chart_actual = [10, 12, 11, 13, 12.5, 14, 13.5]
    chart_predicted = [10.2, 12.1, 11.3, 13.2, 12.7, 13.8, 13.6]
    # Dedicated data for power output chart (example, replace with real data as needed)
    power_chart_labels = chart_labels
    power_chart_actual = [2.1, 2.5, 2.3, 2.7, 2.6, 2.9, 2.8]
    power_chart_predicted = [2.0, 2.6, 2.4, 2.8, 2.7, 2.8, 2.9]
    # Recent events
    recent_events = [
        {'date': '2025-08-17', 'type': 'Maintenance', 'details': 'Panel cleaning'},
        {'date': '2025-08-16', 'type': 'Alert', 'details': 'Low output detected'},
        {'date': '2025-08-15', 'type': 'Normal', 'details': 'All systems operational'},
    ]
    panel_status = [
        {'name': 'Panel 1', 'status': 'OK', 'last_maintenance': '2025-08-10'},
        {'name': 'Panel 2', 'status': 'OK', 'last_maintenance': '2025-08-10'},
        {'name': 'Panel 3', 'status': 'Needs Cleaning', 'last_maintenance': '2025-07-30'},
    ]
    latest_weather = ActualWeather.objects.order_by('-timestamp')[:10]
    context = {
        'total_energy': total_energy,
        'current_power': current_power,
        'panel_efficiency': panel_efficiency,
        'co2_saved': co2_saved,
        'cost_saving': cost_saving,
        'cost_saving_display': cost_saving_display,
        'today_generation': today_generation,
        'predicted_output': predicted_output,
        'prediction_accuracy': prediction_accuracy,
        'prediction_accuracy_offset': prediction_accuracy_offset,
        'prediction_accuracy_label': prediction_accuracy_label,
        'prediction_accuracy_label_class': prediction_accuracy_label_class,
        'prediction_accuracy_label_icon': prediction_accuracy_label_icon,
        'prediction_accuracy_gauge_offset': prediction_accuracy_gauge_offset,
        'gauge_needle_x2': gauge_needle_x2,
        'gauge_needle_y2': gauge_needle_y2,
        'weather': weather,
        'chart_labels': chart_labels,
        'chart_actual': chart_actual,
        'chart_predicted': chart_predicted,
        'power_chart_labels': power_chart_labels,
        'power_chart_actual': power_chart_actual,
        'power_chart_predicted': power_chart_predicted,
        'recent_events': recent_events,
        'panel_status': panel_status,
        'latest_weather': latest_weather,
    }
    return render(request, 'dashboard/alternative_dashboard.html', context)