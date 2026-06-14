# SDI Market Android

Ce dossier contient un projet Android minimal pour le repo.

## Étapes pour générer un APK signé

1. Ouvre Android Studio.
2. Sélectionne `Open an existing project` et choisis le dossier `android_app`.
3. Crée ou copie un fichier `local.properties` avec le chemin du SDK Android :
   ```properties
   sdk.dir=C:\\Users\\<ton-utilisateur>\\AppData\\Local\\Android\\Sdk
   ```
4. Si Android Studio ne génère pas encore les fichiers Gradle Wrapper, restaure-les ou crée un `gradle/wrapper/gradle-wrapper.properties`.
5. Le fichier `gradle/wrapper/gradle-wrapper.jar` est maintenant présent dans le projet, ce qui permet à Gradle Wrapper de fonctionner une fois Java et le SDK installés.
6. Dans Android Studio, va dans `Build > Generate Signed Bundle / APK...`.
7. Choisis `APK`, puis sélectionne ton keystore et ton alias.
8. Génére l’APK.

## Importer l’APK dans Django

Une fois l’APK signé généré, exécute :

```bash
cd "c:\wamp64\www\SDI STORE 1\sdi_market"
python upload_real_apk.py "C:\chemin\vers\ton-app-release.apk" 2.0.0 --min-android=8.0 --release-notes="APK signé de production" --active
```

## Limitations

- Le build Android ne peut pas être exécuté ici si le SDK Android et Java ne sont pas installés.
- Le fichier `gradle-wrapper.jar` n’est pas inclus dans le repo, donc il faudra soit générer le wrapper depuis Android Studio, soit ajouter le jar à `android_app/gradle/wrapper/`.
- Android Studio doit être utilisé pour générer le vrai `gradle-wrapper` et l’APK signé.
