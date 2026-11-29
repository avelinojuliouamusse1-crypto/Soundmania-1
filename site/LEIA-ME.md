# Site Sound Mania — protótipo HTML + CSS + JS

Protótipo completo do site, **bilingue (PT/EN)**, construído a partir do *Catálogo Profissional* (96 páginas).
Serve de referência visual e de conteúdo para o desenvolvimento final descrito no
*Guia Técnico e de Gestão do Website* (pasta `guia/`).

## Abrir

- `python -m http.server 8766 --directory site` e abrir `http://localhost:8766` (recomendado), **ou**
- duplo clique em `index.html` (funciona quase tudo; os mapas precisam de servidor).

## Páginas (13 em PT + 13 em EN, pasta `en/`)

| Página | Conteúdo |
|---|---|
| `index.html` | Carrossel por público, barra de confiança, 6 áreas, mais pedidos, como funciona, Serviços Eléctricos, sobre, clientes, catálogo PDF |
| `catalogo.html` | As 6 áreas com todas as subcategorias, pesquisa e um único catálogo PDF |
| `protecao-seguranca.html`, `construcao.html`, `escritorio.html`, `eletrodomesticos.html`, `som-audio.html` | Uma página por área; barra de subcategorias fixa; filtro; 431 artigos com título e círculo de selecção (+/✓) no canto da foto |
| `servicos-electricos.html` | **Nova área** (Charlton Electrical): serviços, produtos e **pedido de visita técnica** |
| `cotacao.html` | **Lista de cotação**: artigos, quantidades, notas, pedido livre e formulário |
| `sobre.html` | História desde 2003, missão, visão, estratégia, serviços, clientes, 2 lojas |
| `destaques.html` + `destaque-*.html` | Campanhas, promoções, acção social, anúncios, produtos em destaque, dias especiais e eventos — filtro por tipo, página própria por publicação, partilha e redes sociais (exemplos) |
| `contacto.html` | Telefones, WhatsApp, 2 emails, 2 lojas com mapa, formulário |
| `privacidade.html` | Privacidade, cookies e termos |

## Funcionalidades

- **Lista de cotação** (carrinho sem preços): círculo + no canto de cada foto (amarelo com ✓ quando seleccionado), ícone de prancheta com contador no cabeçalho, quantidades e notas,
  “Pedir esta linha” por subcategoria, referência `SM-2026-12345`, resumo para WhatsApp.
- **Envio para os 2 emails**: `sm@soundmania.co.mz` e `amustaque@soundmania.co.mz` (campo `enviar_para`).
- **Pesquisa** em todo o catálogo (ícone lupa ou tecla `/`), com acentos ignorados.
- **Selector PT/EN com bandeiras** de Moçambique e do Reino Unido, no cabeçalho.
- **Menu do catálogo por clique**, com seta para abrir as subcategorias de cada área.
- **Marcas e parceiros**: logótipos de clientes e de marcas fornecidas.
- **Redes**: Facebook, Instagram, LinkedIn, TikTok e WhatsApp (links `#` a preencher em `gerar-site.py`: FB, IG, LI, TK).
- Horário: Seg–Sex 8h–17h · Sáb 8h–12h.
- **WhatsApp** flutuante e por subcategoria, com mensagem pronta; número `+258 86 311 8670`.
- Mega-menu com as 6 áreas, ver imagem maior, carrossel com pausa, cookies, animações discretas, telemóvel.

## Configuração — `assets/js/main.js` (topo)

```js
const SM_CONFIG = {
  whatsapp: '258863118670',
  emails: ['sm@soundmania.co.mz', 'amustaque@soundmania.co.mz'],
  formEndpoint: ''   // ← colar o endereço que recebe os formulários (sem isto: modo demonstração)
};
```

## Gerar de novo (pasta `ferramentas/`)

| Script | O que faz |
|---|---|
| `estrutura.py` | Áreas, subcategorias, descrições PT/EN e páginas do catálogo |
| `titulos_*.txt` | Título PT/EN de cada imagem (`id|PT|EN`; `-` = não publicar) |
| `1-extrair-imagens.py`, `2-folhas-de-revisao.py`, `3-extrair-capas.py` | Extrair imagens do PDF, eliminar repetidas, folhas de revisão |
| `preparar-imagens.py` | Converte para WebP e cria `catalogo.json` |
| `dividir-catalogo.py` | Copia o catálogo PDF único (optimizado) |
| `gerar-site.py` | Gera todas as páginas PT e EN e os dados da pesquisa |
| `extras-alojamento.py` | 404, robots, sitemap, .htaccess, _headers |

Ordem: `preparar-imagens.py` → `gerar-site.py` → `extras-alojamento.py`.

## Em falta — `[A PREENCHER]` (marcado a amarelo)

Links Facebook/Instagram/LinkedIn/TikTok, autorização de uso dos logótipos, casos de clientes, condições de promoções,
autorização da Charlton Electrical, confirmação do WhatsApp, texto “Sobre” diferente do da MQS, texto legal.

## ⚠ Imagens

As imagens de produto vêm do Catálogo Profissional da Sound Mania. Muitas mostram produtos de marcas
(Samsung, LG, JBL, Bosch, CAT…) — usar apenas como produtos vendidos e confirmar com os fornecedores.
Substituir por fotografias próprias sempre que possível.
