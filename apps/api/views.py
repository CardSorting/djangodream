from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .serializers import (
    GenerationSerializer,
    ImageGenerationRequestSerializer,
    VideoGenerationRequestSerializer
)
from apps.generator.models import Generation, CustomUser
from apps.generator.services import ComfyUIService, RunPodService


class GenerationListAPIView(generics.ListAPIView):
    """API view to list generations for authenticated users"""
    serializer_class = GenerationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Get CustomUser and filter generations
        custom_user = CustomUser.objects.get(email=self.request.user.email)
        return Generation.objects.filter(user=custom_user)


class GenerationDetailAPIView(generics.RetrieveAPIView):
    """API view to retrieve a specific generation"""
    serializer_class = GenerationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Get CustomUser and filter generations
        custom_user = CustomUser.objects.get(email=self.request.user.email)
        return Generation.objects.filter(user=custom_user)


@api_view(['POST'])
@permission_classes([AllowAny])
def generate_image_api(request):
    """API endpoint for image generation"""
    serializer = ImageGenerationRequestSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        prompt = serializer.validated_data['prompt']
        
        # Get or create CustomUser if authenticated
        custom_user = None
        if request.user.is_authenticated:
            custom_user, created = CustomUser.objects.get_or_create(
                email=request.user.email,
                defaults={
                    'full_name': f"{request.user.first_name} {request.user.last_name}".strip() or None,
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
            
            return Response({
                'success': True,
                'generation_id': generation.id,
                'image_url': result['image_url'],
                'processing_time': result.get('processing_time', 0)
            }, status=status.HTTP_201_CREATED)
        else:
            generation.status = 'failed'
            generation.error_message = result.get('error', 'Unknown error')
            generation.completed_at = timezone.now()
            generation.save()
            
            return Response({
                'success': False,
                'error': result.get('error', 'Generation failed')
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])
def generate_video_api(request):
    """API endpoint for video generation"""
    serializer = VideoGenerationRequestSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        prompt = serializer.validated_data['prompt']
        image_url = serializer.validated_data['image_url']
        
        # Get or create CustomUser if authenticated
        custom_user = None
        if request.user.is_authenticated:
            custom_user, created = CustomUser.objects.get_or_create(
                email=request.user.email,
                defaults={
                    'full_name': f"{request.user.first_name} {request.user.last_name}".strip() or None,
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
            
            return Response({
                'success': True,
                'generation_id': generation.id,
                'video_data': result.get('video_data'),
                'video_url': result.get('video_url'),
                'processing_time': result.get('processing_time', 0)
            }, status=status.HTTP_201_CREATED)
        else:
            generation.status = 'failed'
            generation.error_message = result.get('error', 'Unknown error')
            generation.completed_at = timezone.now()
            generation.save()
            
            return Response({
                'success': False,
                'error': result.get('error', 'Generation failed')
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def task_status_api(request, generation_id):
    """API endpoint to get generation status"""
    try:
        generation = get_object_or_404(Generation, id=generation_id)
        
        # Allow access to generation owner or unauthenticated users for public generations
        if request.user.is_authenticated:
            custom_user = CustomUser.objects.get(email=request.user.email)
            if generation.user != custom_user:
                return Response({
                    'error': 'Access denied'
                }, status=status.HTTP_403_FORBIDDEN)
        
        return Response({
            'generation_id': generation.id,
            'status': generation.status,
            'result_url': generation.result_url,
            'error_message': generation.error_message,
            'processing_time_ms': generation.processing_time_ms,
            'processing_time': generation.processing_time_ms / 1000 if generation.processing_time_ms else None,
            'created_at': generation.created_at.isoformat(),
            'completed_at': generation.completed_at.isoformat() if generation.completed_at else None,
            'options': generation.options,
        })
        
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_favorite_api(request, generation_id):
    """API endpoint to toggle favorite status"""
    try:
        custom_user = CustomUser.objects.get(email=request.user.email)
        generation = get_object_or_404(Generation, id=generation_id, user=custom_user)
        
        # Store favorite status in options JSON field
        if 'is_favorite' not in generation.options:
            generation.options['is_favorite'] = False
        
        generation.options['is_favorite'] = not generation.options['is_favorite']
        generation.save()
        
        return Response({
            'success': True,
            'is_favorite': generation.options['is_favorite']
        })
        
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_info(request):
    """API information endpoint"""
    return Response({
        'name': 'AI Dream Bees API',
        'version': '1.0.0',
        'description': 'API for AI content generation using ComfyUI and RunPod services',
        'endpoints': {
            'image_generation': '/api/generate-image/',
            'video_generation': '/api/generate-video/',
            'task_status': '/api/task/{task_id}/status/',
            'user_tasks': '/api/tasks/',
        },
        'models': {
            'image': 'Animagine XL v3.1 (anime-style SDXL)',
            'video': 'Wan2.2 (image-to-video)'
        }
    })