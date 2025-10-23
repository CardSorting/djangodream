from django.contrib.auth.backends import ModelBackend
from .models import CustomUser


class SupabaseAuthBackend(ModelBackend):
    """Authentication backend that works with CustomUser model and Supabase"""
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        Authenticate using email as username and CustomUser model
        Since we use Supabase for authentication, this backend is mainly for session management
        """
        if username is None:
            return None
        
        try:
            # Find CustomUser by email
            custom_user = CustomUser.objects.get(email=username)
            return custom_user
        except CustomUser.DoesNotExist:
            pass
        
        return None
    
    def get_user(self, user_id):
        """
        Get user by ID
        """
        try:
            return CustomUser.objects.get(pk=user_id)
        except CustomUser.DoesNotExist:
            return None