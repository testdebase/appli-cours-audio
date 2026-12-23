# Consignes pour Claude Code

Ce dépôt sert à transformer les chapitres d'un cours de mathématiques de MP2I en appli web écoutable, pour un élève qui travaille surtout à l'oreille et au clavier.

## Le modèle à suivre

`chapitre11.html` est l'appli du chapitre 11, déjà validée par l'élève. Chaque nouveau chapitre doit reprendre exactement la même structure, le même style et les mêmes raccourcis clavier :

- **Cours** : découpé en petits blocs (définition, proposition, preuve, remarque, exemple, mise en garde, méthode, question du cours avec réponse). Chaque bloc a son fichier audio. On avance, on revient, on répète.
- **Quiz** : questions à 3 choix, réponse au clavier (touches 1, 2, 3), correction lue avec une explication.
- **Exercices du TD** : énoncé, indices progressifs, solution, le tout lu à voix haute. Mettre **tous** les exercices du TD, pas une sélection.
- **Pistes audio** : le cours entier en longues pistes, pour l'écouter comme un podcast.
- Gros caractères, mode fort contraste, navigation complète au clavier.

Le contenu du chapitre 11 est dans `contenu_chapitre11.js` (tableaux `COURS`, `TD`, `QUIZ`). Un nouveau chapitre = un nouveau fichier `contenu_chapitreXX.js` sur le même format, et une page `chapitreXX.html` faite à partir de `modele.html`.

## Règles pour le texte lu

- Toutes les formules sont écrites en mots, comme on les dirait à l'oral : « x appartient à E », « f rond g », « x puissance moins un », « grand K désigne R ou C ».
- Pas de LaTeX, pas de symboles dans le texte lu.
- Phrases courtes. Garder le vocabulaire et les notations du professeur.
- Ne rien inventer : tout vient du chapitre et de la feuille de TD fournis. Si une correction de TD manque, la rédiger et le signaler au professeur pour qu'il la relise.

## Fabriquer l'audio

Les scripts ont été écrits pour le chapitre 11 : adapter les noms de fichiers (contenu, dossiers `audio/` et `voix/`) à chaque nouveau chapitre.

Voix : `fr-FR-HenriNeural` de l'outil gratuit `edge-tts`, ralentie de 12 % (voir `lent.py`, qui ajoute aussi de petites pauses autour des opérateurs).

1. `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
2. `node textes.js` : fabrique `blocs.json` (un texte par bloc) et `segments.json` (les longues pistes) à partir de `contenu.js`.
3. `python gen_blocs.py` : un mp3 par bloc dans `voix/`.
4. `python gen_henri.py` : les longues pistes dans `audio/` (utilise `afconvert`, présent sur Mac ; sur Windows, utiliser `ffmpeg` à la place).

Les dossiers `audio/` et `voix/` sont générés : ils ne sont pas dans le dépôt.

## Toujours montrer avant de publier

Ouvrir l'appli en local et la faire essayer au professeur avant toute mise en ligne. Il doit relire les maths : une formule mal lue est vite arrivée.

## Mise en ligne

L'appli est un site statique servi par Caddy (`Dockerfile`, `Caddyfile`). La page principale doit s'appeler `index.html`, avec les dossiers `audio/` et `voix/` à côté.

Attention : déposer les fichiers sur GitHub ne met rien en ligne. Deux façons de faire :

1. **Depuis l'ordinateur (la plus simple, utilisée pour le chapitre 11)** : se connecter à Railway (connecteur Railway de Claude, ou `railway login` avec l'outil Railway), puis `railway up` dans un dossier qui contient `Dockerfile`, `Caddyfile`, `index.html`, `audio/` et `voix/`. Après chaque correction, refaire `railway up`. Le lien `…up.railway.app` ne change pas.
2. **Mise à jour automatique** : le professeur crée son propre dépôt GitHub (celui-ci n'est qu'un modèle en lecture). Il faut alors y mettre aussi `audio/` et `voix/` (les retirer du `.gitignore`), puis sur railway.com : New, onglet GitHub, Configure GitHub App, choisir le dépôt, Deploy. Ensuite chaque `git push` remet l'appli en ligne.

## Objectif suivant

Une seule appli avec un sommaire : tous les chapitres, et pour chacun le cours, le quiz et tous les exercices du TD. Un seul lien pour toute l'année.
