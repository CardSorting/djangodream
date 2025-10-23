"""
Supabase service utilities for authentication and user management
"""
import logging
from django.conf import settings
from supabase import create_client, Client
from typing import Dict, Optional, Any
import httpx

logger = logging.getLogger(__name__)


class SupabaseService:
    """
    Service class for Supabase operations
    """
    
    def __init__(self):
        if not settings.SUPABASE_URL or not settings.SUPABASE_ANON_KEY:
            logger.warning("Supabase URL and ANON_KEY not configured")
            self.supabase = None
            return
        
        try:
            # Create client with minimal options to avoid proxy issues
            self.supabase: Client = create_client(
                settings.SUPABASE_URL,
                settings.SUPABASE_ANON_KEY
            )
            logger.info("Supabase client initialized successfully")
        except Exception as e:
            logger.error(f"Failed to create Supabase client: {str(e)}")
            # Fallback: create a mock client for development
            self.supabase = None
    
    def sign_up(self, email: str, password: str, user_metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Sign up a new user with Supabase
        """
        if not self.supabase:
            logger.error("Supabase client not available")
            return {
                'success': False,
                'error': 'Authentication service temporarily unavailable'
            }
        
        try:
            response = self.supabase.auth.sign_up({
                'email': email,
                'password': password,
                'options': {
                    'data': user_metadata or {}
                }
            })
            
            return {
                'success': True,
                'user': response.user,
                'session': response.session,
                'message': 'User created successfully'
            }
        except Exception as e:
            logger.error(f"Supabase sign up error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def sign_in(self, email: str, password: str) -> Dict[str, Any]:
        """
        Sign in user with email and password
        """
        if not self.supabase:
            logger.error("Supabase client not available")
            return {
                'success': False,
                'error': 'Authentication service temporarily unavailable'
            }
        
        try:
            response = self.supabase.auth.sign_in_with_password({
                'email': email,
                'password': password
            })
            
            return {
                'success': True,
                'user': response.user,
                'session': response.session,
                'access_token': response.session.access_token if response.session else None,
                'refresh_token': response.session.refresh_token if response.session else None
            }
        except Exception as e:
            logger.error(f"Supabase sign in error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def sign_out(self, access_token: str) -> Dict[str, Any]:
        """
        Sign out user
        """
        try:
            # Set the session for the client
            self.supabase.auth.set_session(access_token, '')
            response = self.supabase.auth.sign_out()
            
            return {
                'success': True,
                'message': 'User signed out successfully'
            }
        except Exception as e:
            logger.error(f"Supabase sign out error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_user(self, access_token: str) -> Dict[str, Any]:
        """
        Get user information from access token
        """
        try:
            # Set the session for the client
            self.supabase.auth.set_session(access_token, '')
            response = self.supabase.auth.get_user()
            
            return {
                'success': True,
                'user': response.user
            }
        except Exception as e:
            logger.error(f"Supabase get user error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def refresh_token(self, refresh_token: str) -> Dict[str, Any]:
        """
        Refresh access token using refresh token
        """
        try:
            response = self.supabase.auth.refresh_session(refresh_token)
            
            return {
                'success': True,
                'session': response.session,
                'access_token': response.session.access_token if response.session else None,
                'refresh_token': response.session.refresh_token if response.session else None
            }
        except Exception as e:
            logger.error(f"Supabase refresh token error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def reset_password(self, email: str) -> Dict[str, Any]:
        """
        Send password reset email
        """
        try:
            response = self.supabase.auth.reset_password_email(email)
            
            return {
                'success': True,
                'message': 'Password reset email sent'
            }
        except Exception as e:
            logger.error(f"Supabase reset password error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def update_user_metadata(self, access_token: str, user_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update user metadata
        """
        try:
            # Set the session for the client
            self.supabase.auth.set_session(access_token, '')
            response = self.supabase.auth.update_user({
                'data': user_metadata
            })
            
            return {
                'success': True,
                'user': response.user,
                'message': 'User metadata updated successfully'
            }
        except Exception as e:
            logger.error(f"Supabase update user metadata error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
