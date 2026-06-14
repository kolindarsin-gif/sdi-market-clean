import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
os.chdir(r'c:\wamp64\www\SDI STORE 1\sdi_market')
django.setup()

from marketplace.models import User, Profile
import secrets

print("\n=== GÉNÉRATION DES CODES DE SÉCURITÉ ===\n")

users = User.objects.all()
updated_count = 0

for user in users:
    # Générer security_pin s'il n'existe pas
    if not user.security_pin:
        pin = ''.join(secrets.choice('0123456789') for _ in range(8))
        user.set_security_pin(pin)
        print(f"✓ {user.username}: security_pin généré → CODE EN CLAIR: {pin}")
        updated_count += 1
    
    # Générer otp_code s'il n'existe pas
    if not user.otp_code:
        otp = ''.join(secrets.choice('0123456789') for _ in range(6))
        user.set_otp_code(otp)
        print(f"✓ {user.username}: otp_code généré → CODE EN CLAIR: {otp}")
        updated_count += 1

print(f"\n✓ Total: {updated_count} codes générés")
print("\n=== VÉRIFICATION FINALE ===\n")

for user in User.objects.all()[:3]:
    print(f"{user.username}: security_pin={'✓' if user.security_pin else '✗'}, otp_code={'✓' if user.otp_code else '✗'}")
