"""
Authentication API views for Supabase integration
"""
import json
import logging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from apps.generator.supabase_service import SupabaseService

logger = logging.getLogger(__name__)


@csrf_exempt
@require_http_methods(["POST"])
def sign_up(request):
    """
    Sign up a new user with Supabase
    """
    try:
        data = json.loads(request.body)
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        
        if not email or not password:
            return JsonResponse({
                'success': False,
                'error': 'Email and password are required'
            }, status=400)
        
        # Validate email format
        if '@' not in email:
            return JsonResponse({
                'success': False,
                'error': 'Invalid email format'
            }, status=400)
        
        # Validate password strength
        if len(password) < 6:
            return JsonResponse({
                'success': False,
                'error': 'Password must be at least 6 characters long'
            }, status=400)
        
        # Create Supabase service and sign up user
        supabase_service = SupabaseService()
        user_metadata = {
            'first_name': first_name,
            'last_name': last_name
        }
        
        result = supabase_service.sign_up(email, password, user_metadata)
        
        if result['success']:
            return JsonResponse({
                'success': True,
                'message': 'User created successfully. Please check your email for verification.',
                'user': {
                    'id': result['user'].id if result['user'] else None,
                    'email': result['user'].email if result['user'] else email,
                    'email_confirmed_at': result['user'].email_confirmed_at if result['user'] else None,
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Sign up failed')
            }, status=400)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Sign up error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def sign_in(request):
    """
    Sign in user with email and password
    """
    try:
        data = json.loads(request.body)
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not email or not password:
            return JsonResponse({
                'success': False,
                'error': 'Email and password are required'
            }, status=400)
        
        # Create Supabase service and sign in user
        supabase_service = SupabaseService()
        result = supabase_service.sign_in(email, password)
        
        if result['success']:
            # Log the user into Django session
            if result['user']:
                # Create or get CustomUser (our Django User model)
                from apps.generator.models import CustomUser
                user, created = CustomUser.objects.get_or_create(
                    email=result['user'].email,
                    defaults={
                        'full_name': f"{result['user'].user_metadata.get('first_name', '')} {result['user'].user_metadata.get('last_name', '')}".strip() or None,
                        'subscription_plan': 'free',
                        'subscription_status': 'free',
                        'is_active': True,
                    }
                )
                
                # Update user data
                user.full_name = f"{result['user'].user_metadata.get('first_name', '')} {result['user'].user_metadata.get('last_name', '')}".strip() or None
                user.is_active = True
                user.save()
                
                # Log user into Django session
                login(request, user, backend='apps.generator.auth_backends.SupabaseAuthBackend')
            
            return JsonResponse({
                'success': True,
                'message': 'Signed in successfully',
                'user': {
                    'id': result['user'].id if result['user'] else None,
                    'email': result['user'].email if result['user'] else email,
                    'first_name': result['user'].user_metadata.get('first_name', '') if result['user'] else '',
                    'last_name': result['user'].user_metadata.get('last_name', '') if result['user'] else '',
                },
                'access_token': result.get('access_token'),
                'refresh_token': result.get('refresh_token')
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Sign in failed')
            }, status=401)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Sign in error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def sign_out(request):
    """
    Sign out user
    """
    try:
        data = json.loads(request.body)
        access_token = data.get('access_token', '').strip()
        
        if access_token:
            # Sign out from Supabase
            supabase_service = SupabaseService()
            result = supabase_service.sign_out(access_token)
            
            if not result['success']:
                logger.warning(f"Supabase sign out failed: {result.get('error')}")
        
        # Sign out from Django session
        logout(request)
        
        return JsonResponse({
            'success': True,
            'message': 'Signed out successfully'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Sign out error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["GET"])
def get_user(request):
    """
    Get current user information
    """
    try:
        if request.user.is_authenticated:
            return JsonResponse({
                'success': True,
                'user': {
                    'id': request.user.id,
                    'username': request.user.username,
                    'email': request.user.email,
                    'first_name': request.user.full_name.split()[0] if request.user.full_name else '',
                    'last_name': ' '.join(request.user.full_name.split()[1:]) if request.user.full_name and len(request.user.full_name.split()) > 1 else '',
                    'is_active': request.user.is_active,
                    'date_joined': request.user.date_joined.isoformat(),
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'User not authenticated'
            }, status=401)
            
    except Exception as e:
        logger.error(f"Get user error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def refresh_token(request):
    """
    Refresh access token using refresh token
    """
    try:
        data = json.loads(request.body)
        refresh_token = data.get('refresh_token', '').strip()
        
        if not refresh_token:
            return JsonResponse({
                'success': False,
                'error': 'Refresh token is required'
            }, status=400)
        
        supabase_service = SupabaseService()
        result = supabase_service.refresh_token(refresh_token)
        
        if result['success']:
            return JsonResponse({
                'success': True,
                'access_token': result.get('access_token'),
                'refresh_token': result.get('refresh_token')
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Token refresh failed')
            }, status=401)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Refresh token error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def reset_password(request):
    """
    Send password reset email
    """
    try:
        data = json.loads(request.body)
        email = data.get('email', '').strip()
        
        if not email:
            return JsonResponse({
                'success': False,
                'error': 'Email is required'
            }, status=400)
        
        supabase_service = SupabaseService()
        result = supabase_service.reset_password(email)
        
        if result['success']:
            return JsonResponse({
                'success': True,
                'message': 'Password reset email sent'
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Password reset failed')
            }, status=400)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Reset password error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def update_profile(request):
    """
    Update user profile information
    """
    try:
        if not request.user.is_authenticated:
            return JsonResponse({
                'success': False,
                'error': 'User not authenticated'
            }, status=401)
        
        data = json.loads(request.body)
        access_token = data.get('access_token', '').strip()
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        
        if not access_token:
            return JsonResponse({
                'success': False,
                'error': 'Access token is required'
            }, status=400)
        
        # Update Supabase user metadata
        supabase_service = SupabaseService()
        user_metadata = {
            'first_name': first_name,
            'last_name': last_name
        }
        
        result = supabase_service.update_user_metadata(access_token, user_metadata)
        
        if result['success']:
            # Update Django user
            request.user.full_name = f"{first_name} {last_name}".strip() or None
            request.user.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Profile updated successfully',
                'user': {
                    'id': request.user.id,
                    'email': request.user.email,
                    'first_name': request.user.full_name.split()[0] if request.user.full_name else '',
                    'last_name': ' '.join(request.user.full_name.split()[1:]) if request.user.full_name and len(request.user.full_name.split()) > 1 else '',
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Profile update failed')
            }, status=400)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        logger.error(f"Update profile error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)
