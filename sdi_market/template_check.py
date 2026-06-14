import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
django.setup()

from django.template import loader

try:
    loader.get_template('marketplace/my_shop.html')
    print('ok')
except Exception as e:
    import traceback
    traceback.print_exc()
