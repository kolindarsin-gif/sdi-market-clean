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

def create_test_order_data():
    print("=== CRÉATION DES DONNÉES DE TEST ===")

    # Récupérer ou créer l'utilisateur testbuyer
    buyer, created = User.objects.get_or_create(
        username='testbuyer',
        defaults={
            'email': 'buyer@test.com',
            'first_name': 'Jean',
            'last_name': 'Dupont'
        }
    )
    if created:
        buyer.set_password('TestPass123!')
        buyer.save()
        print("✓ Acheteur testbuyer créé")

    # Créer un vendeur
    seller, created = User.objects.get_or_create(
        username='testseller',
        defaults={
            'email': 'seller@test.com',
            'first_name': 'Test',
            'last_name': 'Seller',
            'is_seller': True
        }
    )
    if created:
        seller.set_password('TestPass123!')
        seller.save()
        print("✓ Vendeur testseller créé")

    # Créer une boutique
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
            'first_name': 'Test',
            'last_name': 'Driver',
            'is_delivery_agent': True
        }
    )
    if created:
        driver.set_password('TestPass123!')
        driver.save()
        print("✓ Livreur testdriver créé")

    # Créer une commande
    order, created = Order.objects.get_or_create(
        buyer=buyer,
        total_amount=100.00,
        defaults={
            'delivery_address': '123 Rue Test, Port-au-Prince',
            'status': 'ready_for_buyer_confirmation'
        }
    )
    if created:
        print("✓ Commande créée")
    else:
        print("✓ Commande existait déjà")

    # Créer une assignation de livraison
    assignment, created = DeliveryAssignment.objects.get_or_create(
        order=order,
        driver=driver,
        defaults={'status': 'assigned'}
    )
    if created:
        print("✓ Assignation de livraison créée")
    else:
        print("✓ Assignation existait déjà")

    print("
=== DONNÉES DE TEST CRÉÉES ===")
    print(f"Commande ID: {order.id}")
    print(f"Assignation ID: {assignment.id}")
    print(f"Acheteur: {buyer.username} (mot de passe: TestPass123!)")
    print(f"Livreur: {driver.username} (mot de passe: TestPass123!)")
    print(f"Vendeur: {seller.username} (mot de passe: TestPass123!)")

if __name__ == '__main__':
    create_test_order_data()