#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import DeliveryAssignment

# Mettre à jour les assignations existantes avec les coordonnées des vendeurs
assignments = DeliveryAssignment.objects.filter(seller_lat__isnull=True)

for assignment in assignments:
    # Récupérer les coordonnées du vendeur depuis sa boutique
    if assignment.order.items.exists():
        shop = assignment.order.items.first().product.shop
        assignment.seller_lat = shop.latitude
        assignment.seller_lng = shop.longitude
        assignment.save()
        print(f"✅ Assignment {assignment.id}: seller_lat={assignment.seller_lat}, seller_lng={assignment.seller_lng}")

print(f"\n🎉 {assignments.count()} assignations mises à jour!")
