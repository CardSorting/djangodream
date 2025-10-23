from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User
from .models import CustomUser


class CustomUserBackend(ModelBackend):
    """Custom authentication backend that works with CustomUser model"""
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        Authenticate using email as username and CustomUser model
        """
        if username is None or password is None:
            return None
        
        try:
            # Try to find CustomUser by email
            custom_user = CustomUser.objects.get(email=username)
            
            # For now, we'll use Django's default User model for password checking
            # In a full implementation, you might want to store passwords in CustomUser
            try:
                django_user = User.objects.get(email=username)
                if django_user.check_password(password):
                    return django_user
            except User.DoesNotExist:
                pass
            
            # If no Django user exists, create one for session management
            if custom_user:
                django_user, created = User.objects.get_or_create(
                    username=username,
                    defaults={
                        'email': custom_user.email,
                        'first_name': custom_user.full_name.split()[0] if custom_user.full_name else '',
                        'last_name': ' '.join(custom_user.full_name.split()[1:]) if custom_user.full_name and len(custom_user.full_name.split()) > 1 else '',
                        'is_active': True,
                    }
                )
                if created:
                    # Set a default password for the Django user
                    django_user.set_password('default_password_change_me')
                    django_user.save()
                
                return django_user
                
        except CustomUser.DoesNotExist:
            pass
        
        return None
    
    def get_user(self, user_id):
        """
        Get user by ID
        """
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None


class EmailBackend(ModelBackend):
    """Authentication backend that uses email as username"""
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        Authenticate using email as username
        """
        if username is None or password is None:
            return None
        
        try:
            user = User.objects.get(email=username)
            if user.check_password(password):
                return user
        except User.DoesNotExist:
            pass
        
        return None
    
    def get_user(self, user_id):
        """
        Get user by ID
        """
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None