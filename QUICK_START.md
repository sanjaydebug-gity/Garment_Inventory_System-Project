# Quick Start: Login Tracking System

## 🚀 Start Server

```bash
# Navigate to project directory
cd e:\GarmentProject

# Start Django development server
python manage.py runserver
```

The server will start at: `http://127.0.0.1:8000/`

---

## 👤 Admin Login

1. **Go to Admin Panel**: http://127.0.0.1:8000/admin/

2. **If you need to create admin account**:
   ```bash
   python manage.py createsuperuser
   ```
   Then follow the prompts to create username and password

3. **Login with your credentials**

---

## 📋 View Activity Logs

1. Once logged into admin panel
2. Look at the left sidebar
3. Click **"Activity Logs"**
4. You should see your login recorded!

### What You'll See:
- **User**: Your username
- **Action**: Login/Logout
- **Description**: User john logged in
- **IP Address**: Your IP (e.g., 127.0.0.1)
- **Timestamp**: Exact date and time

---

## 🔍 Test Features

### Test 1: Login Tracking
1. Login to admin
2. Go to Activity Logs
3. ✓ You should see LOGIN entry

### Test 2: Session Persistence
1. Login to admin
2. Note the URI: `http://127.0.0.1:8000/admin/`
3. **Close browser completely**
4. Open browser again
5. Go to `http://127.0.0.1:8000/admin/`
6. ✓ You should still be logged in!

### Test 3: Logout Tracking
1. Click logout button in sidebar
2. Go back to admin (should redirect to login)
3. Login again
4. Check Activity Logs
5. ✓ You should see both LOGOUT and LOGIN entries

### Test 4: User Display
1. Look at top of sidebar when logged in
2. ✓ You should see your username displayed
3. ✓ There should be a "Logout" button nearby

---

## 🎯 Admin Panel Features

### Activity Logs View:

**Filter by:**
- Action type (Login, Logout, etc.)
- User
- Date range

**Search by:**
- Username
- IP address
- Description

**View:**
- Readonly logs (can't edit)
- All metadata (IP, browser, timestamp)
- User information

---

## 📱 Example Screenshots (Text Description)

### Admin Dashboard Header:
```
"Garment Inventory System"  [username dropdown] [Logout]
```

### Activity Logs List:
```
User          Action         Description              IP Address      Timestamp
john          Login          User john logged in      127.0.0.1       Mar 24, 2026 14:30:45
admin         Logout         User admin logged out    192.168.1.100   Mar 24, 2026 14:25:12
```

### Sidebar (when logged in):
```
┌─────────────────────────┐
│ Garment Inventory       │
│ System v1.0             │
│                         │
│ User: john              │
│ [Logout]                │
│                         │
│ Dashboard               │
│ Garments                │
│ Categories              │
│ Sales                   │
│ Purchases               │
│ Activity Logs      ← NEW│
│                         │
└─────────────────────────┘
```

---

## ⚙️ Configuration Checks

### Verify Middleware:
```bash
python manage.py shell
>>> from django.conf import settings
>>> 'inventory.middleware.LoginActivityMiddleware' in settings.MIDDLEWARE
True  ✓
```

### Verify Database Sessions:
```bash
python manage.py shell
>>> from django.conf import settings
>>> settings.SESSION_ENGINE
'django.contrib.sessions.backends.db'  ✓
>>> settings.SESSION_COOKIE_AGE
1209600  ✓ (14 days)
```

### Verify ActivityLog Model:
```bash
python manage.py shell
>>> from inventory.models import ActivityLog
>>> ActivityLog.objects.count()
1  ✓ (or more if you've logged in multiple times)
```

---

## 📊 Sample Test Log Entry

When you login, an entry like this is created in MongoDB:

```json
{
  "_id": ObjectId("..."),
  "user": ObjectId("..."),  // References your user account
  "action": "LOGIN",
  "description": "User john logged in",
  "ip_address": "127.0.0.1",
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)...",
  "timestamp": ISODate("2026-03-24T14:30:45.123Z")
}
```

---

## 🆘 Common Issues & Solutions

### Problem: Can't see Activity Logs in Admin
**Solution:**
1. Restart server: `python manage.py runserver`
2. Refresh admin page (Ctrl+R or Cmd+R)
3. Make sure migrations ran: `python manage.py migrate`

### Problem: Session expires immediately
**Solution:**
1. Check settings.py has `SESSION_EXPIRE_AT_BROWSER_CLOSE = False`
2. Check `SESSION_COOKIE_AGE = 1209600`
3. Restart server
4. Clear browser cookies and login again

### Problem: Server won't start
**Solution:**
1. Activate virtual environment
2. Check for syntax errors: `python manage.py check`
3. Run migrations: `python manage.py migrate`

---

## 💡 Key Points

✅ **Login persists for 14 days** - Even after closing browser
✅ **IP address is logged** - Know where admins login from
✅ **Browser info is saved** - Device tracking
✅ **Read-only logs** - Can't be tampered with
✅ **Searchable logs** - Find specific logins easily
✅ **Professional branding** - "Garment Inventory System"

---

## 📞 Support

For issues or questions:
1. Check the log files in terminal
2. Review [LOGIN_TRACKING_COMPLETE.md](LOGIN_TRACKING_COMPLETE.md) for details
3. Check [LOGIN_TRACKING_GUIDE.md](LOGIN_TRACKING_GUIDE.md) for reference

---

**Login Tracking System Ready! 🎉**

Start the server and begin monitoring admin access today.
