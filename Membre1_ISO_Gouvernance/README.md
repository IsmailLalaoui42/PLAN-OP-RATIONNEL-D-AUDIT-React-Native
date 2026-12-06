# Membre 1 — ISO / Gouvernance

**Ikram Tifardine** — ENSA Béni Mellal, module Compliance et Gouvernance International  
Encadrant : **Pr. Abdelhadi Zineddine**  
Équipe : Ikram Tifardine, Nada Elaali, Ismail Laalaoui Rachidi  
Cible : Mattermost Mobile 2.46.0 (build 835), Android, serveur de labo Mattermost 12.1.0 (Team).  
Consolidation : 06/12/2026.

## Livrables

| Fichier | Objet |
|---|---|
| `01_Charte_Audit.pdf` | Cadrage, responsabilités, règles de preuve |
| `02_Inventaire_Actifs.xlsx` | 12 actifs et classification proposée C/I/D |
| `03_Matrice_ISO.xlsx` | 100 critères des articles 4–10 ; 114 mesures de l’annexe A ; justifications ligne à ligne |
| `04_Preuves/` | Index CSV et liens vers les preuves M2/M3, limites |
| `05_Grille_ISO_27001.xlsx` | Grille originale du professeur : neuf onglets et formules d’origine conservés |
| `06_Registre_Constats_Consolide.xlsx` | 36 entrées : 13 SAST et 23 DAST (dont un contre-test) |
| `07_Risques_et_Plan_Action.xlsx` | R1–R5 cotés par M3, R6–R8 proposés par M1 ; contre-tests |
| `08_Synthese_Conformite.pdf` | Résultats et limites de l’évaluation |
| `09_Declaration_Applicabilite_Pedagogique.pdf` | Applicabilité pédagogique et renvoi à la matrice complète |
| `10_Rapport_Final_Consolide.pdf` | Rapport consolidé de travail à relire par le groupe |
| `11_Tableau_de_Bord.html` | Tableau de bord autonome, filtres de recherche |
| `12_Soutenance_Membre1.pdf` | 3 diapositives de cadrage et gouvernance |
| `12_Script_Soutenance.md` | Proposition de prise de parole (3 min) |

## Résultats

| Audit | Conformes au test | Partiels | Non conformes au test | À vérifier | Contre-test | Total |
|---|---:|---:|---:|---:|---:|---:|
| SAST | 5 | 4 | 4 | 0 | 0 | 13 |
| DAST | 14 | 3 | 4 | 1 | 1 | 23 |
| Total | 19 | 7 | 8 | 1 | 1 | 36 |

Les 36 entrées ne sont pas 36 vulnérabilités distinctes. Les écarts prioritaires sont les flux HTTP/AC utilisateur (R1, 15/25) et les sessions (R2, 12/25), puis R4 (9/25), R3 (8/25) et R5 (4/25). Les risques R6–R8 sont des propositions non cotées. Aucun risque résiduel n’est accepté et aucune correction n’est déclarée close.

## Grille ISO : utilisation et limites

Ouvrir `05_Grille_ISO_27001.xlsx` avec Microsoft Excel (recalcul automatique activé ; si le lecteur ne recalcule pas, les caches historiques peuvent subsister). Le classeur original est conservé ; seuls les champs de saisie nécessaires et l'option de recalcul ont été modifiés. Les quatre feuilles d'évaluation et plan d'action ne sont pas reconstruites ; les feuilles de résultats et graphiques du modèle demeurent en place. Les 100 critères organisationnels restent NE, les 114 mesures sont documentées, 8 mesures notées dans le périmètre académique (3 Plutôt Vrai, 5 Plutôt Faux), 106 non évaluées. Les cellules de choix non évaluées conservent le libellé initial du modèle et les commentaires renvoient à la matrice. Couverture : 7,0 %. La moyenne illustrative des huit notes (44,5 %) n'est pas un taux de conformité ISO. Les pondérations fixes de la grille traitent les critères non renseignés d'une manière qui interdit une interprétation du score global comme conformité du SMSI.

Les mentions NE ne sont ni des non-conformités organisationnelles ni des exclusions officielles. L'onglet déclaration n'est pas signé. Le modèle contient notamment `cr 95` répété et un libellé répété en mesure 61 ; aucune correction silencieuse du référentiel. Les évaluations Plutôt Vrai/Faux sont une adaptation pédagogique des niveaux de véracité à des observations ponctuelles, explicitée dans la matrice.

## Traçabilité

- [Données SAST M2](https://github.com/IsmailLalaoui42/PLAN-OP-RATIONNEL-D-AUDIT-React-Native/blob/main/Membre2_Audit_Statique/livrables/donnees_sast.json)
- [Données DAST M3](https://github.com/IsmailLalaoui42/PLAN-OP-RATIONNEL-D-AUDIT-React-Native/blob/main/Membre3_Audit_Dynamique/livrables/donnees_audit.json)
- [Registre et plan M3](https://github.com/IsmailLalaoui42/PLAN-OP-RATIONNEL-D-AUDIT-React-Native/blob/main/Membre3_Audit_Dynamique/livrables/risques_et_plan.json)
- Tag source `v2.46.0`, commit `655df13b131da6810f4f073622c925af1b87c3fb`.
- APK SHA-256 rapporté par M3 : `54f37cd0a38ca028f7be9eb55aae88f37c63d2a2f0c492a086c474030cb2f068`.
- Plan opérationnel (p. 1–4) et grille pédagogique originaux fournis.

Les constats sont synthétisés depuis les JSON et l'arbre main ; aucune nouvelle exécution ni capture et aucune vérification individuelle des empreintes. La preuve SAST-STO-01/01_jeton_keystore.txt, citée dans le JSON M2, n'apparaît pas dans l'arbre consulté. Le registre note la corroboration DAST-STO-01. Le repli HTTPS vers HTTP et le lien magique rapportés dans le SAST nécessitent des contre-tests distincts ; le DAST confirme l'acceptation de HTTP explicite. Le serveur n'est pas Enterprise et la session de 180 jours est lue en configuration. La déclaration d'applicabilité est pédagogique, pas une SoA d'un SMSI approuvé. Les pilotes, classifications, risques supplémentaires et décisions M1 sont proposés et non validés par l'organisation.

## Dépôt

Ajouter ce dossier `Membre1_ISO_Gouvernance/` à côté des dossiers `Membre2_Audit_Statique/` et `Membre3_Audit_Dynamique/`, sans copier leurs preuves ni les écraser. Avant la remise collective, relire le rapport et vérifier les références, l'état des preuves et la cohérence du plan. Le dépôt n'a pas été modifié automatiquement.
