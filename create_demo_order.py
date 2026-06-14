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

def create_test_order_for_user():
    print("=== CRÉATION D'UNE COMMANDE DE TEST POUR testbuyer ===")

    # Récupérer l'utilisateur
    try:
        buyer = User.objects.get(username='testbuyer')
        print(f"✓ Acheteur trouvé: {buyer.username}")
    except User.DoesNotExist:
        print("✗ Acheteur 'testbuyer' non trouvé")
        return

    # Créer un vendeur
    seller, created = User.objects.get_or_create(
        username='demo_seller',
        defaults={
            'email': 'seller@demo.com',
            'first_name': 'Demo',
            'last_name': 'Seller',
            'is_seller': True
        }
    )
    if created:
        seller.set_password('DemoPass123!')
        seller.save()
        print("✓ Vendeur démo créé")

    # Créer une boutique
    shop, created = Shop.objects.get_or_create(
        owner=seller,
        defaults={'name': 'Boutique Démo'}
    )
    if created:
        print("✓ Boutique créée")

    # Créer un produit
    product, created = Product.objects.get_or_create(
        name='Smartphone Test',
        shop=shop,
        defaults={
            'description': 'Un smartphone de test pour démonstration',
            'price_ht': 150.00
        }
    )
    if created:
        print("✓ Produit créé")

    # Créer un livreur
    driver, created = User.objects.get_or_create(
        username='demo_driver',
        defaults={
            'email': 'driver@demo.com',
            'first_name': 'Demo',
            'last_name': 'Driver',
            'is_delivery_agent': True
        }
    )
    if created:
        driver.set_password('DemoPass123!')
        driver.save()
        print("✓ Livreur démo créé")

    # Créer une commande
    order, created = Order.objects.get_or_create(
        buyer=buyer,
        total_amount=150.00,
        defaults={
            'delivery_address': '123 Rue de Test, Port-au-Prince',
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
=== RÉSUMÉ ===")
    print(f"Commande ID: {order.id}")
    print(f"Assignation ID: {assignment.id}")
    print(f"Acheteur: {buyer.username}")
    print(f"Livreur: {driver.username}")
    print(f"Produit: {product.name}")
    print(f"Montant: {order.total_amount} HTG")

if __name__ == '__main__':
    create_test_order_for_user()