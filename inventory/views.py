from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import Garment, Category, Sale, Purchase
from .forms import GarmentForm, SaleForm, PurchaseForm


def dashboard(request):
    try:
        total_garments        = Garment.objects.count()
        total_sales           = Sale.objects.count()
        total_purchases       = Purchase.objects.count()
        sales                 = Sale.objects.select_related('garment').all()
        purchases             = Purchase.objects.select_related('garment').all()
        total_sales_amount    = sales.aggregate(
            total=Sum(ExpressionWrapper(F('quantity_sold') * F('sale_price'), output_field=DecimalField()))
        )['total'] or 0
        total_purchase_amount = purchases.aggregate(
            total=Sum(ExpressionWrapper(F('quantity_bought') * F('purchase_price'), output_field=DecimalField()))
        )['total'] or 0
        inventory_value       = Garment.objects.aggregate(
            total=Sum(ExpressionWrapper(F('quantity') * F('price'), output_field=DecimalField()))
        )['total'] or 0
        low_stock             = Garment.objects.filter(quantity__lt=5)
        recent_sales          = sales.order_by('-sale_date')[:5]
        recent_purchases      = purchases.order_by('-purchase_date')[:5]
        top_selling           = Sale.objects.values('garment__name').annotate(total_sold=Sum('quantity_sold')).order_by('-total_sold')[:5]
        
        context = {
            'total_garments':        total_garments,
            'total_sales':           total_sales,
            'total_purchases':       total_purchases,
            'total_sales_amount':    round(total_sales_amount, 2),
            'total_purchase_amount': round(total_purchase_amount, 2),
            'inventory_value':       round(inventory_value, 2),
            'low_stock':             low_stock,
            'recent_sales':          recent_sales,
            'recent_purchases':      recent_purchases,
            'top_selling':           top_selling,
        }
        return render(request, 'inventory/dashboard.html', context)
    except Exception as e:
        messages.error(request, f"Error loading dashboard: {str(e)}")
        context = {
            'total_garments': 0,
            'total_sales': 0,
            'total_purchases': 0,
            'total_sales_amount': 0,
            'total_purchase_amount': 0,
            'low_stock': [],
            'recent_sales': [],
            'recent_purchases': [],
        }
        return render(request, 'inventory/dashboard.html', context)


def garment_list(request):
    try:
        garments = Garment.objects.all().order_by('-created_at')
        context = {'garments': garments}
        return render(request, 'inventory/garment_list.html', context)
    except Exception as e:
        messages.error(request, f"Error loading garments: {str(e)}")
        return render(request, 'inventory/garment_list.html', {'garments': []})


def garment_add(request):
    if request.method == 'POST':
        form = GarmentForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Garment added successfully!')
                return redirect('garment_list')
            except Exception as e:
                messages.error(request, f"Error saving garment: {str(e)}")
                return render(request, 'inventory/garment_form.html', {'form': form, 'title': 'Add Garment'})
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = GarmentForm()
    return render(request, 'inventory/garment_form.html', {'form': form, 'title': 'Add Garment'})


def garment_edit(request, pk):
    try:
        garment = get_object_or_404(Garment, pk=pk)
        if request.method == 'POST':
            form = GarmentForm(request.POST, instance=garment)
            if form.is_valid():
                form.save()
                messages.success(request, 'Garment updated successfully!')
                return redirect('garment_list')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field}: {error}")
        else:
            form = GarmentForm(instance=garment)
        return render(request, 'inventory/garment_form.html', {'form': form, 'title': 'Edit Garment'})
    except Exception as e:
        messages.error(request, f"Error editing garment: {str(e)}")
        return redirect('garment_list')


def garment_delete(request, pk):
    try:
        garment = get_object_or_404(Garment, pk=pk)
        if request.method == 'POST':
            garment.delete()
            messages.success(request, 'Garment deleted successfully!')
            return redirect('garment_list')
        return render(request, 'inventory/garment_confirm_delete.html', {'garment': garment})
    except Exception as e:
        messages.error(request, f"Error deleting garment: {str(e)}")
        return redirect('garment_list')


def sale_list(request):
    try:
        sales = Sale.objects.select_related('garment').all().order_by('-sale_date')
        context = {'sales': sales}
        return render(request, 'inventory/sale_list.html', context)
    except Exception as e:
        messages.error(request, f"Error loading sales: {str(e)}")
        return render(request, 'inventory/sale_list.html', {'sales': []})


