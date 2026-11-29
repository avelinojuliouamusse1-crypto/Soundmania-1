# -*- coding: utf-8 -*-
"""
Gerador do protótipo HTML da Sound Mania (PT + EN).
Uso:  python ferramentas/gerar-site.py site
Lê:   ferramentas/catalogo.json  (criado por preparar-imagens.py)
Grava: site/*.html (português) e site/en/*.html (inglês) + site/assets/js/catalogo-data.js
Todos os textos estão escritos aqui em pares T('português', 'english').
"""
import sys, os, json, html
from urllib.parse import quote

SITE = sys.argv[1]
CAT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalogo.json'), encoding='utf8'))
AREA = {a['id']: a for a in CAT}
PROD_AREAS = [a for a in CAT if a['id'] != 'servicos-electricos']
ELEC = AREA['servicos-electricos']

WA = '258863118670'
TEL1, TEL1H = '+258 84 311 8610', '+258843118610'
TEL2, TEL2H = '+258 86 311 8670', '+258863118670'
EM1, EM2 = 'sm@soundmania.co.mz', 'amustaque@soundmania.co.mz'
SHOPS = [('Av. Joaquim Chissano, nº 831', 'Maputo', '+258 21 417 672', 'Av.+Joaquim+Chissano+831,+Maputo,+Mozambique'),
         ('Av. Guerra Popular, nº 1498', 'Maputo', '+258 21 302 447', 'Av.+Guerra+Popular+1498,+Maputo,+Mozambique')]
FB = IG = '#'   # [A PREENCHER] links das redes sociais

L = 'pt'
def T(pt, en): return en if L == 'en' else pt
def A(p):  # caminho para assets
    return ('../' if L == 'en' else '') + p
def esc(s): return html.escape(s, quote=True)
def nm(x): return x['en'] if L == 'en' else x['pt']
def page_of(area_id): return 'servicos-electricos.html' if area_id == 'servicos-electricos' else f'{area_id}.html'

