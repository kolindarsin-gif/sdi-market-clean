"""
🔥 DONNÉES DE TEST - Pour démontrer le système de livraison

Ce script crée des données réalistes pour tester toutes les fonctionnalités :
- Utilisateurs (clients, livreurs, admins)
- Produits et boutiques
- Commandes avec assignation automatique
- Suivi GPS et notifications
- Demandes de retour
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import User as AuthUser
from decimal import Decimal
from marketplace.models import (
    User, Product, Shop, Order, OrderItem, Wallet, Transaction,
    DeliveryEmployee, DeliveryAssignment, DeliveryTracking,
    DeliveryNotification, ReturnRequest, Category
)
from marketplace.business_logic import (
    DeliveryAssignmentManager, DeliveryStatusManager,
    NotificationManager, PaymentManager
)


class Command(BaseCommand):
    help = 'Créer des données de test pour le système de livraison'

    def handle(self, *args, **options):
        self.stdout.write('🚀 Création des données de test...\n')

        # Nettoyer les données existantes
        self.clear_existing_data()

        # 1. Créer les utilisateurs
        self.create_users()

        # 2. Créer les catégories
        self.create_categories()

        # 3. Créer les boutiques et produits
        self.create_shops_and_products()

        # 4. Créer les livreurs
        self.create_delivery_agents()

        # 5. Créer des commandes
        self.create_orders()

        # 6. Simuler le processus de livraison (désactivé temporairement)
        # self.simulate_deliveries()

        # 7. Créer des demandes de retour
        self.create_return_requests()

        self.stdout.write('\n✅ Données de test créées avec succès!')
        self.stdout.write('\n📊 Résumé:')
        self.stdout.write(f'   👥 Utilisateurs: {User.objects.count()}')
        self.stdout.write(f'   🏪 Boutiques: {Shop.objects.count()}')
        self.stdout.write(f'   📦 Produits: {Product.objects.count()}')
        self.stdout.write(f'   🚚 Livreurs: {DeliveryEmployee.objects.count()}')
        self.stdout.write(f'   📋 Commandes: {Order.objects.count()}')
        self.stdout.write(f'   📍 Assignations: {DeliveryAssignment.objects.count()}')
        self.stdout.write(f'   🔄 Retours: {ReturnRequest.objects.count()}')

    def clear_existing_data(self):
        """Nettoyer les données de test existantes"""
        self.stdout.write('🧹 Nettoyage des données existantes...')

        ReturnRequest.objects.all().delete()
        DeliveryTracking.objects.all().delete()
        DeliveryNotification.objects.all().delete()
        DeliveryAssignment.objects.all().delete()
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        DeliveryEmployee.objects.all().delete()
        Product.objects.all().delete()
        Shop.objects.all().delete()
        Wallet.objects.all().delete()
        Transaction.objects.all().delete()
        Category.objects.all().delete()

        # Supprimer les utilisateurs de test (mais pas l'admin)
        User.objects.filter(username__in=[
            'client1', 'client2', 'client3', 'vendeur1', 'vendeur2',
            'livreur1', 'livreur2', 'livreur3'
        ]).delete()

    def create_users(self):
        """Créer des utilisateurs de test"""
        self.stdout.write('👥 Création des utilisateurs...')

        # Admin
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@marketplace.com',
                'first_name': 'Admin',
                'last_name': 'System',
                'is_staff': True,
                'is_superuser': True,
                'role': 'super_admin'
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()

        # Clients
        clients_data = [
            {
                'username': 'client1',
                'email': 'client1@test.com',
                'first_name': 'Alice',
                'last_name': 'Dubois',
                'role': 'buyer_seller'
            },
            {
                'username': 'client2',
                'email': 'client2@test.com',
                'first_name': 'Bob',
                'last_name': 'Martin',
                'role': 'buyer_seller'
            },
            {
                'username': 'client3',
                'email': 'client3@test.com',
                'first_name': 'Claire',
                'last_name': 'Garcia',
                'role': 'buyer_seller'
            },
        ]

        for client_data in clients_data:
            user, created = User.objects.get_or_create(
                username=client_data['username'],
                defaults=client_data
            )
            if created:
                user.set_password('client123')
                user.save()

                # Créer wallet
                wallet, created = Wallet.objects.get_or_create(
                    user=user,
                    defaults={'balance': Decimal('2000.00')}
                )
                if not created:
                    wallet.balance = Decimal('2000.00')
                    wallet.save()

        # Vendeurs
        sellers_data = [
            {
                'username': 'vendeur1',
                'email': 'vendeur1@test.com',
                'first_name': 'David',
                'last_name': 'Leroy',
                'role': 'buyer_seller',
                'is_seller': True
            },
            {
                'username': 'vendeur2',
                'email': 'vendeur2@test.com',
                'first_name': 'Emma',
                'last_name': 'Petit',
                'role': 'buyer_seller',
                'is_seller': True
            },
        ]

        for seller_data in sellers_data:
            user, created = User.objects.get_or_create(
                username=seller_data['username'],
                defaults=seller_data
            )
            if created:
                user.set_password('vendeur123')
                user.save()

                # Créer wallet
                Wallet.objects.get_or_create(
                    user=user,
                    defaults={'balance': Decimal('50.00')}
                )

        # Livreurs
        drivers_data = [
            {
                'username': 'livreur1',
                'email': 'livreur1@test.com',
                'first_name': 'François',
                'last_name': 'Moreau',
                'role': 'delivery_employee',
                'is_delivery_employee': True,
                'zone': 'Paris Centre'
            },
            {
                'username': 'livreur2',
                'email': 'livreur2@test.com',
                'first_name': 'Gabrielle',
                'last_name': 'Roux',
                'role': 'delivery_employee',
                'is_delivery_employee': True,
                'zone': 'Paris Nord'
            },
            {
                'username': 'livreur3',
                'email': 'livreur3@test.com',
                'first_name': 'Henri',
                'last_name': 'Simon',
                'role': 'delivery_employee',
                'is_delivery_employee': True,
                'zone': 'Paris Sud'
            },
        ]

        for driver_data in drivers_data:
            user, created = User.objects.get_or_create(
                username=driver_data['username'],
                defaults=driver_data
            )
            if created:
                user.set_password('livreur123')
                user.save()

                # Créer wallet pour le livreur
                Wallet.objects.get_or_create(
                    user=user,
                    defaults={'balance': Decimal('20.00')}
                )

    def create_categories(self):
        """Créer des catégories de test"""
        self.stdout.write('📂 Création des catégories...')

        categories = [
            {'name': 'Électronique', 'slug': 'electronique'},
            {'name': 'Vêtements', 'slug': 'vetements'},
            {'name': 'Maison & Jardin', 'slug': 'maison-jardin'},
            {'name': 'Sports & Loisirs', 'slug': 'sports-loisirs'},
        ]

        for cat_data in categories:
            Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )

    def create_shops_and_products(self):
        """Créer des boutiques et produits"""
        self.stdout.write('🏪 Création des boutiques et produits...')

        # Récupérer les vendeurs
        vendeur1 = User.objects.get(username='vendeur1')
        vendeur2 = User.objects.get(username='vendeur2')

        # Créer boutiques
        shop1, _ = Shop.objects.get_or_create(
            owner=vendeur1,
            defaults={'name': 'TechStore', 'description': 'Boutique d\'électronique'}
        )

        shop2, _ = Shop.objects.get_or_create(
            owner=vendeur2,
            defaults={'name': 'FashionHub', 'description': 'Mode et accessoires'}
        )

        # Produits pour TechStore
        electronique_cat = Category.objects.get(slug='electronique')
        products_data = [
            {
                'name': 'iPhone 15 Pro',
                'description': 'Smartphone dernière génération',
                'price_ht': Decimal('999.00'),
                'quantity': 10,
                'shop': shop1,
                'category': electronique_cat
            },
            {
                'name': 'MacBook Air M3',
                'description': 'Ordinateur portable ultraléger',
                'price_ht': Decimal('1299.00'),
                'quantity': 5,
                'shop': shop1,
                'category': electronique_cat
            },
            {
                'name': 'AirPods Pro',
                'description': 'Écouteurs sans fil avec réduction de bruit',
                'price_ht': Decimal('279.00'),
                'quantity': 15,
                'shop': shop1,
                'category': electronique_cat
            },
        ]

        for product_data in products_data:
            Product.objects.get_or_create(
                name=product_data['name'],
                shop=product_data['shop'],
                defaults=product_data
            )

        # Produits pour FashionHub
        vetements_cat = Category.objects.get(slug='vetements')
        fashion_products = [
            {
                'name': 'Jean Levi\'s 501',
                'description': 'Jean classique coupe droite',
                'price_ht': Decimal('89.00'),
                'quantity': 20,
                'shop': shop2,
                'category': vetements_cat
            },
            {
                'name': 'T-shirt Nike',
                'description': 'T-shirt sport confortable',
                'price_ht': Decimal('29.00'),
                'quantity': 30,
                'shop': shop2,
                'category': vetements_cat
            },
        ]

        for product_data in fashion_products:
            Product.objects.get_or_create(
                name=product_data['name'],
                shop=product_data['shop'],
                defaults=product_data
            )

    def create_delivery_agents(self):
        """Créer des livreurs avec leurs données"""
        self.stdout.write('🚚 Création des livreurs...')

        livreurs = [
            {
                'user': User.objects.get(username='livreur1'),
                'identifier': 'DRV001',
                'assigned_zone': 'Paris Centre',
                'vehicle_type': 'scooter',
                'max_delivery_radius': 15,
                'current_latitude': 48.8566,
                'current_longitude': 2.3522,
                'current_location': 'Place de la Concorde, Paris'
            },
            {
                'user': User.objects.get(username='livreur2'),
                'identifier': 'DRV002',
                'assigned_zone': 'Paris Nord',
                'vehicle_type': 'bike',
                'max_delivery_radius': 10,
                'current_latitude': 48.8800,
                'current_longitude': 2.3500,
                'current_location': 'Montmartre, Paris'
            },
            {
                'user': User.objects.get(username='livreur3'),
                'identifier': 'DRV003',
                'assigned_zone': 'Paris Sud',
                'vehicle_type': 'car',
                'max_delivery_radius': 25,
                'current_latitude': 48.8400,
                'current_longitude': 2.3500,
                'current_location': 'Montparnasse, Paris'
            },
        ]

        for livreur_data in livreurs:
            livreur, created = DeliveryEmployee.objects.get_or_create(
                user=livreur_data['user'],
                defaults=livreur_data
            )
            if created:
                # Créer wallet pour le livreur
                Wallet.objects.get_or_create(
                    user=livreur_data['user'],
                    defaults={'balance': Decimal('20.00')}
                )

    def create_orders(self):
        """Créer des commandes de test"""
        self.stdout.write('📋 Création des commandes...')

        client1 = User.objects.get(username='client1')
        client2 = User.objects.get(username='client2')
        client3 = User.objects.get(username='client3')

        iphone = Product.objects.get(name='iPhone 15 Pro')
        macbook = Product.objects.get(name='MacBook Air M3')
        jean = Product.objects.get(name='Jean Levi\'s 501')

        # Commande 1 - Client 1 achète iPhone
        order1 = Order.objects.create(
            buyer=client1,
            total_amount=iphone.price_ht,
            delivery_address='15 Rue de la Paix, 75002 Paris',
            status='paid'
        )
        OrderItem.objects.create(
            order=order1,
            product=iphone,
            quantity=1,
            price_ht=iphone.price_ht
        )

        # Commande 2 - Client 2 achète MacBook
        order2 = Order.objects.create(
            buyer=client2,
            total_amount=macbook.price_ht,
            delivery_address='25 Avenue des Champs-Élysées, 75008 Paris',
            status='paid'
        )
        OrderItem.objects.create(
            order=order2,
            product=macbook,
            quantity=1,
            price_ht=macbook.price_ht
        )

        # Commande 3 - Client 3 achète Jean
        order3 = Order.objects.create(
            buyer=client3,
            total_amount=jean.price_ht,
            delivery_address='10 Rue Oberkampf, 75011 Paris',
            status='paid'
        )
        OrderItem.objects.create(
            order=order3,
            product=jean,
            quantity=1,
            price_ht=jean.price_ht
        )

        # Bloquer les paiements (escrow)
        PaymentManager.block_payment_on_order(order1)
        PaymentManager.block_payment_on_order(order2)
        PaymentManager.block_payment_on_order(order3)

    def simulate_deliveries(self):
        """Simuler le processus complet de livraison"""
        self.stdout.write('🚚 Simulation des livraisons...')

        orders = Order.objects.filter(status='paid')

        for order in orders:
            # 1. Assigner un livreur automatiquement
            assignment = DeliveryAssignmentManager.assign_delivery_agent_to_order(order)

            if assignment:
                self.stdout.write(f'   ✅ Commande #{order.id} assignée à {assignment.employee.user.username}')

                # 2. Simuler différents statuts de livraison
                import random
                import time

                # 20% des commandes sont en cours de livraison
                if random.random() < 0.2:
                    DeliveryStatusManager.update_delivery_status(
                        assignment, 'in_transit',
                        notes='En route vers le client'
                    )

                    # Ajouter quelques points GPS
                    self.add_gps_tracking(assignment)

                # 30% des commandes sont arrivées
                elif random.random() < 0.5:
                    DeliveryStatusManager.update_delivery_status(assignment, 'picked_up')
                    DeliveryStatusManager.update_delivery_status(
                        assignment, 'in_transit',
                        notes='En route vers le client'
                    )
                    DeliveryStatusManager.update_delivery_status(
                        assignment, 'arrived',
                        notes='Arrivé à destination'
                    )

                    self.add_gps_tracking(assignment)

                # 50% des commandes sont livrées
                else:
                    DeliveryStatusManager.update_delivery_status(assignment, 'picked_up')
                    DeliveryStatusManager.update_delivery_status(assignment, 'in_transit')
                    DeliveryStatusManager.update_delivery_status(assignment, 'arrived')
                    DeliveryStatusManager.update_delivery_status(
                        assignment, 'delivered',
                        notes='Livré avec succès'
                    )

                    self.add_gps_tracking(assignment)

                    # Confirmer le paiement (vendeur reçoit l'argent)
                    PaymentManager.confirm_delivery_payment(order)

    def add_gps_tracking(self, assignment):
        """Ajouter des points GPS simulés"""
        # Simulation de trajet GPS
        gps_points = [
            (48.8566, 2.3522, 'Départ TechStore'),
            (48.8600, 2.3500, 'En route - Louvre'),
            (48.8650, 2.3400, 'En route - Opéra'),
            (48.8700, 2.3300, 'Arrivée destination'),
        ]

        for lat, lng, location in gps_points:
            DeliveryTracking.objects.create(
                assignment=assignment,
                latitude=lat,
                longitude=lng,
                location_name=location,
                status_update=f'Position: {location}'
            )

    def create_return_requests(self):
        """Créer des demandes de retour"""
        self.stdout.write('🔄 Création des demandes de retour...')

        # Trouver les commandes livrées
        delivered_orders = Order.objects.filter(status='delivered')

        for order in delivered_orders[:2]:  # 2 retours seulement
            ReturnRequest.objects.create(
                order=order,
                customer=order.buyer,
                reason='changed_mind',
                description='Changement d\'avis après réflexion'
            )

        # Approuver un retour
        if delivered_orders.exists():
            return_request = ReturnRequest.objects.filter(
                order=delivered_orders.first()
            ).first()

            if return_request:
                from marketplace.business_logic import ReturnManager
                ReturnManager.approve_return(return_request)