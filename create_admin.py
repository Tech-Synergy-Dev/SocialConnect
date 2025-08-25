#!/usr/bin/env python
"""
Script to create a superuser account for the Social Network admin panel.
Run this script with: python create_admin.py
"""

import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project4.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.core.management import call_command

User = get_user_model()

def create_superuser():
    """Create a superuser account"""
    try:
        # Check if superuser already exists
        if User.objects.filter(is_superuser=True).exists():
            print("✅ Superuser already exists!")
            print("You can log in to the admin panel at: http://127.0.0.1:8000/admin/")
            return
        
        # Create superuser using Django management command
        call_command('createsuperuser', interactive=False, username='admin', email='admin@example.com')
        
        print("✅ Superuser created successfully!")
        print("Username: admin")
        print("Email: admin@example.com")
        print("Password: (the one you entered)")
        print("\n🌐 You can now access the admin panel at: http://127.0.0.1:8000/admin/")
        
    except Exception as e:
        print(f"❌ Error creating superuser: {e}")
        print("\n💡 Try running manually with: python manage.py createsuperuser")

if __name__ == '__main__':
    print("🚀 Creating superuser account for Social Network Admin Panel...")
    create_superuser()
