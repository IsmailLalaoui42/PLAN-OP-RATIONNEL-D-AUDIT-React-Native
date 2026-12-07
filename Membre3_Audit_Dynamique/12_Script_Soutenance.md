# Proposition de script — membre 3 (environ 3 min 30 s)

## Diapo 6 — Tests dynamiques (≈ 75 s)
Merci Nada. Ma partie consistait à tester l'application en fonctionnement. J'ai installé l'APK officiel 2.46.0 sur un émulateur Pixel 6 sous Android 14 et je l'ai connecté à un serveur Mattermost local, avec uniquement des comptes fictifs. Cela donne 23 entrées de test : 14 conformes, 3 partielles, 4 non conformes, une à vérifier et un contre-test.

Plusieurs protections fonctionnent bien. Le compte est verrouillé après dix échecs, le jeton est refusé après la déconnexion, les accès à un canal privé sont refusés et les certificats invalides sont rejetés. En revanche, l'application accepte une adresse en HTTP : l'identifiant, le mot de passe et le jeton passent alors en clair. Si une autorité de certification est installée par l'utilisateur, le trafic HTTPS peut aussi être déchiffré. Cela confirme les causes trouvées par Nada dans le code. Enfin, la session mobile dure 180 jours et les messages restent visibles dans les captures d'écran.

## Diapo 7 — Synthèse des risques (≈ 60 s)
Nous avons évalué cinq risques en multipliant la vraisemblance par l'impact. Les deux plus élevés sont R1, l'interception du trafic, à 15 sur 25, et R2, la session de 180 jours sans second facteur, à 12. Ces deux risques se renforcent : un jeton intercepté en clair resterait valable jusqu'à six mois. Viennent ensuite l'exposition par les captures d'écran, à 9, et les données lisibles sur l'appareil, à 8. R5 est un risque faible.

## Diapo 8 — Plan d'action et conclusion (≈ 75 s)
Pour chaque risque, nous proposons une action et un contre-test pour vérifier qu'elle fonctionne. En priorité haute : imposer HTTPS et retirer la confiance aux autorités ajoutées par l'utilisateur, puis raccourcir les sessions à 720 heures avec une expiration par inactivité et la MFA. Ensuite, chiffrer la base locale et bloquer les captures sur les écrans sensibles.

Pour conclure : les contrôles côté serveur tiennent bien, mais les faiblesses portent sur le réseau, la durée des sessions et les données sur l'appareil. C'est un audit académique : huit mesures ISO sur 114 ont été notées, et nous ne déclarons aucun score global de conformité. La prochaine étape serait de corriger R1 et R2, puis de rejouer les contre-tests. Merci de votre attention.
