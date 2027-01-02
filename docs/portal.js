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
le(!!location.hash && (!casa || /^#(ler-|textos)/.test(location.hash)));

// Carrosseis: setas, pontos e, nas manchetes, troca automatica que para com o mouse, o toque, o teclado ou o botao.
const suave = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
let estante = () => {}, parado = false;
const para = v => { parado = v; capa.querySelector('.pz').textContent = v ? 'Continuar' : 'Pausar'; };
for (const c of capa.querySelectorAll('.man,.fl')) {
  const t = c.querySelector('.tr'), [volta, vai] = c.querySelectorAll('.st button'), pts = [...c.querySelectorAll('.pts button')], roda = pts.length > 1;
  const passo = () => t.children.length > 1 ? t.children[1].offsetLeft - t.children[0].offsetLeft : t.clientWidth, cabem = () => Math.max(1, Math.round(t.clientWidth / passo()));
  const vaiPara = i => t.scrollTo({left: i * passo(), behavior: suave}), onde = () => Math.round(t.scrollLeft / passo());
  const pinta = () => {
    const i = onde(), fim = t.scrollLeft + t.clientWidth >= t.scrollWidth - 4;
    if (roda) pts.forEach((p, n) => n === i ? p.setAttribute('aria-current', 'true') : p.removeAttribute('aria-current'));
    else { volta.disabled = t.scrollLeft < 4; vai.disabled = fim; c.querySelector('.st').style.display = t.scrollWidth > t.clientWidth + 4 ? '' : 'none'; }
  };
  const anda = d => vaiPara(roda ? (onde() + d + pts.length) % pts.length : onde() + d * cabem());
  volta.onclick = () => anda(-1); vai.onclick = () => anda(1); pts.forEach((p, n) => p.onclick = () => vaiPara(n));
  t.addEventListener('scroll', pinta, {passive: true}); new ResizeObserver(pinta).observe(t); pinta();
  if (roda) estante = h => { const i = [...t.children].findIndex(e => '#' + e.id === h); if (i < 0) return; if (suave !== 'auto') para(true); cx.scrollIntoView(); t.scrollTo({left: i * passo(), behavior: 'instant'}); };
  if (!roda || suave === 'auto') continue;
  const b = c.querySelector('.pz'); let dentro = false, visto = false, folga = true; b.hidden = false;
  b.onclick = () => para(!parado);
  c.addEventListener('mouseenter', () => dentro = true); c.addEventListener('mouseleave', () => dentro = false);
  c.addEventListener('touchstart', () => para(true), {passive: true});
  new IntersectionObserver(e => visto = e[0].isIntersecting, {threshold: .5}).observe(c);
  setInterval(() => { if (parado || dentro || !visto || document.hidden || c.querySelector(':focus-visible')) return; if (t.children[onde()].matches('.est') && !(folga = !folga)) return; anda(1); }, 7000);
}
// O item "Estante" do menu e os links antigos #estante e #livro abrem o destaque dos livros.
if (casa) {
  document.addEventListener('click', e => { const a = e.target.closest('a[href="#estante"],a[href="#livro"]'); if (!a) return; e.preventDefault(); const h = a.getAttribute('href'); if (location.hash !== h) history.pushState(null, '', h); le(false); estante(h); });
  addEventListener('popstate', () => estante(location.hash));
  if (/^#(estante|livro)$/.test(location.hash)) addEventListener('load', () => estante(location.hash));
}
})();
