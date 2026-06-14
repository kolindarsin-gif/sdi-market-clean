/**
 * Installer JS - Gestion des installations APK et PWA
 * Design System moderne 3D avec effets lumineux
 */

class InstallerManager {
    constructor() {
        this.deferredPrompt = null;
        this.installerData = null;
        this.isInstalled = false;
        this.init();
    }

    /**
     * Initialiser le gestionnaire
     */
    init() {
this.moveOverlayToBody();
            this.setupEventListeners();
            this.loadInstallerData();
            this.detectPWACapabilities();
            this.setupPWAEventListeners();
        }

        moveOverlayToBody() {
            const overlay = document.getElementById('installerOverlay');
            if (overlay && overlay.parentNode !== document.body) {
                document.body.appendChild(overlay);
            }
    }

    /**
     * Charger les données d'installation
     */
    loadInstallerData() {
        fetch('/installer/api/data/')
            .then(response => response.json())
            .then(data => {
                this.installerData = data;
                this.populateInstallerData();
            })
            .catch(error => {
                console.error('Erreur lors du chargement des données:', error);
            });
    }

    /**
     * Remplir les données du formulaire
     */
    populateInstallerData() {
        if (this.installerData.apk) {
            document.getElementById('apkVersion').textContent = this.installerData.apk.version;
            document.getElementById('apkSize').textContent = this.installerData.apk.file_size_mb;
            document.getElementById('apkMinAndroid').textContent = this.installerData.apk.min_android_version;
            
            if (this.installerData.apk.release_notes) {
                document.getElementById('releaseNotes').textContent = this.installerData.apk.release_notes;
                document.getElementById('releaseNotesContainer').style.display = 'block';
            }
        }
    }

    /**
     * Détecter les capacités PWA
     */
    detectPWACapabilities() {
        const userAgent = navigator.userAgent;
        
        // Déterminer le type de navigateur et l'OS
        const isAndroid = /Android/.test(userAgent);
        const isIOS = /iPhone|iPad|iPod/.test(userAgent);
        const isChrome = /Chrome/.test(userAgent) && !/Edge/.test(userAgent);
        const isFirefox = /Firefox/.test(userAgent);
        const isSafari = /Safari/.test(userAgent) && !/Chrome/.test(userAgent);
        const isEdge = /Edge/.test(userAgent);

        // Afficher les instructions appropriées
        const androidInstructions = document.getElementById('androidInstructions');
        const desktopInstructions = document.getElementById('desktopInstructions');

        if (isAndroid && (isChrome || isEdge || isFirefox)) {
            // Android
            androidInstructions.style.display = 'block';
            desktopInstructions.style.display = 'none';
        } else if (!isAndroid && !isIOS) {
            // Desktop
            desktopInstructions.style.display = 'block';
            androidInstructions.style.display = 'none';
        } else if (isIOS) {
            // iOS
            androidInstructions.innerHTML = `
                <h5>Pour iOS:</h5>
                <ol>
                    <li>Ouvrez le navigateur Safari</li>
                    <li>Appuyez sur le bouton Partager</li>
                    <li>Sélectionnez « Sur l'écran d'accueil »</li>
                    <li>Confirmez l'installation</li>
                </ol>
            `;
            desktopInstructions.style.display = 'none';
        }

        // Vérifier si c'est installable
        this.checkPWAInstallability();
    }

    /**
     * Vérifier si la PWA est installable
     */
    checkPWAInstallability() {
        const installBtn = document.getElementById('installPwaBtn');
        const pwaStatus = document.getElementById('pwaStatusText');
        const installedMessage = document.getElementById('pwaInstalledMessage');

        if (window.navigator.standalone === true || window.matchMedia('(display-mode: standalone)').matches) {
            this.isInstalled = true;
            installBtn.style.display = 'none';
            installedMessage.style.display = 'block';
            pwaStatus.textContent = '✓ L\'application Web est déjà installée sur cet appareil';
            return;
        }

        if (!('serviceWorker' in navigator)) {
            pwaStatus.textContent = '⚠️ Votre navigateur ne supporte pas l\'installation Web';
            installBtn.style.display = 'none';
            installBtn.disabled = true;
            return;
        }

        installBtn.style.display = 'flex';
        installBtn.disabled = false;

        if (this.deferredPrompt || window.deferredPrompt) {
            pwaStatus.textContent = '✓ L\'installation Web est disponible sur cet appareil';
        } else {
            pwaStatus.textContent = 'Le site est prêt à l\'installation. Utilisez le menu du navigateur si le prompt n\'apparaît pas.';
        }
    }

