# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('toggle_task/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('delete_completed/', views.delete_completed_tasks, name='delete_completed'),
    path('register/', views.register, name='register'),
    path('save_schedule/', views.save_schedule, name='save_schedule'), # Re-activada para el futuro modal
]