import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.contrib.auth import get_user_model
from marketplace.models import Wallet

User = get_user_model()

for username, email, balance in [
    ('ui_tester', 'ui_test@gmail.com', 200),
    ('ui_receiver', 'ui_receiver@gmail.com', 0),
]:
    user = User.objects.filter(username=username).first()
    if not user:
        user = User.objects.create_user(username=username, email=email, password='Testpass123!')
        print('created', username, user.id)
    else:
        print('exists', username, user.id)
    wallet, created = Wallet.objects.get_or_create(user=user)
    if username == 'ui_tester':
        wallet.balance = balance
        wallet.can_transfer = True
        wallet.is_blocked = False
        wallet.save()
        print('updated wallet', username, wallet.balance, wallet.can_transfer, wallet.is_blocked)
    else:
        wallet.save()
        print('wallet exists', username, wallet.balance)
