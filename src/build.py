"""Ricostruisce index.html e fallatua/index.html dai sorgenti in src/.
Uso: python3 src/build.py  (dalla radice del repository)"""
import re, base64, os
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(R)
mime = {'png': 'image/png', 'jpg': 'image/jpeg', 'woff': 'font/woff'}
def emb(t):
    return re.sub(r'\{\{([\w\-.]+)\}\}', lambda m: f'data:{mime[m.group(1).rsplit(".",1)[1]]};base64,' + base64.b64encode(open(os.path.join(R, 'a', m.group(1)), 'rb').read()).decode(), t)
c = open(os.path.join(R, 'club.html')).read()
c = c.replace(' target="_blank" rel="noopener"', '')
c = c.replace('href="https://www.google.com/maps/', 'target="_blank" rel="noopener" href="https://www.google.com/maps/')
open(os.path.join(ROOT, 'index.html'), 'w').write(emb(c))
print('ok')