# ---------- ícones (SVG em linha) ----------
def S(p, extra=''): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{p}</svg>'
IC = {
 'arrow': S('<path d="M5 12h14M13 6l6 6-6 6"/>'), 'chev': S('<path d="M6 9l6 6 6-6"/>'),
 'search': S('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>'),
 'list': S('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01" stroke-width="3"/>'),
 'phone': S('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'),
 'mail': S('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 'pin': S('<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>'),
 'clock': S('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'check': S('<path d="M5 12.5l4.5 4.5L19 7.5"/>'), 'plus': S('<path d="M12 5v14M5 12h14"/>'),
 'x': S('<path d="M6 6l12 12M18 6L6 18"/>'), 'download': S('<path d="M12 4v11m-5-5l5 5 5-5M5 20h14"/>'),
 'truck': S('<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>'),
 'box': S('<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>'),
 'tool': S('<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L4 12l8-8z"/>'),
 'shield': S('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'),
 'bolt': S('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'), 'sun': S('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 'doc': S('<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>'),
 'star': S('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'),
 'users': S('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>'),
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4a.5.5 0 0 0 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.6a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'fb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8.5V6.6c0-.9.6-1.1 1-1.1h2.6V1.5H14c-4 0-4.8 2.9-4.8 4.8v2.2H6.8v4.1h2.4v9.9H14v-9.9h3.2l.4-4.1z"/></svg>',
 'li': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1v5.45h-4v-4.83c0-1.15-.02-2.63-1.6-2.63-1.6 0-1.85 1.25-1.85 2.55v4.91h-4z"/></svg>',
 'tk': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 2h-3.4v13.3a2.9 2.9 0 1 1-2.1-2.8V9a6.3 6.3 0 1 0 5.5 6.3V8.6a7.9 7.9 0 0 0 4.4 1.4V6.6a4.5 4.5 0 0 1-4.4-4.6z"/></svg>',
 'lock': S('<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3M12 14.5v2.5"/>'),
 'headset': S('<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13.5" width="4" height="6" rx="1.5"/><rect x="17" y="13.5" width="4" height="6" rx="1.5"/><path d="M19 19.5c0 1.4-1.6 2-4 2h-2"/>'),
 'clip': S('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 4h6v2.5H9zM8.5 11.5h7M8.5 15.5h5"/>'),
 'share': S('<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/>'),
 'ig': S('<rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.4" r=".8" fill="currentColor"/>'),
}
AREA_IC = {'protecao-seguranca': 'shield', 'construcao': 'tool', 'escritorio': 'doc', 'eletrodomesticos': 'box', 'som-audio': 'star', 'servicos-electricos': 'bolt'}

def HORARIO(): return T('Seg–Sex 8h–17h · Sáb 8h–12h', 'Mon–Fri 8am–5pm · Sat 8am–12pm')
LI, TK = '#', '#'   # [A PREENCHER] links LinkedIn e TikTok
def social(cls='social'):
    return (f'<div class="{cls}"><a href="{FB}" aria-label="Facebook" target="_blank" rel="noopener">{IC["fb"]}</a>'
            f'<a href="{IG}" aria-label="Instagram" target="_blank" rel="noopener">{IC["ig"]}</a>'
            f'<a href="{LI}" aria-label="LinkedIn" target="_blank" rel="noopener">{IC["li"]}</a>'
            f'<a href="{TK}" aria-label="TikTok" target="_blank" rel="noopener">{IC["tk"]}</a>'
            f'<a href="#" data-wa-link aria-label="WhatsApp">{IC["wa"]}</a></div>')
def fill(t): return f'<span class="fill">[{T("A PREENCHER", "TO FILL IN")}{": " + t if t else ""}]</span>'
def wa_link(text, label, cls='btn btn--wa'):
    return f'<a class="{cls}" href="#" data-wa-link="{esc(text)}">{IC["wa"]} {label}</a>'

# ---------- cabeçalho / rodapé ----------
def head(page, title, desc, wa_msg):
    alt = f'../{page}' if L == 'en' else f'en/{page}'
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0E0E0E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sound Mania">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{A('assets/img/og-soundmania.jpg')}">
<link rel="alternate" hreflang="{'pt' if L == 'en' else 'en'}" href="{alt}">
<link rel="icon" href="{A('assets/img/favicon.svg')}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A('assets/css/style.css')}?v=3">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Sound Mania","url":"https://soundmania.co.mz","foundingDate":"2003","email":"{EM1}","telephone":"{TEL1H}","department":[{{"@type":"Store","name":"Sound Mania — Joaquim Chissano","telephone":"+25821417672","address":{{"@type":"PostalAddress","streetAddress":"Av. Joaquim Chissano 831","addressLocality":"Maputo","addressCountry":"MZ"}}}},{{"@type":"Store","name":"Sound Mania — Guerra Popular","telephone":"+25821302447","address":{{"@type":"PostalAddress","streetAddress":"Av. Guerra Popular 1498","addressLocality":"Maputo","addressCountry":"MZ"}}}}]}}
</script>
</head>
<body data-page="{page.replace('.html', '')}" data-wa="{esc(wa_msg)}">
<a class="skip" href="#conteudo">{T("Saltar para o conteúdo", "Skip to content")}</a>
'''

def lang_switch(page):
    pt_href = f'../{page}' if L == 'en' else page
    en_href = page if L == 'en' else f'en/{page}'
    return (f'<div class="lang" role="group" aria-label="{T("Idioma", "Language")}">'
            f'<a href="{pt_href}" hreflang="pt" lang="pt"{" aria-current=\"true\"" if L == "pt" else ""}><img src="{A("assets/img/flag-mz.svg")}" alt="" width="22" height="15">PT</a>'
            f'<a href="{en_href}" hreflang="en" lang="en"{" aria-current=\"true\"" if L == "en" else ""}><img src="{A("assets/img/flag-gb.svg")}" alt="" width="22" height="11">EN</a></div>')

def header(page):
    rows = ''
    for a in CAT:
        subs = ''.join(f'<li><a href="{page_of(a["id"])}#{s["id"]}">{esc(nm(s))}</a></li>' for s in a['subs'])
        rows += (f'<li class="mega__row"><div class="mega__line"><a class="mega__area" href="{page_of(a["id"])}"><b>{a["n"]}</b>{esc(nm(a))}</a>'
                 f'<button type="button" class="mega__tog" aria-expanded="false" aria-label="{T("Ver subcategorias de", "Show subcategories of")} {esc(nm(a))}">{IC["chev"]}</button></div>'
                 f'<ul class="mega__subs" hidden>{subs}</ul></li>')
    def cur(p): return ' aria-current="page"' if p == page else ''
    cat_cur = ' class="is-cur"' if page in ['catalogo.html'] + [page_of(a['id']) for a in PROD_AREAS] else ''
    return f'''<header class="header">
  <div class="wrap header__bar">
    <a class="logo" href="index.html" aria-label="Sound Mania — {T('página inicial', 'home page')}"><img src="{A('assets/img/logo-sm.png')}" alt="Sound Mania" width="150" height="62"></a>
    <nav class="nav" aria-label="{T('Menu principal', 'Main menu')}">
      <a href="index.html"{cur("index.html")}>{T("Início", "Home")}</a>
      <div class="nav__drop">
        <button type="button" aria-expanded="false"{cat_cur}>{T("Catálogo", "Catalogue")} {IC["chev"]}</button>
        <div class="mega"><ul class="mega__list">{rows}</ul>
          <div class="mega__foot"><a href="catalogo.html">{T("Ver todo o catálogo", "See the whole catalogue")} {IC["arrow"]}</a><a href="{A('assets/catalogo/SoundMania-Catalogo-Profissional.pdf')}" download>{IC["download"]} {T("Catálogo PDF", "Catalogue PDF")}</a></div></div>
      </div>
      <a href="servicos-electricos.html"{cur("servicos-electricos.html")}>{T("Serviços Eléctricos", "Electrical Services")}</a>
      <a href="sobre.html"{cur("sobre.html")}>{T("Sobre", "About")}</a>
      <a href="destaques.html"{cur("destaques.html")}>{T("Destaques", "Highlights")}</a>
      <a href="contacto.html"{cur("contacto.html")}>{T("Contacto", "Contact")}</a>
    </nav>
    <div class="header__tools">
      <button class="icon-btn" type="button" data-search-open aria-label="{T('Pesquisar no catálogo', 'Search the catalogue')}">{IC["search"]}</button>
      <a class="icon-btn quote-btn" href="cotacao.html" aria-label="{T('Lista de cotação', 'Quote list')}" title="{T('Lista de cotação', 'Quote list')}">{IC["clip"]}<span class="quote-count" data-quote-count hidden>0</span></a>
      {lang_switch(page)}
      <button class="burger" type="button" aria-label="{T('Abrir menu', 'Open menu')}" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<main id="conteudo">
'''

def footer():
    areas = ''.join(f'<li><a href="{page_of(a["id"])}">{esc(nm(a))}</a></li>' for a in CAT)
    shops = ''.join(f'<li><small>{T("Loja", "Shop")} {i + 1}</small><b>{s[0]}, {s[1]}</b><span>Telefax {s[2]}</span></li>' for i, s in enumerate(SHOPS))
    return f'''</main>
<footer class="footer">
  <div class="footer__band"><div class="wrap footer__band-in">
    <p><b>{T("Precisa de vários artigos?", "Need several items?")}</b> {T("Junte-os na lista e receba uma única proposta.", "Add them to your list and receive one single proposal.")}</p>
    <div class="btn-row"><a class="btn btn--dark" href="cotacao.html">{IC["clip"]} {T("Abrir lista de cotação", "Open quote list")}</a>{wa_link(T("Olá Sound Mania, gostaria de pedir uma cotação.", "Hello Sound Mania, I would like to request a quote."), "WhatsApp")}</div>
  </div></div>
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <img src="{A('assets/img/logo-soundmania.png')}" alt="Sound Mania" width="190" height="92" class="footer__logo">
        <p>{T("O seu parceiro estratégico, cada vez mais próximo de si. Fornecimento a famílias, empresas, instituições e projectos em Moçambique desde 2003.", "Your strategic partner, ever closer to you. Supplying families, companies, institutions and projects in Mozambique since 2003.")}</p>
        {social()}
      </div>
      <div><h4>{T("Catálogo", "Catalogue")}</h4><ul>{areas}</ul></div>
      <div><h4>{T("Empresa", "Company")}</h4><ul>
        <li><a href="sobre.html">{T("Sobre nós", "About us")}</a></li><li><a href="destaques.html">{T("Destaques", "Highlights")}</a></li>
        <li><a href="catalogo.html#pdf">{T("Catálogo em PDF", "PDF catalogue")}</a></li><li><a href="cotacao.html">{T("Lista de cotação", "Quote list")}</a></li><li><a href="contacto.html">{T("Contacto", "Contact")}</a></li></ul></div>
      <div><h4>{T("Contactos", "Contacts")}</h4><ul class="footer__contact">
        <li><small>{T("Telefone / WhatsApp", "Phone / WhatsApp")}</small><a href="tel:{TEL1H}"><b>{TEL1}</b></a><a href="tel:{TEL2H}"><b>{TEL2}</b></a></li>
        <li><small>Email</small><a href="mailto:{EM1}"><b>{EM1}</b></a><a href="mailto:{EM2}"><b>{EM2}</b></a></li>
        {shops}
        <li><small>{T("Horário", "Opening hours")}</small><b>{HORARIO()}</b></li></ul></div>
    </div>
    <div class="footer__bottom">
      <span>© <span data-year>2026</span> Sound Mania. {T("Todos os direitos reservados.", "All rights reserved.")} · {T("Empresa do grupo", "Group company")}: <a href="https://matolaquickservice.co.mz" target="_blank" rel="noopener">Matola Quick Service</a></span>
      <nav><a href="privacidade.html">{T("Privacidade", "Privacy")}</a><a href="privacidade.html#cookies">Cookies</a><a href="privacidade.html#termos">{T("Termos", "Terms")}</a></nav>
    </div>
  </div>
</footer>
<div class="wa-float"><div class="wa-float__tip">{T("Fale connosco no WhatsApp", "Chat with us on WhatsApp")}<small>{T("Resposta rápida", "Quick reply")}</small></div>
  <a class="wa-float__btn" href="#" data-wa-link aria-label="{T('Falar com a Sound Mania no WhatsApp', 'Chat with Sound Mania on WhatsApp')}">{IC["wa"]}</a></div>
<div class="search" hidden role="dialog" aria-modal="true" aria-label="{T('Pesquisa', 'Search')}">
  <div class="search__box wrap">
    <div class="search__bar">{IC["search"]}<input type="search" placeholder="{T('Ex.: colete, gerador, line array, frigorífico…', 'E.g. vest, generator, line array, fridge…')}" aria-label="{T('Pesquisar', 'Search')}" data-search-input><button type="button" class="icon-btn" data-search-close aria-label="{T('Fechar', 'Close')}">{IC["x"]}</button></div>
    <div class="search__results" data-search-results><p class="muted">{T("Escreva pelo menos 2 letras.", "Type at least 2 letters.")}</p></div>
  </div>
</div>
<div class="lightbox" hidden role="dialog" aria-modal="true"><div class="lightbox__in"><button type="button" class="icon-btn lightbox__x" data-lb-close aria-label="{T('Fechar', 'Close')}">{IC["x"]}</button><img alt=""><div class="lightbox__cap"><b></b><small></small><button type="button" class="btn btn--y btn--sm" data-lb-add>{IC["plus"]} {T("Adicionar à cotação", "Add to quote")}</button></div></div></div>
<div class="toast" role="status" aria-live="polite" hidden></div>
<div class="cookies" hidden role="dialog" aria-label="{T('Aviso de cookies', 'Cookie notice')}">
  <p><b>{T("Usamos cookies", "We use cookies")}</b> {T("para medir visitas e melhorar o site. Pode aceitar ou recusar — o site funciona na mesma.", "to measure visits and improve the site. You can accept or decline — the site works either way.")} <a href="privacidade.html#cookies">{T("Saber mais", "Learn more")}</a></p>
  <div class="btn-row"><button class="btn btn--y btn--sm" data-cookies="sim">{T("Aceitar", "Accept")}</button><button class="btn btn--line btn--sm" data-cookies="nao">{T("Recusar", "Decline")}</button></div>
</div>
<script src="{A('assets/js/main.js')}?v=3" defer></script>
</body>
</html>
'''

# ---------- blocos ----------
def item_card(it, sub, area):
    t = esc(nm(it))
    return (f'<article class="item" data-id="{it["img"]}" data-title="{t}" data-sub="{esc(nm(sub))}" data-img="assets/img/cat/{it["img"]}.webp">'
            f'<div class="item__media"><button class="item__img" type="button" data-zoom aria-label="{T("Ver maior", "Enlarge")}: {t}"><img src="{A("assets/img/cat/" + it["img"] + ".webp")}" alt="{t}" loading="lazy" width="{it["w"]}" height="{it["h"]}"></button>'
            f'<button class="item__pick" type="button" data-add aria-pressed="false" aria-label="{T("Adicionar à cotação", "Add to quote")}: {t}" title="{T("Adicionar à cotação", "Add to quote")}">'
            f'<span class="i-plus">{IC["plus"]}</span><span class="i-check">{IC["check"]}</span></button></div>'
            f'<h3 class="item__t">{t}</h3></article>')

def phero(img, eyebrow, title, lead, crumbs, btns='', cls=''):
    cr = ' / '.join(crumbs)
    return f'''<section class="phero {cls}"><div class="phero__img"><img src="{A('assets/img/' + img + '.webp')}" alt="" fetchpriority="high"></div>
  <div class="wrap phero__in"><nav class="crumbs" aria-label="{T('Caminho', 'Breadcrumb')}">{cr}</nav>
  <span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p class="lead">{lead}</p>{('<div class="btn-row">' + btns + '</div>') if btns else ''}</div></section>
'''

def trust():
    items = [('truck', T('Entregas rápidas', 'Fast deliveries'), T('Moçambique e África do Sul', 'Mozambique and South Africa')),
             ('lock', T('Compras seguras', 'Secure purchases'), T('proposta escrita e factura oficial', 'written proposal and official invoice')),
             ('headset', T('Atendimento personalizado', 'Personalised service'), T('equipa dedicada do pedido à entrega', 'a dedicated team from request to delivery')),
             ('tool', T('Montagem e manutenção', 'Assembly and maintenance'), T('pela nossa equipa técnica', 'by our technical team'))]
    return '<section class="trust"><div class="wrap trust__in">' + ''.join(f'<div class="trust__i">{IC[i]}<div><b>{a}</b><span>{b}</span></div></div>' for i, a, b in items) + '</div></section>'

def steps():
    st = [(T('Escolha', 'Choose'), T('Explore o catálogo e toque no círculo + no canto da imagem dos artigos que precisa.', 'Browse the catalogue and tap the + circle in the corner of the items you need.')),
          (T('Indique quantidades', 'Set quantities'), T('Na lista de cotação ajuste quantidades e deixe notas.', 'In the quote list adjust quantities and add notes.')),
          (T('Envie o pedido', 'Send the request'), T('Um só formulário, uma referência de pedido, também por WhatsApp.', 'One form, one request reference, also via WhatsApp.')),
          (T('Receba a proposta', 'Get the proposal'), T('Confirmamos disponibilidade, prazos e enviamos a proposta comercial.', 'We confirm availability and lead times and send the commercial proposal.'))]
    return '<div class="steps">' + ''.join(f'<div class="step reveal"><span class="step__n">{i + 1:02d}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(st)) + '</div>'

def cta(title=None, text=None):
    return f'''<section class="section section--tight"><div class="wrap"><div class="cta reveal">
  <div><h2>{title or T("Tem uma lista de compras ou um caderno de encargos?", "Have a shopping list or tender document?")}</h2><p>{text or T("Envie-nos o pedido — respondemos com uma proposta clara em até 24 horas úteis.", "Send us your request — we reply with a clear proposal within 24 business hours.")}</p></div>
  <div class="btn-row"><a class="btn btn--dark" href="cotacao.html">{T("Pedir cotação", "Request a quote")} {IC["arrow"]}</a>{wa_link(T("Olá Sound Mania, gostaria de pedir uma cotação.", "Hello Sound Mania, I would like to request a quote."), "WhatsApp")}</div>
</div></div></section>'''

def area_card(a, big=False):
    n_items = sum(len(s['items']) for s in a['subs'])
    img = a['subs'][0]['items'][0]['img'] if a['id'] != 'servicos-electricos' else None
    chips = ''.join(f'<span>{esc(nm(s))}</span>' for s in a['subs'][:3])
    return (f'<a class="acard reveal" href="{page_of(a["id"])}"><div class="acard__img"><img src="{A("assets/img/" + a["hero"] + ".webp")}" alt="" loading="lazy"></div>'
            f'<div class="acard__body"><span class="acard__n">{a["n"]}</span><h3>{esc(nm(a))}</h3>'
            f'<p>{len(a["subs"])} {T("subcategorias", "subcategories")} · {n_items} {T("artigos", "items")}</p><div class="acard__chips">{chips}</div></div>'
            f'<span class="acard__go">{IC["arrow"]}</span></a>')

def write(name, content):
    d = os.path.join(SITE, 'en') if L == 'en' else SITE
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, name), 'w', encoding='utf8').write(content)
    print('ok', ('en/' if L == 'en' else '') + name)

# ---------- formulário de cotação ----------
def quote_form(kind='cotacao'):
    tipo = [('', T('Seleccione', 'Select')), ('particular', T('Particular', 'Individual')), ('empresa', T('Empresa', 'Company')),
            ('governo', T('Governo / Instituição pública', 'Government / Public institution')), ('ong', T('ONG / Organização', 'NGO / Organisation')), ('projecto', T('Projecto / Obra', 'Project / Site'))]
    opts = ''.join(f'<option value="{v}">{t}</option>' for v, t in tipo)
    is_visit = kind == 'visita'
    extra = ''
    if is_visit:
        serv = [T('Instalação eléctrica geral', 'General electrical installation'), T('Alterações e ampliações', 'Alterations and additions'),
                T('Certificado de conformidade (COC)', 'Certificate of compliance (COC)'), T('Avaria / emergência', 'Fault / emergency'),
                T('Manutenção eléctrica', 'Electrical maintenance'), T('Sistema solar', 'Solar system'), T('Inversores e baterias', 'Inverters and batteries'), T('Cerca eléctrica', 'Electric fence')]
        extra = f'''<div class="field"><label for="f-serv">{T("Serviço pretendido", "Service required")} *</label><select id="f-serv" name="servico" required><option value="">{T("Seleccione", "Select")}</option>{''.join(f'<option>{s}</option>' for s in serv)}</select><span class="err">{T("Escolha um serviço.", "Choose a service.")}</span></div>
      <div class="field"><label for="f-imovel">{T("Tipo de imóvel", "Property type")}</label><select id="f-imovel" name="imovel"><option>{T("Residência", "Home")}</option><option>{T("Comércio / escritório", "Shop / office")}</option><option>{T("Indústria / armazém", "Industry / warehouse")}</option><option>{T("Obra / projecto", "Construction / project")}</option></select></div>
      <div class="field"><label for="f-data">{T("Data preferida para a visita", "Preferred visit date")}</label><input id="f-data" type="date" name="data_visita"></div>'''
    return f'''<form class="qform" data-sm-form="{kind}" novalidate>
  <div class="qform__grid">
    <div class="field"><label for="f-nome">{T("Nome", "Name")} *</label><input id="f-nome" name="nome" required autocomplete="name"><span class="err">{T("Indique o seu nome.", "Enter your name.")}</span></div>
    <div class="field"><label for="f-tel">{T("Telefone / WhatsApp", "Phone / WhatsApp")} *</label><input id="f-tel" name="telefone" type="tel" required placeholder="+258 8X XXX XXXX" autocomplete="tel"><span class="err">{T("Indique um telefone.", "Enter a phone number.")}</span></div>
    <div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" required autocomplete="email"><span class="err">{T("Email inválido.", "Invalid email.")}</span></div>
    <div class="field"><label for="f-tipo">{T("Tipo de cliente", "Client type")} *</label><select id="f-tipo" name="tipo_cliente" required>{opts}</select><span class="err">{T("Escolha uma opção.", "Choose an option.")}</span></div>
    <div class="field" data-org hidden><label for="f-org">{T("Organização", "Organisation")}</label><input id="f-org" name="organizacao"></div>
    <div class="field" data-org hidden><label for="f-nuit">NUIT</label><input id="f-nuit" name="nuit" inputmode="numeric"></div>
    <div class="field"><label for="f-local">{T("Local de entrega / instalação", "Delivery / installation location")} *</label><input id="f-local" name="local" required placeholder="{T('Cidade, bairro, província', 'City, area, province')}"><span class="err">{T("Indique o local.", "Enter the location.")}</span></div>
    {extra if is_visit else f'<div class="field"><label for="f-prazo">{T("Prazo pretendido", "Required by")}</label><input id="f-prazo" type="date" name="prazo"></div><div class="field"><label for="f-mont">{T("Precisa de montagem / instalação?", "Need assembly / installation?")}</label><select id="f-mont" name="montagem"><option>{T("Não", "No")}</option><option>{T("Sim", "Yes")}</option></select></div>'}
    <div class="field field--full"><label for="f-obs">{T("Descrição do pedido / observações", "Request description / notes")}</label><textarea id="f-obs" name="observacoes" rows="4" placeholder="{T('Ex.: artigos que não encontrou, marcas preferidas, especificações…', 'E.g. items you did not find, preferred brands, specifications…') if not is_visit else T('Descreva o trabalho: potência, área, problema…', 'Describe the job: power, area, problem…')}"></textarea></div>
    <div class="field field--full"><label for="f-anexo">{T("Anexos (caderno de encargos, fotos)", "Attachments (tender document, photos)")}</label><input id="f-anexo" name="anexos" type="file" multiple accept=".pdf,.jpg,.jpeg,.png"><small class="muted">PDF, JPG, PNG · {T("até 5 ficheiros, 10 MB", "up to 5 files, 10 MB")}</small></div>
    <div class="hp" aria-hidden="true"><label>{T("Não preencher", "Do not fill")}<input name="website" tabindex="-1" autocomplete="off"></label></div>
    <label class="consent field--full"><input type="checkbox" name="consentimento" required> <span>{T("Aceito que a Sound Mania use estes dados para responder ao meu pedido, conforme a", "I agree that Sound Mania may use this data to answer my request, as described in the")} <a href="privacidade.html">{T("Política de Privacidade", "Privacy Policy")}</a>.</span></label>
  </div>
  <div class="btn-row"><button class="btn btn--y" type="submit">{T("Enviar pedido de visita", "Send visit request") if is_visit else T("Enviar pedido de cotação", "Send quote request")} {IC["arrow"]}</button>{wa_link(T("Olá Sound Mania, gostaria de pedir uma cotação.", "Hello Sound Mania, I would like to request a quote."), T("Prefiro WhatsApp", "I prefer WhatsApp"), "btn btn--line")}</div>
  <p class="muted small">{T("O pedido é enviado para", "The request is sent to")} {EM1} {T("e", "and")} {EM2}.</p>
</form>
<div class="success" hidden><div class="success__ic">{IC["check"]}</div><h3>{T("Pedido recebido!", "Request received!")}</h3>
  <p>{T("Guarde a referência do seu pedido. Vamos responder em até 24 horas úteis.", "Keep your request reference. We will reply within 24 business hours.")}</p>
  <p class="success__ref" data-ref>SM-0000</p>
  <div class="btn-row"><a class="btn btn--wa" href="#" data-wa-success target="_blank" rel="noopener">{IC["wa"]} {T("Continuar no WhatsApp", "Continue on WhatsApp")}</a><a class="btn btn--line" href="catalogo.html">{T("Voltar ao catálogo", "Back to catalogue")}</a></div></div>'''

# ======================================================================
def build():
    pages = {}
    # ---------------- INÍCIO ----------------
    slides = [('hero-seguranca', T('Instituições e segurança', 'Institutions and security'), T('Equipamos quem protege.', 'We equip those who protect.'), T('Fardamento, coletes balísticos, EPI, rádios e equipamento de campo para polícia, segurança privada, ONGs e projectos.', 'Uniforms, ballistic vests, PPE, radios and field gear for police, private security, NGOs and projects.'), 'protecao-seguranca.html'),
              ('hero-som', T('Som profissional', 'Professional sound'), T('O som que enche qualquer evento.', 'Sound that fills any event.'), T('Colunas activas, line array, mesas de mistura e sistemas completos para eventos, igrejas e auditórios.', 'Powered speakers, line array, mixers and complete systems for events, churches and auditoriums.'), 'som-audio.html'),
              ('hero-eletro', T('Casa e hotelaria', 'Home and hospitality'), T('Eletrodomésticos com qualidade consistente.', 'Home appliances with consistent quality.'), T('Frio, cozinha, lavandaria, ar condicionado e Smart TV — de uma unidade a grandes volumes.', 'Refrigeration, cooking, laundry, air conditioning and Smart TV — from one unit to large volumes.'), 'eletrodomesticos.html'),
              ('hero-electrico', T('Construção e energia', 'Construction and power'), T('Da obra à energia solar.', 'From the building site to solar power.'), T('Ferramentas, geradores, andaimes, instalações eléctricas e sistemas solares com parceiros sul-africanos.', 'Tools, generators, scaffolding, electrical installations and solar systems with South African partners.'), 'servicos-electricos.html')]
    sl = ''.join(f'''<div class="slide{' is-on' if i == 0 else ''}" data-slide><img src="{A('assets/img/' + img + '.webp')}" alt="" {'fetchpriority="high"' if i == 0 else 'loading="lazy"'}{' style="object-position:50% 12%"' if img == 'hero-seguranca' else ''}>
      <div class="wrap slide__in"><span class="eyebrow eyebrow--y">{e}</span><h1>{h}</h1><p>{p}</p>
      <div class="btn-row"><a class="btn btn--y" href="{lnk}">{T("Ver produtos", "See products")} {IC["arrow"]}</a><a class="btn btn--ghost" href="cotacao.html">{T("Pedir cotação", "Request a quote")}</a></div></div></div>''' for i, (img, e, h, p, lnk) in enumerate(slides))
    dots = ''.join(f'<button type="button" aria-label="{i + 1}" data-dot{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(slides)))
    picks = [('coletes', 3), ('fardamento', 2), ('geradores', 5), ('cadeiras', 1), ('line-array', 1), ('ar-condicionado', 1), ('smart-tv', 1), ('solar-automacao', 5)]
    allsubs = {s['id']: (s, a) for a in CAT for s in a['subs']}
    top = ''.join(item_card(allsubs[sid][0]['items'][i - 1], allsubs[sid][0], allsubs[sid][1]) for sid, i in picks)
    idx = head('index.html', T('Sound Mania | Fornecimento profissional em Moçambique desde 2003', 'Sound Mania | Professional supply in Mozambique since 2003'),
               T('Protecção e segurança, construção, mobiliário de escritório, eletrodomésticos, som profissional e serviços eléctricos. Peça a sua cotação.', 'Protection and security, construction, office furniture, home appliances, professional sound and electrical services. Request your quote.'),
               T('Olá Sound Mania, vi o vosso site e gostaria de mais informações.', 'Hello Sound Mania, I saw your website and would like more information.')) + header('index.html') + f'''
<section class="hero" aria-roledescription="carousel">{sl}
  <div class="hero__dots wrap">{dots}</div><div class="hero__tri" aria-hidden="true"></div></section>
{trust()}
<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("O nosso catálogo", "Our catalogue")}</span><h2>{T("Seis áreas, um só fornecedor", "Six areas, one supplier")}</h2><p class="lead">{T("Mais de 430 artigos organizados como no nosso Catálogo Profissional. Escolha a área e encontre a subcategoria em segundos.", "Over 430 items organised as in our Professional Catalogue. Choose an area and find the subcategory in seconds.")}</p></div>
  <button class="btn btn--line" type="button" data-search-open>{IC["search"]} {T("Pesquisar artigo", "Search item")}</button></div>
  <div class="areas">{''.join(area_card(a) for a in CAT)}</div>
</div></section>
<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("Mais pedidos", "Most requested")}</span><h2>{T("Artigos procurados por instituições e empresas", "Items sought by institutions and companies")}</h2></div><a class="btn btn--line" href="catalogo.html">{T("Ver catálogo completo", "See full catalogue")} {IC["arrow"]}</a></div>
  <div class="items items--4">{top}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("Como funciona", "How it works")}</span><h2>{T("Uma lista, um pedido, uma proposta", "One list, one request, one proposal")}</h2><p class="lead">{T("Sem lojas online nem pagamentos no site: junte o que precisa e a nossa equipa envia-lhe a proposta.", "No online shop or payments: gather what you need and our team sends you the proposal.")}</p></div><a class="btn btn--y" href="cotacao.html">{IC["clip"]} {T("Abrir lista de cotação", "Open quote list")}</a></div>
  {steps()}
