from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('profile/', views.profile, name='profile'),
    path('change-password/', views.change_password, name='change_password'),

    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.add_employee, name='add_employee'),
    path('employees/<int:id>/', views.view_employee, name='view_employee'),

    path('api/login/', views.login_api, name='login_api'),
]