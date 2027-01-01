Logiciel visé par l'utilisateur : PhotoCraft (le launcher n'est pas l'objectif). Kit livré : photocraft-macos-10.13.zip (patch.py, construire.sh, workflow GitHub).

Correctifs : cible 10.13 ; winit (thème, 10.14) ; rustls-platform-verifier (SecTrustEvaluate) ; mise à jour auto désactivée sur macOS.

État : cargo check de photocraft + photocraft-cli (--features heif) réussi pour x86_64-apple-darwin. Pas d'édition de liens (pas de SDK Apple ici), pas de DMG produit, rien testé sur 10.13. Prochaine étape : lancer le workflow GitHub, puis tester sur le Mac ; rapporter les erreurs.

Mise à jour du 01/01/2027 : l'utilisateur indique que ça marche. Publié sur https://github.com/paulmecano/artcraft_10.11/ (contenu non vérifié). GPU du Mac : Metal GPUFamily1 v3.
