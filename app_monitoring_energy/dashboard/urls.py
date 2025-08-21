from django.urls import path, include

from . import views

app_name = 'dashboard'

urlpatterns = [
    # path('', include('dashboard.views.home.urls', namespace='home')),
    path('', views.index, name='index'),
    path('alternative/', views.alternative_dashboard, name='alternative_dashboard'),
]