"""v33 : comptes joueurs facultatifs (comptes.js). À lancer depuis la branche main.
Ajoute la balise et les adresses Firebase, puis recalcule les empreintes et le cache."""
import re,hashlib,base64
s=open('index.html',encoding='utf-8').read()
G=' https://identitytoolkit.googleapis.com https://securetoken.googleapis.com https://firestore.googleapis.com'
if G not in s: s=s.replace("connect-src 'self'","connect-src 'self'"+G,1)
if 'src="comptes.js' not in s: s=s.replace('\n</body></html>','\n<script src="comptes.js"></script>\n</body></html>',1)
s=s.replace('Les classements entre joueurs arriveront avec les comptes.','Les classements entre joueurs arriveront plus tard.')
v=hashlib.sha256(open('comptes.js','rb').read()).hexdigest()[:8]
s=re.sub(r'src="comptes\.js[^"]*"',f'src="comptes.js?v={v}"',s)
h=[f"'sha256-{base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()}'" for x in re.findall(r'<script>(.*?)</script>',s,re.S)]
s=re.sub(r"(script-src 'self')((?: 'sha256-[^']+')+)",lambda m:m[1]+' '+' '.join(h),s,count=1)
open('index.html','w',encoding='utf-8').write(s)
w=open('sw.js').read(); c=hashlib.sha256((s+open('config.js').read()).encode()).hexdigest()[:8]
open('sw.js','w').write(re.sub(r"const C='cc-[^']+'",f"const C='cc-{c}'",w,count=1))
