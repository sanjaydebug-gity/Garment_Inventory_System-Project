from django.db import models
from django.contrib.auth.models import User


class ActivityLog(models.Model):
    """Track admin logins and important system activities"""
    ACTION_CHOICES = [
        ('LOGIN', 'Admin Login'),
        ('LOGOUT', 'Admin Logout'),
        ('GARMENT_CREATE', 'Garment Created'),
        ('GARMENT_UPDATE', 'Garment Updated'),
        ('GARMENT_DELETE', 'Garment Deleted'),
        ('SALE_CREATE', 'Sale Created'),
        ('SALE_DELETE', 'Sale Deleted'),
        ('PURCHASE_CREATE', 'Purchase Created'),
        ('PURCHASE_DELETE', 'Purchase Deleted'),
        ('OTHER', 'Other Action'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    description = models.CharField(max_length=255, blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user} - {self.get_action_display()} - {self.timestamp.strftime('%d %b %Y %H:%M')}"
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = "Activity Log"
        verbose_name_plural = "Activity Logs"
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['user']),
            models.Index(fields=['action']),
        ]


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']


class Garment(models.Model):
    SIZE_CHOICES = [
        ('XS', 'Extra Small'),
        ('S',  'Small'),
        ('M',  'Medium'),
        ('L',  'Large'),
        ('XL', 'Extra Large'),
        ('XXL','Double XL'),
    ]
    owner       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='garments',
                                    null=True, blank=True)  # nullable during migration
    name        = models.CharField(max_length=200)
    category    = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='garments')
    size        = models.CharField(max_length=5, choices=SIZE_CHOICES)
    color       = models.CharField(max_length=100)
    quantity    = models.IntegerField(default=0, help_text="Current stock quantity")
    price       = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per unit in Rs")
    supplier    = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image       = models.ImageField(upload_to='garments/', blank=True, null=True, help_text="Product image")
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.size}) - Stock: {self.quantity}"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Garments"


class Sale(models.Model):
    owner         = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sales',
                                      null=True, blank=True)
    garment       = models.ForeignKey(Garment, on_delete=models.CASCADE, related_name='sales')
    quantity_sold = models.IntegerField(help_text="Number of units sold")
    sale_price    = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per unit in Rs")
    customer_name = models.CharField(max_length=200, blank=True, null=True)
    sale_date     = models.DateTimeField(auto_now_add=True)

    def total_amount(self):
        return float(self.quantity_sold * self.sale_price)

    def __str__(self):
        return f"Sale - {self.garment.name} x {self.quantity_sold} on {self.sale_date.strftime('%d %b %Y')}"

    class Meta:
        ordering = ['-sale_date']
        verbose_name_plural = "Sales"


class Purchase(models.Model):
    owner           = models.ForeignKey(User, on_delete=models.CASCADE, related_name='purchases',
                                        null=True, blank=True)
    garment         = models.ForeignKey(Garment, on_delete=models.CASCADE, related_name='purchases')
    quantity_bought = models.IntegerField(help_text="Number of units purchased")
    purchase_price  = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price per unit in Rs")
    supplier_name   = models.CharField(max_length=200, blank=True, null=True)
    purchase_date   = models.DateTimeField(auto_now_add=True)

    def total_amount(self):
        return float(self.quantity_bought * self.purchase_price)

    def __str__(self):
        return f"Purchase - {self.garment.name} x {self.quantity_bought} on {self.purchase_date.strftime('%d %b %Y')}"

    class Meta:
        ordering = ['-purchase_date']
        verbose_name_plural = "Purchases"