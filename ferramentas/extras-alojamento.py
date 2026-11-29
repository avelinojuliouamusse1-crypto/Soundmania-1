# -*- coding: utf-8 -*-
"""Cria 404.html, robots.txt, sitemap.xml, .htaccess e _headers. Uso: python extras-alojamento.py site"""
import sys, os
site = sys.argv[1]; U = 'https://soundmania.co.mz'
pages = ['index', 'catalogo', 'protecao-seguranca', 'construcao', 'escritorio', 'eletrodomesticos', 'som-audio',
         'servicos-electricos', 'cotacao', 'sobre', 'destaques', 'contacto', 'privacidade']
pages += [os.path.basename(f)[:-5] for f in sorted(__import__('glob').glob(os.path.join(site, 'destaque-*.html')))]
w = lambda n, t: open(os.path.join(site, n), 'w', encoding='utf8', newline='\n').write(t)
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for p in pages:
    f = '' if p == 'index' else p + '.html'
    for loc in (f'{U}/{f}', f'{U}/en/{f}'):
        sm.append(f'  <url><loc>{loc}</loc><xhtml:link rel="alternate" hreflang="pt" href="{U}/{f}"/><xhtml:link rel="alternate" hreflang="en" href="{U}/en/{f}"/></url>')
sm.append('</urlset>'); w('sitemap.xml', '\n'.join(sm) + '\n')
w('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n')
w('.htaccess', '''# Sound Mania — Apache/cPanel (colocar em public_html)
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTPS} off
  RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  Header always set Strict-Transport-Security "max-age=31536000"
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType image/svg+xml "access plus 1 year"
  ExpiresByType application/pdf "access plus 1 month"
  ExpiresByType text/css "access plus 1 week"
  ExpiresByType application/javascript "access plus 1 week"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml
</IfModule>
AddType image/webp .webp
''')
w('_headers', '/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: SAMEORIGIN\n  Referrer-Policy: strict-origin-when-cross-origin\n/assets/*\n  Cache-Control: public, max-age=604800\n')
w('404.html', '''<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página não encontrada — Sound Mania</title><meta name="robots" content="noindex">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&family=Inter:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=3">
<style>.nf{min-height:100vh;display:grid;place-items:center;text-align:center;padding:40px 16px;background:#0E0E0E;color:#fff}.nf b.big{display:block;font:700 clamp(6rem,20vw,11rem)/1 var(--font-title);color:var(--y)}.nf p{color:#CFCDC7}.nf .btn-row{justify-content:center}.nf img{margin:0 auto 26px;background:#fff;padding:10px;border-radius:10px}</style>
</head><body><main class="nf"><div>
<img src="/assets/img/logo-sm.png" alt="Sound Mania" width="150">
<b class="big">404</b><h1>Página não encontrada</h1><p>A página que procura mudou de lugar ou já não existe. <span lang="en">Page not found.</span></p>
<div class="btn-row"><a class="btn btn--y" href="/index.html">Voltar ao início</a><a class="btn btn--ghost" href="/catalogo.html">Catálogo</a><a class="btn btn--ghost" href="/en/index.html" lang="en">English</a></div>
</div></main></body></html>
''')
print('extras ok')
