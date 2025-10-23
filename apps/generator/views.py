from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from django.contrib.auth import login, logout
import json
import time
import requests
import base64
import logging
from .models import Generation, CustomUser
from .services import ComfyUIService, RunPodService
from .supabase_service import SupabaseService

logger = logging.getLogger(__name__)


def home(request):
    """Home page with generation interface"""
    return render(request, 'generator/home.html')


def about(request):
    """About page"""
    return render(request, 'generator/about.html')


@login_required
def dashboard(request):
    """User dashboard with generation history"""
    # Get CustomUser and their generations
    custom_user = CustomUser.objects.get(email=request.user.email)
    user_generations = Generation.objects.filter(user=custom_user)[:20]
    
    # Get favorites using the options JSON field
    favorites = Generation.objects.filter(
        user=custom_user,
        options__is_favorite=True
    )[:10]
    
    context = {
        'recent_generations': user_generations,
        'favorites': favorites,
    }
    return render(request, 'generator/dashboard.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def generate_image(request):
    """Generate image using ComfyUI API"""
    try:
        # Handle both JSON and form data
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            prompt = data.get('prompt', '').strip()
        else:
            prompt = request.POST.get('prompt', '').strip()
        
        if not prompt:
            if request.content_type == 'application/json':
                return JsonResponse({'error': 'Prompt is required'}, status=400)
            else:
                messages.error(request, 'Prompt is required')
                return redirect('generator:home')
        
        # Get or create CustomUser if authenticated
        custom_user = None
        if request.user.is_authenticated:
            custom_user, created = CustomUser.objects.get_or_create(
                email=request.user.email,
                defaults={
                    'full_name': request.user.full_name or None,
                    'subscription_plan': 'free',
                    'subscription_status': 'free'
                }
            )
        
        # Create generation record
        generation = Generation.objects.create(
            user=custom_user,
            type='image',
            prompt=prompt,
            status='processing',
            cost_credits=1
        )
        
        # Generate image
        service = ComfyUIService()
        result = service.generate_image(prompt)
        
        if result['success']:
            generation.status = 'completed'
            generation.result_url = result['image_url']
            generation.completed_at = timezone.now()
            generation.processing_time_ms = int(result.get('processing_time', 0) * 1000)  # Convert to milliseconds
            generation.save()
            
            if request.content_type == 'application/json':
                return JsonResponse({
                    'success': True,
                    'generation_id': generation.id,
                    'image_url': result['image_url'],
                    'processing_time': result.get('processing_time', 0)
                })
            else:
                messages.success(request, 'Image generation started successfully! Check your dashboard for updates.')
                return redirect('generator:dashboard')
        else:
            generation.status = 'failed'
            generation.error_message = result.get('error', 'Unknown error')
            generation.completed_at = timezone.now()
            generation.save()
            
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Generation failed')
            }, status=500)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def generate_video(request):
    """Generate video using RunPod API"""
    try:
        # Handle both JSON and form data
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            prompt = data.get('prompt', '').strip()
            image_url = data.get('image_url', '').strip()
        else:
            prompt = request.POST.get('prompt', '').strip()
            image_url = request.POST.get('image_url', '').strip()
        
        if not prompt or not image_url:
            if request.content_type == 'application/json':
                return JsonResponse({
                    'error': 'Both prompt and image_url are required'
                }, status=400)
            else:
                messages.error(request, 'Both prompt and image URL are required')
                return redirect('generator:home')
        
        # Get or create CustomUser if authenticated
        custom_user = None
        if request.user.is_authenticated:
            custom_user, created = CustomUser.objects.get_or_create(
                email=request.user.email,
                defaults={
                    'full_name': request.user.full_name or None,
                    'subscription_plan': 'free',
                    'subscription_status': 'free'
                }
            )
        
        # Create generation record with options
        generation = Generation.objects.create(
            user=custom_user,
            type='video',
            prompt=prompt,
            options={'image_url': image_url},  # Store image_url in options JSON field
            status='processing',
            cost_credits=5  # Videos typically cost more credits
        )
        
        # Generate video
        service = RunPodService()
        result = service.generate_video(prompt, image_url)
        
        if result['success']:
            generation.status = 'completed'
            generation.result_url = result.get('video_url')  # If service returns URL
            # Store video data in options if it's base64
            if 'video_data' in result:
                generation.options['video_data'] = result['video_data']
            generation.completed_at = timezone.now()
            generation.processing_time_ms = int(result.get('processing_time', 0) * 1000)  # Convert to milliseconds
            generation.save()
            
            return JsonResponse({
                'success': True,
                'generation_id': generation.id,
                'video_data': result.get('video_data'),
                'video_url': result.get('video_url'),
                'processing_time': result.get('processing_time', 0)
            })
        else:
            generation.status = 'failed'
            generation.error_message = result.get('error', 'Unknown error')
            generation.completed_at = timezone.now()
            generation.save()
            
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Generation failed')
            }, status=500)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
