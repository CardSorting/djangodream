from django.contrib import admin
from .models import (
    CustomUser, Generation, Subscription, UsageTracking
)


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'subscription_plan', 'subscription_status', 'created_at']
    list_filter = ['subscription_plan', 'subscription_status', 'created_at']
    search_fields = ['email', 'full_name', 'stripe_customer_id']
    readonly_fields = ['id', 'created_at', 'updated_at']
    fieldsets = (
        ('Basic Info', {
            'fields': ('id', 'email', 'full_name', 'avatar_url')
        }),
        ('Subscription', {
            'fields': ('subscription_plan', 'subscription_status', 'subscription_start_date', 
                      'subscription_end_date', 'trial_end_date')
        }),
        ('Stripe', {
            'fields': ('stripe_customer_id', 'stripe_subscription_id'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Generation)
class GenerationAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'type', 'status', 'prompt_preview', 'cost_credits', 'created_at']
    list_filter = ['type', 'status', 'cached', 'created_at']
    search_fields = ['prompt', 'user__email', 'job_id']
    readonly_fields = ['id', 'created_at', 'completed_at', 'processing_time_ms']
    
    def prompt_preview(self, obj):
        return obj.prompt[:50] + '...' if len(obj.prompt) > 50 else obj.prompt
    prompt_preview.short_description = 'Prompt Preview'


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user', 'plan_name', 'status', 'current_period_start', 'current_period_end']
    list_filter = ['status', 'plan_name', 'created_at']
    search_fields = ['user__email', 'stripe_subscription_id', 'stripe_customer_id']
    readonly_fields = ['id', 'created_at', 'updated_at']


@admin.register(UsageTracking)
class UsageTrackingAdmin(admin.ModelAdmin):
    list_display = ['user', 'plan_name', 'period_start', 'images_generated', 'videos_generated', 'total_credits_used']
    list_filter = ['plan_name', 'is_active', 'created_at']
    search_fields = ['user__email']
    readonly_fields = ['id', 'created_at', 'updated_at']