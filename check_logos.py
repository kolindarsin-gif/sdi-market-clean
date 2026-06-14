#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.insert(0, 'c:/wamp64/www/SDI STORE 1/sdi_market')
django.setup()

from marketplace.models import SiteConfiguration, SiteConfigurationPermission

print("=== LOGOS IN DATABASE ===")
logos = SiteConfiguration.objects.all()
print(f"Total logos: {logos.count()}")
for logo in logos:
    print(f"  {logo.config_type}: '{logo.alt_text}' - Has image: {bool(logo.image)} - Updated: {logo.updated_at}")

print("\n=== PERMISSIONS ===")
perms = SiteConfigurationPermission.objects.all()
print(f"Total permissions: {perms.count()}")
for perm in perms:
    print(f"  {perm.user.username}: can_edit={perm.can_edit_logos} (granted by {perm.granted_by.username})")