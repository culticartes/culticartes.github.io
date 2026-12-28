# Atelier vidéo CultiCartes

Disposition attendue : ce dossier dans `atelier/`, un clone de la branche `main` à côté dans `site/`.

1. Choisir des cartes : `python3 cartes.py` écrit `cards.json` (id, cat, name, r = rareté, cred, clues, fact).
   Garder uniquement les images « Public domain » ou « CC0 » dans `cred`. Pas de personne vivante, de marque, ni de catégorie adulte (XS, X, XP, DG, C).
2. Capturer les cartes : `python3 cap.py N39 M36` crée `c/<id>.png`.
3. Écrire `spec.json` : même forme que `publiees.json`. Types de scènes : hook, card, wall, four, clue, end.
   Fonds : y jaune, b bleu, r rouge, n nuit. Une vidéo dure 13 à 17 secondes et finit par `end`.
4. Vérifier les images : `mkdir -p s; python3 mk.py -s` crée `s/*.jpg`. Le nom d'une vidéo commence par deux chiffres.
5. Rendre : `python3 mk.py` crée les `.mp4` (1080 x 1920) avec un rythme généré.

## Fabrication du jeu

Le dossier `jeu/` garde les scripts qui construisent le site (branche `main`) : `build.py` assemble la page, `v30.js` contient l’arrivée rapide, le défi par lien, les défis passés et le rappel, `dev.py` crée les pages de devinettes. `jours.py` vérifie les défis des 460 premiers jours : le lancer après chaque changement.

`v32.css` et `v32.py` ajoutent le thème « album de vignettes », le bouton des packs en fin de partie, le compteur complet et la règle unique de 30 secondes. Ils s'appliquent à la page déjà construite par `build.py`. `RESTE` est le nombre de cartes visibles de l'encyclopédie qui ne sont pas dans les cartes de démarrage : `RESTE=33619 python3 ../atelier/jeu/v32.py`, depuis le dossier du site.

## Comptes joueurs (v33)
`comptes.js` vit sur la branche main. Il reste éteint tant que `comptes` est vide dans `config.js`.
Pour l'allumer : projet Firebase, connexion e-mail/mot de passe activée, base Firestore en Europe,
règles de `jeu/firestore.rules` publiées, puis clé web et identifiant du projet dans `config.js`.
Essai complet sur le simulateur Firebase : `jeu/essai_comptes.py`.

## Thème, tirages et marché (v34)
`jeu/v34.py` applique `jeu/v34.css`, les sons, les chances des packs et `marche.js`.
Le marché entre joueurs s'allume avec les comptes : il faut en plus la connexion **anonyme** activée dans Firebase.
Règles de la base : `jeu/firestore.rules`. Essai sur le simulateur : `jeu/essai_marche.py`.
