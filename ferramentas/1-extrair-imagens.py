import sys, os, json, hashlib, pymupdf
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
d = pymupdf.open(src)
prod_pages = [p for p in range(9, 23)] + list(range(25, 31)) + list(range(33, 45)) + list(range(47, 69)) + list(range(71, 91)) + [94, 95]
def ahash(im):
    g = im.convert('L').resize((12, 12)); px = list(g.getdata()); m = sum(px) / len(px)
    return ''.join('1' if v > m else '0' for v in px)
seen_x, seen_h, rec = set(), [], []
for pno in prod_pages:
    page = d[pno - 1]
    for info in page.get_image_info(xrefs=True):
        x = info['xref']
        if not x or x in seen_x: continue
        bb = pymupdf.Rect(info['bbox'])
        if bb.width < 40 or bb.height < 40: continue
        if bb.width > page.rect.width * .9 and bb.height > page.rect.height * .5: continue  # fundo de página
        try:
            pix = pymupdf.Pixmap(d, x)
            sm = d.xref_get_key(x, 'SMask')
            if sm[0] == 'xref':
                pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(d, int(sm[1].split()[0])))
            if pix.n - pix.alpha >= 4: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            mode = 'RGBA' if pix.alpha else 'RGB'
            im = Image.frombytes(mode, (pix.width, pix.height), pix.samples)
        except Exception as e:
            print('erro', pno, x, e); continue
        seen_x.add(x)
        if min(im.size) < 90: continue
        if im.mode == 'RGBA':
            bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
        im = im.convert('RGB')
        h = ahash(im)
        dup = next((r for r, hh in seen_h if sum(a != b for a, b in zip(h, hh)) <= 6), None)
        if dup: continue
        name = f'p{pno:02d}_{len([r for r in rec if r["page"] == pno]) + 1:02d}'
        im.thumbnail((1000, 1000)); im.save(f'{out}/{name}.jpg', quality=90)
        seen_h.append((name, h))
        rec.append({'id': name, 'page': pno, 'w': im.width, 'h': im.height, 'y': round(bb.y0), 'x': round(bb.x0)})
json.dump(rec, open(out + '/index.json', 'w'), indent=0)
from collections import Counter
print(len(rec), 'imagens'); print(sorted(Counter(r['page'] for r in rec).items()))
