from django.urls import path
from . import views, auth_views

app_name = 'api'

urlpatterns = [
    path('', views.api_info, name='api_info'),
    
    # Authentication endpoints
    path('auth/signup/', auth_views.sign_up, name='sign_up'),
    path('auth/signin/', auth_views.sign_in, name='sign_in'),
    path('auth/signout/', auth_views.sign_out, name='sign_out'),
    path('auth/user/', auth_views.get_user, name='get_user'),
    path('auth/refresh/', auth_views.refresh_token, name='refresh_token'),
    path('auth/reset-password/', auth_views.reset_password, name='reset_password'),
    path('auth/update-profile/', auth_views.update_profile, name='update_profile'),
    
    # Generation endpoints (Supabase-aligned models)
    path('generate-image/', views.generate_image_api, name='generate_image_api'),
    path('generate-video/', views.generate_video_api, name='generate_video_api'),
    path('generation/<uuid:generation_id>/status/', views.task_status_api, name='generation_status_api'),
    path('generation/<uuid:generation_id>/favorite/', views.toggle_favorite_api, name='toggle_favorite_api'),
    path('generations/', views.GenerationListAPIView.as_view(), name='generation_list'),
    path('generations/<uuid:pk>/', views.GenerationDetailAPIView.as_view(), name='generation_detail'),
]