</div></section>
<section class="band"><div class="band__img"><img src="{A('assets/img/hero-electrico.webp')}" alt="" loading="lazy"></div><div class="wrap band__in reveal">
  <span class="eyebrow eyebrow--y">06 · {T("Novo", "New")}</span><h2>{T("Serviços Eléctricos e Energia Solar", "Electrical Services and Solar Power")}</h2>
  <p>{T("Instalações eléctricas, certificados de conformidade, manutenção, sistemas solares, inversores e baterias — com a experiência de mais de 40 anos da Charlton Electrical.", "Electrical installations, compliance certificates, maintenance, solar systems, inverters and batteries — with Charlton Electrical’s 40+ years of experience.")}</p>
  <div class="btn-row"><a class="btn btn--y" href="servicos-electricos.html">{T("Conhecer serviços", "See services")} {IC["arrow"]}</a><a class="btn btn--ghost" href="servicos-electricos.html#visita">{T("Pedir visita técnica", "Request a site visit")}</a></div></div></section>
<section class="section"><div class="wrap split">
  <div class="split__img reveal"><img src="{A('assets/img/sobre-cliente.webp')}" alt="" loading="lazy"><div class="split__badge"><b>2003</b><span>{T("Ao serviço de Moçambique", "Serving Mozambique")}</span></div></div>
  <div class="reveal"><span class="eyebrow">{T("Sobre a Sound Mania", "About Sound Mania")}</span><h2>{T("O seu parceiro estratégico, cada vez mais próximo de si", "Your strategic partner, ever closer to you")}</h2>
    <p class="lead">{T("Divisão da Sound Mania Southern Africa, estabelecida em Maputo em 2003.", "A division of Sound Mania Southern Africa, established in Maputo in 2003.")}</p>
    <ul class="checks"><li>{IC["check"]} {T("Fornecimento a Governo, ONGs e grandes projectos", "Supply to Government, NGOs and major projects")}</li><li>{IC["check"]} {T("Contratos B2B e venda directa nas 2 lojas", "B2B contracts and direct sales in our 2 shops")}</li><li>{IC["check"]} {T("Montagem, manutenção e entregas rápidas em Moçambique e na África do Sul", "Assembly, maintenance and fast deliveries in Mozambique and South Africa")}</li><li>{IC["check"]} {T("Parceiros na África do Sul para alta tecnologia e indústria", "Partners in South Africa for high-tech and industrial products")}</li></ul>
    <a class="btn btn--dark" href="sobre.html">{T("A nossa história", "Our story")} {IC["arrow"]}</a></div>
