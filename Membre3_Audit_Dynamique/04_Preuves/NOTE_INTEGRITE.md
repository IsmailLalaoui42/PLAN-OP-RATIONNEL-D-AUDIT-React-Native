# Note d'intégrité des preuves DAST

Vérification faite le 7 décembre 2026, lors de la finalisation du dépôt, avec `lab/scripts/verifier_manifest.py`.

Les colonnes d'origine de `MANIFEST.csv` (`horodatage_utc`, `test_id`, `fichier`, `sha256`, `commande`) n'ont pas été modifiées. La colonne `sha256` contient toujours l'empreinte calculée au moment de la capture. Deux colonnes ont été ajoutées :

| Colonne | Contenu |
|---|---|
| `sha256_actuel` | Empreinte SHA-256 du fichier tel qu'il est versionné dans le dépôt |
| `etat_integrite` | `identique`, `modifie_apres_capture`, `hors_depot` ou `ajoute_a_posteriori` |

## Résultat

| État | Lignes | Signification |
|---|---:|---|
| `identique` | 50 | Le fichier versionné est celui qui a été haché à la capture. |
| `modifie_apres_capture` | 20 | Le fichier a été réécrit après le calcul de l'empreinte, par une réexécution du script de capture ou par le masquage des secrets. Le contenu d'origine n'a pas pu être reconstitué. |
| `hors_depot` | 1 | Donnée brute du bac à sable (`SessionAttributesDataStore.preferences_pb`), volontairement non versionnée. Son empreinte de capture reste consignée. |
| `ajoute_a_posteriori` | 1 | `DAST-NET-05/network_security_config.xml`, présent dans le dépôt mais absent du manifeste ; ajouté sans commande de capture. |

Pour les 20 fichiers `modifie_apres_capture`, l'empreinte de référence est désormais `sha256_actuel`. Ce sont des sorties textuelles de commandes, qui peuvent être régénérées avec la commande indiquée sur le banc d'essai du dossier `lab/`. Dans plusieurs d'entre eux, une partie du texte est encodée en Windows-1252 (les accents s'affichent mal sur GitHub). Leur contenu n'a pas été converti, afin de ne pas modifier davantage les preuves.

Pour relancer la vérification :

```bash
python3 lab/scripts/verifier_manifest.py 04_Preuves
```
