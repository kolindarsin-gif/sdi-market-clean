import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
for username in ['ui_tester', 'ui_receiver']:
    u = User.objects.filter(username=username).first()
    if not u:
        print(username, 'missing')
        continue
    print(username, u.account_code, u.email)
