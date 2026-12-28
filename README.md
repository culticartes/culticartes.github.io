# Atelier vidéo CultiCartes

Disposition attendue : ce dossier dans `atelier/`, un clone de la branche `main` à côté dans `site/`.

## Le principe (depuis le 28 décembre 2026)

Baptiste a rejeté la première série : elle faisait « pub ». Son critère : en regardant, on doit avoir envie de jouer.
On ne fabrique donc plus d'affiches animées. On filme de vraies parties du jeu, avec son clavier, son doigt et ses vrais sons.

À faire :
- commencer dans l'action : l'indice est lisible à la première image, et le spectateur cherche la réponse en même temps ;
- laisser le jeu être drôle : il répond « Ce n'est pas « mon coloc » » avec le plus grand sérieux ;
- un enjeu par vidéo : une erreur, un chrono, une carte qui manque, une défaite à une lettre près ;
- couper net à la fin, sur la carte ou sur la défaite ;
- deux textes ajoutés au plus, courts, en minuscules, comme une pensée de joueur.

Interdit :
- « envoie ça à », « tague », « abonne-toi », « ton score en commentaire », « lien en bio », « gratuit », le nombre de cartes ;
- logo ajouté, écran de fin, slogan, accroche en capitales, fond jaune ou rouge, musique techno ;
- ouvrir un pack sans enjeu, ou choisir le tirage (la partie `pack` est suspendue pour cette raison).

## Filmer (`film/`)

`cd film; python3 parties.py -s mouton` : images de contrôle `mouton-00.jpg`... ; sans `-s` : `mouton.mp4` (1080 x 1920, 30 images par seconde).
Sans nom, toutes les parties sont rendues. Compter environ 1 à 2 minutes par vidéo.

- `film.py` : le moteur. `tape`, `efface`, `valide`, `doigt`, `att` (attendre), `saut` (coupe : le jeu avance sans être filmé), `cap` (texte), `pose` (cadre la partie au-dessus du clavier), `plan` et `cadre` (gros plans), `vue` (image de contrôle).
- `parties.py` : une fonction par vidéo. Pour une nouvelle vidéo, copier `mouton` (réponses absurdes), `etoile` (défaite), `poulpe` (très court), `chrono` ou `pack`, puis changer la carte et les réponses.
- Les réponses sont écrites à l'avance mais c'est le vrai jeu qui réagit. Ne jamais prétendre en légende que c'est une réaction spontanée ou un tirage chanceux.
- Garder libres : le haut (150 px), le bas (350 px) et la colonne de droite (130 px), couverts par les boutons des applications.

Choisir une carte : `python3 cartes.py` écrit `cards.json` (id, cat, name, r = rareté, cred, clues, fact).
Garder uniquement les images « Public domain » ou « CC0 » dans `cred`. Pas de personne vivante, de marque, ni de catégorie adulte (XS, X, XP, DG, C).
Une bonne carte a un premier indice qui se prête à une mauvaise réponse évidente ou idiote. Vérifier les indices sur une source fiable.

`publiees.json` : anciennes idées, à ne pas refaire. `parties.py` contient les nouvelles.
Ancien moteur, à ne plus utiliser : `v.html`, `mk.py`, `cap.py`, `legendes.json`.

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
