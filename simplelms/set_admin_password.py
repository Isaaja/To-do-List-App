#!/usr/bin/env python
"""
Script to set the admin user password
Run this after creating the superuser
"""
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'simplelms.settings')
django.setup()

from django.contrib.auth.models import User

def set_admin_password(username='admin', password='admin123'):
    """Set password for the admin user"""
    try:
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
        print(f"[SUCCESS] Password for user '{username}' has been set successfully!")
        print(f"   Username: {username}")
        print(f"   Password: {password}")
        print(f"\nYou can now login at: http://localhost:8000/admin/")
    except User.DoesNotExist:
        print(f"[ERROR] User '{username}' does not exist.")
        print(f"   Please create a superuser first:")
        print(f"   python manage.py createsuperuser")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        username = sys.argv[1]
        password = sys.argv[2] if len(sys.argv) > 2 else 'admin123'
        set_admin_password(username, password)
    else:
        # Default admin password
        set_admin_password('admin', 'admin123')

