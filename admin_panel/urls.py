from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='admin_dashboard'),
    path('login/', views.admin_login_view, name='admin_login'),
    path('logout/', views.admin_logout_view, name='admin_logout'),
    path('users/', views.manage_users, name='admin_manage_users'),
    path('tasks/', views.manage_tasks, name='admin_manage_tasks'),
    path('tasks-admin/', views.manage_tasks_admin, name='admin_manage_tasks_admin'),
    path('tasks/<int:task_id>/report/', views.view_report, name='admin_view_report'),
]
