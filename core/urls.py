from django.urls import path, include

urlpatterns = [
    path("calls/", include("calls.urls")),
    path("accounts/", include("accounts.urls")),
    path("", include("dashboard.urls")),
]