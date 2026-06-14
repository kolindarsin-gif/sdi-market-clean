#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.insert(0, 'c:/wamp64/www/SDI STORE 1/sdi_market')
django.setup()

from marketplace.models import SiteConfiguration, SiteConfigurationPermission, User

print("=== CREATING TEST LOGO DATA ===")

# Créer les configurations de logo de base si elles n'existent pas
logo_configs = [
    {'config_type': 'main', 'alt_text': 'Logo Principal SDI Marché', 'width': 200, 'height': 60},
    {'config_type': 'favicon', 'alt_text': 'Favicon SDI Marché', 'width': 32, 'height': 32},
    {'config_type': 'footer', 'alt_text': 'Logo Footer SDI Marché', 'width': 150, 'height': 40},
]

for config_data in logo_configs:
    config, created = SiteConfiguration.objects.get_or_create(
        config_type=config_data['config_type'],
        defaults={
            'alt_text': config_data['alt_text'],
            'width': config_data['width'],
            'height': config_data['height'],
        }
    )
    if created:
        print(f"✅ Created {config.config_type} logo config")
    else:
        print(f"ℹ️  {config.config_type} logo config already exists")

# Créer une permission de test pour un admin secondaire
try:
    admin_user = User.objects.get(username='admin')
    test_user = User.objects.filter(is_superuser=False).first()

    if test_user:
        perm, created = SiteConfigurationPermission.objects.get_or_create(
            user=test_user,
            defaults={
                'can_edit_logos': True,
                'granted_by': admin_user,
            }
        )
        if created:
            print(f"✅ Granted logo editing permission to {test_user.username}")
        else:
            print(f"ℹ️  {test_user.username} already has logo permission")
    else:
        print("⚠️  No non-superuser found to grant permission")

except Exception as e:
    print(f"❌ Error creating test data: {e}")

print("\n=== FINAL STATE ===")
logos = SiteConfiguration.objects.all()
print(f"Total logos: {logos.count()}")
for logo in logos:
    print(f"  {logo.config_type}: '{logo.alt_text}' - Image: {bool(logo.image)}")

perms = SiteConfigurationPermission.objects.all()
print(f"Total permissions: {perms.count()}")
for perm in perms:
    print(f"  {perm.user.username}: can_edit={perm.can_edit_logos}")