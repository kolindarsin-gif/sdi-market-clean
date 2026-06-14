# Module 1 : Installation et démarrage

## Objectif
Installer le projet SDI Store et démarrer le serveur web local.

## Étapes
1. Ouvrir un terminal dans le dossier du projet.
2. Créer un environnement virtuel (recommandé) :
   ```bash
   python -m venv env
   env\Scripts\activate
   ```
3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```
4. Appliquer les migrations :
   ```bash
   python manage.py migrate
   ```
5. Créer un superutilisateur :
   ```bash
   python manage.py createsuperuser
   ```
6. Démarrer le serveur :
   ```bash
   python manage.py runserver
   ```

## Vérification
Ouvrir le navigateur sur :

- http://127.0.0.1:8000
- http://127.0.0.1:8000/admin/

## Astuce
Pour afficher des données de démonstration, utilisez `create_test_data.py` si nécessaire.
