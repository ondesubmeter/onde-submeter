/* Caixa branca "Pesquisa em pauta": assuntos, lista e materias abrem nela mesma, sem sair da pagina inicial.
   O texto vem da pagina do proprio artigo, que continua existindo para o Google e para quem compartilha.
   O endereco guarda o que esta aberto (#ler-artigo, #ler-assunto-Escrever), e o botao Voltar funciona. */
(() => {
const cx = document.getElementById('textos'), capa = document.getElementById('capa-jornal'), lista = document.getElementById('lista-jornal'), mat = document.getElementById('materia');
if (!cx || !capa) return;                       // nas paginas proprias dos artigos os links sao comuns
const casa = !document.body.classList.contains('jr'), titulo = document.title, so = /^\/artigos\/([\w-]+)\.html$/;
let vez = 0;
const mostra = (q, v) => { for (const e of [capa, lista, mat]) e.hidden = e !== q; cx.querySelectorAll('.as a').forEach(a => a.dataset.v === v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')); };
const sobe = () => cx.scrollIntoView();
const assunto = v => {
  let n = 0; for (const a of lista.querySelectorAll('.gd3>a')) { a.hidden = v !== 'Todos' && a.dataset.t !== v; n += !a.hidden; }
  lista.querySelector('.qt').textContent = n + (n > 1 ? ' textos' : ' texto') + (v === 'Todos' ? '' : ' em ' + v); mostra(lista, v); document.title = titulo;
};
const abre = async s => {
  const n = ++vez, u = '/artigos/' + s + '.html';
  try {
    const r = await fetch(u); if (!r.ok) throw 0;
    const d = new DOMParser().parseFromString(await r.text(), 'text/html'), m = d.getElementById('materia'); if (n !== vez) return;
    m.querySelectorAll('script').forEach(e => e.remove());
    mat.replaceChildren(...m.childNodes); document.title = d.title; mostra(mat, null); sobe();
    mat.querySelectorAll('ins.adsbygoogle').forEach(() => (window.adsbygoogle = window.adsbygoogle || []).push({}));
  } catch (e) { location.href = u; }
};
const le = rolar => {
  const h = decodeURIComponent(location.hash.slice(1)), v = casa ? (h.match(/^ler-assunto-(.+)$/) || [])[1] : h, nomes = [...cx.querySelectorAll('.as a')].map(a => a.dataset.v).filter(Boolean);
  if (nomes.includes(v)) { vez++; assunto(v); if (rolar) sobe(); }
  else if (casa && /^ler-[\w-]+$/.test(h)) abre(h.slice(4));
  else { const aberto = capa.hidden; vez++; mostra(capa, ''); document.title = titulo; if (rolar && aberto && (!h || h === 'textos')) sobe(); }
};
cx.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a || e.button || e.ctrlKey || e.metaKey || e.shiftKey) return;
  const h = a.getAttribute('href'), m = h.match(so); let novo = null;
  if ('v' in a.dataset) novo = a.dataset.v ? (casa ? 'ler-assunto-' : '') + a.dataset.v : (casa ? 'textos' : '');
  else if (m && casa) novo = 'ler-' + m[1];
  else if (casa && /^\/(#|$)/.test(h)) { e.preventDefault(); const l = document.querySelector('#menu a[href="' + (h.slice(1) || '#chamadas') + '"]'); if (l) l.click(); document.getElementById('chamadas').scrollIntoView(); return; }
  if (novo === null) return;
  e.preventDefault();
  history.pushState(null, '', novo ? '#' + encodeURIComponent(novo) : location.pathname); le(true);
});
addEventListener('popstate', () => le(true));
// O logo leva para a pagina inicial limpa: fecha a materia ou o assunto aberto e tira o # do endereco (o resto fica em site_modelo.html).
if (casa) document.getElementById('marca').addEventListener('click', () => { if (location.hash) history.pushState(null, '', location.pathname); le(false); });
le(!!location.hash && (!casa || /^#(ler-|textos)/.test(location.hash)));

// Carrosseis dos livros e dos assuntos: as setas so aparecem quando ha mais do que cabe.
const suave = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
for (const c of capa.querySelectorAll('.est,.fl')) {
  const t = c.querySelector('.tr'), st = c.querySelector('.st'), [volta, vai] = st.children, itens = c.matches('.est') ? t.querySelectorAll('li') : t.children;
  const passo = () => itens.length > 1 ? itens[1].offsetLeft - itens[0].offsetLeft : t.clientWidth;
  const anda = d => t.scrollBy({left: d * Math.max(1, Math.floor(t.clientWidth / passo() + .05)) * passo(), behavior: suave});
  const pinta = () => {
    const sobra = t.scrollWidth - t.clientWidth; st.style.display = sobra > 4 ? '' : 'none'; volta.disabled = t.scrollLeft < 4; vai.disabled = t.scrollLeft > sobra - 4;
  };
  volta.onclick = () => anda(-1); vai.onclick = () => anda(1);
  t.addEventListener('scroll', pinta, {passive: true}); new ResizeObserver(pinta).observe(t); pinta();
}
// Destaques: cinco artigos que passam sozinhos. Param com o mouse em cima, com o teclado ou no botao; depois de um toque, esperam 15 segundos.
const man = capa.querySelector('.man');
if (man) {
  const t = man.querySelector('.tr'), [volta, vai] = man.querySelectorAll('.st button'), pts = [...man.querySelectorAll('.pts button')], b = man.querySelector('.pz');
  const onde = () => Math.round(t.scrollLeft / t.clientWidth), vaiPara = i => t.scrollTo({left: (i + pts.length) % pts.length * t.clientWidth, behavior: suave});
  const pinta = () => pts.forEach((p, n) => n === onde() ? p.setAttribute('aria-current', 'true') : p.removeAttribute('aria-current'));
  let parado = false, dentro = false, visto = false, espera = 0; const segura = () => espera = Date.now() + 15000;
  volta.onclick = () => { segura(); vaiPara(onde() - 1); }; vai.onclick = () => { segura(); vaiPara(onde() + 1); }; pts.forEach((p, n) => p.onclick = () => { segura(); vaiPara(n); });
  t.addEventListener('scroll', pinta, {passive: true}); new ResizeObserver(pinta).observe(t); pinta();
  if (suave !== 'auto') {
    b.hidden = false; b.onclick = () => { parado = !parado; espera = 0; b.textContent = parado ? 'Continuar' : 'Pausar'; };
    man.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') dentro = true; }); man.addEventListener('pointerleave', () => dentro = false);
    man.addEventListener('touchstart', segura, {passive: true});
    new IntersectionObserver(e => visto = e[0].isIntersecting, {threshold: .5}).observe(man);
    setInterval(() => { if (!parado && !dentro && visto && !document.hidden && Date.now() > espera && !man.querySelector(':focus-visible')) vaiPara(onde() + 1); }, 6000);
  }
}
// O item "Estante" do menu e os links #estante (guias) e #livro (gratuitos) levam ate os livros, mesmo com uma materia aberta.
if (casa) {
  const estante = () => { if (!/^#(estante|livro)$/.test(location.hash)) return; const c = capa.querySelector('.est'), i = c?.querySelector(location.hash + ' li'); if (i) { c.scrollIntoView(); c.querySelector('.tr').scrollTo({left: i.offsetLeft - c.querySelector('li').offsetLeft, behavior: 'instant'}); } };
  document.addEventListener('click', e => { const a = e.target.closest('a[href="#estante"],a[href="#livro"]'); if (!a) return; e.preventDefault(); const h = a.getAttribute('href'); if (location.hash !== h) history.pushState(null, '', h); le(false); estante(); });
  addEventListener('popstate', estante); addEventListener('load', estante);
}
})();
