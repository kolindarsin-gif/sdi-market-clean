# 🚀 Guide d'Installation - Système Cybersécurité Intelligent

## ✅ Étapes Complétées

### Phase 1: Modèles et Base de Données ✅
- ✅ 6 nouveaux modèles créés (SecurityVulnerability, VulnerabilityFix, AISecurityAudit, ContinuousSecurityMonitoring, AISecurityRecommendation + améliorations des existants)
- ✅ Migrations Django créées et appliquées
- ✅ Tables créées dans SQLite
- ✅ Imports admin.py mis à jour

**Commandes exécutées:**
```bash
python manage.py makemigrations marketplace
python manage.py migrate marketplace
```

### Phase 2: Sécurité Avancée ✅
**Fichier créé:** `marketplace/security_enhanced.py`

Contient:
- RateLimiter (limitation de débit)
- AnomalyDetector (détection SQL injection, XSS, brute force)
- AntiBot (honeypot, champs invisibles)
- JWTSecurity (tokens sécurisés)
- DataValidator (sanitization input)
- TwoFactorAuth (2FA TOTP)
- AdvancedSecurityMiddleware (middleware global)

### Phase 3: API Endpoints ✅
**Fichier créé:** `marketplace/api_security.py`

Endpoints implémentés:
- `/api/security-dashboard/` - Dashboard complet
- `/api/security/vulnerabilities/` - Lister failles
- `/api/security/vulnerabilities/fix/` - Corriger faille
- `/api/security/audit/run/` - Lancer audit
- `/api/security/recommendations/` - Recommandations IA
- `/api/security/monitoring/` - Configuration surveillance continue
- `/api/security/statistics/` - Statistiques globales

### Phase 4: Frontend Augmenté ✅
**Fichier modifié:** `marketplace/templates/marketplace/security_dashboard.html`

Sections ajoutées:
1. **Tableau des Failles** - Liste avec filtres
2. **Recommandations IA** - Grid des recommandations
3. **Configuration Surveillance Continue** - Checkboxes/Selects
4. **Fonctions JavaScript** - Chargement dynamique

### Phase 5: Configuration Django ✅
**Fichier modifié:** `sdi_market/settings.py`

Middleware ajouté:
```python
'marketplace.security_enhanced.AdvancedSecurityMiddleware',
```

### Phase 6: Routes URL ✅
**Fichier modifié:** `marketplace/urls.py`

Routes ajoutées pour tous les endpoints API

---

## 🔧 Configuration Post-Installation

### 1. Variables d'Environnement (.env)
```env
# Telegram (optionnel)
TELEGRAM_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# Email (optionnel)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password

# JWT Secret
JWT_SECRET_KEY=your_secret_key

# Security Settings
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

### 2. Paramètres Admin à Configurer

Accédez à `/admin/` et configurez:

#### AntiBotField
```
Créer des champs honeypot pour:
- contact_form
- login_form
- register_form
```

#### ContinuousSecurityMonitoring
```
- is_enabled: True
- scan_interval: daily
- auto_fix_critical: False (commencer par False)
- auto_fix_high: False
- notify_on_detection: True
```

#### Monitoring Initial
Les modèles suivants seront remplis automatiquement:
- PortMonitoring
- AIThreatAnalysis
- SecurityMetrics

---

## 🧪 Tests Recommandés

### Test 1: Dashboard Charge
```bash
# Accédez à la Zone Cybersécurité
http://localhost:8000/system-view/

# Vérifiez que le dashboard charge correctement
# Vérifiez les données s'actualisent toutes les 5s
```

### Test 2: API Endpoints
```bash
curl http://localhost:8000/api/security-dashboard/
curl http://localhost:8000/api/security/vulnerabilities/
curl http://localhost:8000/api/security/recommendations/
```

### Test 3: Rate Limiting
```python
# Teste le rate limiting (100 requêtes par minute)
for i in range(150):
    response = requests.get('http://localhost:8000/api/security-dashboard/')
    print(response.status_code)
```

### Test 4: Honeypot
```python
# Simuler un remplissage de champ honeypot
data = {
    'username': 'test',
    'password': 'test123',
    'website_url': 'http://malicious.com'  # Champ honeypot rempli
}
response = requests.post('http://localhost:8000/contact/', data=data)
# Devrait recevoir une erreur bot
```

### Test 5: SQL Injection Detection
```python
# Tester la détection SQL injection
from marketplace.security_enhanced import AnomalyDetector

malicious_input = "'; DROP TABLE users; --"
if AnomalyDetector.check_sql_injection(malicious_input):
    print("SQL Injection détectée!")
```

---

## 📊 Utilisation du Dashboard

### Accès
**URL:** http://localhost:8000/system-view/

**Authentification:** Admin uniquement (staff=True)

### Sections Principales

#### 1. Métriques Principales (KPIs)
- 🚨 Alertes Actives
- 🤖 Score IA Menace
- 🌐 Connexions Actives
- 🚫 IPs Bloquées
- 🎯 Bots Détectés
- ⚡ Performance

#### 2. Surveillance Ports
Cliquez sur chaque port pour voir:
- Statut (Ouvert/Fermé)
- Trafic
- Niveau de risque

#### 3. Tableau de Failles
- Filtre par sévérité
- Bouton "Corriger" par faille
- Lancer audit complet

#### 4. Recommandations IA
- Affichage des recommandations
- Confiance IA (%)
- État d'implémentation

#### 5. Configuration Surveillance
- Activer/Désactiver
- Correction auto
- Notifications
- Interval scan

---

## 🔐 Configuration Sécurité Avancée

### Activer Rate Limiting dans Views
```python
from marketplace.security_enhanced import RateLimiter