@require_http_methods(["POST"])
def toggle_favorite(request, generation_id):
    """Toggle favorite status for a generation"""
    try:
        custom_user = CustomUser.objects.get(email=request.user.email)
        generation = get_object_or_404(Generation, id=generation_id, user=custom_user)
        
        # Store favorite status in options JSON field
        if 'is_favorite' not in generation.options:
            generation.options['is_favorite'] = False
        
        generation.options['is_favorite'] = not generation.options['is_favorite']
        generation.save()
        
        return JsonResponse({
            'success': True,
            'is_favorite': generation.options['is_favorite']
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def task_status(request, generation_id):
    """Get generation status"""
    try:
        generation = get_object_or_404(Generation, id=generation_id)
        
        return JsonResponse({
            'generation_id': generation.id,
            'status': generation.status,
            'result_url': generation.result_url,
            'error_message': generation.error_message,
            'processing_time_ms': generation.processing_time_ms,
            'processing_time': generation.processing_time_ms / 1000 if generation.processing_time_ms else None,  # Convert back to seconds
            'created_at': generation.created_at.isoformat(),
            'completed_at': generation.completed_at.isoformat() if generation.completed_at else None,
            'options': generation.options,
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


# Authentication views for web interface
def auth_login(request):
    """Login page"""
    if request.user.is_authenticated:
        return redirect('generator:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        
        if email and password:
            try:
                supabase_service = SupabaseService()
                result = supabase_service.sign_in(email, password)
                
                if result['success']:
                    # Create or get CustomUser (this is our Django User model)
                    custom_user, created = CustomUser.objects.get_or_create(
                        email=result['user'].email,
                        defaults={
                            'full_name': f"{result['user'].user_metadata.get('first_name', '')} {result['user'].user_metadata.get('last_name', '')}".strip() or None,
                            'subscription_plan': 'free',
                            'subscription_status': 'free',
                            'is_active': True,
                        }
                    )
                    
                    # Update user data
                    custom_user.full_name = f"{result['user'].user_metadata.get('first_name', '')} {result['user'].user_metadata.get('last_name', '')}".strip() or None
                    custom_user.is_active = True
                    custom_user.save()
                    
                    # Log the CustomUser into Django session
                    login(request, custom_user, backend='apps.generator.auth_backends.SupabaseAuthBackend')
                    
                    # Store Supabase tokens in session
                    request.session['supabase_access_token'] = result.get('access_token')
                    request.session['supabase_refresh_token'] = result.get('refresh_token')
                    
                    messages.success(request, 'Successfully logged in!')
                    return redirect('generator:dashboard')
                else:
                    error_msg = result.get('error', 'Login failed')
                    logger.error(f"Supabase login failed for {email}: {error_msg}")
                    messages.error(request, f'Login failed: {error_msg}')
            except Exception as e:
                logger.error(f"Login exception for {email}: {str(e)}")
                messages.error(request, f'Login failed: {str(e)}')
        else:
            messages.error(request, 'Please provide both email and password.')
    
    return render(request, 'generator/login.html')


def auth_register(request):
    """Registration page"""
    if request.user.is_authenticated:
        return redirect('generator:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        
        if not all([email, password, confirm_password]):
            messages.error(request, 'Please fill in all required fields.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
        else:
            try:
                supabase_service = SupabaseService()
                user_metadata = {
                    'first_name': first_name,
                    'last_name': last_name
                }
                
                result = supabase_service.sign_up(email, password, user_metadata)
                
                if result['success']:
                    # Create CustomUser record
                    CustomUser.objects.get_or_create(
                        email=email,
                        defaults={
                            'full_name': f"{first_name} {last_name}".strip() or None,
                            'subscription_plan': 'free',
                            'subscription_status': 'free',
                        }
                    )
                    
                    messages.success(request, 'Account created successfully! Please check your email for verification.')
                    return redirect('generator:login')
                else:
                    messages.error(request, result.get('error', 'Registration failed'))
            except Exception as e:
                messages.error(request, 'Registration failed. Please try again.')
    
    return render(request, 'generator/register.html')


def auth_logout(request):
    """Logout user"""
    if request.user.is_authenticated:
        # Sign out from Supabase if we have tokens
        access_token = request.session.get('supabase_access_token')
        if access_token:
            try:
                supabase_service = SupabaseService()
                supabase_service.sign_out(access_token)
            except Exception as e:
                # Log error but don't fail logout
                pass
        
        # Clear session data
        request.session.pop('supabase_access_token', None)
        request.session.pop('supabase_refresh_token', None)
        
        # Logout from Django
        logout(request)
        messages.success(request, 'Successfully logged out!')
    
    return redirect('generator:home')