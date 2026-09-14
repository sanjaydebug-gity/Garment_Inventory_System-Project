from django.contrib import admin
from django.contrib.auth.models import Group
from .models import Category, Garment, Sale, Purchase, ActivityLog


# Customize admin site
admin.site.site_header = "Garment Storez HQ Admin"
admin.site.site_title = "Garment Storez Admin"
admin.site.index_title = "Welcome to Garment Storez Inventory"


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'description', 'ip_address', 'timestamp']
    list_filter = ['action', 'timestamp', 'user']
    search_fields = ['user__username', 'description', 'ip_address']
    readonly_fields = ['user', 'action', 'description', 'ip_address', 'user_agent', 'timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
    
    def has_change_permission(self, request, obj=None):
        return False


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    ordering = ['name']


@admin.register(Garment)
class GarmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'size', 'color', 'quantity', 'price', 'supplier', 'created_at']
    list_filter = ['category', 'size', 'color', 'created_at']
    search_fields = ['name', 'supplier', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Product Information', {
            'fields': ('name', 'category', 'size', 'color', 'supplier', 'description', 'image')
        }),
        ('Stock & Price', {
            'fields': ('quantity', 'price')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    ordering = ['-created_at']


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['garment', 'quantity_sold', 'sale_price', 'total_amount', 'customer_name', 'sale_date']
    list_filter = ['sale_date', 'garment__category']
    search_fields = ['garment__name', 'customer_name']
    readonly_fields = ['sale_date', 'total_amount']
    fieldsets = (
        ('Sale Information', {
            'fields': ('garment', 'quantity_sold', 'sale_price', 'customer_name')
        }),
        ('Details', {
            'fields': ('total_amount', 'sale_date')
        }),
    )
    ordering = ['-sale_date']

    def total_amount(self, obj):
        return obj.total_amount()
    total_amount.short_description = 'Total Amount (Rs)'


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['garment', 'quantity_bought', 'purchase_price', 'total_amount', 'supplier_name', 'purchase_date']
    list_filter = ['purchase_date', 'garment__category']
    search_fields = ['garment__name', 'supplier_name']
    readonly_fields = ['purchase_date', 'total_amount']
    fieldsets = (
        ('Purchase Information', {
            'fields': ('garment', 'quantity_bought', 'purchase_price', 'supplier_name')
        }),
        ('Details', {
            'fields': ('total_amount', 'purchase_date')
        }),
    )
    ordering = ['-purchase_date']

    def total_amount(self, obj):
        return obj.total_amount()
    total_amount.short_description = 'Total Amount (Rs)'


# Unregister Group to clean up admin
admin.site.unregister(Group)
