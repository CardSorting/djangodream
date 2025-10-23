from rest_framework import serializers
from apps.generator.models import Generation, CustomUser


class GenerationSerializer(serializers.ModelSerializer):
    """Serializer for Generation model (new Supabase-aligned model)"""
    
    class Meta:
        model = Generation
        fields = [
            'id', 'type', 'status', 'prompt', 'options',
            'result_url', 'error_message', 'processing_time_ms', 'cost_credits',
            'cached', 'created_at', 'completed_at', 'job_id',
            'video_duration_seconds', 'image_width', 'image_height', 'image_format'
        ]
        read_only_fields = [
            'id', 'status', 'result_url', 'error_message', 'processing_time_ms',
            'cached', 'created_at', 'completed_at', 'job_id',
            'video_duration_seconds', 'image_width', 'image_height', 'image_format'
        ]


class ImageGenerationRequestSerializer(serializers.Serializer):
    """Serializer for image generation requests"""
    prompt = serializers.CharField(max_length=1000, help_text="Text prompt for image generation")
    
    def validate_prompt(self, value):
        if not value.strip():
            raise serializers.ValidationError("Prompt cannot be empty")
        return value.strip()


class VideoGenerationRequestSerializer(serializers.Serializer):
    """Serializer for video generation requests"""
    prompt = serializers.CharField(max_length=1000, help_text="Text prompt for video generation")
    image_url = serializers.URLField(help_text="URL of the input image")
    
    def validate_prompt(self, value):
        if not value.strip():
            raise serializers.ValidationError("Prompt cannot be empty")
        return value.strip()
    
    def validate_image_url(self, value):
        if not value.strip():
            raise serializers.ValidationError("Image URL cannot be empty")
        return value.strip()