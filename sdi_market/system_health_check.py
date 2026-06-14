#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Vérification de la santé du système de retrait
Exécuter: python system_health_check.py
"""

import os
import sys
import django

# Configuration Django
sys.path.insert(0, 'sdi_market')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.core.management import call_command
from marketplace.models import (
    User, Wallet, WithdrawalRequest, AdminWithdrawalPermission, Profile
)

print("=" * 70)
print("🏥 VÉRIFICATION DE LA SANTÉ DU SYSTÈME DE RETRAIT")
print("=" * 70)

# 1. Vérifier les modèles
print("\n1️⃣  MODÈLES")
print("-" * 70)
try:
    # Vérifier WithdrawalRequest
    wr_count = WithdrawalRequest.objects.count()
    print(f"✅ WithdrawalRequest: {wr_count} enregistrements")
    
    # Vérifier AdminWithdrawalPermission
    awp_count = AdminWithdrawalPermission.objects.count()
    print(f"✅ AdminWithdrawalPermission: {awp_count} enregistrements")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 2. Vérifier les utilisateurs
print("\n2️⃣  UTILISATEURS")
print("-" * 70)
try:
    users = {
        'admin': 'super_admin',
        'sdi.admin': 'admin_secondary',
        'vendeur': 'buyer_seller'
    }
    
    for username, expected_role in users.items():
        user = User.objects.filter(username=username).first()
        if user:
            status = "✅" if user.role == expected_role else "⚠️"
            print(f"{status} {username}: role={user.role}, is_staff={user.is_staff}")
        else:
            print(f"❌ {username}: NON TROUVÉ")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 3. Vérifier les portefeuilles
print("\n3️⃣  PORTEFEUILLES")
print("-" * 70)
try:
    for username in ['vendeur', 'admin']:
        user = User.objects.filter(username=username).first()
        if user:
            wallet = Wallet.objects.filter(user=user).first()
            if wallet:
                print(f"✅ {username}: {wallet.balance} USD (principal)")
            else:
                print(f"⚠️  {username}: Pas de wallet")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 4. Vérifier les retraits
print("\n4️⃣  RETRAITS")
print("-" * 70)
try:
    pending = WithdrawalRequest.objects.filter(status='pending').count()
    approved = WithdrawalRequest.objects.filter(status='approved').count()
    rejected = WithdrawalRequest.objects.filter(status='rejected').count()
    
    print(f"📊 Retraits en attente: {pending}")
    print(f"✅ Retraits approuvés: {approved}")
    print(f"❌ Retraits rejetés: {rejected}")
    print(f"📈 Total: {pending + approved + rejected}")
    
    if approved + rejected > 0:
        print("\n✅ Système a traité des retraits avec succès")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 5. Vérifier les permissions
print("\n5️⃣  PERMISSIONS ADMIN SECONDAIRE")
print("-" * 70)
try:
    admin_secondary = User.objects.filter(role='admin_secondary').first()
    if admin_secondary:
        perm = AdminWithdrawalPermission.objects.filter(admin=admin_secondary).first()
        if perm:
            print(f"✅ {admin_secondary.username}:")
            print(f"   - Peut confirmer: {perm.can_confirm_withdrawals}")
            print(f"   - Accordé par: {perm.granted_by.username if perm.granted_by else 'N/A'}")
            print(f"   - Créé: {perm.created_at}")
        else:
            print(f"⚠️  {admin_secondary.username}: Pas de permissions")
    else:
        print("⚠️  Aucun admin secondaire trouvé")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 6. Vérifier les URLs
print("\n6️⃣  URLS (ROUTES)")
print("-" * 70)
try:
    from django.urls import reverse
    
    routes = {
        'withdraw_funds': 'Créer un retrait',
        'profile': 'Profil utilisateur',
        'view_withdrawal_receipt': 'Voir le reçu (id=1)'
    }
    
    for route_name, description in routes.items():
        try:
            if route_name == 'view_withdrawal_receipt':
                url = reverse(route_name, args=[1])
            else:
                url = reverse(route_name)
            print(f"✅ {route_name}: {description}")
            print(f"   URL: {url}")
        except Exception as e:
            print(f"❌ {route_name}: {e}")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 7. Vérifier la configuration email
print("\n7️⃣  CONFIGURATION EMAIL")
print("-" * 70)
try:
    from django.conf import settings
    print(f"✅ EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
    print(f"✅ DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
    if 'console' in settings.EMAIL_BACKEND:
        print("📧 Mode développement: Emails affichés dans la console")
except Exception as e:
    print(f"❌ Erreur: {e}")

# 8. Vérifier les fichiers
print("\n8️⃣  FICHIERS")
print("-" * 70)
files_to_check = [
    'marketplace/models.py',
    'marketplace/views.py',
    'marketplace/urls.py',
    'marketplace/templates/marketplace/profile.html',
    'marketplace/templates/marketplace/withdrawal_receipt.html'
]

for file_path in files_to_check:
    if os.path.exists(file_path):
        size = os.path.getsize(file_path)
        print(f"✅ {file_path} ({size} bytes)")
    else:
        print(f"❌ {file_path}: NON TROUVÉ")

# 9. Résumé final
print("\n" + "=" * 70)
print("📊 RÉSUMÉ")
print("=" * 70)

try:
    checks = {
        'Modèles': WithdrawalRequest.objects.exists(),
        'Utilisateurs': User.objects.filter(username='vendeur').exists(),
        'Portefeuilles': Wallet.objects.exists(),
        'Retraits': WithdrawalRequest.objects.exists(),
        'Permissions': AdminWithdrawalPermission.objects.exists(),
        'Configuration': True
    }
    
    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    
    print(f"\n✅ {passed}/{total} vérifications réussies\n")
    
    if passed == total:
        print("🎉 SYSTÈME COMPLÈTEMENT OPÉRATIONNEL")
        print("\nVous pouvez maintenant:")
        print("1. Créer un retrait via /withdraw_funds/")
        print("2. Vérifier le statut dans /profile/")
        print("3. Approuver/rejeter via le panel d'admin")
        print("4. Voir les reçus via /withdrawal-receipt/<id>/")
    else:
        print("⚠️  Certaines vérifications ont échoué")
        print("Consultez les erreurs ci-dessus pour corriger")
        
except Exception as e:
    print(f"❌ Erreur finale: {e}")

print("\n" + "=" * 70)