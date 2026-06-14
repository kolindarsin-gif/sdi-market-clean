#!/usr/bin/env python
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.append('sdi_market')
django.setup()

from django.contrib.auth.models import User
from marketplace.models import Order, DeliveryAssignment, Shop, Product

def create_test_order():
    print("=== CRÉATION D'UNE COMMANDE DE TEST ===")

    # Récupérer l'utilisateur créé
    try:
        buyer = User.objects.get(username='testbuyer')
        print(f"✓ Acheteur trouvé: {buyer.username}")
    except User.DoesNotExist:
        print("✗ Acheteur 'testbuyer' non trouvé")
        return

    # Créer un vendeur et une boutique
    seller, created = User.objects.get_or_create(
        username='testseller',
        defaults={
            'email': 'seller@test.com',
            'is_seller': True
        }
    )
    if created:
        seller.set_password('TestPass123!')
        seller.save()
        print("✓ Vendeur créé")

    shop, created = Shop.objects.get_or_create(
        owner=seller,
        defaults={'name': 'Test Shop'}
    )
    if created:
        print("✓ Boutique créée")

    # Créer un produit
    product, created = Product.objects.get_or_create(
        name='Test Product',
        shop=shop,
        defaults={
            'description': 'A test product for delivery confirmation',
            'price_ht': 100.00
        }
    )
    if created:
        print("✓ Produit créé")

    # Créer un livreur
    driver, created = User.objects.get_or_create(
        username='testdriver',
        defaults={
            'email': 'driver@test.com',
            'is_delivery_agent': True
        }
    )
    if created:
        driver.set_password('TestPass123!')
        driver.save()
        print("✓ Livreur créé")

    # Créer une commande
    order, created = Order.objects.get_or_create(
        buyer=buyer,
        total_amount=100.00,
        defaults={
            'delivery_address': buyer.profile.address if hasattr(buyer, 'profile') else 'Test Address 123',
            'status': 'ready_for_buyer_confirmation'
        }
    )
    if created:
        print("✓ Commande créée")

    # Créer une assignation de livraison
    assignment, created = DeliveryAssignment.objects.get_or_create(
        order=order,
        driver=driver,
        defaults={'status': 'assigned'}
    )
    if created:
        print("✓ Assignation de livraison créée")

    print("
=== RÉSUMÉ ===")
    print(f"Commande ID: {order.id}")
    print(f"Assignation ID: {assignment.id}")
    print(f"Acheteur: {buyer.username}")
    print(f"Livreur: {driver.username}")

if __name__ == '__main__':
    create_test_order()