# Module : Administration Django & Déploiement

## Objectif
Permettre aux apprenants de comprendre et gérer l'administration Django, ainsi que préparer un déploiement simple en production.

## Contenu
1. Django Admin
   - Activer et personnaliser l'interface admin
   - Gestion des utilisateurs, commandes, produits
   - Ajout d'actions admin pour tâches récurrentes

2. Sécurité et variables d'environnement
   - `SECRET_KEY` : stockage sûr via `.env` ou variables système
   - `DEBUG = False` en production
   - `ALLOWED_HOSTS` à configurer

3. Configuration de la base de données
   - Utiliser PostgreSQL en production
   - Commandes de migration et sauvegarde

4. Collecte des fichiers statiques
   - `python manage.py collectstatic`

5. Déploiement simple (exemple avec Gunicorn + Nginx)
   - Installer Gunicorn
   - Configurer un service systemd pour Gunicorn
   - Configurer Nginx comme reverse-proxy

## Exercice
- Configurer `sdi_market/sdi_market/settings.py` pour utiliser une base PostgreSQL (local) et vérifier les migrations.

## Ressources
- Django deployment checklist : https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
