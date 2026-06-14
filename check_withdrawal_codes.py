import os
import sys
import django

# Set up Django environment
os.chdir(r'c:\wamp64\www\SDI STORE 1\sdi_market')
sys.path.insert(0, r'c:\wamp64\www\SDI STORE 1\sdi_market')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from marketplace.models import User, Profile

# Get the admin user
user = User.objects.get(username='admin')
profile = Profile.objects.get(user=user)

print('Profile withdrawal_pin:', repr(profile.withdrawal_pin))
print('Profile withdrawal_code:', repr(profile.withdrawal_code))
print('Has withdrawal_pin attr:', hasattr(profile, 'withdrawal_pin'))
print('Has withdrawal_code attr:', hasattr(profile, 'withdrawal_code'))