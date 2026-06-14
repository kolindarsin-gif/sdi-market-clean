#!/usr/bin/env python
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.append('sdi_market')
django.setup()

from django.contrib.auth.models import User

def create_admin():
    print("=== CRÉATION D'UN SUPERUTILISATEUR ===")

    if User.objects.filter(username='admin').exists():
        print("✓ Superutilisateur 'admin' existe déjà")
        admin = User.objects.get(username='admin')
    else:
        admin = User.objects.create_superuser('admin', 'admin@test.com', 'admin123')
        print("✓ Superutilisateur 'admin' créé")

    admin.is_staff = True
    admin.is_superuser = True
    admin.save()

    print(f"Nom d'utilisateur: admin")
    print(f"Mot de passe: admin123")

if __name__ == '__main__':
    create_admin()