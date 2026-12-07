# Proposition de script — membre 2 (environ 3 min)

## Diapo 4 — Méthode et tri des alertes (≈ 80 s)
Merci Ikram. Mon rôle était l'audit statique : lire le code sans l'exécuter. J'ai figé le code source de Mattermost Mobile sur le tag v2.46.0, qui correspond exactement à l'APK testé par Ismail. Cela représente environ 228 000 lignes de JavaScript et TypeScript, 37 fichiers natifs Android et 155 dépendances npm.

J'ai lancé quatre outils : Semgrep et mobsfscan pour les failles dans le code, npm audit pour les dépendances vulnérables et detect-secrets pour les secrets codés en dur. Ils ont produit environ 1 200 alertes. Le travail principal a été de les vérifier à la main, car la plupart sont des faux positifs. Au final, nous retenons 13 constats : 4 non conformes, 4 partiels et 5 conformes. Chaque constat a une preuve : l'extrait de code exact, la commande qui permet de le régénérer et une empreinte SHA-256. Chaque constat est aussi relié à OWASP MASVS, à une mesure de l'annexe A et, quand c'est possible, à un test dynamique d'Ismail.

## Diapo 5 — Trois constats prouvés par le code (≈ 90 s)
Voici les trois constats les plus importants.

Premier constat, SAST-NET-01, de gravité élevée. La configuration réseau Android autorise le trafic HTTP en clair et fait confiance aux autorités de certification installées par l'utilisateur. Le code contient un mécanisme d'épinglage de certificat, mais il est inactif, car le dossier des certificats est vide dans la version publique. Ismail l'a confirmé en dynamique : une AC de laboratoire suffit pour déchiffrer le trafic. Ce constat alimente le risque R1, le plus élevé, à 15 sur 25.

Deuxième constat, SAST-NET-02, également de gravité élevée. Quand on ajoute un serveur, si la connexion HTTPS échoue, l'application remplace automatiquement « https » par « http » et réessaie sans prévenir l'utilisateur. Le test dynamique confirme que le HTTP est accepté ; le scénario précis du repli fait l'objet d'un contre-test proposé.

Troisième constat, SAST-STO-02, de gravité moyenne. La protection contre les captures d'écran est désactivée par défaut et dépend d'une option liée à la licence Enterprise. Ismail a confirmé que les captures et l'aperçu des applications récentes montrent les messages, et que l'activation côté serveur reste inopérante sans cette licence.

Enfin, nous avons aussi documenté ce qui a été écarté, par exemple les 103 « secrets » détectés, dont une clé Firebase qui est publique par conception. Ismail va maintenant présenter les tests dynamiques et le plan d'action.
