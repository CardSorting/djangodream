"""
Schema synchronization utilities for Supabase integration
"""
import logging
from django.contrib.auth import get_user_model
from django.db import transaction
from .models import CustomUser, Generation
from .supabase_service import SupabaseService

logger = logging.getLogger(__name__)


class SchemaSyncManager:
    """
    Manages synchronization between Django models and Supabase schema
    """
    
    def __init__(self):
        try:
            self.supabase_service = SupabaseService()
        except Exception as e:
            logger.warning(f"Supabase service not available: {str(e)}")
            self.supabase_service = None
    
    def sync_users_to_supabase(self):
        """
        Sync Django User model to CustomUser model (Supabase users table)
        """
        logger.info("Starting user synchronization...")
        
        synced_count = 0
        User = get_user_model()
        for django_user in User.objects.all():
            try:
                # Create or update CustomUser
                custom_user, created = CustomUser.objects.get_or_create(
                    email=django_user.email,
                    defaults={
                        'full_name': f"{django_user.first_name} {django_user.last_name}".strip() or None,
                        'subscription_plan': 'free',
                        'subscription_status': 'free',
                    }
                )
                
                if not created:
                    # Update existing user
                    custom_user.full_name = f"{django_user.first_name} {django_user.last_name}".strip() or None
                    custom_user.save()
                
                synced_count += 1
                logger.info(f"Synced user: {django_user.email}")
                
            except Exception as e:
                logger.error(f"Failed to sync user {django_user.email}: {str(e)}")
        
        logger.info(f"User synchronization completed. Synced {synced_count} users.")
        return synced_count
    
    def sync_all_data(self):
        """
        Sync all data from legacy models to new Supabase-compatible models
        """
        logger.info("Starting full data synchronization...")
        
        with transaction.atomic():
            user_count = self.sync_users_to_supabase()
        
        logger.info(f"Full synchronization completed. Users: {user_count}")
        return {
            'users_synced': user_count,
            'generations_synced': 0  # No legacy generations to sync
        }
    
    def get_sync_status(self):
        """
        Get the current synchronization status
        """
        User = get_user_model()
        django_users = User.objects.count()
        custom_users = CustomUser.objects.count()
        generations = Generation.objects.count()
        
        return {
            'django_users': django_users,
            'custom_users': custom_users,
            'django_tasks': 0,  # No legacy tasks
            'generations': generations,
            'users_synced': custom_users > 0,
            'generations_synced': generations > 0,
        }
    
    def create_sample_data(self):
        """
        Create sample data for testing
        """
        logger.info("Creating sample data...")
        
        # Create sample user
        sample_user, created = CustomUser.objects.get_or_create(
            email='test@example.com',
            defaults={
                'full_name': 'Test User',
                'subscription_plan': 'premium',
                'subscription_status': 'active',
            }
        )
        
        if created:
            logger.info(f"Created sample user: {sample_user.email}")
        
        # Create sample generation
        sample_generation, created = Generation.objects.get_or_create(
            user=sample_user,
            type='image',
            prompt='A beautiful sunset over mountains',
            defaults={
                'status': 'completed',
                'result_url': 'https://example.com/sample-image.jpg',
                'cost_credits': 1,
                'processing_time_ms': 2500,
            }
        )
        
        if created:
            logger.info(f"Created sample generation: {sample_generation.id}")
        
        return {
            'user_created': created,
            'generation_created': created,
        }
    
    def validate_schema_match(self):
        """
        Validate that Django models match Supabase schema
        """
        logger.info("Validating schema match...")
        
        issues = []
        
        # Check CustomUser model
        custom_user_fields = [field.name for field in CustomUser._meta.fields]
        expected_user_fields = [
            'id', 'email', 'full_name', 'avatar_url', 'subscription_status',
            'subscription_plan', 'stripe_customer_id', 'stripe_subscription_id',
            'subscription_start_date', 'subscription_end_date', 'trial_end_date',
            'created_at', 'updated_at'
        ]
        
        for field in expected_user_fields:
            if field not in custom_user_fields:
                issues.append(f"Missing field in CustomUser: {field}")
        
        # Check Generation model
        generation_fields = [field.name for field in Generation._meta.fields]
        expected_generation_fields = [
            'id', 'user', 'type', 'prompt', 'options', 'status', 'result_url',
            'error_message', 'processing_time_ms', 'cost_credits', 'cached',
            'created_at', 'completed_at', 'job_id', 'video_duration_seconds',
            'image_width', 'image_height', 'image_format'
        ]
        
        for field in expected_generation_fields:
            if field not in generation_fields:
                issues.append(f"Missing field in Generation: {field}")
        
        if issues:
            logger.warning(f"Schema validation found {len(issues)} issues:")
            for issue in issues:
                logger.warning(f"  - {issue}")
        else:
            logger.info("Schema validation passed - all fields match!")
        
        return {
            'valid': len(issues) == 0,
            'issues': issues
        }