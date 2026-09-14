from django.urls import path
from . import views

urlpatterns = [
    # ── AUTH (public) ──────────────────────────────────────────────────────
    path('',              views.inventory_login,    name='inventory_login'),
    path('login/',        views.inventory_login,    name='login'),
    path('register/',     views.inventory_register, name='inventory_register'),
    path('logout/',       views.inventory_logout,   name='inventory_logout'),

    # ── DASHBOARD (protected) ──────────────────────────────────────────────
    path('dashboard/',    views.dashboard,          name='dashboard'),

    # ── GARMENTS (protected) ───────────────────────────────────────────────
    path('garments/',              views.garment_list,    name='garment_list'),
    path('garments/add/',          views.garment_add,     name='garment_add'),
    path('garments/edit/<pk>/',    views.garment_edit,    name='garment_edit'),
    path('garments/delete/<pk>/',  views.garment_delete,  name='garment_delete'),

    # ── SALES (protected) ──────────────────────────────────────────────────
    path('sales/',                 views.sale_list,       name='sale_list'),
    path('sales/add/',             views.sale_add,        name='sale_add'),
    path('sales/delete/<pk>/',     views.sale_delete,     name='sale_delete'),

    # ── PURCHASES (protected) ──────────────────────────────────────────────
    path('purchases/',              views.purchase_list,   name='purchase_list'),
    path('purchases/add/',          views.purchase_add,    name='purchase_add'),
    path('purchases/delete/<pk>/', views.purchase_delete,  name='purchase_delete'),

    # ── REPORTS & ALERTS (protected) ──────────────────────────────────────
    path('reports/',     views.reports,             name='reports'),
    path('alerts/',      views.alerts,              name='alerts'),

    # ── CUSTOMER-FACING (public) ──────────────────────────────────────────
    path('customer/',                          views.home,              name='customer_home'),
    path('customer/products/',                 views.products,          name='customer_products'),
    path('customer/products/<int:pk>/',        views.product_detail,    name='product_detail'),
    path('customer/register/',                 views.customer_register, name='customer_register'),
    path('customer/login/',                    views.customer_login,    name='customer_login'),
    path('customer/dashboard/',                views.customer_dashboard, name='customer_dashboard'),
]