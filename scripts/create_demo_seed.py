"""
Script de génération de données de démonstration pour SDI Store.
Usage (depuis la racine du projet):
    python scripts/create_demo_seed.py

Ce script appelle l'ORM Django pour créer des utilisateurs, boutiques et produits.
"""
import os
import django
from django.contrib.auth.hashers import make_password

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import User, Product, Shop

def run():
    print('Création des comptes démo...')
    if not User.objects.filter(email='demo@buyer.local').exists():
        User.objects.create(
            email='demo@buyer.local',
            username='demo_buyer',
            password=make_password('demo1234'),
            is_active=True
        )
    if not User.objects.filter(email='seller@demo.local').exists():
        seller = User.objects.create(
            email='seller@demo.local',
            username='demo_seller',
            password=make_password('demo1234'),
            is_active=True
        )
        Shop.objects.get_or_create(owner=seller, defaults={'name':'Demo Shop'})

    print('Création de produits démo...')
    seller = User.objects.filter(username='demo_seller').first()
    shop = Shop.objects.filter(owner=seller).first()
    if shop:
        for i in range(1,6):
            Product.objects.get_or_create(
                sku=f'DEMO-{i}',
                defaults={
                    'name': f'Produit Démo {i}',
                    'price': 10 * i,
                    'quantity': 50,
                    'shop': shop,
                }
            )

    print('Données de démonstration ajoutées.')

if __name__ == '__main__':
    run()
