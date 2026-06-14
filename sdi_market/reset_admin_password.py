#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import User

try:
    admin = User.objects.get(username='admin')
    admin.set_password('admin123')
    admin.save()
    
    # Vérifier que c'est bien enregistré
    admin_check = User.objects.get(username='admin')
    is_valid = admin_check.check_password('admin123')
    
    print(f'✓ Mot de passe réinitialisé pour admin')
    print(f'✓ Vérification du mot de passe: {is_valid}')
    print(f'✓ Compte actif: {admin_check.is_active}')
    print(f'✓ Admin: {admin_check.is_staff}')
    print(f'✓ Superuser: {admin_check.is_superuser}')
    print(f'\nIdentifiants de connexion:')
    print(f'  Nom d\'utilisateur: admin')
    print(f'  Mot de passe: admin123')
except User.DoesNotExist:
    print('✗ Compte admin introuvable')
except Exception as e:
    print(f'✗ Erreur: {e}')
