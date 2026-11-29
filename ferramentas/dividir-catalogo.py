# -*- coding: utf-8 -*-
"""Copia o catálogo PDF (optimizado) para o site — um único catálogo.
Uso: python dividir-catalogo.py <catalogo.pdf> <site>"""
import pymupdf, os, sys
src, site = sys.argv[1], sys.argv[2]
out = os.path.join(site, 'assets', 'catalogo'); os.makedirs(out, exist_ok=True)
f = os.path.join(out, 'SoundMania-Catalogo-Profissional.pdf')
pymupdf.open(src).save(f, garbage=4, deflate=True)
print('catálogo', round(os.path.getsize(f) / 1e6, 1), 'MB')
