"""
WSGI config for garment_web project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/wsgi/
"""

import os

# Compatibility fix for Python 3.12+ with Django 3.1 (distutils removed in 3.12)
try:
    import distutils
except ImportError:
    try:
        import setuptools
    except ImportError:
        pass

from django.core.wsgi import get_wsgi_application


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')

application = get_wsgi_application()
app = application