def sale_add(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            try:
                sale    = form.save(commit=False)
                garment = sale.garment
                
                if sale.quantity_sold > garment.quantity:
                    messages.error(request, f'Insufficient stock! Only {garment.quantity} units available.')
                    return render(request, 'inventory/sale_form.html', {'form': form, 'title': 'Add Sale'})
                
                if sale.quantity_sold <= 0:
                    messages.error(request, 'Quantity must be greater than 0.')
                    return render(request, 'inventory/sale_form.html', {'form': form, 'title': 'Add Sale'})
                
                garment.quantity -= sale.quantity_sold
                garment.save()
                sale.save()
                messages.success(request, 'Sale recorded successfully!')
                return redirect('sale_list')
            except Exception as e:
                messages.error(request, f"Error saving sale: {str(e)}")
                return render(request, 'inventory/sale_form.html', {'form': form, 'title': 'Add Sale'})
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = SaleForm()
    return render(request, 'inventory/sale_form.html', {'form': form, 'title': 'Add Sale'})


def sale_delete(request, pk):
    try:
        sale = get_object_or_404(Sale, pk=pk)
        if request.method == 'POST':
            sale.garment.quantity += sale.quantity_sold
            sale.garment.save()
            sale.delete()
            messages.success(request, 'Sale deleted and stock restored!')
            return redirect('sale_list')
        return render(request, 'inventory/sale_confirm_delete.html', {'sale': sale})
    except Exception as e:
        messages.error(request, f"Error deleting sale: {str(e)}")
        return redirect('sale_list')


def purchase_list(request):
    try:
        purchases = Purchase.objects.select_related('garment').all().order_by('-purchase_date')
        context = {'purchases': purchases}
        return render(request, 'inventory/purchase_list.html', context)
    except Exception as e:
        messages.error(request, f"Error loading purchases: {str(e)}")
        return render(request, 'inventory/purchase_list.html', {'purchases': []})


def purchase_add(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            try:
                purchase = form.save(commit=False)
                garment  = purchase.garment
                
                if purchase.quantity_bought <= 0:
                    messages.error(request, 'Quantity must be greater than 0.')
                    return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Add Purchase'})
                
                garment.quantity += purchase.quantity_bought
                garment.save()
                purchase.save()
                messages.success(request, 'Purchase recorded and stock updated!')
                return redirect('purchase_list')
            except Exception as e:
                messages.error(request, f"Error saving purchase: {str(e)}")
                return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Add Purchase'})
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = PurchaseForm()
    return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Add Purchase'})


def purchase_delete(request, pk):
    try:
        purchase = get_object_or_404(Purchase, pk=pk)
        if request.method == 'POST':
            purchase.garment.quantity -= purchase.quantity_bought
            purchase.garment.save()
            purchase.delete()
            messages.success(request, 'Purchase deleted!')
            return redirect('purchase_list')
        return render(request, 'inventory/purchase_confirm_delete.html', {'purchase': purchase})
    except Exception as e:
        messages.error(request, f"Error deleting purchase: {str(e)}")
        return redirect('purchase_list')


def reports(request):
    try:
        sales     = Sale.objects.select_related('garment').all().order_by('-sale_date')
        purchases = Purchase.objects.select_related('garment').all().order_by('-purchase_date')
        total_sales_amount    = sales.aggregate(
            total=Sum(ExpressionWrapper(F('quantity_sold') * F('sale_price'), output_field=DecimalField()))
        )['total'] or 0
        total_purchase_amount = purchases.aggregate(
            total=Sum(ExpressionWrapper(F('quantity_bought') * F('purchase_price'), output_field=DecimalField()))
        )['total'] or 0
        profit         = total_sales_amount - total_purchase_amount
        total_garments = Garment.objects.count()
        inventory_value = Garment.objects.aggregate(
            total=Sum(ExpressionWrapper(F('quantity') * F('price'), output_field=DecimalField()))
        )['total'] or 0
        low_stock_count = Garment.objects.filter(quantity__lt=5).count()
        sales_dates    = ",".join([s.sale_date.strftime("%d %b") for s in sales]) if sales.exists() else ""
        sales_amounts  = ",".join([str(float(s.total_amount())) for s in sales]) if sales.exists() else ""
        top_selling    = Sale.objects.values('garment__name').annotate(total_sold=Sum('quantity_sold')).order_by('-total_sold')[:5]
        
        context = {
            'sales':                 sales,
            'purchases':             purchases,
            'total_sales_amount':    round(total_sales_amount, 2),
            'total_purchase_amount': round(total_purchase_amount, 2),
            'profit':                round(profit, 2),
            'total_garments':        total_garments,
            'inventory_value':       round(inventory_value, 2),
            'low_stock_count':       low_stock_count,
            'top_selling':           top_selling,
            'sales_dates':           sales_dates,
            'sales_amounts':         sales_amounts,
        }
        return render(request, 'inventory/reports.html', context)
    except Exception as e:
        messages.error(request, f"Error loading reports: {str(e)}")
        context = {
            'sales':                 [],
            'purchases':             [],
            'total_sales_amount':    0,
            'total_purchase_amount': 0,
            'profit':                0,
            'total_garments':        0,
            'sales_dates':           "",
            'sales_amounts':         "",
        }
        return render(request, 'inventory/reports.html', context)


def alerts(request):
    try:
        low_stock    = Garment.objects.filter(quantity__lt=5).order_by('quantity')
        medium_stock = Garment.objects.filter(quantity__gte=5, quantity__lt=20).order_by('quantity')
        good_stock   = Garment.objects.filter(quantity__gte=20).order_by('-quantity')
        
        context = {
            'low_stock':    low_stock,
            'medium_stock': medium_stock,
            'good_stock':   good_stock,
        }
        return render(request, 'inventory/alerts.html', context)
    except Exception as e:
        messages.error(request, f"Error loading alerts: {str(e)}")
        context = {
            'low_stock':    [],
            'medium_stock': [],
            'good_stock':   [],
        }
        return render(request, 'inventory/alerts.html', context)


# ==================== CUSTOMER-FACING VIEWS ====================

def home(request):
    """Home page for customers with login option"""
    try:
        featured_garments = Garment.objects.all()[:12].order_by('?')  # Random featured items
        categories = Category.objects.all()
        total_products = Garment.objects.count()
        
        context = {
            'featured_garments': featured_garments,
            'categories': categories,
            'total_products': total_products,
            'is_home': True,
        }
        return render(request, 'inventory/customer/home.html', context)
    except Exception as e:
        return render(request, 'inventory/customer/home.html', {'error': str(e)})


def products(request, category_id=None):
    """Customer product listing page"""
    try:
        # Check for category from URL or query parameter
        if category_id:
            category = get_object_or_404(Category, id=category_id)
            garments = Garment.objects.filter(category=category).order_by('-created_at')
            page_title = f"Products in {category.name}"
        elif request.GET.get('category'):
            try:
                category_id = int(request.GET.get('category'))
                category = get_object_or_404(Category, id=category_id)
                garments = Garment.objects.filter(category=category).order_by('-created_at')
                page_title = f"Products in {category.name}"
            except:
                garments = Garment.objects.all().order_by('-created_at')
                category = None
                page_title = "All Products"
        else:
            garments = Garment.objects.all().order_by('-created_at')
            category = None
            page_title = "All Products"
        
        categories = Category.objects.all().order_by('name')
        
        context = {
            'garments': garments,
            'categories': categories,
            'selected_category': category,
            'page_title': page_title,
        }
        return render(request, 'inventory/customer/products.html', context)
    except Exception as e:
        messages.error(request, f"Error loading products: {str(e)}")
        return render(request, 'inventory/customer/products.html', {'garments': [], 'categories': []})


def product_detail(request, pk):
    """Individual product detail page"""
    try:
        garment = get_object_or_404(Garment, pk=pk)
        related_products = Garment.objects.filter(
            category=garment.category
        ).exclude(pk=pk)[:6]
        
        context = {
            'garment': garment,
            'related_products': related_products,
            'in_stock': garment.quantity > 0,
        }
        return render(request, 'inventory/customer/product_detail.html', context)
    except Exception as e:
        messages.error(request, f"Error loading product: {str(e)}")
        return redirect('customer_products')


def customer_register(request):
    """Customer registration page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        try:
            # Validation
            if not username or not email or not password:
                messages.error(request, 'All fields are required.')
                return render(request, 'inventory/customer/register.html')
            
            if password != password_confirm:
                messages.error(request, 'Passwords do not match.')
                return render(request, 'inventory/customer/register.html')
            
            if len(password) < 6:
                messages.error(request, 'Password must be at least 6 characters.')
                return render(request, 'inventory/customer/register.html')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already taken.')
                return render(request, 'inventory/customer/register.html')
            
            if User.objects.filter(email=email).exists():
                messages.error(request, 'Email already registered.')
                return render(request, 'inventory/customer/register.html')
            
            # Create user
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('customer_login')
        
        except Exception as e:
            messages.error(request, f"Registration error: {str(e)}")
            return render(request, 'inventory/customer/register.html')
    
    return render(request, 'inventory/customer/register.html')


def customer_login(request):
    """Customer login page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        try:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('customer_dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        except Exception as e:
            messages.error(request, f"Login error: {str(e)}")
    
    return render(request, 'inventory/customer/login.html')


@login_required(login_url='customer_login')
def customer_dashboard(request):
    """Customer dashboard with orders and wishlist"""
    try:
        # For now, show a simple dashboard
        # In a full implementation, you'd have Order and Wishlist models
        featured_products = Garment.objects.all()[:12].order_by('?')
        
        context = {
            'user': request.user,
            'featured_products': featured_products,
        }
        return render(request, 'inventory/customer/dashboard.html', context)
    except Exception as e:
        messages.error(request, f"Error loading dashboard: {str(e)}")
        return render(request, 'inventory/customer/dashboard.html')