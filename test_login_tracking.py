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
    print("[OK] Testing ActivityLog Model...")
    try:
        # Check if ActivityLog table exists
        count = ActivityLog.objects.count()
        print(f"  [OK] ActivityLog table exists with {count} entries")
        
        # List action choices
        print(f"  [OK] Available actions: {[choice[0] for choice in ActivityLog.ACTION_CHOICES]}")
        assert isinstance(count, int) and count >= 0
        return None
    except Exception as e:
        print(f"  [FAIL] Error: {e}")
        raise

def test_middleware_exists():
    """Test that middleware is configured"""
    print("\n[OK] Testing Middleware Configuration...")
    try:
        from garment_web import settings
        middleware = settings.MIDDLEWARE
        
        assert 'inventory.middleware.LoginActivityMiddleware' in middleware, "LoginActivityMiddleware not configured"
        print(f"  [OK] LoginActivityMiddleware is configured")
        return None
    except Exception as e:
        print(f"  [FAIL] Error: {e}")
        raise

def test_session_settings():
    """Test that session persistence is configured"""
    print("\n[OK] Testing Session Configuration...")
    try:
        from django.conf import settings
        
        print(f"  [OK] SESSION_ENGINE: {settings.SESSION_ENGINE}")
        print(f"  [OK] SESSION_COOKIE_AGE: {settings.SESSION_COOKIE_AGE} seconds ({settings.SESSION_COOKIE_AGE // 86400} days)")
        print(f"  [OK] SESSION_EXPIRE_AT_BROWSER_CLOSE: {settings.SESSION_EXPIRE_AT_BROWSER_CLOSE}")
        print(f"  [OK] SESSION_COOKIE_PERSIST: {getattr(settings, 'SESSION_COOKIE_PERSIST', 'Not set')}")
        assert settings.SESSION_ENGINE == 'django.contrib.sessions.backends.db', 'SESSION_ENGINE is not database backend'
        return None
    except Exception as e:
        print(f"  [FAIL] Error: {e}")
        raise

def test_signal_handlers():
    """Test that signal handlers are imported"""
    print("\n[OK] Testing Signal Handlers...")
    try:
        from inventory import middleware
        
        # Check if signal handlers exist
        handlers = [
            ('log_user_login', 'Login handler'),
            ('log_user_logout', 'Logout handler'),
            ('log_login_failed', 'Failed login handler'),
        ]
        
        missing = [name for name, _ in handlers if not hasattr(middleware, name)]
        assert not missing, f"Missing signal handlers: {missing}"
        for handler_name, desc in handlers:
            print(f"  [OK] {desc} loaded")
        return None
    except Exception as e:
        print(f"  [FAIL] Error: {e}")
        raise

def test_existing_data():
    """Test that existing data is accessible"""
    print("\n[OK] Testing Existing Data Access...")
    try:
        garment_count = Garment.objects.count()
        category_count = Category.objects.count()
        sale_count = Sale.objects.count()
        purchase_count = Purchase.objects.count()
        user_count = User.objects.count()
        
        print(f"  [OK] Categories: {category_count}")
        print(f"  [OK] Garments: {garment_count}")
        print(f"  [OK] Sales: {sale_count}")
        print(f"  [OK] Purchases: {purchase_count}")
        print(f"  [OK] Users: {user_count}")
        assert all(isinstance(x, int) and x >= 0 for x in [garment_count, category_count, sale_count, purchase_count, user_count])
        return None
    except Exception as e:
        print(f"  [FAIL] Error: {e}")
        raise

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
            test()
            results.append(True)
        except AssertionError as ae:
            print(f"[FAIL] Assertion failed: {ae}")
            results.append(False)
        except Exception as e:
            print(f"[FAIL] Test failed with error: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"TEST RESULTS: {passed}/{total} tests passed")
    print("=" * 60)
    
    if all(results):
        print("\nAll tests passed! Login tracking system is ready.")
        print("\nNext Steps:")
        print("   1. Run: python manage.py runserver")
        print("   2. Go to: http://localhost:8000/admin/")
        print("   3. Login with your admin credentials")
        print("   4. Check 'Activity Logs' to see your login recorded")
        return 0
    else:
        print("\nSome tests failed. Please review the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