</div></section>
<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("Destaques", "Highlights")}</span><h2>{T("Campanhas, promoções e eventos", "Campaigns, promotions and events")}</h2><p class="lead">{T("Novidades da Sound Mania, também no Facebook, Instagram, LinkedIn e TikTok.", "Sound Mania news, also on Facebook, Instagram, LinkedIn and TikTok.")}</p></div><a class="btn btn--line" href="destaques.html">{T("Ver todos os destaques", "See all highlights")} {IC["arrow"]}</a></div>
  <div class="hls hls--3">{''.join(hl_card(h) for h in HLS()[:3])}</div>
</div></section>
{brands_section()}
<section class="section section--tight"><div class="wrap pdfband reveal">
  <div><span class="eyebrow">{T("Catálogo Profissional", "Professional Catalogue")}</span><h2>{T("Leve o catálogo consigo", "Take the catalogue with you")}</h2><p>{T("Todas as áreas e produtos num único catálogo em PDF.", "All areas and products in one single PDF catalogue.")}</p></div>
  <div class="btn-row"><a class="btn btn--y" href="{A('assets/catalogo/SoundMania-Catalogo-Profissional.pdf')}" download>{IC["download"]} {T("Descarregar catálogo (PDF)", "Download catalogue (PDF)")}</a></div>
