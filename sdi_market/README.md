# SDI Marché Mondial

Application e-commerce complète avec comptes acheteur/vendeur, MicroSDICash, commissions, livraisons par zone.

## Installation

1. Installer Python et pip.
2. Créer un environnement virtuel : `python -m venv env`
3. Activer : `env\Scripts\activate` (Windows)
4. Installer dépendances : `pip install django djangorestframework pillow djangorestframework-simplejwt`
5. Migrer : `python manage.py makemigrations && python manage.py migrate`
6. Créer superuser : `python manage.py createsuperuser`
7. Lancer : `python manage.py runserver`

## API Endpoints

- /api/products/ : Gestion produits
- /api/shops/ : Boutiques
- /api/orders/ : Commandes
- /api/wallets/ : MicroSDICash
- /api/transactions/ : Transactions
- /api/delivery-employees/ : Employés livraison
- /api/admin/ : Actions admin

## Technologies

- Backend : Django + DRF
- Auth : JWT
- DB : SQLite (configurer pour MySQL si besoin)
- Mobile : Compatible API pour Flutter/React Native