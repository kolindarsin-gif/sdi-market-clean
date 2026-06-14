# Exercices pratiques pour la formation SDI Store

## Exercice 1 : installation et vérification
- Installer le projet dans un environnement virtuel.
- Lancer le serveur Django.
- Accéder à `http://127.0.0.1:8000` et vérifier que la page d'accueil s'affiche.

## Exercice 2 : ajouter une adresse dans le profil
- Ouvrir le fichier de modèle utilisateur.
- Ajouter un champ `adresse` ou `ville`.
- Mettre à jour le formulaire de profil et la vue correspondante.
- Vérifier l'affichage dans `/profile/`.

## Exercice 3 : alerte de stock
- Rechercher le code qui met à jour le panier.
- Ajouter une validation pour empêcher l'ajout si le produit est en rupture.
- Afficher un message d'erreur clair dans la page du produit.

## Exercice 4 : message de solde faible
- Rechercher le code de la wallet et des transactions.
- Ajouter une notification utilisateur lorsque le solde passe en dessous de 10 USD.
- Afficher le message dans l'interface utilisateur ou le chat.

## Exercice 5 : documentation de projet
- Ajouter un lien dans `README.md` vers `FORMATION.md`.
- Écrire un résumé en français de chaque module de formation.
