#!/usr/bin/env python
"""
Setup script for AI Dream Bees Django application
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def setup_django_app():
    """Setup the Django application"""
    print("🚀 Setting up AI Dream Bees Django Application")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("manage.py").exists():
        print("❌ Error: manage.py not found. Please run this script from the project root directory.")
        return False
    
    # Create logs directory
    logs_dir = Path("logs")
    if not logs_dir.exists():
        logs_dir.mkdir()
        print("✅ Created logs directory")
    
    # Check if virtual environment exists
    venv_path = Path("venv")
    if not venv_path.exists():
        print("📦 Creating virtual environment...")
        if not run_command("python -m venv venv", "Creating virtual environment"):
            return False
    
    # Activate virtual environment and install requirements
    if sys.platform == "win32":
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
        python_cmd = "venv\\Scripts\\python"
    else:
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
        python_cmd = "venv/bin/python"
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing requirements"):
        return False
    
    # Create .env file if it doesn't exist
    env_file = Path(".env")
    env_example = Path(".env.example")
    if not env_file.exists() and env_example.exists():
        shutil.copy(env_example, env_file)
        print("✅ Created .env file from .env.example")
        print("⚠️  Please edit .env file with your API keys")
    
    # Run Django migrations
    if not run_command(f"{python_cmd} manage.py makemigrations", "Creating migrations"):
        return False
    
    if not run_command(f"{python_cmd} manage.py migrate", "Running migrations"):
        return False
    
    # Collect static files
    if not run_command(f"{python_cmd} manage.py collectstatic --noinput", "Collecting static files"):
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file with your API keys")
    print("2. Create a superuser: python manage.py createsuperuser")
    print("3. Start the server: python manage.py runserver")
    print("4. Access the application at: http://localhost:8000")
    print("\n📚 Documentation:")
    print("- Setup Guide: DJANGO_SETUP_GUIDE.md")
    print("- API Documentation: DJANGO_API_DOCUMENTATION.md")
    print("- Project Summary: PROJECT_SUMMARY.md")
    
    return True

if __name__ == "__main__":
    success = setup_django_app()
    sys.exit(0 if success else 1)
