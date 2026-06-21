#!/usr/bin/env python
"""Simple script to create garments without deleting existing data."""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import Category, Garment
from decimal import Decimal

print("\n" + "=" * 60)
print("CREATING SAMPLE GARMENT DATA")
print("=" * 60 + "\n")

try:
    # Create/get categories
    categories_data = ['Casual Wear', 'Formal Wear', 'Party Wear', 'Sports Wear', 'Traditional']
    categories = {}
    
    for name in categories_data:
        try:
            # Use get_or_create to avoid duplicates
            cat, created = Category.objects.get_or_create(name=name)
            if cat.id:  # Only count if it has a valid ID
                categories[name] = cat
                status = "✓ Created" if created else "✓ Found"
                print(f"{status}: {cat.name}")
        except Exception as e:
            print(f"⚠ Skipping {name}: {e}")
    
    print()
    
    if not categories:
        # Create them fresh
        for name in categories_data:
            cat = Category.objects.create(name=name)
            categories[name] = cat
            print(f"✓ Created fresh: {cat.name}")
    
    print("\n" + "-" * 60)
    
    # Create garments
    garments_data = [
        ('Black Denim Jeans', 'Casual Wear', 'L', 'Black', 50, Decimal('1500')),
        ('White Cotton Shirt', 'Casual Wear', 'M', 'White', 75, Decimal('500')),
        ('Blue Saree', 'Traditional', 'One Size', 'Blue', 30, Decimal('2500')),
        ('Red Evening Dress', 'Party Wear', 'S', 'Red', 45, Decimal('3200')),
        ('Sport T-Shirt', 'Sports Wear', 'L', 'Green', 60, Decimal('400')),
        ('Formal White Shirt', 'Formal Wear', 'XL', 'White', 40, Decimal('1800')),
        ('Casual Blazer', 'Casual Wear', 'M', 'Navy', 20, Decimal('3500')),
        ('Summer Shorts', 'Casual Wear', 'M', 'Beige', 55, Decimal('800')),
        ('Traditional Kurta', 'Traditional', 'L', 'Gold', 35, Decimal('1200')),
        ('Sports Jersey', 'Sports Wear', 'M', 'Orange', 25, Decimal('600')),
    ]
    
    created_count = 0
    for name, cat_name, size, color, qty, price in garments_data:
        try:
            # Check if already exists
            if Garment.objects.filter(name=name).exists():
                print(f"⊲ Already exists: {name}")
                continue
            
            cat = categories.get(cat_name)
            if not cat:
                print(f"✗ Skipping {name}: No valid category for {cat_name}")
                continue
            
            garment = Garment.objects.create(
                name=name,
                category=cat,
                size=size,
                color=color,
                quantity=qty,
                price=price,
                supplier="Sample Supplier",
                description=f"{name} - Perfect for every occasion"
            )
            print(f"✓ Created: {name} ({size}, {color}) - Stock: {qty}")
            created_count += 1
        except Exception as e:
            print(f"✗ Error with {name}: {e}")
    
    print("\n" + "=" * 60)
    print(f"✓ SETUP COMPLETE!")
    print(f"✓ Categories: {len([c for c in categories.values() if c.id])}")  
    print(f"✓ Garments created: {created_count}")
    print(f"✓ Total garments now: {Garment.objects.count()}")
    print("=" * 60 + "\n")
    
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
