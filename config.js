/* Réglages de CultiCartes. C'est le seul fichier à modifier après la mise en ligne. */
window.SITE = {
  /* Coordonnées affichées dans les pages légales et sur chaque carte */
  editeur: 'Baptiste Fernagut',
  email: 'culticartes@gmail.com',
  hebergeur: 'GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis (pages.github.com)',
  miseAJour: '28 décembre 2026',

  /* Contenus. Mettre false pour les masquer d'un coup. */
  imagesNonLibres: true,   // images « non libre » et « marque déposée »
  starsDuX: true,          // collection Stars du X

  /* Retrait à la demande : ajouter le numéro interne de la carte entre guillemets.
     Ce numéro figure dans l'objet du mail envoyé par « Signaler une erreur », par exemple "P1".
     retirerCartes enlève la carte du jeu ; retirerImages garde la carte sans sa photo. */
  retirerCartes: [],
  retirerImages: [],

  /* Boutique en argent réel : à laisser sur false. La passer à true ne suffit pas pour encaisser :
     il faut un prestataire de paiement, un serveur et des conditions de vente. */
  boutique: false,

  /* Comptes joueurs (Google Firebase). Vides : tout le monde joue en invité et rien ne s'affiche.
     Ces deux valeurs sont publiques sur tout site qui utilise Firebase. */
  comptes: { cle: 'AIzaSyCldVyhTX6-b_JKIwc2NQ3NyRt4mtP1Ces', projet: 'culticartes-a3855' }
};
