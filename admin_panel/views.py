from django.shortcuts import render, get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from tasks.models import Task 
from .decorators import admin_required, superadmin_required
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and (user.is_staff or user.is_superuser):
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin_panel/login.html',
                          {'error': 'Invalid credentials or not admin.'})
    return render(request, 'admin_panel/login.html')

@login_required
def admin_logout_view(request):
    logout(request)
    return redirect('/admin-panel/login')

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
        tasks = Task.objects.all()
    return render(request, "admin_panel/tasks.html", {"tasks": tasks})

@admin_required
def view_report(request, task_id):
    task = get_object_or_404(Task, id=task_id, status="Completed")
    return render(request, "admin_panel/report_detail.html", {"task": task})
