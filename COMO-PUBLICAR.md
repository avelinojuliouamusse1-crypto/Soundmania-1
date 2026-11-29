# Como publicar o site Sound Mania

`SoundMania-site-hospedagem.zip` contém só o que vai para o servidor (PT, EN, imagens, PDFs do catálogo).

> Antes de abrir ao público: ligar o formulário (`formEndpoint` em `assets/js/main.js`) e preencher os pontos amarelos `[A PREENCHER]`. Para mostrar o site a algumas pessoas, a Opção A serve já.

## Opção A — Link para partilhar (grátis, Netlify Drop)
1. Abrir **https://app.netlify.com/drop**.
2. Arrastar a pasta **`SoundMania-site-para-Netlify`** para a página.
3. Criar a conta grátis quando pedir (para o site não expirar) e copiar o link `https://….netlify.app`.

## Opção B — Domínio próprio (cPanel)
1. cPanel → Gestor de Ficheiros → `public_html` → Carregar o ZIP → Extrair.
   O `index.html` tem de ficar directamente em `public_html`.
2. Activar SSL (Let's Encrypt). O `.htaccess` já força HTTPS e trata segurança, cache e 404.
3. Abrir `https://soundmania.co.mz`.

## Depois de publicar
| Tarefa | Onde |
|---|---|
| Google Search Console | enviar `https://soundmania.co.mz/sitemap.xml` |
| Perfil de Empresa no Google | uma ficha por loja (Joaquim Chissano 831 e Guerra Popular 1498) |
| Emails dos formulários | `formEndpoint` (ex.: Formspree) — os 2 emails já estão configurados |
| Estatísticas | `loadAnalytics()` em `main.js` (GA4 / Meta Pixel) |
| Redireccionar o site antigo | URLs de soundmania.meusalon.online → novas páginas (301) |
