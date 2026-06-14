# Exercices "Petit projet"

## Objectif
Proposer des exercices guidés pour que les apprenants ajoutent des fonctionnalités concrètes au projet.

## Exercice A : Nouvelle catégorie "Offres spéciales"
1. Ajouter une entrée de catégorie `specials` dans le modèle `Category`.
2. Créer une page `/specials/` listant les produits avec un badge "Offre spéciale".
3. Écrire un test unitaire vérifiant que la page `/specials/` renvoie 200.

## Exercice B : Filtre avancé
1. Ajouter un filtre de recherche par intervalle de prix.
2. Ajouter un tri par popularité.
3. Mettre à jour l'interface pour conserver les paramètres de filtre lors de la pagination.

## Exercice C : Promotion simple
1. Ajouter un champ `is_promoted` au modèle `Product`.
2. Afficher une bannière sur la page d'accueil si des produits promus existent.

## Correction proposée
Des indications de correction et points clés :
- Emplacement des modèles : `sdi_market/marketplace/models.py`
- Vues : `sdi_market/marketplace/views.py`
- Templates: `sdi_market/marketplace/templates/`

## Bonus
- Proposer une PR avec une branche `feature/specials` et un fichier `CHANGELOG.md` décrivant les changements.
