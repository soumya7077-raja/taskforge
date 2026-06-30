from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from tasks.models import Task


@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    total = tasks.count()
    completed = tasks.filter(is_completed=True).count()
    pending = tasks.filter(status="pending").count()
    in_progress = tasks.filter(status="in_progress").count()
    overdue = [t for t in tasks if t.is_overdue]

    progress_percent = round((completed / total) * 100) if total else 0

    context = {
        "total": total,
        "completed": completed,
        "pending": pending,
        "in_progress": in_progress,
        "overdue_count": len(overdue),
        "progress_percent": progress_percent,
        "recent_tasks": tasks.order_by("-created_at")[:5],
        "upcoming_tasks": tasks.filter(
            due_date__gte=timezone.now(), is_completed=False
        ).order_by("due_date")[:5],
    }
    return render(request, "dashboard/home.html", context)