from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import JsonResponse
from django.contrib.auth import get_user_model

from calls.models import Call

User = get_user_model()


# ================= DASHBOARD =================
@login_required
def dashboard(request):
    today = timezone.now().date()

    total_calls = Call.objects.count()

    calls_today = Call.objects.filter(
        created_at__date=today
    ).count()

    pending = Call.objects.filter(
        status="Follow-up Required"
    ).count()

    total_employees = User.objects.count()

    # 🔥 latest 10 calls
    calls = Call.objects.all().order_by("-created_at")[:10]

    # 🔥 DEBUG (check in terminal)
    print("CALLS:", calls)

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
    today = timezone.now().date()

    data = {
        "total_calls": Call.objects.count(),

        "today_calls": Call.objects.filter(
            created_at__date=today
        ).count(),

        "pending": Call.objects.filter(
            status="Follow-up Required"
        ).count()
    }

    return JsonResponse(data)