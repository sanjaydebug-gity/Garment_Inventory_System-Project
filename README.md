<img width="1897" height="972" alt="Screenshot 2026-08-03 210341" src="https://github.com/user-attachments/assets/d26a464e-d929-4457-b898-ae1d8419b2cf" />
<img width="1900" height="972" alt="Screenshot 2026-08-03 210506" src="https://github.com/user-attachments/assets/9e41a485-e8c2-44ca-8173-63c88bd10b0a" />
<img width="1898" height="976" alt="Screenshot 2026-08-03 210453" src="https://github.com/user-attachments/assets/3c7a6309-1b19-4c5e-a517-13a02294746b" />
<img width="1919" height="974" alt="Screenshot 2026-08-03 210444" src="https://github.com/user-attachments/assets/07aa36fb-b731-4707-980d-3987ee8b6ed5" />
<img width="1912" height="976" alt="Screenshot 2026-08-03 210435" src="https://github.com/user-attachments/assets/d83d4101-eb24-4273-9cd8-75b7746f7599" />
<img width="1886" height="964" alt="Screenshot 2026-08-03 210421" src="https://github.com/user-attachments/assets/5ea7fbaf-1fe1-49cb-938d-e5824fc0b0be" />

# Garment Inventory System - Professional Inventory Management System

A comprehensive Web-Based Garment/Inventory Management System built with **Django** and **MongoDB** to track garments, manage sales, handle purchases, and generate detailed business analytics.

## Problem Statement

Small shop owners run out of stock without warning, over-order slow-moving items, and lose sales due to poor inventory visibility.

## Features

✨ **Core Features:**
- 📦 Complete Garment Management (Add, Edit, Delete, List)
- 💰 Sales Tracking & Management
- 📥 Purchase Management
- 📊 Advanced Reports & Analytics with Charts
- 🚨 Real-time Stock Alerts
- 📈 Business Dashboard with KPIs
- 🔍 Search & Filter Capabilities
- 📱 Responsive Mobile-Friendly Design
- 💾 MongoDB Database Integration

## Technology Stack

- **Backend:** Django 3.1.12+
- **Database:** MongoDB 4.0+ (via djongo)
- **Frontend:** Bootstrap 5.3, JavaScript, Chart.js
- **ORM:** Django ORM with djongo
- **Authentication:** Django Admin

## Prerequisites

- Python 3.7+
- MongoDB 4.0+ (local or cloud instance)
- pip (Python Package Manager)

## Installation & Setup

### 1. Clone/Download the Project
```bash
cd e:\GarmentProject
```

