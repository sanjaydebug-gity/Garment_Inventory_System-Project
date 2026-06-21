#!/usr/bin/env python
"""
Create sample garment data for testing.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import Category, Garment
from decimal import Decimal

def create_sample_data():
    print("\n" + "=" * 60)
    print("CREATING SAMPLE GARMENT DATA")
    print("=" * 60 + "\n")
    
    try:
        # Create categories
        categories_data = [
            ('Men', 'Clothing for men'),
            ('Women', 'Clothing for women'),
            ('Kids', 'Clothing for children'),
            ('Casual', 'Casual wear'),
            ('Formal', 'Formal wear'),
        ]
        
        categories = {}
        for name, desc in categories_data:
            cat, created = Category.objects.get_or_create(name=name)
            categories[name] = cat
            status = "✓ Created" if created else "✓ Found"
            print(f"{status}: Category '{name}'")
        
        print()
        
        # Create garments
        garments_data = [
            ('Blue Denim Jeans', 'Men', 'M', 'Blue', 50, Decimal('1500'), 'Fashion Depot', 'Classic blue denim jeans'),
            ('Red T-Shirt', 'Men', 'L', 'Red', 75, Decimal('500'), 'Cotton King', 'Premium cotton red t-shirt'),
            ('Cotton Saree', 'Women', 'One Size', 'Navy', 30, Decimal('2500'), 'Tradition Inc', 'Traditional cotton saree'),
            ('Floral Dress', 'Women', 'M', 'Pink', 45, Decimal('1200'), 'Fashion Depot', 'Beautiful floral casual dress'),
            ('Kids Shirt', 'Kids', 'XS', 'Yellow', 60, Decimal('400'), 'Kids World', 'Comfortable kids shirt'),
            ('Formal Shirt', 'Formal', 'L', 'White', 40, Decimal('1800'), 'Formal Wear Co', 'Crisp white formal shirt'),
            ('Black Casual Blazer', 'Casual', 'L', 'Black', 20, Decimal('3500'), 'Style Hub', 'Elegant black blazer'),
            ('Summer shorts', 'Casual', 'M', 'Khaki', 55, Decimal('800'), 'Casual Wear', 'Comfortable summer shorts'),
            ('Cotton Kurta', 'Women', 'S', 'Green', 35, Decimal('900'), 'Indian Wear', 'Traditional cotton kurta'),
            ('Striped Polo', 'Men', 'XL', 'Navy', 25, Decimal('1100'), 'Polo Brand', 'Classic striped polo shirt'),
        ]
        
        for name, cat_name, size, color, qty, price, supplier, desc in garments_data:
            try:
                garment, created = Garment.objects.get_or_create(
                    name=name,
                    defaults={
                        'category': categories[cat_name],
                        'size': size,
                        'color': color,
                        'quantity': qty,
                        'price': price,
                        'supplier': supplier,
                        'description': desc,
                    }
                )
                status = "✓ Created" if created else "✓ Found"
                print(f"{status}: {name} ({size}, {color}) - Stock: {qty}")
            except Exception as e:
                print(f"✗ Error creating {name}: {e}")
        
        print("\n" + "=" * 60)
        print(f"✓ SAMPLE DATA CREATED!")
        print(f"✓ Total categories: {Category.objects.count()}")
        print(f"✓ Total garments: {Garment.objects.count()}")
        print("=" * 60 + "\n")
        
        return True
    
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = create_sample_data()
    sys.exit(0 if success else 1)
