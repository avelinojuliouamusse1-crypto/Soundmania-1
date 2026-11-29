# -*- coding: utf-8 -*-
"""
Prepara as imagens do catálogo para o site.
Uso: python preparar-imagens.py <pasta-imagens-extraidas> <pasta-capas> <site>
 - lê os títulos em ferramentas/titulos_*.txt (id|título PT|título EN)
 - converte cada imagem para WebP (máx. 720 px) e grava em site/assets/img/cat/
 - grava ferramentas/catalogo.json (usado pelo gerador do site)
"""
import sys, os, json, glob
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from estrutura import AREAS

raw, covers, site = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
tit = {}
for f in sorted(glob.glob(os.path.join(here, 'titulos_*.txt'))):
    for line in open(f, encoding='utf8'):
        if '|' in line:
            i, pt, en = line.rstrip('\n').split('|')
            tit[i] = (pt, en)
index = json.load(open(os.path.join(raw, 'index.json')))
by_page = {}
for r in index:
    by_page.setdefault(r['page'], []).append(r)

out_img = os.path.join(site, 'assets', 'img', 'cat'); os.makedirs(out_img, exist_ok=True)
data = []
for a in AREAS:
    A = {k: a[k] for k in ('id', 'n', 'pt', 'en', 'hero', 'lead_pt', 'lead_en')}; A['subs'] = []
    for s in a['subs']:
        S = {k: s[k] for k in ('id', 'pt', 'en', 'dpt', 'den', 'pages')}; S['items'] = []
        n = 0
        for p in s['pages']:
            for r in by_page.get(p, []):
                t = tit.get(r['id'])
                if not t or t[0] == '-': continue
                n += 1
                name = f"{s['id']}-{n:02d}"
                im = Image.open(os.path.join(raw, r['id'] + '.jpg')).convert('RGB')
                im.thumbnail((720, 720), Image.LANCZOS)
                im.save(os.path.join(out_img, name + '.webp'), quality=82, method=6)
                S['items'].append({'img': name, 'pt': t[0], 'en': t[1], 'w': im.width, 'h': im.height})
        A['subs'].append(S)
    data.append(A)
json.dump(data, open(os.path.join(here, 'catalogo.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)

# capas / heróis
crops = {'hero-seguranca': (7, (0, .27, 1, .93)), 'hero-construcao': (23, (0, 0, 1, .5)), 'hero-escritorio': (31, (0, .55, 1, .9)),
         'hero-eletro': (45, (0, .33, 1, .68)), 'hero-som': (69, (0, 0, 1, .62)), 'hero-jbl': (84, (.12, .14, .95, .98)),
         'hero-electrico': (91, (0, 0, 1, .7)), 'sobre-cliente': (5, (0, 0, 1, .88))}
for nme, (pg, (x0, y0, x1, y1)) in crops.items():
    im = Image.open(os.path.join(covers, f'page{pg:02d}.jpg')).convert('RGB'); w, h = im.size
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))); im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(os.path.join(site, 'assets', 'img', nme + '.webp'), quality=80, method=6)

# logótipo com fundo transparente
lg = Image.open(os.path.join(covers, 'logo_crop.png')).convert('RGBA')
px = lg.load()
for y in range(lg.height):
    for x in range(lg.width):
        r, g, b, _ = px[x, y]
        if min(r, g, b) > 185:  # branco / fundo claro
            px[x, y] = (255, 255, 255, 0)
lg.thumbnail((700, 700), Image.LANCZOS); lg.save(os.path.join(site, 'assets', 'img', 'logo-soundmania.png'))
sq = lg.crop((0, 0, lg.width, int(lg.height * .86)))  # só os quadrados, sem o lema
sq.thumbnail((420, 420), Image.LANCZOS); sq.save(os.path.join(site, 'assets', 'img', 'logo-sm.png'))

tot = sum(len(s['items']) for a in data for s in a['subs'])
print('imagens no site:', tot)
for a in data:
    print(a['n'], a['pt'], sum(len(s['items']) for s in a['subs']), [len(s['items']) for s in a['subs']])
