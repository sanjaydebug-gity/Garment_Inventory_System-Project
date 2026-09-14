# GarmentPro - Production Deployment Guide

## 🌐 Deploying to Production

This guide covers deploying GarmentPro to production on platforms like Heroku, AWS, DigitalOcean, or your own server.

## Prerequisites

- Deployed MongoDB instance (MongoDB Atlas recommended)
- Production server (Linux recommended)
- Domain name (optional but recommended)
- SSL/TLS certificate

## Step 1: Prepare Django for Production

### Update settings.py

```python
# garment_web/settings.py

import os
from pathlib import Path

# Security Settings
DEBUG = False  # Critical: Set to False
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-production-secret-key')
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com', 'your-app.herokuapp.com']

# Database Configuration
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'garment_db_production',
        'CLIENT': {
            'host': os.environ.get('MONGODB_URI', 'mongodb+srv://user:password@cluster.mongodb.net/'),
        }
    }
}

# Static Files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Security Headers
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
}

# CORS
CSRF_TRUSTED_ORIGINS = ['https://yourdomain.com', 'https://www.yourdomain.com']

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
        'file': {
            'class': 'logging.FileHandler',
            'filename': 'logs/django.log',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
}
```

## Step 2: Prepare Requirements

Update `requirements.txt` for production:

```
asgiref==3.11.1
Django==3.1.12
djongo==1.3.7
pymongo==3.11.4
pytz==2026.1.post1
sqlparse==0.2.4
tzdata==2025.3
gunicorn==20.1.0
whitenoise==6.2.0
python-decouple==3.6
```

Install all packages:
```bash
pip install -r requirements.txt
```

## Step 3: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

## Option A: Deploy to Heroku

### Prerequisites
- Heroku CLI installed
- MongoDB Atlas account (free tier available)

### Steps

1. **Create Heroku App**
   ```bash
   heroku login
   heroku create your-app-name
   ```

2. **Create Procfile**
   ```bash
   # Create file: Procfile
   web: gunicorn garment_web.wsgi
   release: python manage.py migrate
   ```

3. **Set Environment Variables**
   ```bash
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY='your-random-secret-key'
   heroku config:set MONGODB_URI='mongodb+srv://user:password@cluster.mongodb.net/'
   ```

4. **Deploy**
   ```bash
   git add .
   git commit -m "Production deployment"
   git push heroku main
   ```

5. **Create Superuser**

## Vercel Deployment

Vercel can host this Django app using its Python builder and the WSGI entrypoint.

### Required files
- `vercel.json`
- `.python-version`
- `pyproject.toml`
- `requirements.txt`
- `.vercelignore`

### Recommended production settings
```bash
SECRET_KEY='your-secret-key'
DEBUG=False
ALLOWED_HOSTS='your-app.vercel.app'
MONGODB_URI='mongodb+srv://user:password@cluster.mongodb.net/'
MONGODB_NAME='garment_db'
```

### Deploy
```bash
vercel login
vercel --prod
```

If you use `DEBUG=False`, make sure `SECRET_KEY` and `ALLOWED_HOSTS` are correctly configured in the Vercel dashboard.
   ```bash
   heroku run python manage.py createsuperuser
   ```

6. **View App**
   ```bash
   heroku open
   ```

## Option B: Deploy to AWS (EC2)

### Prerequisites
- AWS account
- EC2 instance (Ubuntu 20.04 recommended)
- Elastic IP address
- Security group configured

### Steps

1. **Connect to EC2 Instance**
   ```bash
   ssh -i your-key.pem ubuntu@your-public-ip
   ```

2. **Install Dependencies**
   ```bash
   sudo apt update
   sudo apt install -y python3-pip python3-venv nginx supervisor
   ```

3. **Clone Project**
   ```bash
   cd /home/ubuntu
   git clone https://github.com/yourrepo/garment-pro.git
   cd garment-pro
   ```

4. **Setup Virtual Environment**
   ```bash
   python3 -m venv env
   source env/bin/activate
   pip install -r requirements.txt
   ```

5. **Create .env File**
   ```bash
   cat > .env << EOF
   DEBUG=False
   SECRET_KEY='your-random-secret-key'
   MONGODB_URI='mongodb+srv://user:password@cluster.mongodb.net/'
   ALLOWED_HOSTS='yourdomain.com,www.yourdomain.com'
   EOF
   ```