</div></section>
''' + footer()
    write('index.html', idx)

    # ---------------- CATÁLOGO ----------------
    blocks = ''
    for a in CAT:
        subs = ''.join(f'<li><a href="{page_of(a["id"])}#{s["id"]}">{esc(nm(s))}<small>{len(s["items"])}</small></a></li>' for s in a['subs'])
        blocks += f'''<div class="catblock reveal"><a class="catblock__head" href="{page_of(a["id"])}"><img src="{A('assets/img/' + a['hero'] + '.webp')}" alt="" loading="lazy"><span><b>{a["n"]}</b>{esc(nm(a))}</span></a><ul>{subs}</ul></div>'''
    cat = head('catalogo.html', T('Catálogo Profissional — Sound Mania', 'Professional Catalogue — Sound Mania'), T('Todas as áreas e subcategorias do catálogo Sound Mania: protecção, construção, escritório, eletrodomésticos, som e serviços eléctricos.', 'All areas and subcategories of the Sound Mania catalogue: protection, construction, office, appliances, sound and electrical services.'),
               T('Olá Sound Mania, estou a ver o vosso catálogo e gostaria de uma cotação.', 'Hello Sound Mania, I am looking at your catalogue and would like a quote.')) + header('catalogo.html') + phero('hero-som', T('Catálogo Profissional', 'Professional Catalogue'), T('Todo o catálogo, organizado para encontrar depressa', 'The whole catalogue, organised to find fast'), T('6 áreas, 75 subcategorias e mais de 430 artigos. Escolha, adicione à cotação e envie um único pedido.', '6 areas, 75 subcategories and over 430 items. Choose, add to your quote and send one single request.'), [f'<a href="index.html">{T("Início", "Home")}</a>', f'<span>{T("Catálogo", "Catalogue")}</span>'], f'<button class="btn btn--y" type="button" data-search-open>{IC["search"]} {T("Pesquisar no catálogo", "Search the catalogue")}</button>') + f'''
<section class="section"><div class="wrap"><div class="catgrid">{blocks}</div></div></section>
<section class="section section--tight" id="pdf"><div class="wrap pdfband">
  <div><span class="eyebrow">PDF</span><h2>{T("Catálogo Profissional", "Professional Catalogue")}</h2><p>{T("Um único catálogo com todas as áreas, para consultar offline ou partilhar.", "One single catalogue with all areas, to browse offline or share.")}</p></div>
  <div class="btn-row"><a class="btn btn--y" href="{A('assets/catalogo/SoundMania-Catalogo-Profissional.pdf')}" download>{IC["download"]} {T("Descarregar catálogo", "Download catalogue")} (PDF)</a></div></div></section>
''' + cta() + footer()
    write('catalogo.html', cat)

    # ---------------- ÁREAS ----------------
    for a in CAT:
        is_e = a['id'] == 'servicos-electricos'
        pg = page_of(a['id'])
        subnav = ''.join(f'<a href="#{s["id"]}">{esc(nm(s))}</a>' for s in a['subs'])
        secs = ''
        for k, s in enumerate(a['subs'], 1):
            msg = T(f'Olá Sound Mania, procuro {s["pt"]}. Podem enviar uma cotação?', f'Hello Sound Mania, I am looking for {s["en"]}. Could you send a quote?')
            items = ''.join(item_card(it, s, a) for it in s['items'])
            secs += f'''<section class="sub" id="{s["id"]}" data-sub-section>
  <div class="sub__head"><div><span class="sub__n">{a["n"]}.{k:02d}</span><h2>{esc(nm(s))}</h2><p>{esc(s["den"] if L == "en" else s["dpt"])}</p></div>
  <div class="sub__btns"><button class="btn btn--line btn--sm" type="button" data-add-sub="{esc(nm(s))}" data-sub-id="{s["id"]}">{IC["plus"]} {T("Pedir esta linha", "Request this line")}</button>{wa_link(msg, "WhatsApp", "btn btn--wa btn--sm")}</div></div>
  <div class="items">{items}</div></section>'''
        others = ''.join(f'<a href="{page_of(o["id"])}"><b>{o["n"]}</b>{esc(nm(o))}</a>' for o in CAT if o['id'] != a['id'])
        intro = ''
        if is_e:
            servs = [('bolt', T('Instalações eléctricas gerais', 'General electrical installations')), ('tool', T('Alterações e ampliações', 'Alterations and additions')),
                     ('doc', T('Certificado de conformidade (COC)', 'Certificate of compliance (COC)')), ('clock', T('Serviços de emergência', 'Emergency services')),
                     ('shield', T('Manutenção e suporte eléctrico', 'Electrical maintenance and support')), ('sun', T('Projecto, instalação e manutenção solar', 'Solar design, installation and maintenance')),
                     ('box', T('Soluções de inversores e baterias', 'Inverter and battery solutions')), ('star', T('Cercas eléctricas certificadas', 'Certified electric fences'))]
            intro = f'''<section class="section"><div class="wrap split">
  <div class="reveal"><span class="eyebrow">{T("Em parceria com", "In partnership with")} Charlton Electrical</span><h2>{T("Onde a energia encontra a possibilidade", "Where power meets possibility")}</h2>
  <p class="lead">{T("Mais de 40 anos de experiência em instalações eléctricas de alta qualidade e soluções solares nos sectores residencial, comercial e industrial.", "Over 40 years of experience in high-quality electrical installations and solar solutions for residential, commercial and industrial sectors.")}</p>
  <p>{T("Equipa certificada pelo programa PV Green Card da África do Sul e acreditada para cercas eléctricas e sistemas de segurança. Mais do que electricidade: construímos parcerias energéticas.", "A team certified under South Africa’s PV Green Card programme and accredited for electric fencing and safety systems. More than electricity: we build energy partnerships.")} {fill(T("confirmar autorização da Charlton Electrical", "confirm Charlton Electrical authorisation"))}</p>
  <a class="btn btn--y" href="#visita">{T("Pedir visita técnica", "Request a site visit")} {IC["arrow"]}</a></div>
  <div class="services reveal">{''.join(f'<div class="service">{IC[i]}<span>{t}</span></div>' for i, t in servs)}</div>
</div></section>'''
        visit = ''
        if is_e:
            visit = f'''<section class="section section--dark" id="visita"><div class="wrap qbox">
  <div class="qbox__side"><span class="eyebrow eyebrow--y">{T("Visita técnica", "Site visit")}</span><h2>{T("Peça uma visita técnica", "Request a site visit")}</h2><p>{T("Avaliamos o local, medimos consumos e enviamos uma proposta para a instalação ou sistema solar.", "We assess the site, measure consumption and send a proposal for the installation or solar system.")}</p>
  <ul class="checks checks--y"><li>{IC["check"]} {T("Residências, comércio e indústria", "Homes, businesses and industry")}</li><li>{IC["check"]} {T("Proposta clara e sem compromisso", "Clear proposal with no obligation")}</li><li>{IC["check"]} {T("Equipa certificada", "Certified team")}</li></ul></div>
  <div class="qbox__form">{quote_form("visita")}</div></div></section>'''
        body = head(pg, T(f'{a["pt"]} — Sound Mania', f'{a["en"]} — Sound Mania'), a['lead_en'] if L == 'en' else a['lead_pt'],
                    T(f'Olá Sound Mania, gostaria de informações sobre {a["pt"]}.', f'Hello Sound Mania, I would like information about {a["en"]}.')) + header(pg) + \
            phero(a['hero'], f'{a["n"]} · {T("Área", "Area")}', esc(nm(a)), a['lead_en'] if L == 'en' else a['lead_pt'],
                  [f'<a href="index.html">{T("Início", "Home")}</a>', f'<a href="catalogo.html">{T("Catálogo", "Catalogue")}</a>', f'<span>{esc(nm(a))}</span>'],
                  (f'<a class="btn btn--y" href="#visita">{T("Pedir visita técnica", "Request a site visit")} {IC["arrow"]}</a>' if is_e else f'<a class="btn btn--y" href="#{a["subs"][0]["id"]}">{T("Ver produtos", "See products")} {IC["arrow"]}</a>') +
                  wa_link(T(f'Olá Sound Mania, gostaria de uma cotação de {a["pt"]}.', f'Hello Sound Mania, I would like a quote for {a["en"]}.'), 'WhatsApp'), 'phero--area') + intro + f'''
<div class="subnav" data-subnav><div class="wrap subnav__in"><span class="subnav__lbl">{len(a["subs"])} {T("subcategorias", "subcategories")}</span><nav aria-label="{T('Subcategorias', 'Subcategories')}">{subnav}</nav>
  <label class="filter">{IC["search"]}<input type="search" placeholder="{T('Filtrar nesta área…', 'Filter this area…')}" data-filter aria-label="{T('Filtrar', 'Filter')}"></label></div></div>
<div class="wrap subs">{secs}<p class="noresult muted" hidden>{T("Nenhum artigo encontrado. Peça-nos na mesma — temos muito mais do que o catálogo mostra.", "No items found. Ask us anyway — we have much more than the catalogue shows.")}</p></div>
{visit}
<section class="section section--grey section--tight"><div class="wrap"><div class="others"><span>{T("Outras áreas", "Other areas")}</span>{others}</div></div></section>
''' + cta(T('Não encontrou o que procura?', 'Didn’t find what you need?'), T('Temos acesso a muito mais artigos através dos nossos parceiros. Diga-nos o que precisa.', 'We can source many more items through our partners. Tell us what you need.')) + footer()
        write(pg, body)

    # ---------------- LISTA DE COTAÇÃO ----------------
    cot = head('cotacao.html', T('Lista de cotação — Sound Mania', 'Quote list — Sound Mania'), T('Junte artigos do catálogo e envie um único pedido de cotação à Sound Mania.', 'Gather catalogue items and send one single quote request to Sound Mania.'),
               T('Olá Sound Mania, gostaria de pedir uma cotação.', 'Hello Sound Mania, I would like to request a quote.')) + header('cotacao.html') + f'''
