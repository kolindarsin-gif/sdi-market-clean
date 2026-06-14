#!/usr/bin/env python
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sdi_market.settings')
sys.path.append('sdi_market')
django.setup()

from django.contrib.auth.models import User
from marketplace.models import Order, DeliveryAssignment

def check_data():
    print("=== VÉRIFICATION DES DONNÉES DE TEST ===")

    users = User.objects.all()
    print(f'\nUtilisateurs dans la base ({users.count()}):')
    for user in users:
        print(f'- {user.username}: buyer={user.is_buyer}, seller={user.is_seller}, driver={user.is_delivery_agent}')

    orders = Order.objects.all()
    print(f'\nCommandes ({orders.count()}):')
    for order in orders:
        print(f'- Order {order.id}: buyer={order.buyer.username}, status={order.status}')

    assignments = DeliveryAssignment.objects.all()
    print(f'\nAssignations ({assignments.count()}):')
    for assignment in assignments:
        print(f'- Assignment {assignment.id}: driver={assignment.driver.username}, status={assignment.status}')

if __name__ == '__main__':
    check_data()