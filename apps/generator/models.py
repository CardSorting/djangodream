import uuid
from django.db import models
from django.utils import timezone
from django.db.models import JSONField


class CustomUser(models.Model):
    """Custom user model that matches Supabase users table"""
    
    SUBSCRIPTION_STATUS_CHOICES = [
        ('free', 'Free'),
        ('active', 'Active'),
        ('canceled', 'Canceled'),
        ('past_due', 'Past Due'),
        ('incomplete', 'Incomplete'),
        ('incomplete_expired', 'Incomplete Expired'),
        ('trialing', 'Trialing'),
        ('unpaid', 'Unpaid'),
    ]
    
    SUBSCRIPTION_PLAN_CHOICES = [
        ('free', 'Free'),
        ('basic', 'Basic'),
        ('premium', 'Premium'),
        ('pro', 'Pro'),
        ('unlimited', 'Unlimited'),
    ]
    
    # Django User model requirements
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    full_name = models.TextField(blank=True, null=True)
    avatar_url = models.TextField(blank=True, null=True)
    subscription_status = models.CharField(
        max_length=20, 
        choices=SUBSCRIPTION_STATUS_CHOICES, 
        default='free'
    )
    subscription_plan = models.CharField(
        max_length=20, 
        choices=SUBSCRIPTION_PLAN_CHOICES, 
        default='free'
    )
    stripe_customer_id = models.TextField(blank=True, null=True, unique=True)
    stripe_subscription_id = models.TextField(blank=True, null=True, unique=True)
    subscription_start_date = models.DateTimeField(blank=True, null=True)
    subscription_end_date = models.DateTimeField(blank=True, null=True)
    trial_end_date = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    
    # Django User model compatibility fields
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name or self.email} ({self.subscription_plan})"
    
    def has_perm(self, perm, obj=None):
        """Django User model compatibility"""
        return self.is_superuser
    
    def has_module_perms(self, app_label):
        """Django User model compatibility"""
        return self.is_superuser
    
    @property
    def is_anonymous(self):
        """Django User model compatibility"""
        return False
    
    @property
    def is_authenticated(self):
        """Django User model compatibility"""
        return True


class Generation(models.Model):
    """Model to track AI generation tasks - matches Supabase generations table"""
    
    TYPE_CHOICES = [
        ('image', 'Image Generation'),
        ('video', 'Video Generation'),
    ]
    
    STATUS_CHOICES = [
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, db_column='user_id')
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    prompt = models.TextField()
    options = JSONField(default=dict, blank=True)
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='processing'
    )
    result_url = models.TextField(blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)
    processing_time_ms = models.IntegerField(blank=True, null=True)
    cost_credits = models.IntegerField(default=1)
    cached = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(blank=True, null=True)
    job_id = models.TextField(blank=True, null=True)
    video_duration_seconds = models.IntegerField(blank=True, null=True)
    image_width = models.IntegerField(blank=True, null=True)
    image_height = models.IntegerField(blank=True, null=True)
    image_format = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'generations'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.type.title()} - {self.prompt[:50]}..."


class Subscription(models.Model):
    """Model for user subscriptions - matches Supabase subscriptions table"""
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('canceled', 'Canceled'),
        ('incomplete', 'Incomplete'),
        ('incomplete_expired', 'Incomplete Expired'),
        ('past_due', 'Past Due'),
        ('trialing', 'Trialing'),
        ('unpaid', 'Unpaid'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, db_column='user_id')
    stripe_subscription_id = models.TextField(unique=True)
    stripe_customer_id = models.TextField()
    stripe_price_id = models.TextField()
    plan_name = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    current_period_start = models.DateTimeField()
    current_period_end = models.DateTimeField()
    cancel_at_period_end = models.BooleanField(default=False)
    canceled_at = models.DateTimeField(blank=True, null=True)
    trial_start = models.DateTimeField(blank=True, null=True)
    trial_end = models.DateTimeField(blank=True, null=True)
    metadata = JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'subscriptions'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.plan_name} ({self.status})"


class UsageTracking(models.Model):
    """Model for tracking user usage - matches Supabase usage_tracking table"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, db_column='user_id')
    period_start = models.DateTimeField()
    period_end = models.DateTimeField()
    plan_name = models.TextField()
    images_generated = models.IntegerField(default=0)
    videos_generated = models.IntegerField(default=0)
    total_credits_used = models.IntegerField(default=0)
    image_limit = models.IntegerField()
    video_limit = models.IntegerField()
    credit_limit = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'usage_tracking'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.plan_name} ({self.period_start.date()})"