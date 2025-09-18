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
    if request.method == "POST":
        action = request.POST.get("action")
        user_id = request.POST.get("user_id")

        # Delete user
        if action == "delete" and user_id:
            user = get_object_or_404(User, id=user_id)
            user.delete()
            return redirect('admin_manage_users')

        # Update roles
        elif action == "update_role" and user_id:
            user = get_object_or_404(User, id=user_id)
            user.is_staff = bool(request.POST.get("is_staff"))
            user.is_superuser = bool(request.POST.get("is_superuser"))
            user.save()
            return redirect('admin_manage_users')

        # Create new user
        elif action == "create":
            username = request.POST.get("username")
            email = request.POST.get("email")
            password = request.POST.get("password")
            is_staff = bool(request.POST.get("is_staff"))
            is_superuser = bool(request.POST.get("is_superuser"))

            if username and password:
                User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    is_staff=is_staff,
                    is_superuser=is_superuser
                )
            return redirect('admin_manage_users')

    users = User.objects.all()
    return render(request, "admin_panel/users.html", {"users": users})

@superadmin_required
def manage_tasks(request):
    users = User.objects.all()
    tasks = Task.objects.all()

    if request.method == "POST":
        action = request.POST.get("action")
        task_id = request.POST.get("task_id")

        # Create task
        if action == "create":
            title = request.POST.get("title")
            description = request.POST.get("description")
            assigned_to_id = request.POST.get("assigned_to")
            due_date = request.POST.get("due_date")
            assigned_to = User.objects.get(id=assigned_to_id)
            Task.objects.create(title=title, description=description, assigned_to=assigned_to, due_date=due_date)
            return redirect("admin_manage_tasks")

        # Update task
        elif action == "update" and task_id:
            task = get_object_or_404(Task, id=task_id)
            title = request.POST.get("title")
            if title:
                task.title = title

            description = request.POST.get("description")
            if description:
                task.description = description

            task.status = request.POST.get("status")
            assigned_to_id = request.POST.get("assigned_to")
            if assigned_to_id:                     
                task.assigned_to = User.objects.get(id=assigned_to_id)

            task.worked_hours = request.POST.get("worked_hours") or None
            task.completion_report = request.POST.get("completion_report") or ""

            task.save()
            return redirect("admin_manage_tasks")

        # Delete task
        elif action == "delete" and task_id:
            task = get_object_or_404(Task, id=task_id)
            task.delete()
            return redirect("admin_manage_tasks")

    return render(request, "admin_panel/tasks.html", {"tasks": tasks, "users": users})

@admin_required
def manage_tasks_admin(request):
    # Get all users assigned to this admin
    users = User.objects.filter(userprofile__assigned_admin=request.user)
    tasks = Task.objects.filter(assigned_to__in=users)

    if request.method == "POST":
        action = request.POST.get("action")
        task_id = request.POST.get("task_id")

        # Create task for assigned user
        if action == "create":
            title = request.POST.get("title")
            description = request.POST.get("description")
            assigned_to_id = request.POST.get("assigned_to")
            due_date = request.POST.get("due_date")
            assigned_to = User.objects.get(id=assigned_to_id)
            Task.objects.create(title=title, description=description, assigned_to=assigned_to, due_date=due_date)
            return redirect("admin_manage_tasks_admin")

        # Update task (status, report, worked_hours)
        elif action == "update" and task_id:
            task = get_object_or_404(Task, id=task_id)
            task.status = request.POST.get("status")
            task.completion_report = request.POST.get("completion_report")
            task.worked_hours = request.POST.get("worked_hours") or None
            task.save()
            return redirect("admin_manage_tasks_admin")

    return render(request, "admin_panel/tasks_admin.html", {"tasks": tasks, "users": users})


@admin_required
def view_report(request, task_id):
    task = get_object_or_404(Task, id=task_id, status="Completed")
    return render(request, "admin_panel/report_detail.html", {"task": task})
