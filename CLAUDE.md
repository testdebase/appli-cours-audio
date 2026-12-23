# Consignes pour Claude Code

Ce dépôt sert à transformer les chapitres d'un cours de mathématiques de MP2I en appli web écoutable, pour un élève qui travaille surtout à l'oreille et au clavier.

## Première fois : installer le projet chez le professeur

Ce dépôt (github.com/testdebase/appli-cours-audio) est un modèle en lecture seule. Le professeur ne peut pas écrire dedans. Quand il demande de « mettre en place le projet », faire dans l'ordre, en lui expliquant chaque fenêtre à valider :

1. **Copier le modèle** dans le dossier de travail (`git clone`), puis couper le lien avec ce dépôt (`git remote remove origin`).
2. **Se connecter à son compte GitHub** (`gh auth login`, connexion par le navigateur : il recopie un code et clique sur Authorize). Si `gh` ou `git` manquent, les installer ou lui dire quoi cliquer.
3. **Créer un dépôt à son nom** (par exemple `appli-cours-audio`), y envoyer tout le projet, **fichiers audio compris** : retirer `audio/` et `voix/` du `.gitignore`, sinon l'appli en ligne n'aura pas de son.
4. **Se connecter à son compte Railway** (connecteur Railway de Claude s'il est activé, sinon l'outil Railway avec `railway login`).
5. **Relier Railway à son dépôt GitHub** pour que chaque envoi sur GitHub remette l'appli en ligne tout seul. La première fois, Railway doit avoir accès à ses dépôts : lui faire ouvrir railway.com, New, onglet GitHub, **Configure GitHub App**, et autoriser le dépôt. Puis créer le service à partir du dépôt, générer un nom de domaine, et lui donner le lien `…up.railway.app`.
6. Vérifier que les liens s'ouvrent et que le son marche.
7. Donner au professeur **un lien par chapitre** (`https://…up.railway.app/chapitre11.html`, `…/chapitre12.html`…) et le lien du sommaire (`https://…up.railway.app/`).

Ensuite, pour chaque nouveau chapitre ou correction : faire le travail, le montrer en local, puis l'enregistrer sur son GitHub (`git add`, `git commit`, `git push`). Railway remet l'appli en ligne tout seul. Attendre que le déploiement soit fini, vérifier la page, puis donner au professeur le lien direct du nouveau chapitre.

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

Les dossiers `audio/` et `voix/` sont générés. Ils ne sont pas dans ce modèle, pour qu'il reste léger : il faut regénérer l'audio du chapitre 11 avec ces scripts, puis l'envoyer dans le dépôt du professeur.

## Toujours montrer avant de publier

Ouvrir l'appli en local et la faire essayer au professeur avant toute mise en ligne. Il doit relire les maths : une formule mal lue est vite arrivée.

## Mise en ligne

L'appli est un site statique servi par Caddy (`Dockerfile`, `Caddyfile`). Railway construit le `Dockerfile` à la racine du dépôt. La page d'accueil doit s'appeler `index.html` : un sommaire qui mène à chaque chapitre (`chapitre11.html`, `chapitre12.html`…), avec les dossiers audio à côté.

Déposer sur GitHub ne met en ligne que si le dépôt est relié à un service Railway (étape 5 ci-dessus). Pour vérifier : le service Railway doit avoir le dépôt GitHub comme source.

## Objectif suivant

Une seule appli avec un sommaire : tous les chapitres, et pour chacun le cours, le quiz et tous les exercices du TD. Un seul lien pour toute l'année.
