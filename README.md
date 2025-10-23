# AI Dream Bees - Fullstack Django Application

A comprehensive Django web application for AI content generation, integrating with ComfyUI and RunPod APIs to create stunning anime-style images and dynamic videos.

## 🚀 What's New

This repository now includes a **complete Django fullstack application** alongside the existing API documentation. You can now:

- **Generate AI content through a beautiful web interface**
- **Use the REST API for integration**
- **Manage users and generation history**
- **Deploy a production-ready application**

## 📁 Repository Contents

### 🎨 Django Fullstack Application
- **Complete Django project** with modern UI/UX
- **REST API** for external integration
- **User management** and generation history
- **Admin interface** for content management
- **Production-ready** configuration

### 📚 API Documentation
- **ComfyUI API Guide** - Image generation with Animagine XL v3.1
- **RunPod API Guide** - Video generation with Wan2.2
- **Simple Examples** - Quick start code snippets
- **Integration Patterns** - Best practices and workflows

## 🚀 Quick Start

### Option 1: Django Web Application (Recommended)

```bash
# 1. Clone and navigate to the project
cd /Users/bozoegg/Desktop/api-integration

# 2. Run the automated setup
python setup.py

# 3. Edit .env file with your API keys
# 4. Create admin user
python manage.py createsuperuser

# 5. Start the server
python manage.py runserver
```

**Access the application at: http://localhost:8000**

### Option 2: Direct API Integration

Use the existing API documentation for direct integration:

- **Image Generation**: [COMFYUI_API_USAGE.md](./COMFYUI_API_USAGE.md)
- **Video Generation**: [RUNPOD_VIDEO_API_USAGE.md](./RUNPOD_VIDEO_API_USAGE.md)
- **Quick Examples**: [SIMPLE_API_EXAMPLES.md](./SIMPLE_API_EXAMPLES.md)

## 🎯 Features

### Web Application Features
- **Modern UI/UX** with Bootstrap 5
- **Image Generation** using ComfyUI API
- **Video Generation** using RunPod API
- **User Dashboard** with generation history
- **Favorites System** for saving content
- **Real-time Status** updates
- **Admin Interface** for management

### API Features
- **RESTful API** with comprehensive endpoints
- **Authentication** support
- **Error Handling** with detailed responses
- **Rate Limiting** and security
- **Documentation** with examples

### Technical Features
- **Django 4.2.7** with modern practices
- **Django REST Framework** for APIs
- **SQLite Database** (configurable for production)
- **Celery Integration** for background tasks
- **Redis Caching** for performance
- **Comprehensive Logging** and monitoring

## 📋 API Comparison

| Feature | ComfyUI API | RunPod Video API | Django App |
|---------|-------------|------------------|------------|
| **Purpose** | Image Generation | Video Generation | Full Web App |
| **Model** | Animagine XL v3.1 | Wan2.2 | Both Models |
| **Authentication** | None required | API key required | User system |
| **Interface** | API only | API only | Web + API |
| **Storage** | Automatic cloud | Manual handling | Database + Files |
| **History** | None | None | Full tracking |
| **Cost** | Free | Pay-per-use | Free + API costs |

## 🛠️ Technology Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API framework
- **SQLite** - Database (production: PostgreSQL)
- **Celery** - Background tasks
- **Redis** - Cache and message broker

### Frontend
- **Bootstrap 5** - UI framework
- **Font Awesome** - Icons
- **Vanilla JavaScript** - Interactive features
- **Responsive Design** - Mobile-friendly

### External APIs
- **ComfyUI API** - Image generation
- **RunPod API** - Video generation

## 📚 Documentation

### Django Application
- **[DJANGO_APP_README.md](./DJANGO_APP_README.md)** - Complete application guide
- **[DJANGO_SETUP_GUIDE.md](./DJANGO_SETUP_GUIDE.md)** - Step-by-step setup
- **[DJANGO_API_DOCUMENTATION.md](./DJANGO_API_DOCUMENTATION.md)** - API reference
- **[PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md)** - Project overview

### API Integration
- **[COMFYUI_API_USAGE.md](./COMFYUI_API_USAGE.md)** - Image generation guide
- **[RUNPOD_VIDEO_API_USAGE.md](./RUNPOD_VIDEO_API_USAGE.md)** - Video generation guide
- **[SIMPLE_API_EXAMPLES.md](./SIMPLE_API_EXAMPLES.md)** - Quick start examples

## 🎨 Usage Examples

### Web Interface
1. **Generate Images**: Enter a prompt and click "Generate Image"
2. **Create Videos**: Provide an image URL and describe the motion
3. **Save Favorites**: Add generations to your favorites
4. **View History**: Check your generation history in the dashboard

### API Integration
```python
import requests

# Generate an image
response = requests.post('http://localhost:8000/api/generate-image/', json={
    'prompt': '1girl, beautiful anime character, detailed'
})

if response.json()['success']:
    print(f"Image URL: {response.json()['image_url']}")
```

### Direct API Usage
```javascript
// Using ComfyUI API directly
const image = await generateImage("1girl, beautiful anime character");

// Using RunPod API directly  
const video = await generateVideo(imageUrl, "a beautiful landscape video");
```

## 🔧 Configuration

### Environment Variables
```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# API Configuration
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
RUNPOD_API_KEY=your_runpod_api_key_here
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k
```

### Required API Keys
- **RunPod API Key**: Get from [RunPod](https://runpod.io)
- **ComfyUI API**: No authentication required

## 🚀 Deployment

### Development
```bash
python manage.py runserver
```

### Production
```bash
# Use Gunicorn for production
gunicorn ai_dream_bees.wsgi:application

# Or use the provided setup script
python setup.py
```

## 🎯 Use Cases

### Content Creators
- Generate anime-style artwork
- Create dynamic video content
- Build content libraries

### Developers
- Integrate AI generation into applications
- Build custom AI-powered tools
- Create AI content platforms

### Businesses
- Add AI features to existing products
- Create AI-powered marketing content
- Develop AI content services

## 🔒 Security & Performance

- **CSRF Protection** on all forms
- **Input Validation** and sanitization
- **Error Handling** with secure messages
- **Rate Limiting** and API protection
- **Caching** for improved performance
- **Logging** for monitoring and debugging

## 🆘 Support

### Getting Help
1. **Check Documentation**: Review the comprehensive guides
2. **Run Setup Script**: Use `python setup.py` for automated setup
3. **Test Examples**: Try the provided code examples
4. **Check Issues**: Look for existing solutions

### Common Issues
- **API Key Errors**: Verify your RunPod API key
- **Database Issues**: Run migrations with `python manage.py migrate`
- **Static Files**: Run `python manage.py collectstatic`
- **Dependencies**: Install with `pip install -r requirements.txt`

## 🔮 What's Next

This project provides a solid foundation for AI content generation. Potential enhancements:

- **Additional AI Models**: Support for more generation models
- **User Authentication**: OAuth and social login
- **Payment Integration**: Subscription and billing
- **Advanced Analytics**: Usage tracking and insights
- **Mobile App**: React Native or Flutter app

## 📄 License

This project is open source and available under the MIT License.

---

**🎉 Ready to generate amazing AI content? Start with the Django application or use the API directly!**

**Last Updated**: January 2025  
**Version**: 1.0.0  
**Status**: Production Ready
