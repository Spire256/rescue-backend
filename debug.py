
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')

def debug_server():
    # Setup Django
    django.setup()
    
    print("="*70)
    print("RESCUE Backend Debug")
    print("="*70)
    
    # Check database
    print("\n1. Checking Database...")
    from django.db import connection
    try:
        connection.ensure_connection()
        print("   ✅ Database connected")
    except Exception as e:
        print(f"   ❌ Database error: {e}")
        return
    
    # Check migrations
    print("\n2. Checking Migrations...")
    from django.core.management import call_command
    from io import StringIO
    
    buffer = StringIO()
    call_command('showmigrations', '--plan', stdout=buffer)
    migrations_output = buffer.getvalue()
    
    if '[X]' in migrations_output or migrations_output.strip():
        print("   ✅ Migrations exist")
    else:
        print("   ⚠️  No migrations found - run: python manage.py migrate")
    
    # Check imports
    print("\n3. Checking Critical Imports...")
    try:
        from apps.users.models import User
        from apps.authentication.views import RegisterView
        print("   ✅ Core imports successful")
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return
    
    # Check URL configuration
    print("\n4. Checking URLs...")
    from django.urls import get_resolver
    try:
        resolver = get_resolver()
        print(f"   ✅ URL configuration loaded")
    except Exception as e:
        print(f"   ❌ URL error: {e}")
        return
    
    print("\n" + "="*70)
    print("✅ All checks passed! Server should start successfully.")
    print("Run: python manage.py runserver")
    print("="*70)

if __name__ == '__main__':
    debug_server()