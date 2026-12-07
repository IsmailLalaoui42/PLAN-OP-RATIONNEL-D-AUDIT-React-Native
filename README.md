# Plan opérationnel d'audit — application React Native

Projet de fin de module **Compliance et Gouvernance International** — ENSA Béni Mellal  
Encadrant : **Pr. Abdelhadi Zineddine**

Il s'agit de l'audit technique d'une application mobile React Native, complété par un auto-diagnostic fondé sur la grille pédagogique ISO/IEC 27001:2013. C'est un exercice académique : **il ne s'agit pas d'une certification ISO**. L'édition en vigueur de la norme est la 2022.

## Cible

| Élément | Valeur |
|---|---|
| Application | Mattermost Mobile 2.46.0 (build 835), paquet `com.mattermost.rnbeta` |
| Code source | [mattermost/mattermost-mobile](https://github.com/mattermost/mattermost-mobile), tag `v2.46.0`, commit `655df13b131da6810f4f073622c925af1b87c3fb` |
| APK testé | SHA-256 `54f37cd0a38ca028f7be9eb55aae88f37c63d2a2f0c492a086c474030cb2f068` |
| Environnement | Émulateur Pixel 6, Android 14 (API 34) ; serveur Mattermost 12.1.0 isolé (Docker, licence Team) |
| Hors périmètre | iOS, serveur de production, données réelles, SMSI de l'organisation |

Tous les tests ont été faits sur un serveur de laboratoire local, avec des comptes fictifs.

## Équipe et rôles

| Rôle | Membre | Dossier |
|---|---|---|
| Membre 1 — ISO / Gouvernance | Ikram Tifardine | [`Membre1_ISO_Gouvernance/`](Membre1_ISO_Gouvernance/) |
| Membre 2 — Audit statique (SAST) | Nada Elaali | [`Membre2_Audit_Statique/`](Membre2_Audit_Statique/) |
| Membre 3 — Audit dynamique / Risques (DAST) | Ismail Laalaoui Rachidi | [`Membre3_Audit_Dynamique/`](Membre3_Audit_Dynamique/) |

Référentiels : OWASP MASVS 2.x et MASTG pour les tests techniques ; grille ISO 27001:2013 du professeur pour la gouvernance.

## Livrables demandés par le plan (§ 7)

| Livrable attendu | Où le trouver |
|---|---|
| 01 Charte d'audit | [`Membre1_ISO_Gouvernance/01_Charte_Audit.pdf`](Membre1_ISO_Gouvernance/01_Charte_Audit.pdf) |
| 02 Grille ISO 27001 complétée | [`Membre1_ISO_Gouvernance/05_Grille_ISO_27001.xlsx`](Membre1_ISO_Gouvernance/05_Grille_ISO_27001.xlsx) et la matrice justifiée [`03_Matrice_ISO.xlsx`](Membre1_ISO_Gouvernance/03_Matrice_ISO.xlsx) |
| 03 Registre des constats | [`Membre1_ISO_Gouvernance/06_Registre_Constats_Consolide.xlsx`](Membre1_ISO_Gouvernance/06_Registre_Constats_Consolide.xlsx) (36 entrées) |
| 04 Preuves | [`Membre2_Audit_Statique/04_Preuves/`](Membre2_Audit_Statique/04_Preuves/) et [`Membre3_Audit_Dynamique/04_Preuves/`](Membre3_Audit_Dynamique/04_Preuves/), chacun avec un `MANIFEST.csv` (horodatage, commande, SHA-256 ; état d'intégrité des preuves DAST dans [`NOTE_INTEGRITE.md`](Membre3_Audit_Dynamique/04_Preuves/NOTE_INTEGRITE.md)) ; index commun dans [`Membre1_ISO_Gouvernance/04_Preuves/`](Membre1_ISO_Gouvernance/04_Preuves/) |
| 05 Rapport final | [`05_Rapport_Final.pdf`](05_Rapport_Final.pdf) (58 pages, source LaTeX dans [`05_Rapport_Source/`](05_Rapport_Source/), à compiler avec XeLaTeX) ; version intermédiaire : [`Membre1_ISO_Gouvernance/10_Rapport_Final_Consolide.pdf`](Membre1_ISO_Gouvernance/10_Rapport_Final_Consolide.pdf) |
| 06 Soutenance | [`06_Soutenance.pdf`](06_Soutenance.pdf) (8 diapositives). Parties et scripts : [M1](Membre1_ISO_Gouvernance/12_Script_Soutenance.md) diapos 1–3, [M2](Membre2_Audit_Statique/12_Script_Soutenance.md) diapos 4–5, [M3](Membre3_Audit_Dynamique/12_Script_Soutenance.md) diapos 6–8 |

Autres pièces : inventaire des actifs, risques et plan d'action, synthèse de conformité, déclaration d'applicabilité pédagogique ([`Membre1_ISO_Gouvernance/`](Membre1_ISO_Gouvernance/)) ; tableaux de bord HTML ([M1](Membre1_ISO_Gouvernance/11_Tableau_de_Bord.html), [M3](Membre3_Audit_Dynamique/livrables/tableau_de_bord.html)) ; données brutes au format JSON ([SAST](Membre2_Audit_Statique/livrables/donnees_sast.json), [DAST](Membre3_Audit_Dynamique/livrables/donnees_audit.json), [risques](Membre3_Audit_Dynamique/livrables/risques_et_plan.json)).

## Résultats

| Audit | Conformes au test | Partiels | Non conformes au test | À vérifier | Contre-test | Total |
|---|---:|---:|---:|---:|---:|---:|
| SAST | 5 | 4 | 4 | 0 | 0 | 13 |
| DAST | 14 | 3 | 4 | 1 | 1 | 23 |
| **Total** | **19** | **7** | **8** | **1** | **1** | **36** |

Les 36 entrées ne correspondent pas à 36 vulnérabilités distinctes : plusieurs constats statiques expliquent la cause d'un même effet observé en dynamique.

Risques prioritaires (vraisemblance × impact, sur 25) :

| ID | Risque | Score | Constats DAST (M3) | Cause statique (M2) |
|---|---|---:|---|---|
| R1 | Interception du trafic : AC utilisateur acceptée, pas d'épinglage, HTTP accepté | 15 | DAST-NET-03, DAST-NET-05 | SAST-NET-01, SAST-NET-02 |
| R2 | Session mobile de 180 jours, sans expiration par inactivité ni second facteur | 12 | DAST-AUTH-06 | — |
| R4 | Contenu visible dans les captures d'écran et l'aperçu des applications récentes | 9 | DAST-STO-07, CT-STO-07 | SAST-STO-02 |
| R3 | Messages et jeton stockés en clair dans le bac à sable de l'application | 8 | DAST-STO-01 | SAST-STO-01 |
| R5 | Écarts mineurs : énumération par temps de réponse, demandes d'autorisation répétées | 4 | DAST-AUTH-02, DAST-PLT-03 | — |

Les risques R6–R8 sont proposés par le Membre 1 sans cotation ([`07_Risques_et_Plan_Action.xlsx`](Membre1_ISO_Gouvernance/07_Risques_et_Plan_Action.xlsx)).

Côté ISO : 100 critères des articles 4–10 documentés mais non notés (pas d'accès au SMSI de l'organisation) ; 8 mesures de l'annexe A sur 114 évaluées au périmètre du laboratoire (3 « Plutôt Vrai », 5 « Plutôt Faux »). **Aucun score global de conformité ISO n'est déclaré.**

## Reproduire

- **Audit statique** : commandes dans [`Membre2_Audit_Statique/README.md`](Membre2_Audit_Statique/README.md). `scripts/ev.py` régénère toutes les preuves depuis le tag `v2.46.0`.
- **Banc d'essai dynamique** : `cd Membre3_Audit_Dynamique/lab && python3 scripts/gen_pki.py && docker compose -p mmlab up -d`. Ports locaux : 8065 (HTTP, test NET-03), 8443 (HTTPS de référence), 8444 (nom d'hôte incorrect), 8445 (certificat expiré).

Aucun secret n'est versionné : la PKI de laboratoire et les comptes de test sont exclus par le `.gitignore`.

## Limites

- Audit applicatif ponctuel sur Android uniquement ; iOS et le serveur de production ne sont pas couverts.
- Serveur sans licence Enterprise : les protections mobiles sous licence (anti-capture, biométrie, détection root) n'ont pas pu être validées côté application.
- SAST-NET-02 (repli HTTPS → HTTP) et SAST-PLT-01 (lien magique) sont déduits du code ; des contre-tests dynamiques sont proposés.
- La grille ISO est un support pédagogique : « non évalué » ne signifie ni non conforme ni exclu.

## Structure

```
.
├── Plan_Audit_React_Native_3_Semaines.pdf   # Plan opérationnel fourni
├── 05_Rapport_Final.pdf                     # Rapport final consolidé
├── 05_Rapport_Source/                       # Source LaTeX du rapport (XeLaTeX)
├── 06_Soutenance.pdf                        # Soutenance complète (diapos 1–8)
├── Membre1_ISO_Gouvernance/                 # Charte, actifs, matrice et grille ISO, registre, risques, rapport final
├── Membre2_Audit_Statique/                  # Inventaire, sorties d'outils, preuves SAST, constats JSON, scripts
└── Membre3_Audit_Dynamique/                 # Banc d'essai, preuves DAST, constats, risques et plan correctif
```
