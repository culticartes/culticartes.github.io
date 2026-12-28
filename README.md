# Atelier vidéo CultiCartes

Disposition attendue : ce dossier dans `atelier/`, un clone de la branche `main` à côté dans `site/`.

## Le principe (depuis le 28 décembre 2026, deuxième version)

Baptiste a rejeté deux séries. La première faisait « pub ». La deuxième filmait des parties tapées au clavier avec les sons du jeu : bruitages « beaucoup trop enfantins et désagréables aux oreilles », et aucune envie de jouer.
On fait maintenant des mèmes de 5 à 15 secondes : une phrase où l'on se reconnaît, des cartes en grand, une chute, une vraie musique.

À faire :
- une seule idée par vidéo, comprise en deux secondes ;
- la carte porte la blague : son nom, son image, sa rareté (« Pou du pubis », épique) ;
- texte en minuscules, police TikTok Sans, ton d'un joueur qui parle à ses potes ;
- musique d'orchestre du domaine public, coupes calées sur un temps fort du morceau ;
- finir sur la chute, sans rien après.

Interdit :
- les sons du jeu, les bruits de clavier et tout bruitage fabriqué ;
- filmer quelqu'un qui répond au quiz au clavier ;
- « envoie ça à », « tague », « abonne-toi », « lien en bio », « gratuit », le nombre de cartes ;
- logo ajouté, écran de fin, slogan, accroche en capitales ;
- présenter en légende un tirage composé comme un vrai coup de chance.

Rien n'est programmé sans l'accord de Baptiste sur la vidéo elle-même.

## Fabriquer (`film/`)

`cd film; python3 memes.py -s poissons` : images de contrôle ; sans `-s` : la vidéo (1080 x 1920, 30 images par seconde). Sans nom : toutes.

- `memes.py` : une fonction par vidéo. `txt` (texte), `gros` (une ou plusieurs cartes en grand), `finir` (musiques : fichier, début dans le morceau, moment, durée, volume, fondu).
- Deuxième série, « trouver la réponse soi-même » : `bte` (l'indice, en noir sur blanc), `dos` (carte face cachée), `flip` (retourner la carte). Les indices viennent du jeu. On montre quelqu'un qui cherche, se trompe ou trouve, jamais un clavier. Baptiste a rejeté deux idées de cette série, à ne pas refaire : la réponse « sur le bout de la langue » avec compte à rebours, et la réponse criée en pleine nuit.
- `film.py` et `memes.html` : le moteur (horloge, cadrage, images).
- `son.py` : sort un morceau de l'archive « Musopen DVD » d'archive.org (domaine public) sans tout télécharger. Les morceaux vont dans `son/`, hors dépôt. Exemple : `python3 son.py "Musopen DVD/Grieg - Peer Gynt/Peer Gynt Suite No. 1, Op. 46 - I. Morning.mp3"`.
- `TikTokSans.ttf` : licence libre OFL.
- Garder libres : le haut (150 px), le bas (350 px) et la colonne de droite (130 px).

Cartes : uniquement les images « Public domain » ou « CC0 » dans `cred`. Pas de personne vivante, de marque, ni de catégorie adulte (XS, X, XP, DG, C).

`publiees.json` : anciennes idées, à ne pas refaire. `memes.py` contient les nouvelles.
Anciens essais, à ne plus utiliser : `parties.py`, `scene.html`, `v.html`, `mk.py`, `cap.py`, `legendes.json`.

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
