# Django App Setup Guide

This guide will walk you through setting up and running the AI Dream Bees Django application.

## 🚀 Quick Start

### 1. Prerequisites
Make sure you have the following installed:
- Python 3.8+
- pip
- Redis (for background tasks)

### 2. Installation Steps

```bash
# 1. Navigate to the project directory
cd /Users/bozoegg/Desktop/api-integration

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env file with your settings

# 5. Run database migrations
python manage.py makemigrations
python manage.py migrate

# 6. Create admin user
python manage.py createsuperuser

# 7. Collect static files
python manage.py collectstatic --noinput

# 8. Start the development server
python manage.py runserver
```

### 3. Access the Application

- **Web Interface**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Documentation**: http://localhost:8000/api

## 🔧 Configuration

### Environment Variables (.env file)

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# API Configuration
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k

# Celery Configuration (optional)
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

### Required API Keys

1. **RunPod API Key**: 
   - Sign up at [RunPod](https://runpod.io)
   - Get your API key from the dashboard
   - Add it to your `.env` file

2. **ComfyUI API**: 
   - No authentication required
   - Uses the default endpoint

## 📱 Usage

### Web Interface

1. **Generate Images**:
   - Go to the home page
   - Enter a descriptive prompt (e.g., "1girl, beautiful anime character, detailed")
   - Click "Generate Image"
   - Wait for processing (up to 10 minutes)
   - Download or save to favorites

2. **Create Videos**:
   - Provide an image URL
   - Describe the desired motion
   - Click "Generate Video"
   - Wait for processing
   - Download the result

### API Usage

```python
import requests

# Generate an image
response = requests.post('http://localhost:8000/api/generate-image/', json={
    'prompt': '1girl, beautiful anime character, magical forest'
})

if response.json()['success']:
    print(f"Image URL: {response.json()['image_url']}")
```

## 🛠️ Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Admin Interface
Access the Django admin at `/admin` to:
- Manage users
- View generation tasks
- Monitor system status

## 🚨 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Errors**:
   ```bash
   python manage.py migrate
   ```

3. **Static Files Not Loading**:
   ```bash
   python manage.py collectstatic
   ```

4. **API Key Errors**:
   - Check your `.env` file
   - Verify API key is correct
   - Ensure no extra spaces

### Debug Mode

For development, ensure `DEBUG=True` in your `.env` file.

## 📊 Monitoring

### Logs
- Application logs: `logs/django.log`
- Console output for errors
- Django admin for task monitoring

### Health Checks
- API status: `GET /api/`
- Database: Django admin
- External APIs: Service endpoints

## 🔒 Production Deployment

### Security Checklist
- [ ] Change `SECRET_KEY`
- [ ] Set `DEBUG=False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use HTTPS
- [ ] Set up proper database
- [ ] Configure static file serving

### Recommended Stack
- **Web Server**: Nginx
- **WSGI Server**: Gunicorn
- **Database**: PostgreSQL
- **Cache**: Redis
- **Process Manager**: Supervisor

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [ComfyUI API Documentation](./COMFYUI_API_USAGE.md)
- [RunPod API Documentation](./RUNPOD_VIDEO_API_USAGE.md)

## 🆘 Support

If you encounter issues:
1. Check this guide
2. Review the main README
3. Check existing issues
4. Create a new issue with details

---

**Happy Generating! 🎨✨**
