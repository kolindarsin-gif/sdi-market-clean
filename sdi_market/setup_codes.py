#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os, sys, django
os.chdir(r'c:\wamp64\www\SDI STORE 1\sdi_market')
sys.path.insert(0, os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()
from marketplace.models import User
import secrets
users = User.objects.all()
count = 0
for user in users:
    if not user.security_pin:
        user.set_security_pin(''.join(secrets.choice('0123456789') for _ in range(8)))
        count += 1
    if not user.otp_code:
        user.set_otp_code(''.join(secrets.choice('0123456789') for _ in range(6)))
        count += 1
print("Initialisation OK: {} codes generes pour {} utilisateurs".format(count, users.count()))
