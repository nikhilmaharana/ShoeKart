#!/usr/bin/env python
"""
ShoeKart Django E-commerce Platform - Quick Setup Script
This script helps set up the Django project quickly.
"""

import os
import sys
import subprocess
import django
from django.core.management import execute_from_command_line

def run_command(command):
    """Run a shell command and return its output"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {command}")
            return True
        else:
            print(f"❌ {command}")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error running {command}: {e}")
        return False

def setup_django():
    """Set up Django project"""
    print("🚀 Setting up ShoeKart Django Project...")

    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shoekart.settings')
    django.setup()

    print("\n📦 Running Django migrations...")
    success = True

    # Create migrations
    if run_command("python manage.py makemigrations"):
        print("✅ Migrations created")
    else:
        success = False

    # Apply migrations
    if run_command("python manage.py migrate"):
        print("✅ Database migrated")
    else:
        success = False

    if success:
        print("\n🎉 Django setup completed successfully!")
        print("\nNext steps:")
        print("1. Create a superuser: python manage.py createsuperuser")
        print("2. Run the server: python manage.py runserver")
        print("3. Visit: http://127.0.0.1:8000/")
        print("4. Admin panel: http://127.0.0.1:8000/admin/")
    else:
        print("\n❌ Setup failed. Please check the errors above.")

if __name__ == "__main__":
    setup_django()
