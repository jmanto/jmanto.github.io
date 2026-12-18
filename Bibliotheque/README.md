# Bibliothèque

Liste consultable de mes livres : recherche (titres, nouvelles des recueils, auteurs, éditeurs), tri par colonne, filtres, ajout et modification.

## Classement des ouvrages hors fiction

Les livres hors fiction ont quatre champs supplémentaires dans `livres.json` :
`type` (Biographie, Histoire, Science…), `theme` (liste : Écrivain, Politique, Seconde Guerre mondiale…),
`periode` (liste : Antiquité, Moyen Âge, Renaissance, XVIIe siècle… ou Toutes époques) et `lieu` (liste : France, Japon, Monde…).
Les romans, nouvelles, pièces, contes, poèmes, etc. n'en ont pas.
Attention : `convertir_excel.py` régénère le fichier depuis l'Excel et **efface** ce classement.

## Fichiers

- `index.html` : la page.
- `livres.json` : les données (une ligne par livre), issues de la feuille « Livres » du fichier Excel.
- `convertir_excel.py` : régénère `livres.json` depuis le fichier Excel, si besoin :
  `python3 convertir_excel.py Bibliothèque2026.xlsx livres.json` (nécessite `pip install openpyxl`).

## Mise en ligne sur GitHub Pages

1. Créer un dépôt sur GitHub (par ex. `bibliotheque`) et y déposer ces fichiers (bouton « Add file › Upload files »).
2. Dans le dépôt : Settings › Pages › Source : « Deploy from a branch », branche `main`, dossier `/ (root)`.
3. La page est disponible après une minute à l'adresse `https://<utilisateur>.github.io/bibliotheque/`.

## Modifier la liste depuis la page

1. Sur GitHub : Settings (du compte) › Developer settings › Personal access tokens › Fine-grained tokens › Generate new token.
   - Repository access : « Only select repositories » › ce dépôt.
   - Permissions › Repository permissions › Contents : « Read and write ».
2. Sur la page : « Mode édition » › « ⚙︎ GitHub », saisir le nom d'utilisateur, le dépôt et le jeton.
3. Ajouter ou modifier des livres, puis cliquer sur « Publier sur GitHub ».

Le jeton reste dans le navigateur où il a été saisi (il faut le saisir sur chaque appareil). Les modifications non publiées sont conservées dans le navigateur jusqu'à la publication.
« Exporter .xlsx » télécharge la liste à jour au format Excel.
