import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'sdi_market'))
os.chdir(os.path.join(os.path.dirname(__file__), 'sdi_market'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

print("Users with account_code:")
for user in User.objects.exclude(account_code='').order_by('account_code'):
    print(f"  {user.username}: {user.account_code}")

print(f"\nTotal users with account_code: {User.objects.exclude(account_code='').count()}")
print(f"Total users: {User.objects.count()}")

# Check for duplicates
from django.db.models import Count
duplicates = User.objects.values('account_code').annotate(count=Count('account_code')).filter(count__gt=1).exclude(account_code='')
if duplicates:
    print("\nDuplicate account_codes:")
    for dup in duplicates:
        print(f"  {dup['account_code']}: {dup['count']} users")
else:
    print("\nNo duplicate account_codes found.")
