from django.urls import path
from .views import today_calls, call_history, add_call

urlpatterns = [
    path('today-calls/', today_calls, name="today_calls"),
    path('history/', call_history, name="call_history"),

    # ✅ API
    path("api/add/", add_call, name="add_call"),
]