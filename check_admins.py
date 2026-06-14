import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sdi_market'))
os.chdir(os.path.join(os.path.dirname(__file__), 'sdi_market'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

print("Admin users:")
for user in User.objects.filter(is_staff=True):
    print(f"  {user.username} (superuser: {user.is_superuser})")
