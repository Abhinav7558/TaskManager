from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='admin_dashboard'),
    path('users/', views.manage_users, name='admin_manage_users'),
    path('tasks/', views.manage_tasks, name='admin_manage_tasks'),
    path('tasks/<int:task_id>/report/', views.view_report, name='admin_view_report'),
]
