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

def create_test_data():
    print("=== CRÉATION DES DONNÉES DE TEST ===")

    # Créer un superutilisateur
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser('admin', 'admin@test.com', 'admin123')
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()
        print("✓ Superutilisateur 'admin' créé")

    # Créer un acheteur
    if not User.objects.filter(username='testbuyer').exists():
        buyer = User.objects.create_user('testbuyer', 'buyer@test.com', 'password123')
        buyer.is_buyer = True
        buyer.save()
        print("✓ Acheteur 'testbuyer' créé")

    # Créer un livreur
    if not User.objects.filter(username='testdriver').exists():
        driver = User.objects.create_user('testdriver', 'driver@test.com', 'password123')
        driver.is_delivery_agent = True
        driver.save()
        print("✓ Livreur 'testdriver' créé")

    # Créer un vendeur
    if not User.objects.filter(username='testseller').exists():
        seller = User.objects.create_user('testseller', 'seller@test.com', 'password123')
        seller.is_seller = True
        seller.save()
        print("✓ Vendeur 'testseller' créé")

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

    # Créer une commande
    order, created = Order.objects.get_or_create(
        buyer=buyer,
        total_amount=100.00,
        defaults={
            'delivery_address': 'Test Address 123',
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
    print(f"Acheteur: {buyer.username} (mot de passe: password123)")
    print(f"Livreur: {driver.username} (mot de passe: password123)")
    print(f"Admin: admin (mot de passe: admin123)")

if __name__ == '__main__':
    create_test_data()