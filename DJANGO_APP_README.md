# AI Dream Bees - Django Fullstack Application

A comprehensive Django web application for AI content generation, integrating with ComfyUI and RunPod APIs to create stunning anime-style images and dynamic videos.

## 🚀 Features

### Core Functionality
- **Image Generation**: Create anime-style images using Animagine XL v3.1 model
- **Video Generation**: Transform images into dynamic videos using Wan2.2 model
- **User Management**: Authentication, profiles, and generation history
- **Favorites System**: Save and organize your favorite generations
- **REST API**: Complete API for integration with external applications

### Technical Features
- **Modern UI/UX**: Responsive design with Bootstrap 5
- **Real-time Updates**: Live status updates for generation tasks
- **File Management**: Automatic handling of generated content
- **Error Handling**: Comprehensive error handling and logging
- **Admin Interface**: Django admin for content management
- **API Documentation**: Interactive API documentation

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Redis (for Celery task queue)
- Git

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd api-integration
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
```bash
cp .env.example .env
# Edit .env file with your configuration
```

### 5. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Collect Static Files
```bash
python manage.py collectstatic
```

## 🚀 Running the Application

### Development Server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

### Production Deployment
For production deployment, use a WSGI server like Gunicorn:

```bash
gunicorn ai_dream_bees.wsgi:application
```

## 📁 Project Structure

```
api-integration/
├── ai_dream_bees/          # Django project settings
│   ├── __init__.py
│   ├── settings.py         # Main settings file
│   ├── urls.py            # URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── apps/                   # Django applications
│   ├── generator/         # Main generation app
│   │   ├── models.py      # Database models
│   │   ├── views.py       # View functions
│   │   ├── urls.py        # URL patterns
│   │   ├── services.py    # API integration services
│   │   └── admin.py       # Admin configuration
│   ├── api/               # REST API app
│   │   ├── views.py       # API views
│   │   ├── serializers.py # Data serializers
│   │   └── urls.py        # API URL patterns
│   ├── templates/         # HTML templates
│   │   ├── base/          # Base templates
│   │   └── generator/     # App-specific templates
│   └── static/            # Static files
│       ├── css/           # Stylesheets
│       ├── js/            # JavaScript files
│       └── images/        # Images
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# API Configuration
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

### API Keys

1. **ComfyUI API**: No authentication required
2. **RunPod API**: Get your API key from [RunPod](https://runpod.io)

## 📚 API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Endpoints

#### Image Generation
```http
POST /api/generate-image/
Content-Type: application/json

{
    "prompt": "1girl, beautiful anime character, detailed"
}
```

#### Video Generation
```http
POST /api/generate-video/
Content-Type: application/json

{
    "prompt": "a beautiful landscape video",
    "image_url": "https://example.com/image.jpg"
}
```

#### Task Status
```http
GET /api/task/{task_id}/status/
```

#### User Tasks
```http
GET /api/tasks/
Authorization: Bearer <token>
```

### Response Format

All API responses follow this format:

```json
{
    "success": true,
    "data": {...},
    "error": null
}
```

## 🎨 Usage Examples

### Web Interface

1. **Generate Images**:
   - Navigate to the home page
   - Enter a descriptive prompt
   - Click "Generate Image"
   - Wait for processing (up to 10 minutes)
   - Download or save to favorites

2. **Create Videos**:
   - Provide an image URL
   - Describe the desired video motion
   - Click "Generate Video"
   - Wait for processing
   - Download the result

### API Integration

```python
import requests

# Generate an image
response = requests.post('http://localhost:8000/api/generate-image/', json={
    'prompt': '1girl, beautiful anime character, magical forest'
})

if response.json()['success']:
    image_url = response.json()['image_url']
    print(f"Generated image: {image_url}")
```

## 🔍 Monitoring and Logs

### Log Files
- Application logs: `logs/django.log`
- Error logs: Console output
- Access logs: Web server logs

### Health Checks
- API health: `GET /api/`
- Database: Django admin interface
- External APIs: Service status endpoints

## 🚨 Troubleshooting

### Common Issues

1. **API Key Errors**:
   - Verify RunPod API key is correct
   - Check API key permissions

2. **Generation Timeouts**:
   - Normal for complex generations
   - Check network connectivity
   - Verify API endpoint availability

3. **Database Errors**:
   - Run migrations: `python manage.py migrate`
   - Check database permissions
   - Verify database file exists

4. **Static Files Not Loading**:
   - Run: `python manage.py collectstatic`
   - Check STATIC_ROOT setting
   - Verify web server configuration

### Debug Mode

Enable debug mode in development:

```python
# settings.py
DEBUG = True
```

## 🔒 Security Considerations

### Production Deployment

1. **Change Secret Key**:
   ```python
   SECRET_KEY = 'your-production-secret-key'
   ```

2. **Disable Debug Mode**:
   ```python
   DEBUG = False
   ```

3. **Configure Allowed Hosts**:
   ```python
   ALLOWED_HOSTS = ['yourdomain.com']
   ```

4. **Use HTTPS**:
   - Configure SSL certificates
   - Redirect HTTP to HTTPS

5. **Database Security**:
   - Use PostgreSQL in production
   - Configure proper user permissions
   - Enable connection encryption

## 📈 Performance Optimization

### Caching
- Redis for session storage
- Database query optimization
- Static file caching

### Scaling
- Use Celery for background tasks
- Implement database connection pooling
- Use CDN for static files

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the documentation
- Review existing issues
- Create a new issue with detailed information

## 🔄 Updates

### Version 1.0.0
- Initial release
- Image and video generation
- User management
- REST API
- Admin interface

---

**Last Updated**: January 2025  
**Version**: 1.0.0  
**Status**: Production Ready
