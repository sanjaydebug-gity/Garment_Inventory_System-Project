#!/usr/bin/env python
"""
Script to clean up duplicate garments from the database.
Keeps the garment with the highest stock quantity for each unique name.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import Garment
from django.db.models import Q

def cleanup_duplicates():
    print("=" * 60)
    print("GARMENT DUPLICATE CLEANUP SCRIPT")
    print("=" * 60)
    
    try:
        # Get all garments and group them manually
        all_garments = list(Garment.objects.all().order_by('name', '-quantity', '-id'))
        
        if not all_garments:
            print("\n✓ No garments found in database!")
            return True
        
        # Group by name
        garment_by_name = {}
        for garment in all_garments:
            if garment.name not in garment_by_name:
                garment_by_name[garment.name] = []
            garment_by_name[garment.name].append(garment)
        
        # Find duplicates
        duplicates = {name: items for name, items in garment_by_name.items() if len(items) > 1}
        
        if not duplicates:
            print("\n✓ No duplicate garments found!")
            return True
        
        print(f"\n Found {len(duplicates)} garment names with duplicates:\n")
        
        total_deleted = 0
        
        for name, garments in sorted(duplicates.items()):
            print(f"  • {name}: {len(garments)} copies")
            
            # Keep the one with most stock (already sorted by -quantity)
            keep = garments[0]
            delete_list = garments[1:]
            
            print(f"    → Keeping: {keep} (Stock: {keep.quantity})")
            
            # Merge stock from other copies
            total_extra_stock = sum(g.quantity for g in delete_list)
            if total_extra_stock > 0:
                keep.quantity += total_extra_stock
                keep.save()
                print(f"    → Added {total_extra_stock} units from other copies")
            
            # Delete duplicates
            for dup in delete_list:
                dup.delete()
                total_deleted += 1
                print(f"    → Deleted: {dup}")
            
            print()
        
        print("=" * 60)
        print(f"✓ CLEANUP COMPLETE!")
        print(f"✓ Total duplicates removed: {total_deleted}")
        print(f"✓ Remaining unique garments: {Garment.objects.count()}")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = cleanup_duplicates()
    sys.exit(0 if success else 1)
