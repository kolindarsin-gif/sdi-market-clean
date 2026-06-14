import os, sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, os.path.dirname(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()

username = 'admin2'
try:
    u = User.objects.get(username=username)
except User.DoesNotExist:
    print('User not found:', username); sys.exit(1)

perms = [
    'marketplace.principal_admin_power',
    'marketplace.manage_withdrawal_commissions',
    'marketplace.manage_deposit_commissions',
    'marketplace.manage_admin_permissions',
    'marketplace.manage_system_fees',
    'marketplace.create_commission',
    'marketplace.edit_commission',
    'marketplace.delete_commission',
    'marketplace.view_commission',
]
for p in perms:
    print(p, u.has_perm(p))
