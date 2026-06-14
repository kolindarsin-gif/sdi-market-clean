import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

print('=== Super Admin Users ===')
admins = User.objects.filter(role='super_admin')[:5]
for admin in admins:
    print(f"Username: {admin.username}, Email: {admin.email}")

print('\n=== All Staff Users ===')
staff = User.objects.filter(is_staff=True)[:10]
for user in staff:
    print(f"Username: {user.username}, Role: {user.role}, Email: {user.email}")