<section class="pagehead"><div class="wrap"><nav class="crumbs"><a href="index.html">{T("Início", "Home")}</a> / <span>{T("Lista de cotação", "Quote list")}</span></nav>
  <h1>{T("A sua lista de cotação", "Your quote list")}</h1><p class="lead">{T("Ajuste as quantidades, acrescente notas e envie. Recebe uma referência e a nossa proposta em até 24 horas úteis.", "Adjust quantities, add notes and send. You get a reference and our proposal within 24 business hours.")}</p></div></section>
<section class="section section--tight"><div class="wrap qlayout">
  <div class="qlist">
    <div class="qlist__head"><h2>{T("Artigos", "Items")} <span data-quote-total>0</span></h2><button class="link-btn" type="button" data-quote-clear>{T("Limpar lista", "Clear list")}</button></div>
    <ul class="qlist__items" data-quote-list></ul>
    <div class="qlist__empty" data-quote-empty><p><b>{T("A lista está vazia.", "Your list is empty.")}</b> {T("Explore o catálogo e carregue em “+ Cotação”, ou descreva o pedido no formulário.", "Browse the catalogue and press “+ Quote”, or describe your request in the form.")}</p><a class="btn btn--y btn--sm" href="catalogo.html">{T("Ir para o catálogo", "Go to catalogue")} {IC["arrow"]}</a></div>
    <div class="qlist__free"><label for="f-livre"><b>{T("Pedido livre", "Free request")}</b> — {T("artigos que não estão no catálogo", "items not in the catalogue")}</label><textarea id="f-livre" rows="3" data-quote-free placeholder="{T('Ex.: 30 capacetes brancos com logótipo; 2 geradores 20 kVA…', 'E.g. 30 white helmets with logo; 2 × 20 kVA generators…')}"></textarea></div>
  </div>
  <div class="qform-wrap"><h2>{T("Os seus dados", "Your details")}</h2>{quote_form("cotacao")}</div>
</div></section>
''' + footer()
    write('cotacao.html', cot)

    # ---------------- SOBRE ----------------
    sobre = head('sobre.html', T('Sobre nós — Sound Mania', 'About us — Sound Mania'), T('Sound Mania: divisão da Sound Mania Southern Africa, em Maputo desde 2003. Missão, visão, serviços e lojas.', 'Sound Mania: a division of Sound Mania Southern Africa, in Maputo since 2003. Mission, vision, services and shops.'),
                 T('Olá Sound Mania, gostaria de conhecer melhor a vossa empresa.', 'Hello Sound Mania, I would like to know more about your company.')) + header('sobre.html') + phero('hero-escritorio', T('Sobre nós', 'About us'), T('Desde 2003 a servir Moçambique', 'Serving Mozambique since 2003'), T('O seu parceiro estratégico — a chegar a novas fronteiras, cada vez mais próximo de si.', 'Your strategic partner — reaching new frontiers, ever closer to you.'), [f'<a href="index.html">{T("Início", "Home")}</a>', f'<span>{T("Sobre", "About")}</span>']) + f'''
<section class="section"><div class="wrap split">
  <div class="reveal"><span class="eyebrow">{T("Quem somos", "Who we are")}</span><h2>{T("Uma divisão da Sound Mania Southern Africa", "A division of Sound Mania Southern Africa")}</h2>
  <p class="lead">{T("Estabelecida em Maputo em 2003, a Sound Mania começou como uma pequena unidade de negócios dedicada a eletrodomésticos, acessórios automóveis e equipamento de som, com preços competitivos e qualidade consistente.", "Established in Maputo in 2003, Sound Mania began as a small business unit dedicated to home appliances, automotive accessories and sound equipment, with competitive prices and consistent quality.")}</p>
  <p>{T("Ao longo dos anos apoiámos instituições governamentais e não governamentais de referência e grandes projectos em Moçambique. Com parcerias estratégicas e o apoio dos nossos parceiros na África do Sul, alargámos a oferta a materiais industriais, equipamento de alta tecnologia e produtos especializados.", "Over the years we have supported leading government and non-governmental institutions and major projects in Mozambique. Through strategic partnerships and the support of our partners in South Africa, we have expanded into industrial materials, high-tech equipment and specialised products.")}</p>
  <p class="small muted">{fill(T("validar texto e diferenciá-lo do texto da MQS", "validate text and differentiate it from the MQS text"))}</p></div>
  <div class="split__img reveal"><img src="{A('assets/img/sobre-cliente.webp')}" alt="" loading="lazy"><div class="split__badge"><b>2003</b><span>Maputo</span></div></div>
</div></section>
<section class="section section--grey"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("O que nos guia", "What guides us")}</span><h2>{T("Guiados pelas necessidades dos clientes", "Driven by our customers’ needs")}</h2></div></div>
  <div class="values">
    <div class="value reveal"><span>{IC["star"]}</span><h3>{T("Missão", "Mission")}</h3><p>{T("Fornecer eletrodomésticos, dispositivos electrónicos e equipamento especializado de alta qualidade, criando valor com produtos e serviços fiáveis.", "To supply high-quality home appliances, electronic devices and specialised equipment, creating value through reliable products and services.")}</p></div>
    <div class="value reveal"><span>{IC["arrow"]}</span><h3>{T("Visão", "Vision")}</h3><p>{T("Crescer continuamente e tornar-nos um dos principais fornecedores de produtos e soluções de qualidade na região.", "To grow continuously and become one of the leading suppliers of quality products and solutions in the region.")}</p></div>
    <div class="value reveal"><span>{IC["users"]}</span><h3>{T("Clientes", "Customers")}</h3><p>{T("Relações de longo prazo: tratamos os clientes como parceiros estratégicos e pomos a sua satisfação no centro.", "Long-term relationships: we treat customers as strategic partners and put their satisfaction at the centre.")}</p></div>
    <div class="value reveal"><span>{IC["box"]}</span><h3>{T("Estratégia", "Strategy")}</h3><p>{T("Fornecimento contratual B2B a organizações e venda directa nas nossas lojas em Maputo.", "Contract B2B supply to organisations and direct sales in our shops in Maputo.")}</p></div>
    <div class="value reveal"><span>{IC["tool"]}</span><h3>{T("Serviços", "Services")}</h3><p>{T("Montagem, manutenção e entregas rápidas em Moçambique e na África do Sul.", "Assembly, maintenance and fast deliveries in Mozambique and South Africa.")}</p></div>
  </div>
</div></section>
{brands_section('')}
{shops_section()}
''' + cta() + footer()
    write('sobre.html', sobre)

    # ---------------- DESTAQUES ----------------
    tabs = f'<button type="button" aria-pressed="true" data-hl-filter="all">{T("Todos", "All")}</button>' + ''.join(f'<button type="button" aria-pressed="false" data-hl-filter="{c}">{lbl}</button>' for c, lbl in HL_CATS())
    dest = head('destaques.html', T('Destaques — Campanhas, promoções e eventos | Sound Mania', 'Highlights — Campaigns, promotions and events | Sound Mania'), T('Campanhas, promoções, acção social, anúncios, produtos em destaque, dias especiais e eventos da Sound Mania.', 'Sound Mania campaigns, promotions, social action, announcements, featured products, special days and events.'),
                T('Olá Sound Mania, vi um destaque no vosso site.', 'Hello Sound Mania, I saw a highlight on your website.')) + header('destaques.html') + f'''
<section class="pagehead"><div class="wrap"><nav class="crumbs"><a href="index.html">{T("Início", "Home")}</a> / <span>{T("Destaques", "Highlights")}</span></nav>
  <h1>{T("Destaques", "Highlights")}</h1><p class="lead">{T("Campanhas, promoções, acção social, anúncios, produtos em destaque, dias especiais e eventos. Tudo o que publicamos aqui também sai nas nossas redes sociais.", "Campaigns, promotions, social action, announcements, featured products, special days and events. Everything we publish here also goes out on our social media.")}</p>
  {social('social social--dark')}</div></section>
<section class="section section--tight"><div class="wrap">
  <div class="hltabs" role="group" aria-label="{T('Filtrar destaques', 'Filter highlights')}">{tabs}</div>
  <div class="hls" data-hl-list>{''.join(hl_card(h) for h in HLS())}</div>
  <p class="muted small" style="margin-top:18px">{fill(T("exemplos: substituir por campanhas, acções e eventos reais", "examples: replace with real campaigns, actions and events"))}</p></div></section>
<section class="section section--dark"><div class="wrap socialband">
  <div><span class="eyebrow eyebrow--y">{T("Redes sociais", "Social media")}</span><h2>{T("Siga a Sound Mania", "Follow Sound Mania")}</h2><p>{T("As campanhas e promoções saem primeiro no Facebook, Instagram, LinkedIn, TikTok e WhatsApp.", "Campaigns and promotions appear first on Facebook, Instagram, LinkedIn, TikTok and WhatsApp.")}</p></div>
  {social('social social--big')}</div></section>