    /**
     * Configurer les écouteurs d'événements PWA
     */
    setupPWAEventListeners() {
        // Événement beforeinstallprompt
        window.addEventListener('beforeinstallprompt', (e) => {
            e.preventDefault();
            window.deferredPrompt = e;
            this.deferredPrompt = e;
            
            const installBtn = document.getElementById('installPwaBtn');
            const pwaStatus = document.getElementById('pwaStatusText');
            
            installBtn.style.display = 'flex';
            installBtn.disabled = false;
            pwaStatus.textContent = '✓ L\'installation Web est disponible sur cet appareil';
        });

        // Événement appinstalled
        window.addEventListener('appinstalled', () => {
            console.log('PWA has been installed');
            this.isInstalled = true;
            
            const installBtn = document.getElementById('installPwaBtn');
            const pwaStatus = document.getElementById('pwaStatusText');
            const installedMessage = document.getElementById('pwaInstalledMessage');
            
            installBtn.style.display = 'none';
            installedMessage.style.display = 'block';
            pwaStatus.textContent = '✓ L\'application Web est maintenant installée';
            
            this.logInstallation('pwa', 'success');
            this.showNotification('✓ Application installée avec succès!', 'success');
        });

        // Vérifier la visibilité du document (app peut être lancée depuis l'écran d'accueil)
        document.addEventListener('visibilitychange', () => {
            if (!document.hidden && this.isInstalled) {
                // L'application est revenue au premier plan
                console.log('App is now visible');
            }
        });
    }

    /**
     * Installer la PWA
     */
    async installPWA() {
        if (!this.deferredPrompt && window.deferredPrompt) {
            this.deferredPrompt = window.deferredPrompt;
        }

        if (!this.deferredPrompt) {
            const pwaStatus = document.getElementById('pwaStatusText');
            pwaStatus.textContent = 'Le prompt d\'installation n\'est pas encore disponible. Utilisez le menu du navigateur pour ajouter l\'application à l\'écran d\'accueil.';
            this.showNotification('Aucun prompt d\'installation disponible. Utilisez le menu du navigateur.', 'info');
            return;
        }

        try {
            this.deferredPrompt.prompt();
            const { outcome } = await this.deferredPrompt.userChoice;
            
            console.log(`User response to the install prompt: ${outcome}`);
            
            this.deferredPrompt = null;
            
            if (outcome === 'accepted') {
                this.showNotification('✓ Installation en cours...', 'success');
            } else {
                this.showNotification('Installation annulée', 'info');
            }
        } catch (error) {
            console.error('Error during PWA installation:', error);
            this.showNotification('Erreur lors de l\'installation', 'error');
        }
    }

    /**
     * Configurer les écouteurs d'événements
     */
    setupEventListeners() {
        // Bouton de téléchargement APK
        const downloadBtn = document.getElementById('downloadApkBtn');
        if (downloadBtn) {
            downloadBtn.addEventListener('click', () => this.downloadAPK());
        }

        // Bouton d'installation PWA
        const installPwaBtn = document.getElementById('installPwaBtn');
        if (installPwaBtn) {
            installPwaBtn.addEventListener('click', () => this.installPWA());
        }

        // Bouton de fermeture
        const closeBtn = document.getElementById('closeInstaller');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => this.closeInstaller());
        }

        // Fermer en cliquant sur l'overlay
        const overlay = document.getElementById('installerOverlay');
        if (overlay) {
            overlay.addEventListener('click', (e) => {
                if (e.target === overlay) {
                    this.closeInstaller();
                }
            });
        }
    }

    /**
     * Télécharger l'APK
     */
    downloadAPK() {
        if (!this.installerData || !this.installerData.apk) {
            this.showNotification('APK non disponible', 'error');
            return;
        }

        try {
            const link = document.createElement('a');
            link.href = `/installer/api/download-apk/`;
            link.download = `sdi_market_v${this.installerData.apk.version}.apk`;
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            
            this.logInstallation('apk', 'success');
            this.showNotification('Téléchargement de l\'APK en cours...', 'success');
        } catch (error) {
            console.error('Error downloading APK:', error);
            this.showNotification('Erreur lors du téléchargement', 'error');
            this.logInstallation('apk', 'failed');
        }
    }

    /**
     * Enregistrer l'installation
     */
    logInstallation(type, status) {
        fetch('/installer/api/log-installation/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': this.getCookie('csrftoken')
            },
            body: JSON.stringify({
                type: type,
                status: status,
                timestamp: new Date().toISOString()
            })
        })
        .catch(error => {
            console.error('Error logging installation:', error);
        });
    }

    /**
     * Afficher une notification
     */
    showNotification(message, type = 'info') {
        // Créer une notification simple (peut être remplacée par un système plus avancé)
        console.log(`[${type.toUpperCase()}] ${message}`);
        
        // Optionnel: utiliser une bibliothèque de notifications si disponible
        if (typeof notify !== 'undefined') {
            notify(message, type);
        }
    }

    /**
     * Fermer le gestionnaire d'installation
     */
    closeInstaller() {
        const overlay = document.getElementById('installerOverlay');
        if (overlay) {
            overlay.classList.remove('active');
        }
        document.body.classList.remove('installer-open');
    }

    /**
     * Obtenir un cookie
     */
    getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    /**
     * Ouvrir le gestionnaire d'installation
     */
    static openInstaller() {
        const overlay = document.getElementById('installerOverlay');
        if (overlay) {
            overlay.classList.add('active');
            document.body.classList.add('installer-open');
        }
    }
}

// Initialiser automatiquement quand le DOM est prêt
document.addEventListener('DOMContentLoaded', () => {
    window.installerManager = new InstallerManager();
});

// Rendre la fonction accessible globalement
window.openInstaller = () => {
    if (window.installerManager) {
        InstallerManager.openInstaller();
    } else {
        window.installerManager = new InstallerManager();
        InstallerManager.openInstaller();
    }
};
