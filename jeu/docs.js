const DOCS={
mentions:['Mentions légales',()=>`
<h3>Éditeur</h3><p>CultiCartes est édité par ${F(EDITEUR.nom)}, particulier résidant en Belgique, à titre gratuit et non professionnel.</p>
<p>Contact : <a href="mailto:${F(EDITEUR.email)}">${F(EDITEUR.email)}</a></p>
<h3>Hébergement</h3><p>${esc(EDITEUR.hebergeur)}</p>
<h3>Signaler un contenu ou demander un retrait</h3>
<p>Une carte vous concerne, une image vous appartient, ou un contenu vous semble illicite ? Écrivez à ${F(EDITEUR.email)} en indiquant le nom de la carte et la raison. Le lien « Signaler une erreur » présent sur chaque carte prépare ce message. Chaque demande est examinée et la carte ou l'image peut être retirée.</p>
<h3>Textes et images</h3><ul>
<li>Cartes écrites : textes rédigés pour CultiCartes.</li>
<li>Fiches automatiques : adaptées de Wikipédia en français, sous licence CC BY-SA 4.0, et de Wikidata (CC0). Les textes adaptés restent sous licence CC BY-SA 4.0, et chaque carte renvoie vers son article.</li>
<li>Photos : la plupart viennent de Wikimedia Commons, sous licence libre ou dans le domaine public. D'autres montrent des logos, des personnages ou des œuvres dont les droits appartiennent à leurs titulaires. L'auteur et le statut sont indiqués sous chaque carte.</li>
<li>Polices : Barlow et Barlow Condensed, licence SIL Open Font License.</li></ul>
<p>CultiCartes n'est ni affilié à Wikipédia, à la Wikimedia Foundation ou aux marques et personnes citées, ni approuvé par elles.</p>`],
privacy:['Politique de confidentialité',()=>`
<p>Dernière mise à jour : ${esc(EDITEUR.maj)}.</p>
<h3>Responsable</h3><p>${F(EDITEUR.nom)}, joignable à ${F(EDITEUR.email)}.</p>
<h3>Ce qui est traité</h3>
<table class="ltable"><thead><tr><th>Donnée</th><th>Pourquoi</th><th>Durée</th></tr></thead><tbody>
<tr><td>Progression (cartes, orbes, réglages), stockée uniquement dans votre navigateur</td><td>Faire fonctionner le jeu</td><td>Jusqu'à ce que vous l'effaciez</td></tr>
<tr><td>Adresse IP et données techniques de connexion, reçues par l'hébergeur</td><td>Envoyer les pages et protéger le site (intérêt légitime, art. 6.1.f du RGPD)</td><td>Selon la politique de l'hébergeur</td></tr>
<tr><td>Messages que vous envoyez par e-mail</td><td>Vous répondre (intérêt légitime)</td><td>Un an après le dernier échange</td></tr></tbody></table>
<p>L'éditeur ne reçoit pas votre progression. Le jeu ne demande pas de compte, ne contient pas de publicité et ne mesure pas l'audience.</p>
<h3>Transferts</h3><p>L'hébergeur est établi aux États-Unis et peut y traiter des données techniques, selon les garanties décrites dans sa politique de confidentialité.</p>
<h3>Vos droits</h3><p>Vous pouvez télécharger ou effacer votre progression dans Profil, « Mes données ». Pour le reste (accès, rectification, effacement, opposition, limitation), écrivez à ${F(EDITEUR.email)} : vous recevrez une réponse dans le mois. Vous pouvez aussi introduire une plainte auprès de l'Autorité de protection des données, rue de la Presse 35, 1000 Bruxelles, www.autoriteprotectiondonnees.be.</p>
<h3>Mineurs</h3><p>Le jeu est réservé aux personnes de 18 ans et plus.</p>`],
cookies:['Cookies et stockage',()=>`
<p>CultiCartes ne dépose aucun cookie. Votre progression est enregistrée dans le stockage local du navigateur, sous le nom « wikidex-v1 ». Cet enregistrement est nécessaire au jeu, il ne demande donc pas de consentement.</p>
<p>Les fichiers du jeu (cartes, images, polices) sont aussi gardés dans le cache du navigateur, pour que le jeu s'ouvre plus vite et sans réseau. Ce cache ne contient aucune donnée sur vous et s'efface avec les données du site.</p>
<p>Il n'y a ni publicité, ni mesure d'audience, ni bouton de réseau social. Les liens vers Wikipédia ne s'ouvrent que si vous cliquez dessus.</p>
<p>Pour tout effacer : Profil, « Mes données », « Tout effacer », ou videz les données du site dans votre navigateur.</p>`],
cgu:['Conditions d\'utilisation',()=>`
<p>Dernière mise à jour : ${esc(EDITEUR.maj)}. En jouant, vous acceptez ces conditions.</p>
<h3>1. Le jeu</h3><p>CultiCartes est un jeu gratuit de culture générale et de collection, édité par ${F(EDITEUR.nom)}. Aucun compte n'est nécessaire.</p>
<h3>2. Âge</h3><p>Le jeu est réservé aux personnes de 18 ans et plus. Les catégories sur la sexualité, les drogues et les crimes sont masquées au départ et s'activent dans le profil.</p>
<h3>3. Monnaie, cartes et packs</h3><p>Les orbes, les cartes et les packs s'obtiennent uniquement en jouant. Rien n'est à vendre. Ils n'ont aucune valeur en argent et ne peuvent pas être échangés contre de l'argent. Le contenu des packs est aléatoire et les probabilités sont affichées. Sur le marché, les autres enchérisseurs sont des robots.</p>
<h3>4. Contenus</h3><p>Une partie des cartes est générée automatiquement à partir de Wikipédia et peut contenir des erreurs. Signalez-les à ${F(EDITEUR.email)}. Des cartes peuvent être corrigées, ajoutées ou retirées, ce qui peut modifier une collection.</p>
<h3>5. Disponibilité</h3><p>Le jeu est fourni tel quel et peut être interrompu. Votre progression est perdue si vous effacez les données de votre navigateur sans avoir téléchargé de sauvegarde.</p>
<h3>6. Modifications et droit applicable</h3><p>Ces conditions peuvent évoluer ; les changements importants vous seront soumis dans le jeu. Le droit belge s'applique, sans priver les consommateurs de la protection impérative de leur pays de résidence.</p>`],
access:['Accessibilité',()=>`
<p>Le jeu se parcourt au clavier, les photos ont un texte alternatif et les animations se réduisent si votre système le demande. Les parties sont chronométrées : l'option « Temps de réponse doublé » du profil allonge le défi du jour et les duels.</p>
<p>Un problème ? Écrivez à ${F(EDITEUR.email)}.</p>`],
};
