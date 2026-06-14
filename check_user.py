import os
import sys
import django

# Add the sdi_market directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sdi_market'))
os.chdir(os.path.join(os.path.dirname(__file__), 'sdi_market'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# Check if testdemo user exists
try:
    user = User.objects.get(username='testdemo')
    print(f"✓ User exists: {user.username}")
    print(f"  Account Code: {user.account_code}")
    print(f"  Is active: {user.is_active}")
except User.DoesNotExist:
    print("✗ User 'testdemo' does not exist")
    print("\nAll users in database:")
    for u in User.objects.all():
        print(f"  - {u.username} (code: {u.account_code}, active: {u.is_active})")
