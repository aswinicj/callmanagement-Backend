from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # 🔥 FIX THIS
    path('api/', views.dashboard_api, name='dashboard_api'),
]