6. **Run Migrations**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. **Configure Gunicorn**
   ```bash
   cat > /etc/supervisor/conf.d/garment-pro.conf << EOF
   [program:garment-pro]
   directory=/home/ubuntu/garment-pro
   command=/home/ubuntu/garment-pro/env/bin/gunicorn \
       --workers 3 \
       --bind 127.0.0.1:8000 \
       garment_web.wsgi:application
   autostart=true
   autorestart=true
   stderr_logfile=/var/log/garment-pro.err.log
   stdout_logfile=/var/log/garment-pro.out.log
   EOF
   ```

8. **Configure Nginx**
   ```bash
   cat > /etc/nginx/sites-available/garment-pro << EOF
   server {
       server_name yourdomain.com www.yourdomain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
       
       location /static/ {
           alias /home/ubuntu/garment-pro/staticfiles/;
       }
       
       listen 80;
   }
   EOF
   ```

9. **Enable Site**
   ```bash
   sudo ln -s /etc/nginx/sites-available/garment-pro /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

10. **Enable SSL (Let's Encrypt)**
    ```bash
    sudo apt install certbot python3-certbot-nginx
    sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
    ```

## Option C: Deploy to DigitalOcean

### Prerequisites
- DigitalOcean account
- App Platform or Droplet

### DigitalOcean App Platform (Easiest)

1. **Create app.yaml**
   ```yaml
   name: garment-pro
   services:
   - name: web
     github:
       repo: your-username/garment-pro
       branch: main
     build_command: pip install -r requirements.txt && python manage.py migrate
     run_command: gunicorn garment_web.wsgi:application
     envs:
     - key: DEBUG
       value: "False"
     - key: SECRET_KEY
       value: ${SECRET_KEY}
     - key: MONGODB_URI
       value: ${MONGODB_URI}
   ```

2. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Deploy to DigitalOcean"
   git push origin main
   ```

3. **Deploy via DigitalOcean Console**
   - Go to DigitalOcean > App Platform
   - Connect GitHub repo
   - Set environment variables
   - Deploy

## Post-Deployment Checklist

- [ ] DEBUG = False
- [ ] SECRET_KEY is strong and random
- [ ] ALLOWED_HOSTS configured correctly
- [ ] HTTPS/SSL enabled
- [ ] Database backups configured
- [ ] Email notifications set up
- [ ] Logging configured
- [ ] Database indexed
- [ ] Monitoring set up
- [ ] Admin credentials secure
- [ ] Static files working
- [ ] Database migrations completed
- [ ] Superuser created
- [ ] CORS headers configured

## Monitoring & Maintenance

### Health Checks

```bash
# Monitor Gunicorn
systemctl status gunicorn

# Monitor Nginx
systemctl status nginx

# View logs
tail -f /var/log/garment-pro.out.log
tail -f /var/log/garment-pro.err.log
```

### Backups

```bash
# MongoDB Atlas automatic backups
# AWS: Create RDS snapshots
# Digital Ocean: Use built-in backups

# Manual backup
mongodump --uri "mongodb+srv://user:pass@cluster..." --out ./backup
```

### Updates

```bash
# Check for updates
pip list --outdated

# Update packages
pip install --upgrade package-name

# Test in staging first!
```

## Performance Optimization

### 1. Enable Caching
```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 2. Database Optimization
- Add indexes on frequently queried fields
- Use `select_related()` and `prefetch_related()`
- Enable MongoDB compression

### 3. Static File Optimization
- Use WhiteNoise for efficient serving
- Implement CDN for global reach
- Gzip compression enabled

### 4. Monitoring
```python
# Install django-extensions
pip install django-extensions

# Analyze queries
python manage.py runserver --use-debugger --use-reloader
```

## Troubleshooting

### 500 Internal Server Error
```bash
# Check logs
tail -f /var/log/garment-pro.err.log

# Test locally
python manage.py runserver --verbosity=2
```

### Database Connection Issues
```bash
# Verify MongoDB connection
python manage.py shell
>>> from django.db import connection
>>> connection.ensure_connection()
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

## Security Hardening

1. **Update all packages regularly**
   ```bash
   pip install --upgrade pip setuptools
   ```

2. **Use environment variables for secrets**
   ```python
   import os
   SECRET_KEY = os.environ.get('SECRET_KEY')
   ```

3. **Enable HTTPS everywhere**
4. **Configure CORS properly**
5. **Set secure cookie flags**
6. **Enable CSRF protection**

## Support

- Django Docs: https://docs.djangoproject.com/
- Gunicorn Docs: https://gunicorn.org/
- Nginx Docs: https://nginx.org/
- MongoDB Docs: https://docs.mongodb.com/

---

**Happy Production Deployment! 🚀**
