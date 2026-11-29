import pymupdf, os
from PIL import Image
d = pymupdf.open(r"C:\Users\Avelino\Desktop\catalogo.pdf"); out = os.path.join(os.environ['S'], 'sm', 'covers'); os.makedirs(out, exist_ok=True)
for pno in [1, 2, 5, 7, 23, 31, 45, 69, 84, 91]:
    p = d[pno - 1]; best = None
    for info in p.get_image_info(xrefs=True):
        bb = pymupdf.Rect(info['bbox']); a = bb.width * bb.height
        if not best or a > best[0]: best = (a, info['xref'], bb)
    print(pno, best and (round(best[0]), best[1], [round(v) for v in best[2]]))
    pix = p.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5)); pix.save(f'{out}/page{pno:02d}.jpg')
# logo: cover top-left
p = d[0]; clip = pymupdf.Rect(0, 0, p.rect.width * .45, p.rect.height * .12)
p.get_pixmap(matrix=pymupdf.Matrix(6, 6), clip=clip).save(f'{out}/logo_area.png')
