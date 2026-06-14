#!/usr/bin/env python
import os
import sys
import django

# Setup Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sdi_market'))

django.setup()

from django.contrib.auth.models import User

try:
    u = User.objects.create_user(username='testuser2', password='testpass123', email='test@test.com')
    print(f'✅ Utilisateur créé: {u.username}')
except Exception as e:
    print(f'Erreur: {str(e)}')
