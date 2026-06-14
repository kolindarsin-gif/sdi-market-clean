import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
os.chdir(r'c:\wamp64\www\SDI STORE 1\sdi_market')
sys.path.insert(0, r'c:\wamp64\www\SDI STORE 1\sdi_market')
django.setup()

from marketplace.models import User
import secrets

users = User.objects.all()
updated = 0

for user in users:
    if not user.security_pin:
        pin = ''.join(secrets.choice('0123456789') for _ in range(8))
        user.set_security_pin(pin)
        updated += 1
    
    if not user.otp_code:
        otp = ''.join(secrets.choice('0123456789') for _ in range(6))
        user.set_otp_code(otp)
        updated += 1

print("Codes generes: " + str(updated))
