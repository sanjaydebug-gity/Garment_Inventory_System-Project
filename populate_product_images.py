import os
import sys
import urllib.request
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from inventory.models import Garment

# Curated high-resolution fashion photography URLs from Unsplash CDN
# Tailored to match garment category, color, material, and type
IMAGE_MAP = {
    # T-Shirts
    1: 'https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=800&auto=format&fit=crop&q=80',   # Blue Cotton T-Shirt
    2: 'https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=800&auto=format&fit=crop&q=80',   # White Plain T-Shirt
    3: 'https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=800&auto=format&fit=crop&q=80',   # Black Casual T-Shirt
    
    # Shirts
    4: 'https://images.unsplash.com/photo-1620012253295-c15c429fcc71?w=800&auto=format&fit=crop&q=80',   # Formal White Shirt
    5: 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=800&auto=format&fit=crop&q=80',   # Casual Blue Shirt
    
    # Jeans
    6: 'https://images.unsplash.com/photo-1542272604-780c96856592?w=800&auto=format&fit=crop&q=80',   # Blue Denim Jeans
    7: 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=800&auto=format&fit=crop&q=80',   # Black Slim Jeans
    
    # Pants
    8: 'https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=800&auto=format&fit=crop&q=80',   # Casual Cotton Pants Khaki
    9: 'https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=800&auto=format&fit=crop&q=80',   # Formal Trousers Black
    
    # Kurta & Ethnic Wear
    10: 'https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=800&auto=format&fit=crop&q=80',  # Traditional Cotton Kurta Red
    11: 'https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=800&auto=format&fit=crop&q=80',  # Designer Kurta Blue
    
    # Sarees
    12: 'https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?w=800&auto=format&fit=crop&q=80',  # Cotton Saree Green
    13: 'https://images.unsplash.com/photo-1610030469668-932d5e23eb01?w=800&auto=format&fit=crop&q=80',  # Silk Blend Saree Maroon
    
    # Sports Wear
    14: 'https://images.unsplash.com/photo-1517838277536-f5f99be501cd?w=800&auto=format&fit=crop&q=80',  # Blue Sports T-Shirt
    15: 'https://images.unsplash.com/photo-1539185441755-769473a23570?w=800&auto=format&fit=crop&q=80',  # Athletic Shorts Black
    
    # Suits & Blazers
    16: 'https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=800&auto=format&fit=crop&q=80',  # Business Suit Black
    17: 'https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=800&auto=format&fit=crop&q=80',  # Formal Blazer Navy
    
    # Hoodies & Sweatshirts
    18: 'https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=800&auto=format&fit=crop&q=80',  # Premium Black Hoodie
    19: 'https://images.unsplash.com/photo-1578587018452-892bacefd3f2?w=800&auto=format&fit=crop&q=80',  # Grey Comfort Sweatshirt
    20: 'https://images.unsplash.com/photo-1509967419530-da38b4704bc6?w=800&auto=format&fit=crop&q=80',  # Navy Zip Hoodie
    
    # Dresses
    21: 'https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=800&auto=format&fit=crop&q=80',  # Elegant Black Dress
    22: 'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=800&auto=format&fit=crop&q=80',  # Summer Casual Dress Floral
    23: 'https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=800&auto=format&fit=crop&q=80',  # Evening Gown Red
    
    # Skirts
    24: 'https://images.unsplash.com/photo-1583496661160-fb5886a0aaaa?w=800&auto=format&fit=crop&q=80',  # Casual Denim Skirt Blue
    25: 'https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=800&auto=format&fit=crop&q=80',  # Formal A-Line Skirt Black
    26: 'https://images.unsplash.com/photo-1509631179647-0177331693ae?w=800&auto=format&fit=crop&q=80',  # Printed Midi Skirt
    
    # Lehenga
    27: 'https://images.unsplash.com/photo-1583391733975-0453531b212f?w=800&auto=format&fit=crop&q=80',  # Traditional Red Lehenga
    28: 'https://images.unsplash.com/photo-1610030469800-47b864a938c5?w=800&auto=format&fit=crop&q=80',  # Silk Lehenga Maroon
    29: 'https://images.unsplash.com/photo-1610030469956-621e84df9a4e?w=800&auto=format&fit=crop&q=80',  # Designer Gold Lehenga
    
    # Shawls & Wraps
    30: 'https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=800&auto=format&fit=crop&q=80',  # Silk Shawl Black
    31: 'https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=800&auto=format&fit=crop&q=80',  # Cotton Wrap Beige
    32: 'https://images.unsplash.com/photo-1598033129183-c4f50c736f10?w=800&auto=format&fit=crop&q=80',  # Embroidered Shawl Purple
    
    # Accessories
    33: 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&auto=format&fit=crop&q=80',  # Designer Belt Black
    34: 'https://images.unsplash.com/photo-1589756823695-278bc923f962?w=800&auto=format&fit=crop&q=80',  # Silk Tie Navy
    35: 'https://images.unsplash.com/photo-1627123424574-724758594e93?w=800&auto=format&fit=crop&q=80',  # Leather Wallet Brown
    
    # Blazers
    36: 'https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=800&auto=format&fit=crop&q=80',  # Formal Black Blazer
    37: 'https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=800&auto=format&fit=crop&q=80',  # Business Navy Blazer
    38: 'https://images.unsplash.com/photo-1598808503746-f34c53b9323e?w=800&auto=format&fit=crop&q=80',  # Casual Brown Blazer
    
    # Activewear
    39: 'https://images.unsplash.com/photo-1517838277536-f5f99be501cd?w=800&auto=format&fit=crop&q=80',  # Running Track Pants
    40: 'https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=800&auto=format&fit=crop&q=80',  # Yoga Leggings Black
    41: 'https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=800&auto=format&fit=crop&q=80',  # Gym T-Shirt Grey
    
    # Ethnic Wear
    42: 'https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=800&auto=format&fit=crop&q=80',  # Traditional Dhoti White
    43: 'https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=800&auto=format&fit=crop&q=80',  # Punjabi Suit Red
    44: 'https://images.unsplash.com/photo-1610030469668-932d5e23eb01?w=800&auto=format&fit=crop&q=80',  # Angrakha Kurta Blue
    
    # Wedding Collection
    45: 'https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?w=800&auto=format&fit=crop&q=80',  # Bridal Saree Red
    46: 'https://images.unsplash.com/photo-1597983073493-88cd35cf93b0?w=800&auto=format&fit=crop&q=80',  # Wedding Sherwani Gold
    47: 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=800&auto=format&fit=crop&q=80',  # Bridesmaid Dress Peach
    
    # Designer Collection
    48: 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=800&auto=format&fit=crop&q=80',  # Limited Edition Shirt White
    49: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=800&auto=format&fit=crop&q=80',  # Haute Couture Top Black
    50: 'https://images.unsplash.com/photo-1479064555552-3ef4979f8908?w=800&auto=format&fit=crop&q=80',  # Signature Pant Charcoal
    
    # Streetwear / Men
    51: 'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800&auto=format&fit=crop&q=80',  # baggy purple with black
    52: 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=800&auto=format&fit=crop&q=80',  # tored jean blue with black
    53: 'https://images.unsplash.com/photo-1551854838-212c50b4c184?w=800&auto=format&fit=crop&q=80',  # baggy torned white-black
    54: 'https://images.unsplash.com/photo-1542272604-780c96856592?w=800&auto=format&fit=crop&q=80',  # Blue Jeans Male
    55: 'https://images.unsplash.com/photo-1592878904946-b3cd8ae243d0?w=800&auto=format&fit=crop&q=80',  # Red Stone Blazer Red
}


def populate():
    media_dir = os.path.join(os.path.dirname(__file__), 'media', 'garments')
    os.makedirs(media_dir, exist_ok=True)
    
    # Header for urllib requests
    opener = urllib.request.build_opener()
    opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
    urllib.request.install_opener(opener)

    updated_count = 0
    garments = Garment.objects.all().order_by('id')

    for garment in garments:
        image_url = IMAGE_MAP.get(garment.id)
        if not image_url:
            # Fallback category-based match
            image_url = 'https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?w=800&auto=format&fit=crop&q=80'
            
        filename = f"garment_{garment.id}_{garment.name.lower().replace(' ', '_')}.jpg"
        filepath = os.path.join(media_dir, filename)

        try:
            print(f"Downloading image for [{garment.id}] {garment.name}...")
            urllib.request.urlretrieve(image_url, filepath)
            garment.image = f"garments/{filename}"
            garment.save()
            updated_count += 1
            print(f"  [OK] Saved to {filepath} and updated database.")
        except Exception as e:
            print(f"  [FAIL] Failed for {garment.name}: {e}")

    print(f"\nSuccessfully populated images for {updated_count}/{garments.count()} garments!")


if __name__ == '__main__':
    populate()
