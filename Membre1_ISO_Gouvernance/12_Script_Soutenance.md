# Proposition de script — membre 1 (environ 3 min)

## Diapo 1 — Contexte et objectif (≈ 50 s)
Bonjour. Notre projet porte sur l’audit de la sécurité d’une application mobile React Native, Mattermost Mobile, version 2.46.0. C’est une application de messagerie qui traite des données comme les identifiants, les jetons de session et les messages. L’objectif est d’identifier les risques techniques, de vérifier les protections existantes et de rapprocher nos observations des contrôles pertinents de l’ISO 27001:2013. Il s’agit d’un audit académique, et non d’une certification du SMSI de Mattermost.

## Diapo 2 — Périmètre et démarche (≈ 60 s)
Nous avons limité l’audit à Android et à un serveur local Mattermost, avec des comptes fictifs. Nous n’avons pas testé iOS ni le serveur de production. Nada s’est chargée de l’analyse statique du code et des dépendances, Ismail des tests dynamiques et des risques, et ma partie concerne le cadrage, l’inventaire des actifs, l’analyse ISO et la consolidation. Notre démarche repose sur OWASP MASVS et MASTG pour les tests techniques, et sur la grille ISO du professeur pour la partie gouvernance. Les preuves sont reliées à chaque constat dans le registre.

## Diapo 3 — Passage à la conformité (≈ 65 s)
Nous avons consolidé 13 constats statiques et 23 entrées dynamiques. Dans la matrice ISO, j’ai analysé les 100 critères organisationnels et les 114 mesures de l’annexe A. Comme nous n’avons pas accès au SMSI de l’entreprise, je n’ai pas attribué de note aux exigences organisationnelles. Huit mesures ont été évaluées uniquement au périmètre du projet et du laboratoire, dont trois Plutôt Vrai et cinq Plutôt Faux. Les autres sont justifiées comme non évaluées, et non comme non conformes. Les résultats les plus importants concernent le réseau, les sessions et le stockage local. Nada va maintenant vous présenter les causes techniques relevées pendant l’audit statique.
