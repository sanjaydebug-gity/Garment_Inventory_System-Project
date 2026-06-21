# GarmentPro - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.7+
- MongoDB running locally (or cloud MongoDB connection string)
- Git (optional)

### Step 1: Activate Virtual Environment
```bash
# Windows
env\Scripts\activate

# Mac/Linux
source env/bin/activate
```

### Step 2: Install Requirements (if not done)
```bash
pip install -r requirements.txt
```

### Step 3: Configure MongoDB

Check `garment_web/settings.py` - it's already configured for local MongoDB:
```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'garment_db',
        'CLIENT': {
            'host': 'mongodb://localhost:27017',
        }
    }
}
```

For MongoDB Atlas cloud, update the host string with your connection URL.

### Step 4: Run Migrations
```bash
python manage.py migrate
```

### Step 5: Create Admin Account
```bash
python manage.py createsuperuser
```

### Step 6: Start Server
```bash
python manage.py runserver
```

### Step 7: Access Application

| URL | Purpose |
|-----|---------|
| http://localhost:8000/ | Main App |
| http://localhost:8000/admin/ | Admin Panel |

## 📊 Main Features

| Feature | URL | Description |
|---------|-----|-------------|
| Dashboard | / | KPIs and overview |
| Garments | /garments/ | Manage products |
| Sales | /sales/ | Track sales |
| Purchases | /purchases/ | Track purchases |
| Reports | /reports/ | Analytics & charts |
| Alerts | /alerts/ | Stock alerts |
| Admin | /admin/ | Full admin panel |

## ✨ Quick Actions

### Add a Garment
1. Go to Garments page
2. Click "Add Garment"
3. Fill in details:
   - Name (required)
   - Category (required)
   - Size (required)
   - Color (required)
   - Quantity (initial stock)
   - Price (per unit)
   - Supplier (optional)
   - Description (optional)
4. Click "Save"

### Record a Sale
1. Go to Sales page
2. Click "Add Sale"
3. Select garment from dropdown
4. Enter quantity sold
5. Enter sale price
6. Add customer name (optional)
7. Click "Save Sale"

### Record a Purchase
1. Go to Purchases page
2. Click "Add Purchase"
3. Select garment from dropdown
4. Enter quantity bought
5. Enter purchase price
6. Add supplier name (optional)
7. Click "Save Purchase"

### View Reports
1. Go to Reports page
2. See:
   - Revenue metrics
   - Profit/Loss
   - Charts and analytics
   - Sales history
   - Purchase history

### Check Stock Alerts
1. Go to Stock Alerts page
2. See three categories:
   - 🔴 Critical (< 5 units)
   - 🟡 Warning (5-20 units)
   - 🟢 Healthy (20+ units)

## 📱 Mobile Access

The application is fully responsive:
- Access from any device
- Adaptive layout for mobile/tablet/desktop
- Touch-friendly buttons

## 🔑 Admin Panel Features

Access `/admin/` to:
- Manage all data
- Create bulk entries
- Filter and search
- Export data
- User management

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| "Connection refused" | Start MongoDB: `mongod` |
| "Port already in use" | Use `python manage.py runserver 8001` |
| "No database found" | Run `python manage.py migrate` |
| "Template not found" | Run from project root directory |

## 📚 Next Steps

1. **Add Categories**: Go to Admin > Categories > Add
2. **Create Sample Data**: Add test garments, sales, purchases
3. **View Reports**: Generate reports with your data
4. **Customize**: Modify templates and styling in `inventory/templates/`
5. **Deploy**: See DEPLOYMENT.md for production setup

## 💡 Tips & Tricks

1. **Search Garments**: Use search box on Garments page
2. **Filter by Category**: Use sidebar filters (Admin panel)
3. **Quick Restock**: Click "Restock" button on Alerts
4. **Undo Transactions**: Delete button reverses stock changes
5. **Export Data**: Use Admin > Export function

## 🔐 Security

- Always use strong passwords
- Change admin credentials
- Keep Django updated
- Use HTTPS in production
- Enable MongoDB authentication

## 📞 Need Help?

1. Check README.md for detailed documentation
2. Review MONGODB_SETUP.md for database issues
3. Check Django logs: `python manage.py runserver --verbosity=2`
4. See DEPLOYMENT.md for production issues

## 🚀 Feature Requests

Want to add features? Common enhancements:
1. Multi-user support
2. Email notifications
3. PDF reports export
4. Advanced filtering
5. Data import/export (CSV, Excel)
6. Mobile app (Flutter/React Native)

---

**Happy Inventory Management! 📦**