''' + cta() + footer()
    write('destaques.html', dest)

    # ---------------- PÁGINA DE CADA DESTAQUE ----------------
    allsubs = {s['id']: (s, a) for a in CAT for s in a['subs']}
    for h in HLS():
        prods = ''
        if h.get('items'):
            prods = f'''<h2 class="art__h">{T("Produtos desta publicação", "Products in this post")}</h2><div class="items items--4">{''.join(item_card(allsubs[sid][0]['items'][i - 1], allsubs[sid][0], allsubs[sid][1]) for sid, i in h['items'])}</div>'''
        others = ''.join(hl_card(o) for o in [o for o in HLS() if o['id'] != h['id']][:3])
        pg = f'destaque-{h["id"]}.html'
        body = head(pg, f'{h["t"]} — Sound Mania', h['p'], T(f'Olá Sound Mania, vi o destaque "{h["t"]}" no vosso site.', f'Hello Sound Mania, I saw the highlight "{h["t"]}" on your website.')) + header(pg) + \
            phero(h['img'], h['lbl'], h['t'], h['p'], [f'<a href="index.html">{T("Início", "Home")}</a>', f'<a href="destaques.html">{T("Destaques", "Highlights")}</a>', f'<span>{h["lbl"]}</span>'],
                  f'<a class="btn btn--y" href="{h["link"]}">{h["cta"]} {IC["arrow"]}</a>' + wa_link(T(f'Olá Sound Mania, quero saber mais sobre: {h["t"]}', f'Hello Sound Mania, I would like to know more about: {h["t"]}'), 'WhatsApp')) + f'''
<section class="section"><div class="wrap art">
  <article class="art__body"><p class="art__meta">{IC["clock"]} {h["date"]} · {h["lbl"]}</p>{h["body"]}{prods}</article>
  <aside class="art__side"><div class="sharebox"><b>{T("Partilhar", "Share")}</b>{share_links(pg, h["t"])}</div>
    <div class="sharebox"><b>{T("Siga-nos", "Follow us")}</b>{social()}</div>
    <a class="btn btn--y" href="cotacao.html">{T("Pedir cotação", "Request a quote")} {IC["arrow"]}</a></aside>
</div></section>
<section class="section section--grey"><div class="wrap"><div class="head"><div><span class="eyebrow">{T("Mais destaques", "More highlights")}</span><h2>{T("Outras publicações", "Other posts")}</h2></div><a class="btn btn--line" href="destaques.html">{T("Ver todos", "See all")} {IC["arrow"]}</a></div>
  <div class="hls hls--3">{others}</div></div></section>
''' + footer()
        write(pg, body)

    # ---------------- CONTACTO ----------------
    cont = head('contacto.html', T('Contacto — Sound Mania', 'Contact — Sound Mania'), T(f'Contactos e lojas da Sound Mania em Maputo: {TEL1}, {TEL2}, {EM1}.', f'Sound Mania contacts and shops in Maputo: {TEL1}, {TEL2}, {EM1}.'),
                T('Olá Sound Mania, gostaria de falar com a vossa equipa.', 'Hello Sound Mania, I would like to talk to your team.')) + header('contacto.html') + f'''
<section class="pagehead"><div class="wrap"><nav class="crumbs"><a href="index.html">{T("Início", "Home")}</a> / <span>{T("Contacto", "Contact")}</span></nav>
  <h1>{T("Fale connosco", "Talk to us")}</h1><p class="lead">{T("Ligue, escreva, envie WhatsApp ou visite uma das nossas lojas em Maputo.", "Call, write, send a WhatsApp or visit one of our shops in Maputo.")}</p></div></section>
<section class="section section--tight"><div class="wrap ccards">
  <a class="ccard" href="tel:{TEL1H}">{IC["phone"]}<small>{T("Telefone", "Phone")}</small><b>{TEL1}</b></a>
  <a class="ccard" href="tel:{TEL2H}">{IC["phone"]}<small>{T("Celular", "Mobile")}</small><b>{TEL2}</b></a>
  <a class="ccard ccard--wa" href="#" data-wa-link>{IC["wa"]}<small>WhatsApp</small><b>{TEL2}</b></a>
  <a class="ccard" href="mailto:{EM1}">{IC["mail"]}<small>Email</small><b>{EM1}</b></a>
  <a class="ccard" href="mailto:{EM2}">{IC["mail"]}<small>{T("Desenvolvimento de Negócios", "Business Development")}</small><b>{EM2}</b></a>
</div><div class="wrap socialrow"><b>{T("Redes sociais", "Social media")}</b>{social('social social--dark')}</div></section>
{shops_section(True)}
<section class="section section--grey"><div class="wrap qbox qbox--light">
  <div class="qbox__side"><span class="eyebrow">{T("Mensagem", "Message")}</span><h2>{T("Peça uma cotação ou envie a sua questão", "Request a quote or send your question")}</h2><p>{T("Para vários artigos use a", "For several items use the")} <a href="cotacao.html"><b>{T("lista de cotação", "quote list")}</b></a>.</p></div>
  <div class="qbox__form">{quote_form("contacto")}</div></div></section>
''' + footer()
    write('contacto.html', cont)

    # ---------------- PRIVACIDADE ----------------
    priv = head('privacidade.html', T('Privacidade — Sound Mania', 'Privacy — Sound Mania'), T('Política de privacidade, cookies e termos do site Sound Mania.', 'Privacy policy, cookies and terms of the Sound Mania website.'), T('Olá Sound Mania, tenho uma questão sobre os meus dados.', 'Hello Sound Mania, I have a question about my data.')) + header('privacidade.html') + f'''
<section class="pagehead"><div class="wrap"><nav class="crumbs"><a href="index.html">{T("Início", "Home")}</a> / <span>{T("Privacidade", "Privacy")}</span></nav><h1>{T("Privacidade, cookies e termos", "Privacy, cookies and terms")}</h1></div></section>
<section class="section section--tight"><div class="wrap prose">
  <p>{fill(T("texto final validado por jurista", "final text validated by a lawyer"))}</p>
  <h3>{T("1. Dados recolhidos", "1. Data collected")}</h3><p>{T("Nome, telefone, email, organização, local de entrega, os artigos pedidos e os anexos que nos envia.", "Name, phone, email, organisation, delivery location, the items requested and any attachments you send.")}</p>
  <h3>{T("2. Utilização", "2. Use")}</h3><p>{T("Apenas para responder ao seu pedido, preparar propostas e acompanhar o fornecimento. Não vendemos nem cedemos dados a terceiros.", "Only to answer your request, prepare proposals and follow up on the supply. We do not sell or share data with third parties.")}</p>
  <h3>{T("3. Conservação", "3. Retention")}</h3><p>{T("Os pedidos são guardados durante", "Requests are kept for")} {fill(T("ex.: 3 anos", "e.g. 3 years"))}. {T("Os anexos são apagados após 12 meses.", "Attachments are deleted after 12 months.")}</p>
  <h3>{T("4. Direitos", "4. Rights")}</h3><p>{T("Pode pedir acesso, correcção ou eliminação dos seus dados através de", "You may request access, correction or deletion of your data via")} {EM1}.</p>
  <h3 id="cookies">{T("5. Cookies", "5. Cookies")}</h3><p>{T("A lista de cotação é guardada apenas no seu navegador. Cookies de medição (Google Analytics) e publicidade (Meta Pixel) só são usados se aceitar.", "The quote list is stored only in your browser. Measurement (Google Analytics) and advertising (Meta Pixel) cookies are used only if you accept.")}</p>
  <h3 id="termos">{T("6. Termos", "6. Terms")}</h3><p>{T("As imagens são ilustrativas. Preços, disponibilidade e condições são confirmados por escrito na proposta comercial. O site não realiza vendas nem pagamentos.", "Images are illustrative. Prices, availability and conditions are confirmed in writing in the commercial proposal. The website does not process sales or payments.")}</p>
</div></section>
''' + footer()
    write('privacidade.html', priv)

def shops_section(full=False):
    cards = ''
    for i, (addr, city, fax, q) in enumerate(SHOPS, 1):
        mp = f'<iframe title="{T("Mapa", "Map")} {i}" loading="lazy" src="https://maps.google.com/maps?q={q}&amp;output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe>' if full else ''
        cards += f'''<div class="shop reveal">{mp}<div class="shop__body"><span class="shop__n">{T("Loja", "Shop")} {i}</span><h3>{addr}</h3><p>{city}, {T("Moçambique", "Mozambique")}</p>
      <ul class="info"><li>{IC["phone"]} Telefax {fax}</li><li>{IC["clock"]} {HORARIO()}</li></ul>
      <a class="btn btn--dark btn--sm" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">{IC["pin"]} {T("Como chegar", "Get directions")}</a></div></div>'''
    return f'''<section class="section"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("As nossas lojas", "Our shops")}</span><h2>{T("Visite-nos em Maputo", "Visit us in Maputo")}</h2></div></div>
  <div class="shops">{cards}</div></div></section>'''

# ---------- marcas e clientes ----------
CLIENTES = [('edm', 'Electricidade de Moçambique'), ('cfm', 'CFM — Portos e Caminhos de Ferro de Moçambique'), ('vodacom', 'Vodacom'),
            ('cimentos', 'Cimentos de Moçambique'), ('tropigalia', 'Tropigalia'), ('hisense', 'Hisense')]
