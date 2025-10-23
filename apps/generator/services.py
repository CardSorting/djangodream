"""
Services for integrating with external AI APIs
"""
import requests
import time
import base64
from django.conf import settings
from django.core.files.base import ContentFile
import logging

logger = logging.getLogger(__name__)


class ComfyUIService:
    """Service for ComfyUI image generation API"""
    
    def __init__(self):
        self.endpoint = settings.COMFYUI_ENDPOINT
        self.timeout = 600  # 10 minutes
    
    def generate_image(self, prompt):
        """
        Generate image using ComfyUI API
        
        Args:
            prompt (str): Text prompt for image generation
            
        Returns:
            dict: Result with success status, image_url, and processing_time
        """
        try:
            start_time = time.time()
            
            payload = {
                "prompt": prompt,
                "model": "Animagine XL v3.1"
            }
            
            logger.info(f"Generating image with prompt: {prompt[:100]}...")
            
            response = requests.post(
                self.endpoint,
                json=payload,
                timeout=self.timeout
            )
            
            processing_time = time.time() - start_time
            
            if response.status_code == 200:
                result = response.json()
                
                if result.get('success'):
                    return {
                        'success': True,
                        'image_url': result.get('image_url'),
                        'processing_time': processing_time
                    }
                else:
                    return {
                        'success': False,
                        'error': result.get('error', 'Generation failed')
                    }
            else:
                return {
                    'success': False,
                    'error': f'API request failed with status {response.status_code}'
                }
                
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': 'Request timeout - generation took too long'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': f'Request failed: {str(e)}'
            }
        except Exception as e:
            logger.error(f"Unexpected error in ComfyUI service: {str(e)}")
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}'
            }


class RunPodService:
    """Service for RunPod video generation API"""
    
    def __init__(self):
        self.api_key = settings.RUNPOD_API_KEY
        self.endpoint_id = settings.RUNPOD_VIDEO_ENDPOINT_ID
        self.base_url = f"https://api.runpod.ai/v2/{self.endpoint_id}"
        self.timeout = 600  # 10 minutes
    
    def generate_video(self, prompt, image_url):
        """
        Generate video using RunPod API
        
        Args:
            prompt (str): Text prompt for video generation
            image_url (str): URL of the input image
            
        Returns:
            dict: Result with success status, video_data, and processing_time
        """
        try:
            if not self.api_key:
                return {
                    'success': False,
                    'error': 'RunPod API key not configured'
                }
            
            start_time = time.time()
            
            payload = {
                "input": {
                    "prompt": prompt,
                    "image_url": image_url,
                    "model": "Wan2.2"
                }
            }
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            logger.info(f"Generating video with prompt: {prompt[:100]}...")
            
            # Start the job
            response = requests.post(
                f"{self.base_url}/run",
                json=payload,
                headers=headers,
                timeout=30
            )
            
            if response.status_code != 200:
                return {
                    'success': False,
                    'error': f'Failed to start job: {response.status_code}'
                }
            
            job_data = response.json()
            job_id = job_data.get('id')
            
            if not job_id:
                return {
                    'success': False,
                    'error': 'No job ID returned'
                }
            
            # Poll for completion
            max_attempts = 60  # 10 minutes with 10-second intervals
            for attempt in range(max_attempts):
                time.sleep(10)
                
                status_response = requests.get(
                    f"{self.base_url}/status/{job_id}",
                    headers=headers,
                    timeout=30
                )
                
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    status = status_data.get('status')
                    
                    if status == 'COMPLETED':
                        result = status_data.get('output', {})
                        video_data = result.get('video_data')
                        
                        if video_data:
                            processing_time = time.time() - start_time
                            return {
                                'success': True,
                                'video_data': video_data,
                                'processing_time': processing_time
                            }
                        else:
                            return {
                                'success': False,
                                'error': 'No video data in response'
                            }
                    elif status == 'FAILED':
                        error = status_data.get('error', 'Unknown error')
                        return {
                            'success': False,
                            'error': f'Job failed: {error}'
                        }
                    # Continue polling if still processing
                else:
                    logger.warning(f"Status check failed: {status_response.status_code}")
            
            # Timeout
            return {
                'success': False,
                'error': 'Job timeout - generation took too long'
            }
            
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': 'Request timeout'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': f'Request failed: {str(e)}'
            }
        except Exception as e:
            logger.error(f"Unexpected error in RunPod service: {str(e)}")
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}'
            }
    
    def save_video_from_base64(self, video_data, filename):
        """
        Save base64 video data to file
        
        Args:
            video_data (str): Base64 encoded video data
            filename (str): Output filename
            
        Returns:
            str: Path to saved file
        """
        try:
            # Decode base64 data
            video_bytes = base64.b64decode(video_data)
            
            # Save to file
            with open(filename, 'wb') as f:
                f.write(video_bytes)
            
            return filename
            
        except Exception as e:
            logger.error(f"Error saving video: {str(e)}")
            raise
