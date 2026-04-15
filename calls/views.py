from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import get_user_model
from django.utils.timezone import now
import json

from accounts.models import Profile
from calls.models import Call

User = get_user_model()


# ================= DASHBOARD =================
@login_required
def dashboard(request):
    user = request.user

    # ✅ Admin → ALL calls | User → only their calls
    if hasattr(user, "role") and user.role == "admin":
        queryset = Call.objects.all()
    else:
        queryset = Call.objects.filter(user=user)

    total_calls = queryset.count()

    calls_today = queryset.filter(
        created_at__date=now().date()
    ).count()

    pending = queryset.filter(
        status="Follow-up Required"
    ).count()

    total_employees = User.objects.count()

    # 🔥 latest 10 calls for table
    calls = queryset.order_by("-created_at")[:10]

    return render(request, "dashboard.html", {
        "total_calls": total_calls,
        "calls_today": calls_today,
        "pending": pending,
        "total_employees": total_employees,
        "calls": calls
    })


# ================= DASHBOARD API =================
@login_required
def dashboard_api(request):
    user = request.user

    if hasattr(user, "role") and user.role == "admin":
        queryset = Call.objects.all()
    else:
        queryset = Call.objects.filter(user=user)

    data = {
        "total_calls": queryset.count(),
        "today_calls": queryset.filter(created_at__date=now().date()).count(),
        "pending": queryset.filter(status="Follow-up Required").count()
    }

    return JsonResponse(data)


# ================= TODAY CALLS PAGE =================
@login_required
def today_calls(request):
    user = request.user

    if hasattr(user, "role") and user.role == "admin":
        queryset = Call.objects.all()
    else:
        queryset = Call.objects.filter(user=user)

    calls = queryset.filter(
        created_at__date=now().date()
    ).order_by("-created_at")

    return render(request, "today_calls.html", {"calls": calls})


# ================= CALL HISTORY =================
@login_required
def call_history(request):
    user = request.user

    if hasattr(user, "role") and user.role == "admin":
        calls = Call.objects.all()
    else:
        calls = Call.objects.filter(user=user)

    calls = calls.order_by("-created_at")

    return render(request, "call_history.html", {"calls": calls})


# ================= ADD CALL (FORM - DJANGO) =================
@login_required
def add_call_form(request):
    if request.method == "POST":
        Call.objects.create(
            user=request.user,
            client_name=request.POST.get("client_name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            address=request.POST.get("address"),
            source=request.POST.get("source"),
            priority=request.POST.get("priority"),
            status=request.POST.get("status"),
            notes=request.POST.get("notes"),
        )
        return redirect("dashboard")

    return render(request, "today_calls.html")


# ================= ADD CALL API (REACT) =================

@csrf_exempt
def add_call(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            # 🔥 HARD FIX: assign default user
            user = User.objects.first()   # or specific user

            call = Call.objects.create(
                user=user,
                client_name=data.get("client_name"),
                phone=data.get("phone"),
                email=data.get("email", ""),
                address=data.get("address", ""),
                source=data.get("source", "Website"),
                priority=data.get("priority", "Medium"),
                status=data.get("status", "Connected"),
                notes=data.get("notes", "")
            )

            return JsonResponse({
                "message": "saved",
                "id": call.id
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)

# ================= EMPLOYEE =================
@login_required
def add_employee(request):
    if request.method == "POST":
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        user = User.objects.create_user(
            username=email,
            email=email,
            password="123456"
        )

        Profile.objects.get_or_create(user=user, defaults={"phone": phone})

        return redirect("employee_list")

    return render(request, "accounts/add_employee.html")


@login_required
def employee_list(request):
    users = User.objects.all()
    return render(request, "accounts/employee_list.html", {"users": users})




