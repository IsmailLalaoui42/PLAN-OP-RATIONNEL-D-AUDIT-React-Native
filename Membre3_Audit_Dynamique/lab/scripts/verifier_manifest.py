"""Vérifie 04_Preuves/MANIFEST.csv et ajoute l'état d'intégrité de chaque preuve.

Usage : python3 verifier_manifest.py <dossier 04_Preuves> [--ecrire]

Le script n'efface aucune valeur d'origine : la colonne sha256 garde l'empreinte
calculée au moment de la capture. Deux colonnes sont ajoutées :
  sha256_actuel    empreinte du fichier tel qu'il est versionné
  etat_integrite   identique | modifie_apres_capture | hors_depot | ajoute_a_posteriori
"""
import csv
import hashlib
import os
import sys
from datetime import datetime, timezone

base = sys.argv[1]
ecrire = '--ecrire' in sys.argv
chemin = os.path.join(base, 'MANIFEST.csv')
champs_origine = ['horodatage_utc', 'test_id', 'fichier', 'sha256', 'commande']


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


with open(chemin, newline='', encoding='utf-8') as f:
    lignes = list(csv.DictReader(f, delimiter=';'))

listes = set()
compte = {}
for l in lignes:
    p = os.path.join(base, l['fichier'])
    if l['fichier'].startswith('/') or not os.path.exists(p):
        l['sha256_actuel'], l['etat_integrite'] = '', 'hors_depot'
    else:
        listes.add(os.path.normpath(l['fichier']))
        l['sha256_actuel'] = sha(p)
        if l.get('etat_integrite') == 'ajoute_a_posteriori':
            pass
        else:
            l['etat_integrite'] = 'identique' if l['sha256_actuel'] == l['sha256'] else 'modifie_apres_capture'
    compte[l['etat_integrite']] = compte.get(l['etat_integrite'], 0) + 1

# Fichiers présents mais absents du manifeste
maintenant = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
for racine, _, fichiers in os.walk(base):
    for nom in sorted(fichiers):
        rel = os.path.normpath(os.path.relpath(os.path.join(racine, nom), base))
        if nom in ('MANIFEST.csv', 'NOTE_INTEGRITE.md') or rel in listes:
            continue
        h = sha(os.path.join(base, rel))
        lignes.append({'horodatage_utc': maintenant, 'test_id': rel.split(os.sep)[0], 'fichier': rel.replace(os.sep, '/'),
                       'sha256': h, 'commande': 'ajout au manifeste lors de la finalisation (aucune commande de capture enregistrée)',
                       'sha256_actuel': h, 'etat_integrite': 'ajoute_a_posteriori'})
        compte['ajoute_a_posteriori'] = compte.get('ajoute_a_posteriori', 0) + 1

print(compte)
if ecrire:
    entete = champs_origine + ['sha256_actuel', 'etat_integrite']
    with open(chemin, 'w', newline='', encoding='utf-8') as f:
        # Écriture brute, comme le manifeste d'origine (aucun champ ne contient « ; »).
        f.write(';'.join(entete) + '\n')
        for l in lignes:
            f.write(';'.join(l[c] for c in entete) + '\n')
