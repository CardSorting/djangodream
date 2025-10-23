# Django API Documentation

Complete API documentation for the AI Dream Bees Django application.

## 🌐 Base URL

```
http://localhost:8000/api/
```

## 🔑 Authentication

Most endpoints support both authenticated and anonymous access:
- **Authenticated**: Full access to user-specific data
- **Anonymous**: Basic generation functionality

## 📋 API Endpoints

### 1. API Information

#### GET /api/
Get general API information and available endpoints.

**Response:**
```json
{
    "name": "AI Dream Bees API",
    "version": "1.0.0",
    "description": "API for AI content generation using ComfyUI and RunPod services",
    "endpoints": {
        "image_generation": "/api/generate-image/",
        "video_generation": "/api/generate-video/",
        "task_status": "/api/task/{task_id}/status/",
        "user_tasks": "/api/tasks/",
        "user_history": "/api/history/"
    },
    "models": {
        "image": "Animagine XL v3.1 (anime-style SDXL)",
        "video": "Wan2.2 (image-to-video)"
    }
}
```

### 2. Image Generation

#### POST /api/generate-image/
Generate anime-style images using the ComfyUI API.

**Request Body:**
```json
{
    "prompt": "1girl, beautiful anime character, detailed, high quality"
}
```

**Response (Success):**
```json
{
    "success": true,
    "task_id": 123,
    "image_url": "https://example.com/generated-image.jpg",
    "processing_time": 45.2
}
```

**Response (Error):**
```json
{
    "success": false,
    "error": "Generation failed: Invalid prompt"
}
```

**Status Codes:**
- `201 Created`: Generation successful
- `400 Bad Request`: Invalid request data
- `500 Internal Server Error`: Generation failed

### 3. Video Generation

#### POST /api/generate-video/
Generate videos from images using the RunPod API.

**Request Body:**
```json
{
    "prompt": "a beautiful landscape video with flowing water",
    "image_url": "https://example.com/input-image.jpg"
}
```

**Response (Success):**
```json
{
    "success": true,
    "task_id": 124,
    "video_data": "base64-encoded-video-data",
    "processing_time": 120.5
}
```

**Response (Error):**
```json
{
    "success": false,
    "error": "API key not configured"
}
```

**Status Codes:**
- `201 Created`: Generation successful
- `400 Bad Request`: Invalid request data
- `500 Internal Server Error`: Generation failed

### 4. Task Status

#### GET /api/task/{task_id}/status/
Get the status and results of a generation task.

**Response:**
```json
{
    "task_id": 123,
    "status": "completed",
    "result_url": "https://example.com/result.jpg",
    "result_data": null,
    "error_message": null,
    "processing_time": 45.2,
    "created_at": "2025-01-15T10:30:00Z",
    "completed_at": "2025-01-15T10:30:45Z"
}
```

**Task Statuses:**
- `pending`: Task created, waiting to start
- `processing`: Generation in progress
- `completed`: Generation successful
- `failed`: Generation failed

### 5. User Tasks (Authenticated)

#### GET /api/tasks/
Get all generation tasks for the authenticated user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
    {
        "id": 123,
        "task_type": "image",
        "status": "completed",
        "prompt": "1girl, beautiful anime character",
        "image_url": null,
        "result_url": "https://example.com/result.jpg",
        "result_data": null,
        "error_message": null,
        "created_at": "2025-01-15T10:30:00Z",
        "completed_at": "2025-01-15T10:30:45Z",
        "processing_time": 45.2
    }
]
```

### 6. Task Details (Authenticated)

#### GET /api/tasks/{task_id}/
Get detailed information about a specific task.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
    "id": 123,
    "task_type": "image",
    "status": "completed",
    "prompt": "1girl, beautiful anime character",
    "image_url": null,
    "result_url": "https://example.com/result.jpg",
    "result_data": null,
    "error_message": null,
    "created_at": "2025-01-15T10:30:00Z",
    "completed_at": "2025-01-15T10:30:45Z",
    "processing_time": 45.2
}
```

### 7. Generation History (Authenticated)

#### GET /api/history/
Get generation history with favorites for the authenticated user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
    {
        "id": 456,
        "task": {
            "id": 123,
            "task_type": "image",
            "status": "completed",
            "prompt": "1girl, beautiful anime character",
            "result_url": "https://example.com/result.jpg",
            "created_at": "2025-01-15T10:30:00Z"
        },
        "is_favorite": true,
        "created_at": "2025-01-15T10:30:00Z"
    }
]
```

### 8. Toggle Favorite (Authenticated)

#### POST /api/task/{task_id}/favorite/
Toggle favorite status for a generation task.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
    "success": true,
    "is_favorite": true
}
```

