# Supabase Database Setup Guide

This guide will help you configure Supabase as the database for your Django AI Dream Bees application.

## Prerequisites

1. A Supabase account and project
2. Python 3.8+ installed
3. Django project with Supabase authentication already set up

## Step 1: Get Supabase Database Credentials

### 1.1 Access Your Supabase Project

1. Go to [supabase.com](https://supabase.com) and sign in
2. Select your project
3. Go to **Settings** > **Database**

### 1.2 Get Connection Details

From the Database settings page, you'll need:

- **Host**: Found in "Connection string" section
- **Database name**: Usually `postgres`
- **Username**: Usually `postgres`
- **Password**: Your database password
- **Port**: Usually `5432`

The connection string will look like:
```
postgresql://postgres:[YOUR-PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres
```

## Step 2: Configure Environment Variables

Create or update your `.env` file with the database credentials:

```env
# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Supabase Configuration
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key-here

# Supabase Database Configuration
SUPABASE_DB_HOST=db.your-project-ref.supabase.co
SUPABASE_DB_NAME=postgres
SUPABASE_DB_USER=postgres
SUPABASE_DB_PASSWORD=your-database-password
SUPABASE_DB_PORT=5432

# API Configuration
COMFYUI_ENDPOINT=https://cardsorting--comfyui-api-web.modal.run
RUNPOD_API_KEY=your-runpod-api-key
RUNPOD_VIDEO_ENDPOINT_ID=4ysn9sekzaod9k

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

## Step 3: Install Dependencies

The PostgreSQL adapter is already included in the requirements:

```bash
pip install -r requirements.txt
```

## Step 4: Set Up the Database

### 4.1 Test the Connection

```bash
python manage.py setup_supabase --test-connection
```

This will verify that Django can connect to your Supabase database.

### 4.2 Run Migrations

```bash
python manage.py setup_supabase --run-migrations
```

This will create all the necessary tables in your Supabase database.

### 4.3 Set Up Row Level Security (Optional)

```bash
python manage.py setup_supabase --setup-rls
```

This sets up security policies for your tables.

### 4.4 Create a Superuser

```bash
python manage.py setup_supabase --create-superuser
```

This will create a Django admin user.

### 4.5 Run All Setup Tasks

```bash
python manage.py setup_supabase --all
```

This runs all the above tasks in sequence.

## Step 5: Verify the Setup

### 5.1 Check Database Tables

You can verify the setup by checking the tables in your Supabase dashboard:

1. Go to **Table Editor** in your Supabase dashboard
2. You should see Django tables like:
   - `django_migrations`
   - `auth_user`
   - `generator_generationtask`
   - `generator_generationhistory`

### 5.2 Test the Application

```bash
python manage.py runserver
```

Visit `http://localhost:8000/admin/` and log in with your superuser credentials.

## Step 6: Database Management

### 6.1 Using Django Admin

- Access: `http://localhost:8000/admin/`
- Manage users, tasks, and other data
- Create and edit records through the web interface

### 6.2 Using Supabase Dashboard

- **Table Editor**: View and edit data directly
- **SQL Editor**: Run custom SQL queries
- **Database**: Monitor performance and connections

### 6.3 Using Django Shell

```bash
python manage.py shell
```

```python
# Test database connection
from django.db import connection
cursor = connection.cursor()
cursor.execute("SELECT version()")
print(cursor.fetchone())

# Test your models
from apps.generator.models import GenerationTask
tasks = GenerationTask.objects.all()
print(f"Total tasks: {tasks.count()}")
```

## Step 7: Production Considerations

### 7.1 Security

- **Never commit database credentials** to version control
- Use environment variables for all sensitive data
- Enable SSL connections (already configured)
- Set up proper Row Level Security policies

### 7.2 Performance

- Monitor database performance in Supabase dashboard
- Use database indexes for frequently queried fields
- Consider connection pooling for high-traffic applications

### 7.3 Backups

- Supabase automatically backs up your database
- Access backups via **Settings** > **Database** > **Backups**
- Test restore procedures regularly

## Troubleshooting

### Common Issues

1. **Connection Refused**
   ```
   django.db.utils.OperationalError: could not connect to server
   ```
   - Check your database host and port
   - Verify your password is correct
   - Ensure your IP is whitelisted in Supabase

2. **SSL Connection Required**
   ```
   django.db.utils.OperationalError: SSL connection is required
   ```
   - The configuration already includes `sslmode: require`
   - This should work automatically

3. **Authentication Failed**
   ```
   django.db.utils.OperationalError: FATAL: password authentication failed
   ```
   - Double-check your database password
   - Ensure you're using the correct username

4. **Database Does Not Exist**
   ```
   django.db.utils.OperationalError: FATAL: database "postgres" does not exist
   ```
   - Verify the database name in your configuration
   - Check your Supabase project settings

### Debug Mode

Enable debug logging to troubleshoot connection issues:

```python
# In settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

## Database Schema

Your Supabase database will contain the following main tables:

### Django System Tables
- `django_migrations` - Migration history
- `django_session` - User sessions
- `django_content_type` - Content types
- `django_admin_log` - Admin action logs

### Authentication Tables
- `auth_user` - User accounts
- `auth_group` - User groups
- `auth_permission` - Permissions
- `auth_user_groups` - User-group relationships
- `auth_user_user_permissions` - User permissions

### Application Tables
- `generator_generationtask` - AI generation tasks
- `generator_generationhistory` - User generation history

## API Integration

With Supabase as your database, you can also use Supabase's built-in features:

### Real-time Subscriptions
```javascript
// Subscribe to changes in generation tasks
const subscription = supabase
  .channel('generation_tasks')
  .on('postgres_changes', 
    { event: '*', schema: 'public', table: 'generator_generationtask' },
    (payload) => console.log('Change received!', payload)
  )
  .subscribe()
```

### Direct Database Access
```javascript
// Query tasks directly from Supabase
const { data, error } = await supabase
  .from('generator_generationtask')
  .select('*')
  .eq('user_id', userId)
```

## Support

For issues related to:
- **Supabase Database**: Check the [Supabase documentation](https://supabase.com/docs/guides/database)
- **Django PostgreSQL**: Review the [Django database documentation](https://docs.djangoproject.com/en/4.2/ref/databases/#postgresql-notes)
- **This implementation**: Check the code comments and error logs

## Next Steps

1. **Set up monitoring**: Use Supabase's built-in monitoring tools
2. **Optimize queries**: Add database indexes for better performance
3. **Set up backups**: Configure automated backup schedules
4. **Scale as needed**: Supabase handles scaling automatically
