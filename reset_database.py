#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import Category, Garment
from decimal import Decimal

print("\n" + "=" * 60)
print("DATABASE CLEANUP & RESET")
print("=" * 60 + "\n")

try:
    # Delete all garments first (due to FK constraint)
    deleted_g, _ = Garment.objects.all().delete()
    print(f"✓ Deleted {deleted_g} garments")
    
    # Delete ALL categories and start fresh
    deleted_c, _ = Category.objects.all().delete()
    print(f"✓ Deleted {deleted_c} categories (including broken ones)")
    
    # Verify clean state
    print(f"✓ Remaining categories: {Category.objects.count()}")
    
    print("\n" + "-" * 60)
    print("CREATING FRESH SAMPLE DATA")
    print("-" * 60 + "\n")
    
    # Create fresh categories
    categories_data = ['Men', 'Women', 'Kids', 'Casual', 'Formal']
    categories = {}
    
    for name in categories_data:
        cat = Category.objects.create(name=name)
        categories[name] = cat
        print(f"✓ Created: {cat.name} (ID: {cat.id})")
    
    print()
    
    # Now create garments
    garments_data = [
        ('Blue Denim Jeans', 'Men', 'M', 'Blue', 50, Decimal('1500')),
        ('Red T-Shirt', 'Men', 'L', 'Red', 75, Decimal('500')),
        ('Cotton Saree', 'Women', 'One Size', 'Navy', 30, Decimal('2500')),
        ('Floral Dress', 'Women', 'M', 'Pink', 45, Decimal('1200')),
        ('Kids Shirt', 'Kids', 'XS', 'Yellow', 60, Decimal('400')),
        ('Formal Shirt', 'Formal', 'L', 'White', 40, Decimal('1800')),
        ('Black Blazer', 'Casual', 'L', 'Black', 20, Decimal('3500')),
        ('Summer Shorts', 'Casual', 'M', 'Khaki', 55, Decimal('800')),
        ('Cotton Kurta', 'Women', 'S', 'Green', 35, Decimal('900')),
        ('Striped Polo', 'Men', 'XL', 'Navy', 25, Decimal('1100')),
    ]
    
    for name, cat_name, size, color, qty, price in garments_data:
        garment = Garment.objects.create(
            name=name,
            category=categories[cat_name],
            size=size,
            color=color,
            quantity=qty,
            price=price,
            supplier="Sample Supplier",
            description=f"Sample {name} for testing"
        )
        print(f"✓ Created: {name} ({size}, {color}) - Stock: {qty}")
    
    print("\n" + "=" * 60)
    print("✓ SETUP COMPLETE!")
    print(f"✓ Categories: {Category.objects.count()}")
    print(f"✓ Garments: {Garment.objects.count()}")
    print("=" * 60 + "\n")
    
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
