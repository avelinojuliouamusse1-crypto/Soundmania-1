import sys, json, pymupdf
from PIL import Image, ImageDraw, ImageFont
raw = sys.argv[1]; d = pymupdf.open(sys.argv[2])
rec = json.load(open(raw + '/index.json'))
# recuperar imagens que falharam: recortar da página renderizada
fails = {22: 890, 39: 732, 53: 505}
for pno, x in fails.items():
    page = d[pno - 1]
    for info in page.get_image_info(xrefs=True):
        if info['xref'] == x:
            bb = pymupdf.Rect(info['bbox'])
            pix = page.get_pixmap(matrix=pymupdf.Matrix(3, 3), clip=bb)
            im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
            n = f'p{pno:02d}_{len([r for r in rec if r["page"] == pno]) + 1:02d}'
            im.thumbnail((1000, 1000)); im.save(f'{raw}/{n}.jpg', quality=90)
            rec.append({'id': n, 'page': pno, 'w': im.width, 'h': im.height, 'y': round(bb.y0), 'x': round(bb.x0)})
rec.sort(key=lambda r: (r['page'], r['y'], r['x']))
json.dump(rec, open(raw + '/index.json', 'w'), indent=0)
W = 150; cols = 10; rows = 7; per = cols * rows
try: f = ImageFont.truetype('arialbd.ttf', 13)
except: f = None
for s in range(0, len(rec), per):
    chunk = rec[s:s + per]
    sh = Image.new('RGB', (W * cols, (W + 18) * ((len(chunk) + cols - 1) // cols)), 'white'); dr = ImageDraw.Draw(sh)
    for k, r in enumerate(chunk):
        im = Image.open(f"{raw}/{r['id']}.jpg"); im.thumbnail((W - 6, W - 6))
        x = (k % cols) * W; y = (k // cols) * (W + 18)
        sh.paste(im, (x + 3 + (W - 6 - im.width) // 2, y + 3 + (W - 6 - im.height) // 2))
        dr.rectangle([x, y, x + W - 1, y + W + 17], outline=(220, 220, 220))
        dr.text((x + 4, y + W + 1), r['id'], fill=(200, 0, 0), font=f)
    sh.save(f'{raw}/../sheet_{s // per + 1}.png')
print(len(rec), 'imagens;', (len(rec) + per - 1) // per, 'folhas')
