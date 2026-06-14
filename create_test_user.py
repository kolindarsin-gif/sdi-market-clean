import os
import sys
import django

# Configuration Django
sys.path.insert(0, 'sdi_market')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import User
from django.contrib.auth.hashers import make_password

# Créer un utilisateur de test
try:
    user = User.objects.create(
        username='testgps',
        email='testgps@example.com',
        password=make_password('test123'),
        role='buyer_seller'
    )
    print(f'Utilisateur cree: {user.username} / test123')
except Exception as e:
    print(f'Erreur: {e}')