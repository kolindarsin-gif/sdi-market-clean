# 🎯 Génération Automatique d'Images de Produits

## Vue d'ensemble

Le système de génération automatique d'images permet de créer des produits avec des images pertinentes sans effort manuel. Utilise l'API Unsplash pour trouver des images adaptées au nom du produit.

## 🚀 Fonctionnalités

### ✅ Auto-génération intelligente
- Tapez le nom du produit → Image générée automatiquement
- Utilise l'API Unsplash pour des images de qualité
- Fallback vers des placeholders si pas de résultats

### ✅ Remplacement manuel
- Uploadez votre propre image pour remplacer l'auto-générée
- Images multiples pour la galerie produit
- Optimisation automatique des images uploadées

### ✅ Interface utilisateur moderne
- Aperçu en temps réel de l'image générée
- Boutons pour régénérer ou voir des suggestions
- Modal avec grille de suggestions d'images

## 🛠️ Configuration

### 1. Clé API Unsplash

Ajoutez votre clé API dans `settings.py` :

```python
# Clé API Unsplash pour génération automatique d'images
UNSPLASH_ACCESS_KEY = 'votre_clé_api_unsplash_ici'
```

**Obtenir une clé API :**
1. Allez sur https://unsplash.com/developers
2. Créez une application
3. Copiez la clé d'accès

### 2. Dépendances

Le système utilise :
- `requests` pour les appels API
- `Pillow` pour l'optimisation d'images
- `django` pour la gestion des fichiers

## 📋 Utilisation

### Interface Web

1. **Allez sur "Ajouter un produit"**
2. **Tapez le nom** (ex: "iPhone 15 Pro")
3. **L'image apparaît automatiquement**
4. **Options :**
   - 🔄 Régénérer une nouvelle image
   - 💡 Voir des suggestions
   - 📤 Uploader votre propre image

### API REST

#### Générer une image
```
GET /api/generate-image/?name=iPhone
```

**Réponse :**
```json
{
  "image_url": "https://images.unsplash.com/photo-123...",
  "product_name": "iPhone"
}
```

#### Suggestions d'images
```
GET /api/image-suggestions/?name=laptop&count=6
```

**Réponse :**
```json
{
  "suggestions": ["url1", "url2", "url3", ...],
  "product_name": "laptop",
  "count": 6
}
```

## 🗂️ Structure des Données

### Modèle Product

```python
class Product(models.Model):
    name = models.CharField(max_length=100)
    image = models.URLField(blank=True, null=True)  # Image auto-générée
    custom_image = models.ImageField(upload_to="products/", blank=True, null=True)  # Image custom
    # ... autres champs

    def get_display_image(self):
        """Retourne l'image à afficher (custom si existe, sinon auto)"""
        return self.custom_image.url if self.custom_image else self.image
```

### Logique d'affichage

| Situation | Image affichée |
|-----------|----------------|
| Image custom uploadée | `custom_image` |
| Pas d'image custom | `image` (auto-générée) |
| Galerie disponible | Images de `ProductImage` |

## 🎨 Interface Utilisateur

### Formulaire d'ajout de produit

- **Champ nom** avec génération automatique
- **Aperçu image** qui se met à jour
- **Boutons d'action** : Régénérer, Suggestions
- **Upload custom** pour remplacer
- **Galerie multiple** pour plus d'images

### JavaScript Features

- **Génération en temps réel** (1s après arrêt de frappe)
- **Indicateur de chargement** pendant la génération
- **Modal de suggestions** avec grille responsive
- **Drag & drop** pour l'upload custom

## 🔧 Développement

### Fichiers modifiés

- `models.py` : Nouveau champ `custom_image`
- `forms.py` : Formulaire mis à jour
- `views.py` : Logique de génération automatique
- `image_utils.py` : Fonctions API Unsplash
- `add_product.html` : Interface enrichie
- `settings.py` : Clé API Unsplash
- `urls.py` : Nouveaux endpoints API

### Tests

```bash
# Tester l'API de génération
curl "http://localhost:8000/api/generate-image/?name=ordinateur"

# Tester les suggestions
curl "http://localhost:8000/api/image-suggestions/?name=phone&count=3"
```

## 🚀 Améliorations Futures

### IA Avancée
- Utiliser DALL-E ou Midjourney pour des images uniques
- Génération basée sur description complète
- Détection automatique de catégorie

### Performance
- Cache des images générées
- Optimisation des appels API
- CDN pour les images

### UX
- Historique des générations
- Favoris d'images
- Édition d'images (crop, filtres)

---

## 📞 Support

Si vous rencontrez des problèmes :

1. **Vérifiez la clé API Unsplash** dans `settings.py`
2. **Testez les endpoints API** directement
3. **Vérifiez les logs Django** pour les erreurs
4. **Assurez-vous que `requests` est installé**

Le système fonctionne même sans clé API (utilise des placeholders).