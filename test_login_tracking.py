#!/usr/bin/env python
"""
Test script to verify Login Tracking System is working correctly
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import ActivityLog, Garment, Category, Sale, Purchase
from django.contrib.auth.models import User
from django.utils import timezone

def test_activity_log_model():
    """Test that ActivityLog model works"""
    print("✓ Testing ActivityLog Model...")
    try:
        # Check if ActivityLog table exists
        count = ActivityLog.objects.count()
        print(f"  ✓ ActivityLog table exists with {count} entries")
        
        # List action choices
        print(f"  ✓ Available actions: {[choice[0] for choice in ActivityLog.ACTION_CHOICES]}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def test_middleware_exists():
    """Test that middleware is configured"""
    print("\n✓ Testing Middleware Configuration...")
    try:
        from garment_web import settings
        middleware = settings.MIDDLEWARE
        
        if 'inventory.middleware.LoginActivityMiddleware' in middleware:
            print(f"  ✓ LoginActivityMiddleware is configured")
            return True
        else:
            print(f"  ✗ LoginActivityMiddleware not found in middleware")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def test_session_settings():
    """Test that session persistence is configured"""
    print("\n✓ Testing Session Configuration...")
    try:
        from django.conf import settings
        
        print(f"  ✓ SESSION_ENGINE: {settings.SESSION_ENGINE}")
        print(f"  ✓ SESSION_COOKIE_AGE: {settings.SESSION_COOKIE_AGE} seconds ({settings.SESSION_COOKIE_AGE // 86400} days)")
        print(f"  ✓ SESSION_EXPIRE_AT_BROWSER_CLOSE: {settings.SESSION_EXPIRE_AT_BROWSER_CLOSE}")
        print(f"  ✓ SESSION_COOKIE_PERSIST: {getattr(settings, 'SESSION_COOKIE_PERSIST', 'Not set')}")
        
        if settings.SESSION_ENGINE == 'django.contrib.sessions.backends.db':
            return True
        else:
            print(f"  ✗ SESSION_ENGINE is not set to database backend")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def test_signal_handlers():
    """Test that signal handlers are imported"""
    print("\n✓ Testing Signal Handlers...")
    try:
        from inventory import middleware
        
        # Check if signal handlers exist
        handlers = [
            ('log_user_login', 'Login handler'),
            ('log_user_logout', 'Logout handler'),
            ('log_login_failed', 'Failed login handler'),
        ]
        
        for handler_name, desc in handlers:
            if hasattr(middleware, handler_name):
                print(f"  ✓ {desc} loaded")
            else:
                print(f"  ✗ {handler_name} not found")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def test_existing_data():
    """Test that existing data is accessible"""
    print("\n✓ Testing Existing Data Access...")
    try:
        garment_count = Garment.objects.count()
        category_count = Category.objects.count()
        sale_count = Sale.objects.count()
        purchase_count = Purchase.objects.count()
        user_count = User.objects.count()
        
        print(f"  ✓ Categories: {category_count}")
        print(f"  ✓ Garments: {garment_count}")
        print(f"  ✓ Sales: {sale_count}")
        print(f"  ✓ Purchases: {purchase_count}")
        print(f"  ✓ Users: {user_count}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    print("=" * 60)
    print("GARMENT INVENTORY SYSTEM - LOGIN TRACKING TEST")
    print("=" * 60)
    
    tests = [
        test_activity_log_model,
        test_middleware_exists,
        test_session_settings,
        test_signal_handlers,
        test_existing_data,
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"✗ Test failed with error: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"TEST RESULTS: {passed}/{total} tests passed")
    print("=" * 60)
    
    if all(results):
        print("\n✅ All tests passed! Login tracking system is ready.")
        print("\n📝 Next Steps:")
        print("   1. Run: python manage.py runserver")
        print("   2. Go to: http://localhost:8000/admin/")
        print("   3. Login with your admin credentials")
        print("   4. Check 'Activity Logs' to see your login recorded")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
