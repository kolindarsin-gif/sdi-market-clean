#!/usr/bin/env python
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.append('.')
django.setup()

from marketplace.models import CustomUser

try:
    admin_user = CustomUser.objects.get(username='admin')
    print(f'Solde actuel de admin: ${admin_user.wallet_balance}')
    admin_user.wallet_balance = 200.00
    admin_user.save()
    print(f'Nouveau solde: ${admin_user.wallet_balance}')
except CustomUser.DoesNotExist:
    print('Utilisateur admin non trouvé')
except Exception as e:
    print(f'Erreur: {e}')