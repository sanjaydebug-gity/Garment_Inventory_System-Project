# MongoDB Setup Guide for GarmentPro

## Option 1: Local MongoDB Installation (Recommended for Development)

### Windows

1. **Download MongoDB Community Edition**
   - Visit: https://www.mongodb.com/try/download/community
   - Choose Windows (.msi)
   - Run the installer

2. **Install MongoDB**
   - Run `mongodb-windows-x86_64-5.0.0-msi.exe`
   - Follow installation wizard
   - Default installation path: `C:\Program Files\MongoDB\Server\5.0`

3. **Verify Installation**
   ```bash
   mongod --version
   ```

4. **Start MongoDB Service**
   ```bash
   # Windows Command Prompt (Run as Administrator)
   mongod --install
   net start MongoDB
   
   # Or start manually
   "C:\Program Files\MongoDB\Server\5.0\bin\mongod.exe"
   ```

5. **Verify MongoDB is Running**
   ```bash
   mongo
   > db.adminCommand('ping')
   # Should return { "ok" : 1 }
   ```

### Mac (using Homebrew)

1. **Install MongoDB**
   ```bash
   brew install mongodb-community
   ```

2. **Start MongoDB**
   ```bash
   brew services start mongodb-community
   ```

3. **Verify**
   ```bash
   mongo
   > db.adminCommand('ping')
   ```

### Linux (Ubuntu/Debian)

1. **Install MongoDB**
   ```bash
   sudo apt-get update
   sudo apt-get install -y mongodb
   ```

2. **Start MongoDB**
   ```bash
   sudo systemctl start mongodb
   sudo systemctl enable mongodb
   ```

3. **Verify**
   ```bash
   mongo
   > db.adminCommand('ping')
   ```

## Option 2: MongoDB Atlas (Cloud - Recommended for Production)

### Steps:

1. **Create MongoDB Atlas Account**
   - Visit: https://www.mongodb.com/cloud/atlas
   - Click "Sign Up"
   - Create account with email

2. **Create Cluster**
   - Click "Create a Cluster"
   - Choose the free tier (M0)
   - Select your region
   - Click "Create Cluster"

3. **Create Database User**
   - Go to "Database Access"
   - Click "Add New Database User"
   - Set username and password
   - Click "Add User"

4. **Get Connection String**
   - Click "Connect"
   - Choose "Connect your application"
   - Copy the connection string

5. **Configure in Django**
   Edit `garment_web/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'djongo',
           'NAME': 'garment_db',
           'ENFORCE_SCHEMA': False,
           'CLIENT': {
               'host': 'mongodb+srv://username:password@cluster0.mongodb.net/?retryWrites=true&w=majority',
           }
       }
   }
   ```

   Replace:
   - `username`: Your database user
   - `password`: Your database password
   - `cluster0`: Your cluster name

6. **Whitelist IP Address**
   - Go to "Network Access"
   - Click "Add IP Address"
   - Click "Allow Access from Anywhere" (for testing)
   - Or add specific IP: Your machine's public IP

## Django Configuration

### Update settings.py

```python
# Database Configuration
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'garment_db',
        'ENFORCE_SCHEMA': False,
        'CLIENT': {
            'host': 'mongodb://localhost:27017',
            # For Atlas:
            # 'host': 'mongodb+srv://user:pass@cluster.mongodb.net/?retryWrites=true&w=majority',
            'connectTimeoutMS': 5000,
            'serverSelectionTimeoutMS': 5000,
        }
    }
}

# For production, also set:
# ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

## Verify Django Connection

After MongoDB is running and configured:

```bash
# Activate virtual environment
env\Scripts\activate  # Windows
source env/bin/activate  # Mac/Linux

# Test MongoDB connection
python manage.py shell
>>> from django.db import connection
>>> connection.ensure_connection()
>>> print("MongoDB connected successfully!")

# Exit Python shell
>>> exit()
```

## Run Migrations

```bash
python manage.py migrate
```

This will create all necessary collections in MongoDB.

## Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create admin account.

## Start Development Server

```bash
python manage.py runserver
```

Access at: http://localhost:8000/

## Troubleshooting

### MongoDB Connection Error
```
Error: [Errno 111] Connection refused
```
**Solution:** 
- Check MongoDB is running: `mongod` (local) or check Atlas connection
- Verify connection string in settings.py
- Check firewall settings

### Authentication Failed
```
Error: OperationFailure: authentication failed
```
**Solution:**
- Verify username and password are correct
- If using Atlas, whitelist your IP address
- Check database user has proper permissions

### Database Not Found
```
Error: No database named 'garment_db'
```
**Solution:**
- Run `python manage.py migrate`
- This creates the database automatically

### Port Already in Use
```
Error: Address already in use (':27017')
```
**Solution:**
- MongoDB is already running
- Or use different port in settings.py: `'host': 'mongodb://localhost:27018'`

## Backup & Restore

### Backup Database
```bash
# Local MongoDB
mongodump --db garment_db --out ./backup

# MongoDB Atlas
# Use Atlas backup feature in console
```

### Restore Database
```bash
# Local MongoDB
mongorestore ./backup/garment_db

# MongoDB Atlas
# Use Atlas restore feature
```

## Monitor MongoDB

### Check Database Size
```bash
mongo
> db.stats()

# Show all collections
> db.getCollectionNames()

# Count documents in a collection
> db.inventory_garment.countDocuments()
```

## Performance Tips

1. **Create Indexes**
   ```python
   # In models.py Meta class:
   class Garment(models.Model):
       class Meta:
           indexes = [
               models.Index(fields=['name']),
               models.Index(fields=['category']),
           ]
   ```

2. **Use Connection Pooling**
   ```python
   DATABASES = {
       'default': {
           'CLIENT': {
               'maxPoolSize': 50,
               'minPoolSize': 10,
           }
       }
   }
   ```

3. **Enable Compression**
   ```python
   DATABASES = {
       'default': {
           'CLIENT': {
               'compressors': 'snappy'
           }
       }
   }
   ```

## Security Best Practices

1. **Use Strong Passwords** for database users
2. **Whitelist IPs** in Atlas Network Access
3. **Enable Authentication** in local MongoDB
4. **Use SSL/TLS** connections in production
5. **Regular Backups** of production data
6. **Monitor Access Logs** for suspicious activity

## Contact & Support

For MongoDB help:
- Official Docs: https://docs.mongodb.com
- Atlas Support: https://www.mongodb.com/support

For Django + MongoDB issues:
- Djongo Docs: https://djongo.readthedocs.io
- Django Docs: https://docs.djangoproject.com
