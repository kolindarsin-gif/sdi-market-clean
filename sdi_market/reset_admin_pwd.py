import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# Get the admin user
admin_user = User.objects.get(username='admin')

# Set password to 'password123'
admin_user.set_password('password123')
admin_user.save()

print(f"✅ Password for user '{admin_user.username}' has been reset to 'password123'")
