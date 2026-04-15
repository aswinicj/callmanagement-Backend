from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.http import JsonResponse
from django.utils.timezone import now
from django.views.decorators.csrf import csrf_exempt

import json
import random
import string

from .models import Profile
from .forms import UserUpdateForm, ProfileUpdateForm
from calls.models import Call

User = get_user_model()

# ================= LOGIN =================
def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            error = "Invalid Credentials"

    return render(request, "login.html", {"error": error})


# ================= LOGOUT =================
def logout_view(request):
    logout(request)
    return redirect("login")


# ================= PROFILE =================
@login_required
def profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect("profile")
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    return render(request, "accounts/profile.html", {
        "u_form": u_form,
        "p_form": p_form
    })


# ================= CHANGE PASSWORD =================
@login_required
def change_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("profile")
    else:
        form = PasswordChangeForm(request.user)

    return render(request, "accounts/change_password.html", {"form": form})


# ================= EMPLOYEE LIST =================
@login_required
def employee_list(request):
    users = User.objects.all().order_by("-id")

    return render(request, "accounts/employee_list.html", {
        "users": users
    })


# ================= ADD EMPLOYEE =================
@login_required
def add_employee(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        if User.objects.filter(username=email).exists():
            return render(request, "accounts/add_employee.html", {
                "error": "Email already exists"
            })

        password = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        user.first_name = name
        user.save()

        # ✅ profile update
        profile = user.profile
        profile.phone = phone
        profile.temp_password = password
        profile.save()

        return render(request, "accounts/add_employee.html", {
            "username": email,
            "password": password,
            "success": "Employee created successfully"
        })

    return render(request, "accounts/add_employee.html")

# ================= VIEW EMPLOYEE =================
@login_required
def view_employee(request, id):
    user = get_object_or_404(User, id=id)

    return render(request, "accounts/view_employee.html", {
        "u": user
    })


# ================= LOGIN API =================
@csrf_exempt
def login_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            username = data.get("username")
            password = data.get("password")

            user = authenticate(request, username=username, password=password)

            if user:
                login(request, user)
                request.session.save()
                return JsonResponse({"message": "Login success"})

            return JsonResponse({"error": "Invalid credentials"}, status=400)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "POST only"}, status=405)


# ================= DASHBOARD API =================
@login_required
def dashboard_api(request):
    user = request.user

    data = {
        "total_calls": Call.objects.filter(user=user).count(),
        "today_calls": Call.objects.filter(
            user=user,
            created_at__date=now().date()
        ).count(),
        "pending": Call.objects.filter(
            user=user,
            status="Follow-up Required"
        ).count()
    }

    return JsonResponse(data)