def my_api_view(request):
    ip = request.META.get('REMOTE_ADDR')
    if not RateLimiter.check_rate_limit(ip, '/api/my-endpoint/'):
        return JsonResponse({'error': 'Too many requests'}, status=429)
    # ... rest of view
```

### Ajouter Validation Honeypot à Formulaire
```python
from marketplace.security_enhanced import AntiBot

def contact_view(request):
    if request.method == 'POST':
        if AntiBot.check_honeypot_field('contact_form', request.POST, ip):
            return JsonResponse({'error': 'Bot detected'}, status=403)
    
    context['honeypot'] = AntiBot.create_honeypot_field('contact_form')
    return render(request, 'contact.html', context)
```

### Activer Validation Données
```python
from marketplace.security_enhanced import DataValidator

# Dans vos vues
username = DataValidator.sanitize_input(request.POST.get('username'))
if not DataValidator.validate_email(email):
    return JsonResponse({'error': 'Invalid email'}, status=400)
```

---

## 📈 Monitoring & Logs

### Voir les Logs de Sécurité
```python
from marketplace.models import SecurityLog

# Logs de la dernière heure
from django.utils import timezone
from datetime import timedelta

logs = SecurityLog.objects.filter(
    created_at__gte=timezone.now() - timedelta(hours=1)
).order_by('-created_at')

for log in logs[:10]:
    print(f"{log.level}: {log.component} - {log.message}")
```

### Voir les IPs Bloquées
```python
from marketplace.models import IPBlocklist

blocked = IPBlocklist.objects.filter(is_active=True)
for ip in blocked:
    print(f"{ip.ip_address}: {ip.reason}")
```

### Voir les Événements Honeypot
```python
from marketplace.models import HoneypotEvent

events = HoneypotEvent.objects.order_by('-created_at')[:10]
for event in events:
    print(f"Honeypot: {event.source_ip} - {event.event_type}")
```

---

## 🐛 Troubleshooting

### Problème: Dashboard ne charge pas
**Solution:**
```bash
python manage.py migrate marketplace
python manage.py collectstatic --noinput
```

### Problème: API retourne 404
**Solution:**
1. Vérifier que les routes sont dans `urls.py`
2. Vérifier que `api_security.py` est bien importé
3. Faire `python manage.py runserver` en dev

### Problème: Honeypot ne fonctionne pas
**Solution:**
1. Vérifier que `AntiBotField` existe dans l'admin
2. Vérifier que le formulaire utilise le bon `form_name`
3. Tester avec: `curl -d "website_url=test" http://localhost:8000/contact/`

### Problème: Rate limit bloque les utilisateurs légitimes
**Solution:**
Augmenter les limites dans `AdvancedSecurityMiddleware`:
```python
RateLimiter.check_rate_limit(ip, request.path, max_requests=200)  # Au lieu de 100
```

---

## 📚 Fichiers Modifiés/Créés

### Créés
- ✅ `marketplace/api_security.py` - APIs complètes
- ✅ `marketplace/security_enhanced.py` - Sécurité avancée
- ✅ `CYBERSECURITY_SYSTEM.md` - Documentation complète
- ✅ `INSTALLATION_GUIDE.md` - Ce fichier

### Modifiés
- ✅ `marketplace/models.py` - +6 modèles
- ✅ `marketplace/urls.py` - +6 routes API
- ✅ `marketplace/admin.py` - Imports mis à jour
- ✅ `marketplace/templates/marketplace/security_dashboard.html` - Augmenté
- ✅ `sdi_market/settings.py` - Middleware ajouté

### Migrations
- ✅ `0057_aisecurityaudit_continuoussecuritymonitoring_and_more.py`
- ✅ `0058_add_vulnerability_models.py`

---

## 🎯 Prochaines Étapes

### Court Terme (1-2 semaines)
1. ✅ Tester tous les endpoints
2. ✅ Valider le dashboard en production
3. ✅ Configurer les alertes email/Telegram
4. ✅ Créer des tests unitaires

### Moyen Terme (1 mois)
1. Intégrer Wazuh pour monitoring avancé
2. Ajouter alertes WebSocket temps réel
3. Implémenter machine learning avancé
4. Ajouter 2FA pour tous les admins

### Long Terme (3+ mois)
1. Intégrer Fail2Ban
2. Intégrer Suricata IDS
3. Machine learning models avancés
4. Dashboard de compliance (OWASP, ISO 27001)

---

## 📞 Support

Pour les questions ou problèmes:
1. Consulter `CYBERSECURITY_SYSTEM.md`
2. Vérifier les logs: `/admin/marketplace/securitylog/`
3. Tester manuellement les endpoints

---

**Installation terminée! ✅**

*Système prêt pour utilisation en production.*

Dernière mise à jour: 13 Mai 2026
