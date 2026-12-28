import json,html,os,asyncio,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='dist',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8151),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
async def futurs():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page();await g.goto('http://127.0.0.1:8151/');await g.wait_for_selector('#gOk',timeout=60000)
    r=await g.evaluate("(()=>{const o=[];for(let k=-1;k<120;k++)o.push(...dailyIds(today()+k));return o})()");await b.close();return set(r)
F=asyncio.run(futurs())
D={d['id']:d for d in json.load(open('all.json'))}
NON={'N70','N66','N25','N24','N61','N12','N63','N26','N68','N62','N11','N4','N38'}
HORSN={'Fosse des Mariannes','Armillaire','Lune','Vésuve','Dionée','Soleil','Voie lactée','Aurore boréale','Comète de Halley','Mojito','Burger','Pancakes'}
import re
nom=lambda d:re.sub(r' \((dieu|gorgone|plat)\)','',d['name'])
for i,d in D.items():
    d['clues']=[c.replace('que Ulysse','qu\'Ulysse').replace('Il dépasse 828 mètres','Il mesure 828 mètres').replace('Les nouveau-nés jugés faibles y étaient abandonnés.','Selon Plutarque, les nouveau-nés jugés faibles y étaient abandonnés.') if c else c for c in d['clues']]
    if d['name']=='Sagrada Família' and not i.startswith('Wd'):d['fact']='Gaudí est enterré dans sa crypte.'
    if d['name']=='Foie gras' and not i.startswith('Wd'):d['fact']='Les restaurants de Californie n\'ont plus le droit d\'en servir.'
