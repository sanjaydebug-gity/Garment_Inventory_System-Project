#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# Compatibility fix for Python 3.12+ with Django 3.1 (distutils removed in 3.12)
try:
    import distutils
except ImportError:
    try:
        import setuptools
    except ImportError:
        pass



def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
