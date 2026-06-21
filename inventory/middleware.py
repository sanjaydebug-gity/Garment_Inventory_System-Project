from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.signals import user_login_failed, user_logged_in, user_logged_out
from django.dispatch import receiver
from django.http import HttpRequest
from .models import ActivityLog


def get_client_ip(request):
    """Extract client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


class LoginActivityMiddleware(MiddlewareMixin):
    """Middleware to track login activities"""
    
    def process_request(self, request):
        # Store IP and user agent for later use
        request.client_ip = get_client_ip(request)
        request.user_agent = request.META.get('HTTP_USER_AGENT', '')
        return None


# Signal handlers for login/logout tracking
@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    """Log when a user logs in"""
    try:
        ActivityLog.objects.create(
            user=user,
            action='LOGIN',
            description=f'User {user.username} logged in',
            ip_address=get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
        )
    except Exception as e:
        print(f"Error logging login activity: {e}")


@receiver(user_logged_out)
def log_user_logout(sender, request, user, **kwargs):
    """Log when a user logs out"""
    try:
        ActivityLog.objects.create(
            user=user,
            action='LOGOUT',
            description=f'User {user.username} logged out',
            ip_address=get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
        )
    except Exception as e:
        print(f"Error logging logout activity: {e}")


@receiver(user_login_failed)
def log_login_failed(sender, credentials, request, **kwargs):
    """Log failed login attempts"""
    try:
        username = credentials.get('username', 'Unknown')
        ActivityLog.objects.create(
            user=None,
            action='LOGIN',
            description=f'Failed login attempt for username: {username}',
            ip_address=get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
        )
    except Exception as e:
        print(f"Error logging failed login: {e}")