P=[('animaux','Devinettes sur les animaux','animaux','N',"Du poulpe au panda, retrouve l'animal qui se cache derrière chaque série d'indices."),
('monuments','Devinettes sur les monuments','monuments et lieux célèbres','M','Temples, tours et châteaux du monde entier, à reconnaître en quatre indices.'),
('pays-et-villes','Devinettes sur les pays et les villes','pays et villes','G','Un peu de géographie : quel pays ou quelle ville décrivent ces indices ?'),
('mythologie','Devinettes sur la mythologie','personnages de la mythologie','D','Dieux, héros et monstres : qui sont-ils ?'),
('cuisine','Devinettes sur la cuisine','plats, desserts et spécialités','I','Fromages, desserts et plats du monde entier. À lire le ventre plein.'),
('antiquite','Devinettes sur la préhistoire et l\'Antiquité','sujets d\'histoire ancienne','Q','De Néandertal à Caligula, une série pour ceux qui aimaient l\'histoire à l\'école.'),
('sciences','Devinettes sur les sciences et les inventions','inventions et découvertes','S','Du Big Bang au four à micro-ondes, à toi de trouver.'),
('moyen-age','Devinettes sur le Moyen Âge','rois, objets et légendes du Moyen Âge','K','Rois, chevaliers et légendes, en quatre indices.'),
('regions','Devinettes sur les régions du monde','régions et territoires','L','De la Bretagne au Tibet, quatre indices par territoire, et souvent un plat.'),
('oeuvres','Devinettes sur les œuvres célèbres','tableaux, livres et œuvres','O','Tableaux, romans et chefs-d\'œuvre à reconnaître sans les voir.')]
U='https://culticartes.github.io/';e=html.escape
CSS='''@font-face{font-family:B;font-weight:400;font-display:swap;src:url(/fonts/Barlow-400.woff2)}@font-face{font-family:B;font-weight:600;font-display:swap;src:url(/fonts/Barlow-600.woff2)}@font-face{font-family:C;font-style:italic;font-weight:800;font-display:swap;src:url(/fonts/BarlowCondensed-800i.woff2)}@font-face{font-family:C;font-weight:700;font-display:swap;src:url(/fonts/BarlowCondensed-700.woff2)}
*{box-sizing:border-box}body{margin:0;background:#0C1018;color:#E9EDF5;font:400 18px/1.55 B,system-ui,sans-serif}main,header,footer{max-width:720px;margin:0 auto;padding:0 20px}header{padding-top:22px}.lg{font:italic 800 30px/1 C;text-transform:uppercase;color:#fff;text-decoration:none}.lg span{background:#FFD23F;color:#0C1018;padding:0 7px 2px;border-radius:5px;margin-left:3px}
h1{font:italic 800 clamp(38px,9vw,60px)/1 C;text-transform:uppercase;margin:34px 0 14px;text-wrap:balance}a{color:#FFD23F}.go{display:inline-block;background:#FFD23F;color:#0C1018;font:700 21px/1 C;text-transform:uppercase;padding:16px 24px;border-radius:10px;text-decoration:none;margin:10px 0 6px}
ol.q{list-style:none;padding:0;margin:30px 0}ol.q>li{border-top:1px solid #2B3346;padding:24px 0}h2{font:700 26px/1.15 C;margin:0 0 10px}ol.i{margin:0 0 14px;padding-left:24px}ol.i li{margin:5px 0}ol.i li::marker{color:#FFD23F;font-weight:600}
summary{cursor:pointer;color:#FFD23F;font-weight:600;padding:8px 0;min-height:44px}details p{margin:4px 0 0}details b{font:700 24px C;color:#fff}.ap{background:#1F33E6;border-radius:14px;padding:24px;margin:34px 0}.ap p{margin:0 0 8px}ul.l{padding-left:20px}ul.l li{margin:8px 0}footer{border-top:1px solid #2B3346;margin-top:40px;padding:22px 20px 50px;font-size:15px;color:#9AA4B8}'''
def page(path,titre,desc,corps):
    os.makedirs('site/'+path,exist_ok=True)
    open(f'site/{path}/index.html','w').write(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(titre)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{U}{path}/"><meta property="og:title" content="{e(titre)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{U}partage.png"><meta property="og:locale" content="fr_BE"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/icones/icone-192.png"><style>{CSS}</style></head><body><header><a class="lg" href="/">Culti<span>Cartes</span></a></header><main>{corps}</main><footer><p>Textes rédigés d'après Wikipédia (CC BY-SA 4.0). Une erreur ? Écris à <a href="mailto:culticartes@gmail.com">culticartes@gmail.com</a>.</p></footer></body></html>''')
AP='<div class="ap"><p>Dans CultiCartes, trois nouveaux sujets sont à deviner chaque jour, les mêmes pour tout le monde. Chaque sujet trouvé devient une carte de ta collection. Gratuit, sans inscription, réservé aux 18 ans et plus.</p><a class="go" href="/">Jouer au défi du jour</a></div>'
urls=['devinettes'];liens=[];tot=0
for slug,t,quoi,cat,intro in P:
    L=[d for i,d in D.items() if d['cat']==cat and not i.startswith('Wd') and i not in F and i not in NON and d['name'] not in HORSN and all(d['clues']) and not any('…' in c for c in d['clues'])]
    if cat=='M':L=[d for d in L if d['name'] not in('Tchernobyl','Auschwitz')]
    L=[d for d in L if d['name'] not in('Bombe atomique','Waze','AirPods')];L.sort(key=lambda d:'crelm'.index(d['r'])*-1);L=L[:25];n=len(L);tot+=n
    if cat=='G':L=[d for d in L]
    corps=f'<h1>{n} {e(t[0].lower()+t[1:])}</h1><p>{e(intro)} Les indices vont du plus difficile au plus facile : arrête-toi dès que tu as trouvé, puis vérifie la réponse.</p>'
    q=''.join(f'<li><h2>Devinette {k}</h2><ol class="i">'+''.join(f'<li>{e(c)}</li>' for c in d['clues'])+f'</ol><details><summary>Voir la réponse</summary><p><b>{e(nom(d))}</b></p><p>{e(d["fact"])}</p></details></li>' for k,d in enumerate(L,1))
    parts=q.split('<li><h2>Devinette 9<');q=parts[0]+('</ol>'+AP+'<ol class="q" start="9"><li><h2>Devinette 9<'+parts[1] if len(parts)>1 else '')
    autres='<h2>D\'autres devinettes</h2><ul class="l">'+''.join(f'<li><a href="/devinettes/{s}/">{e(x)}</a></li>' for s,x,*_ in P if s!=slug)+'</ul>'
    page('devinettes/'+slug,f'{n} {t[0].lower()+t[1:]}, avec réponses | CultiCartes',f'{n} {quoi} à deviner en quatre indices, du plus difficile au plus facile, avec les réponses et une anecdote.',corps+f'<ol class="q">{q}</ol>'+AP+autres)
    urls.append('devinettes/'+slug);liens.append((slug,t,n,intro));print('##',slug,n);[print(nom(d),'|',' / '.join(d['clues']),'| F:',d['fact']) for d in L]
page('devinettes','Devinettes de culture générale en 4 indices, avec réponses | CultiCartes',f'{tot} devinettes de culture générale avec réponses : animaux, monuments, pays, mythologie, cuisine, histoire, sciences et œuvres.',f'<h1>Devinettes de culture générale</h1><p>{tot} devinettes avec réponses, classées par thème. Quatre indices chacune, du plus difficile au plus facile. Pratique pour un apéro, un trajet en voiture ou une soirée quiz.</p><ul class="l">'+''.join(f'<li><a href="/devinettes/{s}/">{n} {e(t[0].lower()+t[1:])}</a><br>{e(i)}</li>' for s,t,n,i in liens)+'</ul>'+AP+'<p><a href="/jeux-quotidiens/">Six jeux quotidiens gratuits en français</a></p>')
J=[('CultiCartes','https://culticartes.github.io/','Trois sujets de culture générale à deviner, cinq indices chacun, du plus difficile au plus facile. Chaque sujet trouvé devient une carte à collectionner. Les défis des jours passés restent jouables. Réservé aux 18 ans et plus. C\'est notre jeu.'),
('Pédantix','https://pedantix.certitudes.org/','Un article de Wikipédia dont presque tous les mots sont cachés. Tu proposes des mots pour les révéler, jusqu\'à trouver le titre.'),
('Cémantix','https://cemantix.certitudes.org/','Un mot secret à trouver par le sens : chaque proposition reçoit une température selon sa proximité avec la réponse.'),
('Sutom','https://sutom.nocle.fr/','Un mot par jour en six essais, à la façon de Motus. La première lettre est donnée.'),
('Tusmo','https://www.tusmo.xyz/','Un mot du jour, une suite de mots et un mode à plusieurs, sur le même principe que Motus.'),
('Le Mot','https://wordle.louan.me/','La version française de Wordle, avec des mots de cinq lettres.')]
page('jeux-quotidiens','Jeux quotidiens gratuits en français : 6 défis à faire chaque jour | CultiCartes','Six jeux gratuits en français avec un nouveau défi chaque jour : culture générale, mots et Wikipédia. Le principe de chacun et le lien pour y jouer.','<h1>Six jeux quotidiens gratuits en français</h1><p>Un défi par jour, quelques minutes, et un score à comparer avec ses amis. Tous se jouent dans le navigateur. Nous avons créé le premier de la liste, les cinq autres sont faits par d\'autres personnes.</p><ol class="q">'+''.join(f'<li><h2><a href="{u}">{e(n)}</a></h2><p>{e(t)}</p></li>' for n,u,t in J)+'</ol><h2>Lequel choisir ?</h2><p>Pour la culture générale, commence par CultiCartes ou Pédantix. Pour le vocabulaire, essaie Cémantix. Si tu aimes chercher des lettres, va vers Sutom, Tusmo ou Le Mot.</p>'+AP+'<p><a href="/devinettes/">Ou entraîne-toi avec nos devinettes et leurs réponses</a></p>')
urls.append('jeux-quotidiens')
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{u}</loc><lastmod>2026-12-28</lastmod></url>' for u in ['']+[x+'/' for x in urls])+'</urlset>\n')
