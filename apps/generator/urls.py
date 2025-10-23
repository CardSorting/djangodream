from django.urls import path
from . import views

app_name = 'generator'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Authentication routes
    path('login/', views.auth_login, name='login'),
    path('register/', views.auth_register, name='register'),
    path('logout/', views.auth_logout, name='logout'),
    
    # Generation routes
    path('generate-image/', views.generate_image, name='generate_image'),
    path('generate-video/', views.generate_video, name='generate_video'),
    path('task/<int:task_id>/status/', views.task_status, name='task_status'),
    path('task/<int:task_id>/favorite/', views.toggle_favorite, name='toggle_favorite'),
]
