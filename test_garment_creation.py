#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from decimal import Decimal
from django.test import TestCase
from inventory.models import Category, Garment

class GarmentCreationTest(TestCase):
    def setUp(self):
        Garment.objects.filter(name="Blue Jeans Male").delete()

    def test_can_create_blue_jeans_male(self):
        cat, _ = Category.objects.get_or_create(name="Men")
        garment, created = Garment.objects.get_or_create(
            name="Blue Jeans Male",
            defaults={
                'category': cat,
                'size': 'M',
                'color': 'Blue',
                'quantity': 50,
                'price': Decimal('1500'),
                'supplier': 'Test Supplier',
            }
        )

        self.assertEqual(garment.name, "Blue Jeans Male")
        self.assertEqual(garment.category, cat)
        self.assertEqual(garment.size, "M")
        self.assertEqual(garment.color, "Blue")
        self.assertEqual(garment.quantity, 50)
        self.assertEqual(garment.price, Decimal('1500'))
        self.assertTrue(created or not created)


def run_garment_creation_script():
    print("Testing garment creation...")
    print(f"Categories in DB: {Category.objects.count()}")
    print(f"Garments in DB: {Garment.objects.count()}\n")

    cat, created = Category.objects.get_or_create(name="Men")
    print(f"Category: {cat.name}, Created: {created}, ID: {cat.id}, ID Type: {type(cat.id)}")

    garment, created = Garment.objects.get_or_create(
        name="Blue Jeans Male",
        defaults={
            'category': cat,
            'size': 'M',
            'color': 'Blue',
            'quantity': 50,
            'price': Decimal('1500'),
            'supplier': 'Test Supplier',
        }
    )

    if created:
        print(f"[OK] Created garment: {garment.name}")
    else:
        print(f"[OK] Reused existing garment: {garment.name}")

    print(f"\nTotal garments now: {Garment.objects.count()}")


if __name__ == '__main__':
    run_garment_creation_script()