MARCAS = [('samsung', 'Samsung'), ('lg', 'LG'), ('hisense', 'Hisense'), ('haier', 'Haier'), ('bosch', 'Bosch'), ('gree', 'Gree'), ('depoint', 'DePoint')]
def brands_section(cls='section--grey'):
    cl = ''.join(f'<div class="logo-box"><img src="{A("assets/img/cliente-" + k + ".webp")}" alt="{n}" loading="lazy"></div>' for k, n in CLIENTES)
    mk = ''.join(f'<div class="logo-box"><img src="{A("assets/img/marca-" + k + ".webp")}" alt="{n}" loading="lazy"></div>' for k, n in MARCAS)
    return f'''<section class="section {cls}"><div class="wrap">
  <div class="head"><div><span class="eyebrow">{T("Marcas e parceiros", "Brands and partners")}</span><h2>{T("Quem confia em nós", "Who trusts us")}</h2><p class="lead">{T("Instituições, empresas e marcas com que trabalhamos.", "Institutions, companies and brands we work with.")}</p></div></div>
  <div class="logos reveal">{cl}</div>
  <h3 class="logos__t">{T("Marcas que fornecemos", "Brands we supply")}</h3>
  <div class="logos logos--7 reveal">{mk}</div>
</div></section>'''

# ---------- destaques (em WordPress: cada um é um artigo com categoria) ----------
def HL_CATS():
    return [('campanhas', T('Campanhas', 'Campaigns')), ('promocoes', T('Promoções', 'Promotions')), ('accao-social', T('Acção social', 'Social action')),
            ('anuncios', T('Anúncios', 'Announcements')), ('produtos', T('Produtos em destaque', 'Featured products')),
            ('dias-especiais', T('Dias especiais', 'Special days')), ('eventos', T('Eventos', 'Events'))]
def HLS():
    lbl = dict(HL_CATS())
    F = fill
    rows = [
      dict(id='catalogo-2026', cat='anuncios', img='hero-som', date='Nov 2026', t=T('Catálogo Profissional 2026 disponível', 'Professional Catalogue 2026 available'),
           p=T('Seis áreas e mais de 430 artigos num único catálogo.', 'Six areas and over 430 items in one single catalogue.'), link='catalogo.html', cta=T('Ver catálogo', 'See catalogue'),
           body=T('<p>O novo Catálogo Profissional reúne Protecção e Segurança, Construção, Mobiliário e Escritório, Eletrodomésticos, Som e Áudio e Serviços Eléctricos.</p><p>Consulte online, adicione os artigos à lista de cotação ou descarregue o PDF.</p>',
                  '<p>The new Professional Catalogue brings together Protection and Security, Construction, Office, Home Appliances, Sound and Audio and Electrical Services.</p><p>Browse online, add items to your quote list or download the PDF.</p>')),
      dict(id='servicos-electricos', cat='anuncios', img='hero-electrico', date='2026', t=T('Nova área: Serviços Eléctricos e Energia Solar', 'New area: Electrical Services and Solar Power'),
           p=T('Instalações, certificados, sistemas solares, inversores e baterias com a Charlton Electrical.', 'Installations, certificates, solar systems, inverters and batteries with Charlton Electrical.'), link='servicos-electricos.html', cta=T('Conhecer serviços', 'See services'),
           body=T('<p>Com a experiência de mais de 40 anos da Charlton Electrical, a Sound Mania passa a oferecer instalações eléctricas, certificados de conformidade, manutenção, energia solar e cercas eléctricas.</p>', '<p>With Charlton Electrical’s 40+ years of experience, Sound Mania now offers electrical installations, compliance certificates, maintenance, solar power and electric fences.</p>'), items=[('solar-automacao', 5), ('equipamento-electrico', 6), ('solar-automacao', 1)]),
      dict(id='epoca-festiva', cat='campanhas', img='hero-jbl', date=F(T('datas', 'dates')), t=T('Campanha Época Festiva: o som da sua festa', 'Festive Season Campaign: the sound of your party'),
           p=T('Colunas de festa, Bluetooth e karaoke para as festas de fim de ano.', 'Party, Bluetooth and karaoke speakers for the year-end celebrations.'), link='som-audio.html#bluetooth-festa', cta=T('Ver colunas', 'See speakers'),
           body=T('<p>Prepare as festas com som potente e luzes. ', '<p>Get ready to celebrate with powerful sound and lights. ') + F(T('condições da campanha', 'campaign conditions')) + '</p>', items=[('bluetooth-festa', 1), ('bluetooth-festa', 3), ('bluetooth-portateis', 1), ('bluetooth-portateis', 4)]),
      dict(id='ar-condicionado', cat='promocoes', img='hero-eletro', date=F(T('validade', 'validity')), t=T('Promoção ar condicionado: prepare-se para o calor', 'Air conditioning promotion: get ready for the heat'),
           p=T('Split, inverter e portáteis com montagem pela nossa equipa.', 'Split, inverter and portable units installed by our team.'), link='eletrodomesticos.html#ar-condicionado', cta=T('Ver ar condicionado', 'See air conditioning'),
           body='<p>' + F(T('preços e condições da promoção', 'promotion prices and conditions')) + '</p>', items=[('ar-condicionado', 1), ('ar-condicionado', 2), ('ar-condicionado', 6), ('ventoinhas', 1)]),
      dict(id='accao-social', cat='accao-social', img='sobre-cliente', date=F(T('data', 'date')), t=T('Sound Mania na comunidade', 'Sound Mania in the community'),
           p=T('Apoio a escolas, instituições e famílias da comunidade.', 'Supporting schools, institutions and families in the community.'), link='sobre.html', cta=T('Sobre nós', 'About us'),
           body='<p>' + F(T('descrever a acção social real: onde, quando, quem foi apoiado, fotos', 'describe the real social action: where, when, who was supported, photos')) + '</p>'),
      dict(id='epi-instituicoes', cat='produtos', img='hero-seguranca', date='2026', t=T('Em destaque: coletes, fardamento e EPI', 'Featured: vests, uniforms and PPE'),
           p=T('Fornecimento em volume para forças de segurança, empresas e projectos.', 'Volume supply for security forces, companies and projects.'), link='protecao-seguranca.html', cta=T('Ver produtos', 'See products'),
           body=T('<p>Coletes tácticos e balísticos, fardamento, botas e EPI com entrega planeada para instituições.</p>', '<p>Tactical and ballistic vests, uniforms, boots and PPE with planned delivery for institutions.</p>'), items=[('coletes', 1), ('coletes', 3), ('fardamento', 2), ('botas', 1)]),
      dict(id='independencia', cat='dias-especiais', img='hero-construcao', date=T('25 de Junho', '25 June'), t=T('Dia da Independência de Moçambique', 'Mozambique Independence Day'),
           p=T('Celebramos Moçambique com quem constrói o país todos os dias.', 'Celebrating Mozambique with those who build the country every day.'), link='index.html', cta=T('Início', 'Home'),
           body='<p>' + F(T('mensagem e oferta do dia especial', 'special day message and offer')) + '</p>'),
      dict(id='demonstracao-som', cat='eventos', img='hero-som', date=F(T('data e local', 'date and place')), t=T('Demonstração de som profissional', 'Professional sound demonstration'),
           p=T('Venha ouvir colunas activas, line array e mesas de mistura na nossa loja.', 'Come and hear powered speakers, line array and mixers at our shop.'), link='som-audio.html', cta=T('Ver som profissional', 'See professional sound'),
           body='<p>' + F(T('programa do evento e inscrição', 'event programme and registration')) + '</p>', items=[('line-array', 1), ('colunas-activas', 1), ('mesas-amplificadores', 2), ('subwoofers', 3)]),
    ]
    for r in rows: r['lbl'] = lbl[r['cat']]
    return rows

def share_links(pg, title):
    u = quote(f'https://soundmania.co.mz/{"en/" if L == "en" else ""}{pg}', safe='')
    tt = quote(title)
    return (f'<div class="share"><a href="https://wa.me/?text={tt}%20{u}" target="_blank" rel="noopener" aria-label="WhatsApp">{IC["wa"]}</a>'
            f'<a href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener" aria-label="Facebook">{IC["fb"]}</a>'
            f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={u}" target="_blank" rel="noopener" aria-label="LinkedIn">{IC["li"]}</a>'
            f'<button type="button" data-copy="{u}" aria-label="{T("Copiar link", "Copy link")}">{IC["share"]}</button></div>')

def hl_card(h):
    pg = f'destaque-{h["id"]}.html'
    return (f'<article class="hl reveal" data-cat="{h["cat"]}"><a class="hl__img" href="{pg}"><img src="{A("assets/img/" + h["img"] + ".webp")}" alt="" loading="lazy"><span class="hl__tag">{h["lbl"]}</span></a>'
            f'<div class="hl__body"><small>{h["date"]}</small><h3><a href="{pg}">{h["t"]}</a></h3><p>{h["p"]}</p>'
            f'<div class="hl__foot"><a class="link" href="{pg}">{T("Ler mais", "Read more")} {IC["arrow"]}</a>{share_links(pg, h["t"])}</div></div></article>')

# ---------- dados para a pesquisa ----------
def search_data():
    rows = []
    for a in CAT:
        for s in a['subs']:
            for it in s['items']:
                rows.append([it['img'], it['pt'], it['en'], s['pt'], s['en'], page_of(a['id']) + '#' + s['id']])
    js = 'window.SM_CAT=' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';'
    open(os.path.join(SITE, 'assets', 'js', 'catalogo-data.js'), 'w', encoding='utf8').write(js)
    print('pesquisa:', len(rows), 'artigos')

os.makedirs(os.path.join(SITE, 'assets', 'js'), exist_ok=True)
for L in ('pt', 'en'):
    build()
search_data()
