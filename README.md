# Sound Mania — Website

Protótipo do site institucional e catálogo da **Sound Mania** (Maputo, desde 2003), em **português e inglês**.
HTML + CSS + JavaScript simples, sem frameworks, gerado a partir do *Catálogo Profissional*.

## Pastas

| Pasta | Conteúdo |
|---|---|
| `site/` | O site pronto a publicar (PT na raiz, EN em `site/en/`). Ver `site/LEIA-ME.md`. |
| `ferramentas/` | Scripts Python que geram o site: estrutura do catálogo, títulos PT/EN, imagens, páginas. |
| `guia/` | Guia técnico e de gestão para o desenvolvedor (HTML + PDF). |
| `COMO-PUBLICAR.md` | Como publicar (Netlify, cPanel, GitHub Pages). |

## Ver localmente

```bash
python -m http.server 8766 --directory site
```

Abrir `http://localhost:8766`.

## Gerar de novo

```bash
python ferramentas/gerar-site.py site
python ferramentas/extras-alojamento.py site
```

## Funcionalidades principais

- Catálogo com 6 áreas, 75 subcategorias e 431 artigos (títulos PT/EN)
- Lista de cotação: círculo de selecção em cada artigo, um único pedido com referência, envio para 2 emails e WhatsApp
- Serviços Eléctricos com pedido de visita técnica
- Destaques: campanhas, promoções, acção social, anúncios, produtos, dias especiais e eventos, com partilha nas redes
- Pesquisa no catálogo, selector PT/EN com bandeiras, WhatsApp flutuante

Configuração (WhatsApp, emails, endereço dos formulários): topo de `site/assets/js/main.js`.
