# Supabase Authentication Integration Setup Guide

This guide will help you set up Supabase authentication with your Django AI Dream Bees application.

## Prerequisites

1. A Supabase account and project
2. Python 3.8+ installed
3. Django project set up

## Step 1: Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

The following packages have been added for Supabase integration:
- `supabase==2.3.4` - Supabase Python client
- `python-jose[cryptography]==3.3.0` - JWT token handling

## Step 2: Configure Supabase

### 2.1 Create a Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Create a new project
3. Note down your project URL and API keys

### 2.2 Get Your Supabase Credentials

From your Supabase dashboard:
1. Go to Settings > API
2. Copy the following values:
   - Project URL
   - Anon (public) key
   - Service role key (keep this secret!)

### 2.3 Configure Environment Variables

Create a `.env` file in your project root with the following variables:

```env
# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Supabase Configuration
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key-here

# API Configuration
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
RUNPOD_API_KEY=your-runpod-api-key
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

## Step 3: Configure Supabase Authentication

### 3.1 Enable Email Authentication

In your Supabase dashboard:
1. Go to Authentication > Settings
2. Enable "Enable email confirmations" if you want email verification
3. Configure your site URL (e.g., `http://localhost:8000` for development)

### 3.2 Set Up Email Templates (Optional)

You can customize the email templates for:
- Email confirmation
- Password reset
- Magic link

## Step 4: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 5: Test the Integration

### 5.1 Start the Development Server

```bash
python manage.py runserver
```

### 5.2 Test Authentication Endpoints

The following API endpoints are now available:

- `POST /api/auth/signup/` - User registration
- `POST /api/auth/signin/` - User login
- `POST /api/auth/signout/` - User logout
- `GET /api/auth/user/` - Get current user
- `POST /api/auth/refresh/` - Refresh access token
- `POST /api/auth/reset-password/` - Reset password
- `POST /api/auth/update-profile/` - Update user profile

### 5.3 Test Web Interface

Visit the following URLs:
- `http://localhost:8000/register/` - Registration page
- `http://localhost:8000/login/` - Login page
- `http://localhost:8000/dashboard/` - User dashboard (requires login)

## Step 6: Frontend Integration

### 6.1 JavaScript Client

The application includes a JavaScript client (`/static/js/supabase-auth.js`) that provides:

- User registration and login
- Token management
- Authenticated API requests
- Automatic token refresh

### 6.2 Usage Example

```javascript
// Sign up a new user
const result = await window.supabaseAuth.signUp('user@example.com', 'password123', {
    first_name: 'John',
    last_name: 'Doe'
});

// Sign in
const loginResult = await window.supabaseAuth.signIn('user@example.com', 'password123');

// Make authenticated API request
const response = await window.supabaseAuth.authenticatedRequest('/api/tasks/', {
    method: 'GET'
});
```

## Step 7: Production Considerations

### 7.1 Security

- Never expose your service role key in frontend code
- Use environment variables for all sensitive configuration
- Enable HTTPS in production
- Configure proper CORS settings

### 7.2 Email Configuration

For production, configure SMTP settings in Supabase:
1. Go to Authentication > Settings
2. Configure SMTP settings for email delivery

### 7.3 Database Security

- Enable Row Level Security (RLS) on your Supabase tables
- Create appropriate policies for data access
- Regularly backup your database

## Troubleshooting

### Common Issues

1. **"Supabase URL and ANON_KEY must be configured"**
   - Ensure your environment variables are set correctly
   - Check that the `.env` file is in the project root

2. **Authentication not working**
   - Verify your Supabase project URL and keys
   - Check that email authentication is enabled in Supabase
   - Ensure your site URL is configured in Supabase settings

3. **CORS errors**
   - Add your frontend domain to the CORS allowed origins in Django settings
   - Configure site URL in Supabase authentication settings

### Debug Mode

Enable debug logging by adding to your Django settings:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'apps.generator.supabase_service': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

## API Documentation

### Authentication Endpoints

#### POST /api/auth/signup/
Register a new user.

**Request Body:**
```json
{
    "email": "user@example.com",
    "password": "password123",
    "first_name": "John",
    "last_name": "Doe"
}
```

**Response:**
```json
{
    "success": true,
    "message": "User created successfully. Please check your email for verification.",
    "user": {
        "id": "user-id",
        "email": "user@example.com",
        "email_confirmed_at": null
    }
}
```

#### POST /api/auth/signin/
Sign in a user.

**Request Body:**
```json
{
    "email": "user@example.com",
    "password": "password123"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Signed in successfully",
    "user": {
        "id": "user-id",
        "email": "user@example.com",
        "first_name": "John",
        "last_name": "Doe"
    },
    "access_token": "jwt-token",
    "refresh_token": "refresh-token"
}
```

## Support

For issues related to:
- Supabase: Check the [Supabase documentation](https://supabase.com/docs)
- Django integration: Review the Django authentication documentation
- This implementation: Check the code comments and error logs
