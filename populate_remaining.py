import os
import urllib.request
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garment_web.settings')
django.setup()
from inventory.models import Garment

opener = urllib.request.build_opener()
opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
urllib.request.install_opener(opener)
media_dir = os.path.join(os.path.dirname(__file__), 'media', 'garments')

fixed_urls = {
    4: 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=800&auto=format&fit=crop&q=80',  # White Shirt
    6: 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=800&auto=format&fit=crop&q=80',  # Blue Jeans
    13: 'https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?w=800&auto=format&fit=crop&q=80', # Silk Saree
    28: 'https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=800&auto=format&fit=crop&q=80', # Silk Lehenga
    29: 'https://images.unsplash.com/photo-1597983073493-88cd35cf93b0?w=800&auto=format&fit=crop&q=80', # Gold Ethnic
    44: 'https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=800&auto=format&fit=crop&q=80', # Angrakha Kurta
    54: 'https://images.unsplash.com/photo-1542272454315-4c01d7abdf4a?w=800&auto=format&fit=crop&q=80', # Blue Jeans Male
}

for gid, url in fixed_urls.items():
    g = Garment.objects.get(id=gid)
    slug = g.name.lower().replace(" ", "_")
    fn = f"garment_{gid}_{slug}.jpg"
    fp = os.path.join(media_dir, fn)
    try:
        urllib.request.urlretrieve(url, fp)
        g.image = f"garments/{fn}"
        g.save()
        print(f"[OK] ID {gid}: {g.name}")
    except Exception as e:
        print(f"[FAIL] ID {gid}: {e}")

missing = Garment.objects.filter(image="").count()
null_img = Garment.objects.filter(image__isnull=True).count()
print(f"Total garments without image: {missing + null_img}")
