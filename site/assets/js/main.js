/* =========================================================
   Sound Mania — script único (JavaScript simples, sem bibliotecas)
   Tudo o que a empresa pode querer mudar está em SM_CONFIG.
   ========================================================= */
const SM_CONFIG = {
  whatsapp: '258863118670',                       // WhatsApp (sem + nem espaços) [A PREENCHER: confirmar]
  // As cotações são enviadas para estes emails (um ou vários).
  emails: ['sm@soundmania.co.mz', 'amustaque@soundmania.co.mz'],
  // Endereço que recebe os formulários. Vazio = modo demonstração (não envia).
  // Ex.: 'https://formspree.io/f/XXXX' ou o endpoint do WordPress (plugin sm-core).
  formEndpoint: '',
  horario: { abre: 8, fecha: 17, sabadoFecha: 12, dias: [1, 2, 3, 4, 5, 6] } // Seg–Sex 8h–17h · Sáb 8h–12h (0 = domingo)
};

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const EN = document.documentElement.lang === 'en';
const T = (pt, en) => (EN ? en : pt);
const BASE = EN ? '../' : '';

/* ---------- Cabeçalho, menu e mega-menu ---------- */
const burger = $('.burger');
burger?.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  burger.setAttribute('aria-expanded', open);
});
$$('.nav__drop').forEach(drop => {
  const btn = $('button', drop);
  const close = () => { drop.removeAttribute('data-open'); btn.setAttribute('aria-expanded', 'false'); };
  btn.addEventListener('click', e => { e.stopPropagation(); btn.setAttribute('aria-expanded', drop.toggleAttribute('data-open')); });
  // abre só com clique (sem abrir ao passar o rato, para não poluir o ecrã)
  $$('.mega__tog', drop).forEach(tg => tg.addEventListener('click', e => {
    e.stopPropagation();
    const ul = tg.closest('.mega__row').querySelector('.mega__subs');
    const open = tg.getAttribute('aria-expanded') !== 'true';
    $$('.mega__tog', drop).forEach(o => { if (o !== tg) { o.setAttribute('aria-expanded', 'false'); o.closest('.mega__row').querySelector('.mega__subs').hidden = true; } });
    tg.setAttribute('aria-expanded', open); ul.hidden = !open;
  }));
  document.addEventListener('click', e => { if (!drop.contains(e.target)) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  $$('.mega a', drop).forEach(a => a.addEventListener('click', () => { close(); document.body.classList.remove('menu-open'); }));
});

/* ---------- WhatsApp ---------- */
const waLink = text => `https://wa.me/${SM_CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;
const pageMsg = document.body.dataset.wa || T('Olá Sound Mania, gostaria de mais informações.', 'Hello Sound Mania, I would like more information.');
$$('[data-wa-link]').forEach(a => {
  a.href = waLink(a.dataset.waLink || pageMsg); a.target = '_blank'; a.rel = 'noopener';
  a.addEventListener('click', () => track('whatsapp_click', { page: location.pathname }));
});
const tip = $('.wa-float__tip small');
if (tip) {
  const d = new Date(), H = SM_CONFIG.horario;
  const open = H.dias.includes(d.getDay()) && d.getHours() >= H.abre && d.getHours() < (d.getDay() === 6 ? H.sabadoFecha : H.fecha);
  tip.textContent = open ? T('Estamos online — resposta rápida', 'We are online — quick reply') : T('Deixe mensagem — respondemos no próximo dia útil', 'Leave a message — we reply next business day');
  setTimeout(() => $('.wa-float')?.classList.add('show-tip'), 5000);
  setTimeout(() => $('.wa-float')?.classList.remove('show-tip'), 12000);
}

/* ---------- Carrossel do topo (7 s por diapositivo, pausa ao passar o rato) ---------- */
const slides = $$('[data-slide]'), dots = $$('[data-dot]');
if (slides.length > 1) {
  let i = 0, timer;
  const go = n => {
    slides[i].classList.remove('is-on'); dots[i]?.removeAttribute('aria-current');
    i = (n + slides.length) % slides.length;
    slides[i].classList.add('is-on'); dots[i]?.setAttribute('aria-current', 'true');
  };
  const play = () => { clearInterval(timer); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(() => go(i + 1), 7000); };
  dots.forEach((d, k) => d.addEventListener('click', () => { go(k); play(); }));
  const hero = $('.hero'); hero.addEventListener('mouseenter', () => clearInterval(timer)); hero.addEventListener('mouseleave', play);
  play();
}

/* ---------- Lista de cotação (guardada só no navegador do visitante) ---------- */
const KEY = 'sm-cotacao';
const Quote = {
  get() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } },
  set(list) { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} Quote.render(); },
  has(id) { return Quote.get().some(x => x.id === id); },
  add(item) {
    const list = Quote.get(); const f = list.find(x => x.id === item.id);
    if (f) f.qty += 1; else list.push({ qty: 1, note: '', ...item });
    Quote.set(list); track('add_to_quote', { item: item.id });
    toast(`${T('Adicionado à cotação', 'Added to quote')}: <b>${item.title}</b> · <a href="${BASE}cotacao.html">${T('Ver lista', 'View list')} (${Quote.count()})</a>`);
    const c = $('[data-quote-count]'); c?.classList.remove('bump'); void c?.offsetWidth; c?.classList.add('bump');
  },
  remove(id) { Quote.set(Quote.get().filter(x => x.id !== id)); },
  count() { return Quote.get().reduce((n, x) => n + 1, 0); },
  render() {
    const list = Quote.get();
    $$('[data-quote-count]').forEach(c => { c.textContent = list.length; c.hidden = !list.length; });
    $$('.item').forEach(el => {
      const on = list.some(x => x.id === el.dataset.id); el.classList.toggle('is-added', on);
      const b = $('.item__pick', el);
      if (b) { b.setAttribute('aria-pressed', on); b.title = on ? T('Remover da cotação', 'Remove from quote') : T('Adicionar à cotação', 'Add to quote'); }
    });
    const ul = $('[data-quote-list]'); if (!ul) return;
    $('[data-quote-total]').textContent = list.length;
    $('[data-quote-empty]').hidden = list.length > 0;
    ul.innerHTML = list.map(x => `<li class="qrow" data-id="${x.id}">
        ${x.img ? `<img src="${BASE}${x.img}" alt="">` : '<span></span>'}
        <div><b>${x.title}</b><small>${x.sub || ''}</small></div>
        <input type="number" min="1" value="${x.qty}" aria-label="${T('Quantidade', 'Quantity')}" data-q-qty>
        <button type="button" class="icon-btn" aria-label="${T('Remover', 'Remove')}" data-q-del><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
        <input class="note" placeholder="${T('Nota (cor, tamanho, marca…)', 'Note (colour, size, brand…)')}" value="${(x.note || '').replace(/"/g, '&quot;')}" data-q-note>
      </li>`).join('');
  }
};
document.addEventListener('click', e => {
  const add = e.target.closest('[data-add]');
  if (add) {
    const el = add.closest('.item'); add.classList.remove('pop'); void add.offsetWidth; add.classList.add('pop');
    if (Quote.has(el.dataset.id)) { Quote.remove(el.dataset.id); toast(`${T('Removido da cotação', 'Removed from quote')}: <b>${el.dataset.title}</b>`); }
    else Quote.add({ id: el.dataset.id, title: el.dataset.title, sub: el.dataset.sub, img: el.dataset.img });
  }
  const addSub = e.target.closest('[data-add-sub]');
  if (addSub) Quote.add({ id: 'linha:' + addSub.dataset.subId, title: `${T('Linha completa', 'Whole line')} — ${addSub.dataset.addSub}`, sub: T('Pedido por subcategoria', 'Request by subcategory'), img: '' });
  const del = e.target.closest('[data-q-del]'); if (del) Quote.remove(del.closest('.qrow').dataset.id);
  if (e.target.closest('[data-quote-clear]') && confirm(T('Limpar a lista de cotação?', 'Clear the quote list?'))) Quote.set([]);
});
document.addEventListener('change', e => {
  const row = e.target.closest('.qrow'); if (!row) return;
  const list = Quote.get(); const it = list.find(x => x.id === row.dataset.id); if (!it) return;
  if (e.target.matches('[data-q-qty]')) it.qty = Math.max(1, parseInt(e.target.value, 10) || 1);
  if (e.target.matches('[data-q-note]')) it.note = e.target.value.slice(0, 160);
  Quote.set(list);
});
const free = $('[data-quote-free]');
if (free) { try { free.value = localStorage.getItem(KEY + '-livre') || ''; } catch (e) {} free.addEventListener('input', () => { try { localStorage.setItem(KEY + '-livre', free.value); } catch (e) {} }); }
Quote.render();

/* ---------- Aviso rápido ---------- */
let toastT;
function toast(html) {
  const t = $('.toast'); if (!t) return;
  t.innerHTML = html; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { t.hidden = true; }, 3600);
}

/* ---------- Ver imagem maior ---------- */
const lb = $('.lightbox'); let lbItem = null;
document.addEventListener('click', e => {
  const z = e.target.closest('[data-zoom]');
  if (z && lb) {
    lbItem = z.closest('.item');
    $('img', lb).src = BASE + lbItem.dataset.img; $('img', lb).alt = lbItem.dataset.title;
    $('.lightbox__cap b', lb).textContent = lbItem.dataset.title; $('.lightbox__cap small', lb).textContent = lbItem.dataset.sub;
    lb.hidden = false; $('[data-lb-close]', lb).focus();
  }
  if (e.target.closest('[data-lb-close]') || e.target === lb) lb.hidden = true;
  if (e.target.closest('[data-lb-add]') && lbItem) { Quote.add({ id: lbItem.dataset.id, title: lbItem.dataset.title, sub: lbItem.dataset.sub, img: lbItem.dataset.img }); lb.hidden = true; }
});
document.addEventListener('keydown', e => { if (e.key === 'Escape') { if (lb) lb.hidden = true; closeSearch(); } });

/* ---------- Pesquisa no catálogo (dados carregados só quando abre) ---------- */
const sBox = $('.search'), sIn = $('[data-search-input]'), sRes = $('[data-search-results]');
function loadCat(cb) {
  if (window.SM_CAT) return cb();
  const s = document.createElement('script'); s.src = BASE + 'assets/js/catalogo-data.js'; s.onload = cb; document.head.appendChild(s);
}
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
function openSearch() { if (!sBox) return; sBox.hidden = false; document.body.classList.remove('menu-open'); sIn.focus(); loadCat(() => {}); }
function closeSearch() { if (sBox) sBox.hidden = true; }
$$('[data-search-open]').forEach(b => b.addEventListener('click', openSearch));
$('[data-search-close]')?.addEventListener('click', closeSearch);
sBox?.addEventListener('click', e => { if (e.target === sBox) closeSearch(); });
sIn?.addEventListener('input', () => loadCat(() => {
  const q = norm(sIn.value.trim());
  if (q.length < 2) { sRes.innerHTML = `<p class="muted">${T('Escreva pelo menos 2 letras.', 'Type at least 2 letters.')}</p>`; return; }
  const words = q.split(/\s+/);
  const hits = window.SM_CAT.filter(r => { const hay = norm(r[1] + ' ' + r[2] + ' ' + r[3] + ' ' + r[4]); return words.every(w => hay.includes(w)); }).slice(0, 40);
  track('search', { q });
  sRes.innerHTML = hits.length ? hits.map(r => `<a class="sres" href="${BASE}${r[5]}" data-close-search>
      <img src="${BASE}assets/img/cat/${r[0]}.webp" alt="" loading="lazy"><span><b>${EN ? r[2] : r[1]}</b><small>${EN ? r[4] : r[3]}</small></span><span class="link">${T('Ver', 'View')}</span></a>`).join('')
    : `<p>${T('Sem resultados.', 'No results.')} <a class="link" href="${BASE}cotacao.html">${T('Peça-nos na mesma', 'Ask us anyway')}</a></p>`;
}));
sRes?.addEventListener('click', e => { if (e.target.closest('[data-close-search]')) closeSearch(); });
document.addEventListener('keydown', e => { if (e.key === '/' && !/input|textarea/i.test(document.activeElement.tagName) && sBox) { e.preventDefault(); openSearch(); } });

/* ---------- Página de área: barra de subcategorias e filtro ---------- */
const subLinks = $$('.subnav nav a');
if (subLinks.length && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(en => {
    if (!en.isIntersecting) return;
    subLinks.forEach(a => a.classList.toggle('is-on', a.getAttribute('href') === '#' + en.target.id));
    // desliza só a barra (não a página), para não interromper o scroll da página
    const on = $('.subnav nav a.is-on'), bar = $('.subnav nav');
    if (on && bar) bar.scrollTo({ left: on.offsetLeft - bar.clientWidth / 2 + on.offsetWidth / 2, behavior: 'smooth' });
  }), { rootMargin: '-40% 0px -55% 0px' });
  $$('[data-sub-section]').forEach(s => io.observe(s));
}
const filt = $('[data-filter]');
filt?.addEventListener('input', () => {
  const q = norm(filt.value.trim()); let any = false;
  $$('[data-sub-section]').forEach(sec => {
    let n = 0;
    $$('.item', sec).forEach(it => { const ok = !q || norm(it.dataset.title + ' ' + it.dataset.sub).includes(q); it.hidden = !ok; if (ok) n++; });
    sec.hidden = n === 0; if (n) any = true;
  });
  $('.noresult').hidden = any;
});

// Ir para a subcategoria com a distância certa (cabeçalho + barra fixa)
function goTo(id, smooth = true) {
  const el = document.getElementById(id); if (!el) return;
  const off = ($('.header')?.offsetHeight || 0) + ($('.subnav')?.offsetHeight || 0) + 12;
  window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - off, behavior: smooth ? 'smooth' : 'auto' });
  // no fim do deslize, corrige pequenos desvios (imagens que carregaram entretanto)
  if (smooth) {
    let done = false;
    const fix = () => { if (done) return; done = true; const d = el.getBoundingClientRect().top - off; if (Math.abs(d) > 3) window.scrollTo({ top: window.scrollY + d, behavior: 'auto' }); };
    window.addEventListener('scrollend', fix, { once: true }); setTimeout(fix, 1200);
  }
}
document.addEventListener('click', e => {
  const a = e.target.closest('a[href*="#"]'); if (!a) return;
  const url = new URL(a.href, location.href);
  if (url.pathname !== location.pathname || !url.hash || url.hash.length < 2) return;
  const id = decodeURIComponent(url.hash.slice(1)); if (!document.getElementById(id)) return;
  e.preventDefault(); history.replaceState(null, '', '#' + id); goTo(id);
  document.body.classList.remove('menu-open');
});
if (location.hash.length > 1) window.addEventListener('load', () => setTimeout(() => goTo(decodeURIComponent(location.hash.slice(1)), false), 60));

/* ---------- Destaques: filtro por tipo e copiar link ---------- */
$$('[data-hl-filter]').forEach(b => b.addEventListener('click', () => {
  $$('[data-hl-filter]').forEach(x => x.setAttribute('aria-pressed', x === b));
  $$('[data-hl-list] .hl').forEach(c => { c.hidden = !(b.dataset.hlFilter === 'all' || c.dataset.cat === b.dataset.hlFilter); });
}));
document.addEventListener('click', e => {
  const c = e.target.closest('[data-copy]'); if (!c) return;
  const url = decodeURIComponent(c.dataset.copy);
  (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(() => toast(T('Link copiado', 'Link copied')), () => toast(url));
});

/* ---------- Formulários (cotação, visita técnica, contacto) ---------- */
$$('form[data-sm-form]').forEach(form => {
  const kind = form.dataset.smForm;
  const tipo = $('[name="tipo_cliente"]', form);
  tipo?.addEventListener('change', () => $$('[data-org]', form).forEach(f => { f.hidden = !tipo.value || tipo.value === 'particular'; }));
  const origin = new URLSearchParams(location.search).get('utm_source') || (document.referrer ? new URL(document.referrer).hostname : 'directo');

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if ($('.hp input', form)?.value) return; // anti-spam
    let ok = true;
    $$('[required]', form).forEach(i => {
      const bad = i.type === 'checkbox' ? !i.checked : !i.value.trim() || (i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value));
      (i.closest('.field') || i.closest('.consent'))?.classList.toggle('is-invalid', bad);
      if (bad) ok = false;
    });
    const items = kind === 'cotacao' ? Quote.get() : [];
    const livre = $('[data-quote-free]')?.value.trim() || '';
    if (kind === 'cotacao' && !items.length && !livre && !$('[name="observacoes"]', form).value.trim()) {
      ok = false; toast(T('Adicione artigos à lista ou descreva o pedido.', 'Add items to the list or describe your request.'));
    }
    if (!ok) { $('.is-invalid input, .is-invalid select', form)?.focus(); return; }

    const pre = kind === 'visita' ? 'SM-V' : 'SM';
    const ref = `${pre}-${new Date().getFullYear()}-${String(Date.now()).slice(-5)}`;
    const lines = items.map(x => `${x.qty} × ${x.title}${x.note ? ' (' + x.note + ')' : ''} [${x.sub}]`);
    const data = new FormData(form);
    data.append('referencia', ref);
    data.append('tipo_pedido', kind);
    data.append('artigos', lines.join('\n'));
    data.append('pedido_livre', livre);
    data.append('enviar_para', SM_CONFIG.emails.join(','));
    data.append('origem', origin);
    data.append('idioma', EN ? 'en' : 'pt');
    data.append('_subject', `[${ref}] ${kind === 'visita' ? 'Visita técnica' : 'Cotação'} — ${data.get('organizacao') || data.get('nome')} — ${items.length} artigos`);

    const btn = $('[type="submit"]', form); btn.disabled = true; btn.textContent = T('A enviar…', 'Sending…');
    if (SM_CONFIG.formEndpoint) {
      try { await fetch(SM_CONFIG.formEndpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } }); }
      catch (err) { console.warn('Envio falhou; o cliente pode continuar pelo WhatsApp.', err); }
    }
    track('generate_lead', { tipo: kind, artigos: items.length });
    if (kind === 'visita') track('tech_visit_request', {});

    const resumo = [T(`Olá Sound Mania, sou ${data.get('nome')}.`, `Hello Sound Mania, I am ${data.get('nome')}.`),
      T(`Acabei de enviar um pedido pelo site. Referência: ${ref}`, `I have just sent a request through the website. Reference: ${ref}`),
      ...lines.slice(0, 15), livre && (T('Pedido livre: ', 'Free request: ') + livre.slice(0, 200)),
      data.get('servico') && (T('Serviço: ', 'Service: ') + data.get('servico')), data.get('local') && (T('Local: ', 'Location: ') + data.get('local'))].filter(Boolean).join('\n');
    const box = form.nextElementSibling;
    $('[data-ref]', box).textContent = ref;
    $('[data-wa-success]', box).href = waLink(resumo);
    form.hidden = true; box.hidden = false; box.scrollIntoView({ behavior: 'smooth', block: 'center' });
    if (kind === 'cotacao') { Quote.set([]); try { localStorage.removeItem(KEY + '-livre'); } catch (e) {} if (free) free.value = ''; }
  });
  $$('input, select, textarea', form).forEach(i => i.addEventListener('input', () => (i.closest('.field') || i.closest('.consent'))?.classList.remove('is-invalid')));
});

/* ---------- Cookies (Analytics/Pixel só depois de aceitar) ---------- */
const ck = $('.cookies'); let consent = null;
try { consent = localStorage.getItem('sm-cookies'); } catch (e) {}
if (ck && !consent) ck.hidden = false;
$$('[data-cookies]').forEach(b => b.addEventListener('click', () => {
  try { localStorage.setItem('sm-cookies', b.dataset.cookies); } catch (e) {}
  ck.hidden = true; if (b.dataset.cookies === 'sim') loadAnalytics();
}));
if (consent === 'sim') loadAnalytics();
function loadAnalytics() { /* [A PREENCHER] colar aqui GA4 e Meta Pixel */ }
function track(name, params) {
  if (window.gtag) window.gtag('event', name, params);
  if (window.fbq && name === 'generate_lead') window.fbq('track', 'Lead', params);
}

/* ---------- Animação de entrada e ano ---------- */
const rio = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('is-in'); rio.unobserve(en.target); } }), { rootMargin: '0px 0px -6% 0px' }) : null;
$$('.reveal').forEach(el => (rio ? rio.observe(el) : el.classList.add('is-in')));
$$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