## 🔧 Usage Examples

### Python

```python
import requests
import json

# Base URL
BASE_URL = "http://localhost:8000/api"

# Generate an image
def generate_image(prompt):
    response = requests.post(f"{BASE_URL}/generate-image/", json={
        "prompt": prompt
    })
    return response.json()

# Generate a video
def generate_video(prompt, image_url):
    response = requests.post(f"{BASE_URL}/generate-video/", json={
        "prompt": prompt,
        "image_url": image_url
    })
    return response.json()

# Check task status
def get_task_status(task_id):
    response = requests.get(f"{BASE_URL}/task/{task_id}/status/")
    return response.json()

# Example usage
image_result = generate_image("1girl, beautiful anime character")
if image_result["success"]:
    print(f"Image URL: {image_result['image_url']}")
    
    # Generate video from the image
    video_result = generate_video("a beautiful landscape video", image_result["image_url"])
    if video_result["success"]:
        print("Video generated successfully!")
```

### JavaScript

```javascript
const API_BASE = 'http://localhost:8000/api';

// Generate an image
async function generateImage(prompt) {
    const response = await fetch(`${API_BASE}/generate-image/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ prompt })
    });
    return await response.json();
}

// Generate a video
async function generateVideo(prompt, imageUrl) {
    const response = await fetch(`${API_BASE}/generate-video/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ prompt, image_url: imageUrl })
    });
    return await response.json();
}

// Check task status
async function getTaskStatus(taskId) {
    const response = await fetch(`${API_BASE}/task/${taskId}/status/`);
    return await response.json();
}

// Example usage
generateImage("1girl, beautiful anime character")
    .then(result => {
        if (result.success) {
            console.log("Image URL:", result.image_url);
            return generateVideo("a beautiful landscape video", result.image_url);
        }
    })
    .then(videoResult => {
        if (videoResult && videoResult.success) {
            console.log("Video generated successfully!");
        }
    });
```

### cURL

```bash
# Generate an image
curl -X POST http://localhost:8000/api/generate-image/ \
  -H "Content-Type: application/json" \
  -d '{"prompt": "1girl, beautiful anime character"}'

# Generate a video
curl -X POST http://localhost:8000/api/generate-video/ \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a beautiful landscape video", "image_url": "https://example.com/image.jpg"}'

# Check task status
curl http://localhost:8000/api/task/123/status/

# Get API information
curl http://localhost:8000/api/
```

## ⚠️ Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
    "error": "Prompt is required"
}
```

#### 403 Forbidden
```json
{
    "error": "Access denied"
}
```

#### 404 Not Found
```json
{
    "error": "Task not found"
}
```

#### 500 Internal Server Error
```json
{
    "error": "Generation failed: API timeout"
}
```

### Error Codes

| Code | Description |
|------|-------------|
| `INVALID_PROMPT` | Prompt is empty or invalid |
| `INVALID_IMAGE_URL` | Image URL is invalid or inaccessible |
| `API_TIMEOUT` | External API request timed out |
| `API_ERROR` | External API returned an error |
| `AUTHENTICATION_REQUIRED` | API key required but not provided |
| `RATE_LIMIT_EXCEEDED` | Too many requests |

## 🔄 Rate Limiting

- **Image Generation**: No rate limits (ComfyUI API)
- **Video Generation**: Subject to RunPod API limits
- **Status Checks**: No rate limits
- **User Data**: No rate limits

## 📊 Response Times

| Operation | Typical Time | Maximum Time |
|-----------|--------------|--------------|
| Image Generation | 30-60 seconds | 10 minutes |
| Video Generation | 2-5 minutes | 10 minutes |
| Status Check | < 1 second | 5 seconds |
| User Data | < 1 second | 2 seconds |

## 🔒 Security

### HTTPS
Always use HTTPS in production environments.

### API Keys
- Store API keys securely
- Never expose keys in client-side code
- Rotate keys regularly

### Input Validation
- All inputs are validated
- Prompt length limits apply
- Image URLs are validated

## 📝 Best Practices

1. **Error Handling**: Always check the `success` field in responses
2. **Timeouts**: Set appropriate timeouts for generation requests
3. **Retry Logic**: Implement retry logic for transient failures
4. **Caching**: Cache results when possible
5. **Monitoring**: Monitor API usage and performance

## 🆘 Support

For API support:
- Check this documentation
- Review error messages
- Test with simple examples first
- Contact support with detailed error information

---

**API Version**: 1.0.0  
**Last Updated**: January 2025
