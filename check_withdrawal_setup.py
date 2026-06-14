import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import User, Profile, Wallet

print("\n=== VÉRIFICATION DE LA CONFIGURATION DE RETRAIT ===\n")

users = User.objects.all()
print(f"Nombre total d'utilisateurs: {users.count()}\n")

for user in users[:10]:
    profile = Profile.objects.filter(user=user).first()
    wallet = Wallet.objects.filter(user=user).first()
    
    print(f"Utilisateur: {user.username}")
    print(f"  - security_pin configuré: {bool(user.security_pin)}")
    print(f"  - otp_code configuré: {bool(user.otp_code)}")
    print(f"  - withdrawal_pin (Profile): {profile.withdrawal_pin if profile else 'Profile inexistant'}")
    print(f"  - withdrawal_code (Profile): {profile.withdrawal_code if profile else 'Profile inexistant'}")
    print(f"  - Wallet balance: {wallet.balance if wallet else 'Wallet inexistant'}")
    print(f"  - Bloqué pour retrait: {user.is_withdrawal_blocked()}")
    print()

# Vérifier si des profils n'ont pas les codes
print("\n=== PROFILS SANS CODES DE RETRAIT ===\n")
profiles_missing = Profile.objects.filter(withdrawal_pin__isnull=True) | Profile.objects.filter(withdrawal_pin='')
print(f"Profils sans PIN: {profiles_missing.count()}")

profiles_missing_code = Profile.objects.filter(withdrawal_code__isnull=True) | Profile.objects.filter(withdrawal_code='')
print(f"Profils sans CODE: {profiles_missing_code.count()}")
