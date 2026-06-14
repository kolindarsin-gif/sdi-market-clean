import os
import sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, os.path.dirname(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType

User = get_user_model()

username = 'admin2'
try:
    u = User.objects.get(username=username)
except User.DoesNotExist:
    print('User not found:', username)
    sys.exit(1)

content_type = ContentType.objects.get_for_model(User)
principal_perm, _ = Permission.objects.get_or_create(
    codename='principal_admin_power',
    defaults={'name': 'Pouvoir admin principal', 'content_type': content_type}
)
perm_codenames = [
    'manage_withdrawal_commissions',
    'manage_deposit_commissions',
    'manage_admin_permissions',
    'manage_system_fees',
    'create_commission',
    'edit_commission',
    'delete_commission',
    'view_commission',
]

u.user_permissions.add(principal_perm)
for code in perm_codenames:
    p, _ = Permission.objects.get_or_create(codename=code, defaults={'name': code.replace('_',' ').capitalize(),'content_type': content_type})
    u.user_permissions.add(p)

print('Granted principal power to', username)