### 2. Create and Activate Virtual Environment
```bash
# Create virtual environment
python -m venv env

# Activate virtual environment
# On Windows:
env\Scripts\activate
# On Mac/Linux:
source env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB Connection
Edit `garment_web/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'garment_db',
        'ENFORCE_SCHEMA': False,
        'CLIENT': {
            'host': 'mongodb://localhost:27017',  # Update if using cloud MongoDB
        }
    }
}
```

For **MongoDB Atlas Cloud:**
```python
'host': 'mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority'
```

### 5. Run Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create admin credentials.

### 7. Start Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Vercel Deployment

This project can deploy to Vercel using `vercel.json`, `.python-version`, and `pyproject.toml`.

> Use Python 3.12 on Vercel for best compatibility with Django 3.1 and the installed packages.

1. Install the Vercel CLI if you have not already:
```bash
npm install -g vercel
```
2. Log in and link the project:
```bash
vercel login
vercel
```
3. Set production environment variables in Vercel:
- `SECRET_KEY` (required)
- `DEBUG=False`
- `ALLOWED_HOSTS` (for example `your-app.vercel.app`)
- `MONGODB_URI` (MongoDB connection string)
- `MONGODB_NAME` (optional, default: `garment_db`)

4. Deploy:
```bash
vercel --prod
```

> Note: For local testing, `MONGODB_URI` is optional. If not set, the app falls back to SQLite.

## Usage

### Access the Application
- **Main Application:** http://localhost:8000/
- **Admin Panel:** http://localhost:8000/admin/

### Dashboard
- View key metrics and recent transactions
- Monitor low stock items
- Quick access to all features

### Garments Management
- Create new garments with categories, sizes, colors
- Edit garment details
- Delete garments (with confirmation)
- Track inventory quantities

### Sales Management
- Record sales transactions
- Track customer information
- Automatic stock deduction
- Undo sales with stock restoration

### Purchase Management
- Record purchase orders
- Track supplier information
- Automatic stock addition
- Delete purchase records

### Reports & Analytics
- Sales revenue visualization
- Cost analysis
- Profit calculations
- Sales trends with charts
- Purchase history tracking

### Stock Alerts
- **Critical:** Items with less than 5 units
- **Warning:** Items with 5-20 units
- **Healthy:** Items with 20+ units
- Direct restocking links

## Database Structure

### Models
- **Category:** Product categories
- **Garment:** Core product inventory
- **Sale:** Transaction records for sales
- **Purchase:** Transaction records for purchases

## Admin Panel Features

Access `/admin/` to manage:
- All garments and categories
- Sales and purchase records
- User accounts and permissions
- System logs

## File Structure

```
GarmentProject/
├── manage.py
├── db.sqlite3                    # Local backup (MongoDB is primary)
├── requirements.txt
├── README.md
├── garment_web/                 # Django project settings
│   ├── settings.py             # Configuration file
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── inventory/                   # Main Django app
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── forms.py                # Form validation
│   ├── admin.py                # Admin customization
│   ├── urls.py                 # URL routing
│   ├── templates/              # HTML templates
│   │   └── inventory/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── garment_*.html
│   │       ├── sale_*.html
│   │       ├── purchase_*.html
│   │       ├── reports.html
│   │       └── alerts.html
│   └── migrations/             # Database migrations
└── env/                        # Virtual environment
```

## Key Screenshots & Features

### 1. Professional Dashboard
- Real-time KPI cards
- Sales and purchase metrics
- Recent transactions
- Low stock alerts

### 2. Garment Management
- Advanced data table with search
- Color-coded stock status
- Quick edit/delete actions
- Bulk operations

### 3. Sales & Purchase Tracking
- Transaction history
- Customer/Supplier management
- Amount calculations
- Delete with confirmation

### 4. Advanced Reports
- Interactive charts (Bar, Doughnut, Line)
- Revenue vs Cost analysis
- Profit calculations
- Detailed transaction tables

### 5. Stock Alert System
- Three-tier alerting (Critical/Warning/Healthy)
- Quick restock buttons
- Visual indicators

## Common Issues & Solutions

### MongoDB Connection Error
```
Error: OperationFailure: authentication failed
```
**Solution:** Check MongoDB is running and credentials are correct in settings.py

### Port Already in Use
```
Error: Address already in use
```
**Solution:** Use different port:
```bash
python manage.py runserver 8001
```

### Template Not Found
**Solution:** Ensure `APP_DIRS = True` in Django settings.py

### Import Errors
```bash
# Upgrade Django/djongo
pip install --upgrade django djongo
```

## Performance Tips

1. **Database Indexing:** Add indexes on frequently searched fields
2. **Pagination:** Implement pagination for large datasets
3. **Caching:** Use Django cache framework for reports
4. **Query Optimization:** Use `select_related()` and `prefetch_related()`

## Security Considerations

⚠️ **Production Deployment:**
1. Set `DEBUG = False` in settings.py
2. Update `SECRET_KEY` to a secure value
3. Configure proper `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Enable HTTPS/SSL
6. Set up regular database backups

## Contributing

To improve this project:
1. Test all features
2. Report bugs with details
3. Suggest enhancements
4. Follow Django best practices

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check the README troubleshooting section
2. Review Django documentation
3. Check MongoDB official documentation
4. Consult djongo GitHub repository

## Version

**Current Version:** 1.0.0  
**Last Updated:** March 2024

---

**Built with ❤️ for Professional Inventory Management**

**Key Technologies:**
- Django Framework
- MongoDB Database
- Bootstrap 5
- Chart.js for Analytics
- Django Admin Interface

Enjoy using Garment Storez!
