#!/usr/bin/env python
import os
import sys
import django

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

# Run migrations
from django.core.management import call_command
call_command('migrate', 'marketplace')
print("✅ Migration completed successfully!")
