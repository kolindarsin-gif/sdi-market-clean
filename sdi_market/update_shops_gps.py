#!/usr/bin/env python
import os
import django
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import Shop

# Coordonnées de Port-au-Prince, Haïti (centre)
base_lat = Decimal('18.5944')
base_lng = Decimal('-72.2957')

shops = Shop.objects.all()
count = 0

for i, shop in enumerate(shops):
    # Ajouter des variations pour chaque boutique
    shop.latitude = base_lat + Decimal(str(i * 0.01))
    shop.longitude = base_lng + Decimal(str(i * 0.01))
    shop.save()
    print(f"✅ Updated Shop {shop.id}: {shop.name} -> lat: {shop.latitude}, lng: {shop.longitude}")
    count += 1

print(f"\n🎉 {count} boutiques mises à jour avec les coordonnées GPS!")
