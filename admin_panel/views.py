from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from tasks.models import Task 
from .decorators import admin_required, superadmin_required

@admin_required
def dashboard(request):
    return render(request, "admin_panel/dashboard.html")

@superadmin_required
def manage_users(request):
    users = User.objects.all()
    return render(request, "admin_panel/users.html", {"users": users})

@admin_required
def manage_tasks(request):
    if request.user.is_superuser:
        tasks = Task.objects.all()
    else:
        tasks = Task.objects.all()  # filter to their own users if you add that relation
    return render(request, "admin_panel/tasks.html", {"tasks": tasks})

@admin_required
def view_report(request, task_id):
    task = get_object_or_404(Task, id=task_id, status="Completed")
    return render(request, "admin_panel/report_detail.html", {"task": task})
