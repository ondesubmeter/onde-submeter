/* Verificador de referencias (ABNT NBR 6023:2025). Roda inteiro no navegador: nada e enviado. */
(function (raiz) {
'use strict';
const TIPOS = {livro: 'Livro', capitulo: 'Capítulo de livro', artigo: 'Artigo de revista', tese: 'Tese, dissertação ou TCC', evento: 'Trabalho em evento', site: 'Página da internet', lei: 'Legislação ou julgado'};
const MES = {janeiro: 'jan.', fevereiro: 'fev.', março: 'mar.', marco: 'mar.', abril: 'abr.', maio: 'maio', junho: 'jun.', julho: 'jul.', agosto: 'ago.', setembro: 'set.', outubro: 'out.', novembro: 'nov.', dezembro: 'dez.', jan: 'jan.', fev: 'fev.', mar: 'mar.', abr: 'abr.', mai: 'maio', jun: 'jun.', jul: 'jul.', ago: 'ago.', set: 'set.', out: 'out.', nov: 'nov.', dez: 'dez.'};
const LISTA = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'];
const M = '(?:janeiro|fevereiro|março|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro|jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)';
const mes = s => MES[s.toLowerCase().replace('.', '')] || s;
const ANO = /\[?(?:1[4-9]|20)\d{2}\??\]?|\[(?:1[4-9]|20)[\d-]{1,2}\??\]/;
const EVENTO = /\b(CONGRESSO|SIMPÓSIO|ENCONTRO|SEMINÁRIO|COLÓQUIO|JORNADA|CONFERÊNCIA|REUNIÃO|FÓRUM|WORKSHOP|SEMANA|SYMPOSIUM|CONFERENCE|CONGRESS|CONGRESO|MOSTRA|CICLO)\b/i;
const PART = new Set(['de', 'da', 'do', 'dos', 'das', 'e', 'del', 'di', 'von', 'van', 'der', 'du', 'la', 'y']);
const maius = s => { const l = s.replace(/[^\p{L}]/gu, ''); return l.length > 0 && l === l.toUpperCase(); };

/* texto com negrito e italico: vetor de {c, b, i} */
const doc = (t, b, i) => [...t].map(c => ({c, b: !!b, i: !!i}));
const txt = d => d.map(x => x.c).join('');
function troca(d, re, f) {
  const s = txt(d), g = new RegExp(re.source, re.flags.includes('g') ? re.flags : re.flags + 'g'), out = [];
  let p = 0;
  for (const m of s.matchAll(g)) {
    const novo = typeof f === 'function' ? f(...m, m.index) : f.replace(/\$(\d)/g, (_, n) => m[n] || '');
    if (novo === m[0] || novo == null) continue;
    for (; p < m.index; p++) out.push(d[p]);
    // preserva o estilo do comeco e do fim que nao mudaram
    let a = 0, z = 0; const v = m[0];
    while (a < v.length && a < novo.length && v[a] === novo[a]) a++;
    while (z < v.length - a && z < novo.length - a && v[v.length - 1 - z] === novo[novo.length - 1 - z]) z++;
    for (let k = 0; k < a; k++) out.push(d[m.index + k]);
    const st = d[m.index + Math.min(a, v.length - 1)] || {};
    for (const c of novo.slice(a, novo.length - z)) out.push({c, b: st.b, i: st.i});
    for (let k = v.length - z; k < v.length; k++) out.push(d[m.index + k]);
    p = m.index + v.length;
  }
  for (; p < d.length; p++) out.push(d[p]);
  return out;
}
/* troca links por um simbolo do mesmo tamanho, para as regras nao mexerem neles */
const URL_ = /(?:https?:\/\/|www\.)[^\s<>]*[^\s<>.,;)\]]|\b(?:[a-z0-9-]+\.)+(?:com|org|net|gov|edu|info|io|br|pt)\b(?:\/[^\s<>]*[^\s<>.,;)\]])?/gi;
const mascara = s => s.replace(URL_, u => '\u0001'.repeat(u.length)).replace(/\b10\.\d{4,}\/[^\s<>]*[^\s<>.,;]/g, u => '\u0002'.repeat(u.length));

/* onde termina a autoria */
function autoria(s) {
  const r = {fim: 0, autores: [], tipo: 'nenhum'};
  const sob = /^([\p{L}'’´`\- ]{2,60}?),\s*/u;
  let p = 0;
  for (;;) {
    const m = s.slice(p).match(sob);
    if (!m || m[1].split(' ').length > 6) break;
    const ini = p; let q = p + m[0].length, ult = 'nada', nomes = [], fim = -1, prox = false;
    for (;;) {
      const t = s.slice(q).match(/^(\S+)(\s*)/); if (!t) { fim = s.length; break; }
      let w = t[1]; const ini_ = /^(?:\p{Lu}\.-?)+;?$/u.test(w) || /^\p{Lu}(?:h|r)?\.;?$/u.test(w) || /^(?:Jr|Jr\.|II|III)[.;]?$/.test(w);
      if (/^\(/.test(w)) break;
      if (/^et$/i.test(w)) break;
      const limpo = w.replace(/[.;,]+$/, '');
      if (ini_) { nomes.push(limpo); ult = 'inicial'; q += t[0].length; fim = q; if (w.endsWith(';')) { prox = true; break; } continue; }
      if (PART.has(limpo.toLowerCase()) && limpo === limpo.toLowerCase()) {
        if (/^(e|y)$/.test(limpo) && /^\S+\s+[\p{Lu}'’-]{2,}(?: [\p{Lu}'’-]{2,})*,/u.test(s.slice(q))) { r.eMal = true; q += t[0].length; prox = true; fim = q; break; }
        nomes.push(limpo); q += t[0].length; ult = 'part'; if (/[.;]$/.test(w)) { fim = q; prox = w.endsWith(';'); break; } continue;
      }
      if (w === '&') { r.eMal = true; q += t[0].length; prox = true; fim = q; break; }
      if (ult === 'inicial' || !/^\p{Lu}/u.test(w)) break;
      nomes.push(limpo); q += t[0].length; ult = 'nome';
      if (w.endsWith(';')) { fim = q; prox = true; break; }
      if (w.endsWith('.')) { fim = q; break; }
      if (w.endsWith(',')) { r.eMal = r.eMal || /^[\p{Lu}'’-]{2,},/u.test(s.slice(q)); fim = q; prox = r.eMal; break; }
      if (nomes.length > 8) { fim = -1; break; }
    }
    if (!nomes.length) break;
    const cola = s.slice(q).match(/^\s*(?:;?\s*et\.? al\.?,?\s*)?(?:\((?:orgs?|coords?|eds?|comps?|trads?|dirs?)\.?\)\.?;?\s*)?/i)[0];
    if (cola.trim()) { q += cola.length; fim = q; if (/;\s*$/.test(cola)) prox = true; }
    if (fim < 0) { if (p === 0) return r; break; }
    r.autores.push({sob: m[1], nomes, ini}); r.fim = fim; r.tipo = 'pessoa'; p = fim;
    if (!prox) break;
  }
  if (r.autores.length) return r;
  const e = s.match(/^((?:[\p{Lu}\d][\p{Lu}\d'’\-–&,/ ]+|(?:[\p{Lu}'’-]{2,}(?: (?:de|da|do|das|dos|e|E) | )?)+)(?:\s?\([^)]{2,40}\))?)\.\s+/u);
  if (e && maius(e[1].replace(/\([^)]*\)/g, '').replace(/\b(de|da|do|das|dos|e)\b/g, ''))) {
    r.tipo = 'entidade'; r.fim = e[0].length; let x;
    while ((x = s.slice(r.fim).match(/^(?:Ministério|Secretaria|Conselho|Departamento|Supremo|Superior|Câmara|Senado|Tribunal|Instituto|Fundação|Coordenação|Presidência|Assembleia|Faculdade|Escola|Universidade)[^.:]{0,110}\.\s+/))) { r.sub = (r.sub || 0) + 1; r.fim += x[0].length; if (r.sub > 2) break; }
  }
  return r;
}
/* titulo que comeca em p, ate os dois-pontos ou o ponto */
function titulo(s, p) {
  while (s[p] === ' ') p++;
  const m = s.slice(p).match(/^.*?(?=:\s|[?!](?:\s|$)|\.\s(?=[\p{Lu}\d\[(])|\.$|$)/su);
  let f = p + (m ? m[0].length : 0); if (/[?!]/.test(s[f] || '')) f++;
  return f > p ? [p, f] : null;
}
const DIA = new RegExp(`,\\s\\d{1,2}\\s(?:de\\s)?${M}\\b\\.?\\s(?:de\\s)?\\d{4}`, 'i');
const local = s => /(?:^|[.,\]]\s)[^.:]{2,60}(?:,\s[A-Z]{2})?\s?:\s[^:]{2,90},\s*(?:c|©)?\[?(?:1[4-9]|20)\d/.test(s) || /\[S\. ?l\.[:\]]/i.test(s);

function tipoDe(s) {
  if (/\bin:\s/i.test(s)) { const d = s.slice(s.search(/\bin:\s/i) + 4); return /\bAnais\b|\bProceedings\b|\bCaderno de resumos\b/i.test(d) || EVENTO.test(d.slice(0, 90)) && maius(d.slice(0, 12)) ? 'evento' : 'capitulo'; }
  if (/\b(Tese|Dissertação|Monografia|Trabalho de Conclusão(?: de Curso)?|TCC)\b\s*(?:\(|de (?:doutorado|mestrado)|[–-])/i.test(s)) return 'tese';
  if (/^[^.]+\.\s(?:[^.]+\.\s){0,2}(?:Lei|Decreto|Decreto-Lei|Constituição|Portaria|Resolução|Medida Provisória|Emenda|Súmula|Instrução Normativa|Parecer|Acórdão|Recurso|Habeas Corpus|Agravo|Apelação|Ação)\b/.test(s) && maius(s.split(/[.(]/)[0])) return 'lei';
  if (/,\s*(?:v|vol|volume)\.?\s*\d/i.test(s) || /,\s*(?:n|nº|n°|no|num)\.?\s*\d/i.test(s) || /,\s*\d+\s?\(\d+\)/.test(s)) return 'artigo';
  if (DIA.test(s.replace(/Acesso em[\s\S]*$/i, '')) && !local(mascara(s))) return 'artigo';
  if (/\u0001/.test(mascara(s)) && !local(mascara(s))) return 'site';
  return 'livro';
}

/* regras de escrita: [expressao, conserto, gravidade, explicacao, tipos] */
const R = [
  [/[ \t]{2,}/, () => ' ', 'aviso', 'Há espaços a mais entre as palavras.'],
  [/\s+(?=[,;:](?:\s|$))/, () => '', 'erro', 'Há um espaço antes da pontuação.'],
  [/\s+(?=\.(?:\s|$))/, () => '', 'erro', 'Há um espaço antes do ponto.'],
  [/([,;])(?=[\p{L}])/u, '$1 ', 'erro', 'Falta um espaço depois da vírgula ou do ponto e vírgula.'],
  [/([\p{Ll}\d)\]])\.(?=\p{Lu}\p{Ll}{2})/u, '$1. ', 'erro', 'Falta um espaço depois do ponto.'],
  [/\b(\p{Lu})\.(?=\p{Lu}\.)/u, '$1. ', 'aviso', 'Deixe um espaço entre as iniciais, como em “J. P.”.'],
  [/(?:;\s*|,\s*)?\bet\.? ?al\b\.?(?=[\s,;.(]|$)/i, m => / et al\.$/.test(' ' + m) && !/^[;,]/.test(m) ? m : (/^[;,]/.test(m) ? ' ' : '') + 'et al.', 'erro', 'A expressão se escreve “et al.”, com ponto só no fim e sem ponto e vírgula antes.'],
  [/\be outros\.(?= )/i, () => 'et al.', 'erro', 'No lugar de “e outros”, use “et al.”.'],
  [/\((org|coord|ed|comp|dir|trad)(s?)\.?\)/i, (m, a) => `(${a.toLowerCase()}.)`, 'erro', 'A função vai em letras minúsculas e no singular, mesmo com várias pessoas: “(org.)”.'],
  [/\b(\d{1,3})\s?(?:\.?\s?[ªº°]|a\.?|\.)\s?(?:edição|edicao|ed)\b\.?/i, (m, n) => `${n}. ed.`, 'erro', 'A edição se escreve com ponto e abreviada: “2. ed.”.'],
  [/<\s*(\u0001+)\s*>/, '$1', 'erro', 'O link não leva mais os sinais < >.'],
  [/\b(Dispon[ií]vel (?:em|no|na|online em)|Available at)\s*:?\s*(?=\u0001|<)/i, () => 'Disponível em: ', 'erro', 'Antes do link vai “Disponível em:”, com dois-pontos.'],
  [/\b(?:Acess(?:o|ado|ada) (?:em|dia|no dia)|Acesso|Consultado em|Accessed)\s*:?\s*(?=\d)/i, () => 'Acesso em: ', 'erro', 'A data de acesso vem depois de “Acesso em:”, com dois-pontos.'],
  [/(Acesso em: )(\d{1,2})[/.-](\d{1,2})[/.-](\d{4}|\d{2})\b/, (m, a, d, k, y) => LISTA[k - 1] ? `${a}${+d} ${LISTA[k - 1]} ${y.length === 2 ? '20' + y : y}` : m, 'erro', 'A data de acesso leva o mês abreviado: “10 jun. 2026”.'],
  [new RegExp(`(Acesso em: )(\\d{1,2})[º°]?\\s?(?:de\\s)?(${M})\\b\\.?,?\\s?(?:de\\s)?(\\d{4})`, 'i'), (m, a, d, k, y) => `${a}${d} ${mes(k)} ${y}`, 'erro', 'A data de acesso leva o mês abreviado, em minúsculas e sem “de”: “10 jun. 2026”. Só maio não se abrevia.'],
  [/\bdoi\s*[:.]?\s*(?=\u0002)/i, () => 'DOI: ', 'erro', 'O DOI se escreve assim: “DOI: 10.1000/exemplo”.'],
  [/\bS\/N\b/i, () => '[s. n.]', 'erro', 'Quando não há editora, use “[s. n.]”.'],
  [/[\[(]\s?s\.?\s?l\.?\s?[\])]/i, m => /^\[[Ss]\. l\.\]$/.test(m) ? m : '[S. l.]', 'erro', 'Quando não há local, use “[S. l.]”, com espaço.'],
  [/[\[(]\s?s\.?\s?n\.?\s?[\])]/i, m => m === '[s. n.]' ? m : '[s. n.]', 'erro', 'Quando não há editora, use “[s. n.]”, com espaço.'],
  [/[\[(]\s?S\.?\s?l\.?\s?[:;,]\s?s\.?\s?n\.?\s?[\])]/i, m => m === '[S. l.: s. n.]' ? m : '[S. l.: s. n.]', 'erro', 'Sem local e sem editora, use “[S. l.: s. n.]”.'],
  [/\bin\s?:\s*(?=[\p{Lu}\[_])/iu, m => /^In: $/.test(m) ? m : 'In: ', 'erro', 'Antes da obra maior vai “In:”, com inicial maiúscula e dois-pontos.', 'capitulo evento'],
  [/\bAnais\s?(?:\.{3}|…|\[…\]|\(\.{3}\))\.?/i, () => 'Anais [...].', 'erro', 'O título dos anais se escreve “Anais [...]”.', 'evento'],
  [/,\s(\d{1,3})(?:[ºª°]\.?)?,\s(?=\d{4})/, ', $1., ', 'erro', 'O número do evento leva ponto: “15., 2006”.', 'evento'],
  [/(,\s*)(?:vol|volume|V)\.?\s*(?=\d)/, '$1v. ', 'erro', 'O volume se abrevia “v.”, em minúscula.', 'artigo'],
  [/(,\s*)v(?:\.(?=\d)|\s?(?=\d))/, '$1v. ', 'erro', 'O volume se escreve “v. 10”, com ponto e espaço.', 'artigo'],
  [/(,\s*)(?:n[º°]|nº\.|no|num|núm|número|N)\.?\s*(?=\d)/, '$1n. ', 'erro', 'O número se abrevia “n.”, em minúscula.', 'artigo'],
  [/(,\s*)n(?:\.(?=\d)|\s?(?=\d))/, '$1n. ', 'erro', 'O número se escreve “n. 2”, com ponto e espaço.', 'artigo'],
  [/(,\s*)(?:v\.\s)?(\d{1,4})\s?\((\d{1,3})\)/, (m, a, v, n) => `${a}v. ${v}, n. ${n}`, 'erro', 'Volume e número vão separados: “v. 10, n. 2”.', 'artigo'],
  [/([,.]\s*)(?:pp?|pgs?|págs?)\.?\s*(?=e-?\d{3,})/, '$1', 'erro', 'O código eletrônico do artigo entra sem “p.”: “v. 52, e03304, 2018”.'],
  [/([,.]\s*)(?:pp|pgs?|págs?|paginas?|páginas?|P)\.?\s*(?=\d)/, '$1p. ', 'erro', 'As páginas se indicam com “p.”.'],
  [/([,.]\s*)p(?:\.(?=\d)|\s?(?=\d))/, '$1p. ', 'erro', 'As páginas se escrevem “p. 10-20”, com ponto e espaço.'],
  [/(\bp\. \d+)\s?(?:\s[-–—]\s?|[–—]\s?|-\s|\sa\s|\saté\s)(\d+)/, '$1-$2', 'erro', 'As páginas inicial e final se ligam por hífen, sem espaços: “p. 10-20”.'],
  [new RegExp(`\\b(${M})\\.?\\s?(?:[-–/]|\\sa\\s)\\s?(${M})\\b\\.?(?=\\s(?:de\\s)?\\d{4})`, 'i'), (m, a, b) => { const x = `${mes(a)}/${mes(b)}`; return x; }, 'erro', 'Os meses vão abreviados, em minúsculas e separados por barra: “jan./jun.”.', 'artigo'],
  [new RegExp(`(,\\s(?:\\d{1,2}\\s)?)(${M})\\b\\.?\\s(?:de\\s)?(?=\\d{4})`, 'i'), (m, a, k) => `${a}${mes(k)} `, 'erro', 'O mês vai abreviado e em minúsculas: “jun. 2026”. Só maio não se abrevia.', 'artigo'],
  [/((?:\((?:Doutorado|Mestrado|Graduação|Especialização|Bacharelado|Licenciatura|Livre)[^)]*\)|\b\d{4}\.?\)))\s?[-—]\s?/i, '$1 – ', 'aviso', 'Depois do tipo de trabalho vai um traço médio (–).', 'tese'],
];

function verificar(entrada, tipoEscolhido) {
  let d = entrada.slice();
  while (d.length && /\s/.test(d[0].c)) d.shift();
  while (d.length && /\s/.test(d[d.length - 1].c)) d.pop();
  d = d.map(x => /\s/.test(x.c) || x.c === '\u00a0' ? {...x, c: ' '} : x);
  const num = txt(d).match(/^(?:\[\d{1,3}\]|\(\d{1,3}\)|\d{1,3}[.)]|[•·▪-])\s+/); if (num) d = d.slice(num[0].length);
  const original = d.slice(), s0 = txt(d), problemas = [];
  const add = (g, m, trecho) => { if (!problemas.some(p => p.m === m)) problemas.push({g, m, trecho: trecho ? trecho.trim().slice(0, 90) : ''}); };
  const formatado = d.some(x => x.b || x.i);
  const tipo = tipoEscolhido || tipoDe(s0);

  /* consertos de escrita, com os links protegidos */
  const guardados = []; let ms = mascara(s0);
  for (const m of ms.matchAll(/\u0001+|\u0002+/g)) guardados.push(s0.substr(m.index, m[0].length));
  let w = d.map((x, k) => ({...x, c: ms[k]}));
  for (const [re, f, g, m, so] of R) {
    if (so && !so.includes(tipo)) continue;
    const antes = txt(w), depois = troca(w, re, f), t = txt(depois);
    if (t !== antes) { let a = 0; while (antes[a] === t[a]) a++; let i0 = antes.lastIndexOf(' ', a - 2) + 1, i1 = antes.indexOf(' ', a + 3); const tr = antes.slice(Math.max(0, i0), i1 < 0 ? undefined : i1); add(g, m, /[\u0001\u0002]/.test(tr) ? '' : tr); w = depois; }
  }
  /* autoria */
  let s = txt(w), au = autoria(s);
  const p1 = s.match(/^[\p{L}\d'’´`-]+/u);
  if (/^_{2,}/.test(s)) add('aviso', 'O traço no lugar do nome repetido saiu da norma. Repita o nome da autora ou do autor.', s.match(/^_+/)[0]);
  if (au.tipo === 'pessoa') {
    const muda = [];
    for (const a of au.autores) {
      if (!maius(a.sob.replace(/\b(de|da|do|dos|das|e)\b/g, ''))) { add('erro', 'O sobrenome vai em letras maiúsculas.', a.sob); muda.push(a); }
      if (/^(J[ÚU]NIOR|FILHO|NETO|SOBRINHO)$/i.test(a.sob)) add('aviso', 'Júnior, Filho, Neto e Sobrinho acompanham o sobrenome: “SILVA JÚNIOR, João”.', a.sob);
      if (/^(DE|DA|DO|DOS|DAS) /i.test(a.sob)) add('aviso', 'Em nomes brasileiros, “de”, “da” e “dos” costumam ir depois do prenome: “SILVA, João da”. Confira como a pessoa assina.', a.sob);
    }
    for (const a of muda) for (let k = 0; k < a.sob.length; k++) w[a.ini + k] = {...w[a.ini + k], c: w[a.ini + k].c.toUpperCase().slice(0, 1)};
    if (au.eMal) { add('erro', 'Separe as pessoas com ponto e vírgula, sem “e”, “&” ou vírgula entre elas.', s.slice(0, Math.min(au.fim, 80))); w = troca(w, /(\p{Ll}|\.|\p{L})(?:,? (?:e|&|and) |, )(?=[\p{Lu}'’-]{2,}(?: [\p{Lu}'’-]{2,})*, )/u, (m, a, at) => at < au.fim ? a + '; ' : m); }
    if (/et al\./.test(s.slice(0, au.fim)) && au.autores.length > 1) add('aviso', 'Com “et al.”, cite só a primeira pessoa. Se preferir, escreva os nomes de todas.', s.slice(0, au.fim));
  } else if (au.tipo === 'nenhum' && p1 && !/^_/.test(s)) {
    const ps = s.split(' ');
    if (!maius(p1[0]) && !/^\d/.test(p1[0])) {
      if (/^\p{Lu}\p{Ll}+(?: (?:de|da|do|dos|das|e|\p{Lu}\p{Ll}+|\p{Lu}\.)){1,5}\.\s/u.test(s) && !/^(O|A|Os|As|Um|Uma) /.test(s)) add('erro', 'A referência começa pelo sobrenome em maiúsculas, uma vírgula e o prenome: “SILVA, Maria”. Nome de instituição também vai em maiúsculas.', s.split('.')[0]);
      else { add('erro', 'Quando não há autoria, a primeira palavra do título vai em maiúsculas. Se houver autoria, comece pelo sobrenome: “SILVA, Maria”.', ps.slice(0, 3).join(' ')); const n = ps[0].length + (ps[0].length < 4 && ps[1] ? ps[1].length + 1 : 0); for (let k = 0; k < n; k++) w[k] = {...w[k], c: w[k].c.toUpperCase()}; }
    } else if (/^(O|A|OS|AS|UM|UMA|E|É|EM|NO|NA|DE|DO|DA)$/.test(ps[0]) && ps[1] && !maius(ps[1])) { add('erro', 'Quando o título começa com artigo ou monossílabo, a palavra seguinte também vai em maiúsculas: “UM GUIA do conhecimento”.', ps.slice(0, 2).join(' ')); const a = ps[0].length + 1; for (let k = 0; k < ps[1].length; k++) w[a + k] = {...w[a + k], c: w[a + k].c.toUpperCase()}; }
  }
  /* ano entre parenteses, no estilo APA */
  s = txt(w);
const apa = tipo !== 'lei' && s.slice(0, 260).match(/^(?:[^()]|\((?:org|ed|coord)\.\))*?\s?(\((?:\s?)((?:1[4-9]|20)\d{2})[a-z]?(?:,[^)]*)?\)[.,:]?)\s/);
  if (apa) {
    add('erro', 'O ano entre parênteses depois do nome é do estilo APA. Na ABNT, o ano vai no fim dos dados de publicação.', apa[1]);
    const a = apa[0].length - apa[1].length - 1; w.splice(a, apa[1].length + 1); if (/[^.\s]\s?$/.test(txt(w.slice(0, a)))) { let k = a; while (k && w[k - 1].c === ' ') k--; w.splice(k, a - k, {c: '.'}, {c: ' '}); }
    if (!/[\u0001\u0002]/.test(s) && !/(?:1[4-9]|20)\d{2}/.test(s.slice(apa[0].length))) { while (/[.\s]/.test((w[w.length - 1] || {c: 'x'}).c)) w.pop(); w = w.concat(doc(`, ${apa[2]}.`)); }
    s = txt(w);
  }
  if (/^[“"']|\.\s[“"][^”"]{8,}[”"][.,]/.test(s)) add('aviso', 'O título não leva aspas, a não ser que elas façam parte dele.', (s.match(/[“"][^”"]{8,}[”"]/) || [''])[0]);

  /* links e acesso */
  const temUrl = /\u0001/.test(s), temDoi = /\u0002/.test(s) || guardados.some(g => /doi\.org/i.test(g));
  if (temUrl && !/Disponível em: \u0001/.test(s)) { add('erro', 'Antes do link vai “Disponível em:”.'); w = troca(w, /(^|[^\u0001])(\u0001+)/, (m, a, b) => `${a}Disponível em: ${b}`); }
  if (temUrl && !/Acesso em: /.test(s)) add('erro', 'Falta a data em que você abriu o link: “Acesso em: 10 jun. 2026.”');
  const ac = s.match(/Acesso em: ([^\u0001]*?)\.?$/);
  if (ac && !/^\d{1,2}º? (?:jan\.|fev\.|mar\.|abr\.|maio|jun\.|jul\.|ago\.|set\.|out\.|nov\.|dez\.) \d{4}$/.test(ac[1].trim())) add('erro', 'A data de acesso tem dia, mês abreviado e ano: “10 jun. 2026”.', ac[0]);
  if (/Acesso em: /.test(s) && !temUrl) add('erro', 'Há data de acesso, mas falta o link depois de “Disponível em:”.');
  if (/(?:^|[\s\[(])s\. ?d\./i.test(s)) add('erro', 'A norma não aceita “s. d.”. Sem data no documento, coloque a data aproximada entre colchetes: “[2018?]” ou “[201-]”.', 's. d.');

  const semData = /[\[(]?\bs\.\s?d\./i.test(s);
  /* o que falta em cada tipo */
  s = txt(w); au = autoria(s);
  const corpo = s.replace(/\s*(?:DOI: |Disponível em: )[\s\S]*$/, ''), semAno = !semData && !ANO.test(corpo.slice(au.fim));
  const pag = /\bp\. ?(?:\d|[ivxlc]+\b)/i.test(s) || /\be-?\d{3,}|\bart\. \d|\be-location|\[n\. p\.\]|\be\d+/i.test(corpo);
  if (tipo === 'livro') {
    if (semAno) add('erro', 'Falta o ano de publicação.');
    if (!local(s) && !semData) add('erro', 'Falta o trecho “Local: Editora, ano”, como em “São Paulo: Cortez, 2020”. Sem local, use “[S. l.]”; sem editora, “[s. n.]”.');
  }
  if (tipo === 'capitulo') {
    if (!/\bIn: /.test(s)) add('erro', 'Falta “In:” antes da obra em que o capítulo está.');
    if (semAno) add('erro', 'Falta o ano de publicação.');
    if (!local(s)) add('erro', 'Falta o trecho “Local: Editora, ano” do livro.');
    if (!pag && !/\bcap\. \d/.test(s)) add('erro', 'Faltam as páginas do capítulo no fim: “p. 10-20”.');
    const dp = s.slice(s.indexOf('In: ') + 4), a2 = autoria(dp); if (s.includes('In: ') && a2.tipo === 'nenhum' && !maius((dp.match(/^\p{L}+/u) || ['X'])[0]) && !/^_/.test(dp)) add('erro', 'Depois de “In:” vem quem assina ou organiza o livro, com o sobrenome em maiúsculas.', dp.slice(0, 40));
    if (a2.tipo === 'pessoa') for (const a of a2.autores) if (!maius(a.sob.replace(/\b(de|da|do|dos|das|e)\b/g, ''))) { add('erro', 'O sobrenome vai em letras maiúsculas.', a.sob); const b = s.indexOf('In: ') + 4; for (let k = 0; k < a.sob.length; k++) w[b + a.ini + k] = {...w[b + a.ini + k], c: w[b + a.ini + k].c.toUpperCase()}; }
  }
  if (tipo === 'artigo') {
    if (semAno) add('erro', 'Falta o ano, no fim dos dados da revista.');
    if (!DIA.test(corpo) && !/, v\. \d/.test(s) && !/, n\. \d/.test(s) && !/, ano /.test(s)) add('erro', 'Faltam o volume e o número da revista: “v. 10, n. 2”.');
    if (!pag && !DIA.test(corpo)) add('aviso', 'Não encontrei as páginas (“p. 10-20”) nem o número eletrônico do artigo (“e1234”). Se a revista informa, inclua.');
    const j = corpo.match(/([^.?!]+?),\s(?:ano |v\. |n\. )/);
    if (j && !j[1].includes(',')) add('aviso', 'A norma pede a cidade da revista depois do nome dela: “Educação & Sociedade, Campinas, v. 10”. Sem local, use “[s. l.]”.', j[1]);
    const ap = corpo.match(/\b(?:1[4-9]|20)\d{2}\b(?=.*\bp\. \d)/); if (ap && !/\b(?:1[4-9]|20)\d{2}\.?$/.test(corpo.trim()) && !semAno) add('erro', 'O ano vai no fim, depois das páginas: “v. 10, n. 2, p. 10-20, 2026”.');
  }
  if (tipo === 'tese') {
    if (!/(Tese|Dissertação|Monografia|Trabalho de Conclusão de Curso) \([^)]+\)/i.test(s)) add('erro', 'O tipo de trabalho leva o grau e o curso entre parênteses: “Dissertação (Mestrado em Educação)”.', (s.match(/\b(Tese|Dissertação|Monografia|TCC|Trabalho de Conclusão)[^,.]{0,40}/i) || [''])[0]);
    const anos = corpo.slice(au.fim).match(/\b(?:1[89]|20)\d{2}\b/g) || [];
    if (!anos.length) add('erro', 'Falta o ano.'); else if (anos.length < 2) add('erro', 'O ano aparece duas vezes: o da entrega, depois do título, e o da defesa, no fim. Exemplo: “Título. 2016. Tese (Doutorado em Letras) – Universidade, Cidade, 2016.”');
    if (!/Universidade|Instituto|Faculdade|Escola|Centro|Fundação|University|Pontif|\bPUC|\bUF[A-Z]+|\bUSP|Museu|Colégio/i.test(s)) add('erro', 'Falta a instituição em que o trabalho foi defendido.');
  }
  if (tipo === 'evento') {
    if (!/\bIn: /.test(s)) add('erro', 'Falta “In:” antes do nome do evento.');
    const dp = s.slice(s.indexOf('In: ') + 4, s.indexOf('In: ') + 24); if (s.includes('In: ') && !maius(dp.split(' ').slice(0, 2).join(' '))) { add('erro', 'O nome do evento vai em letras maiúsculas.', dp); for (let k = s.indexOf('In: ') + 4; k < w.length && w[k].c !== ','; k++) w[k] = {...w[k], c: w[k].c.toUpperCase()}; }
    if (semAno) add('erro', 'Falta o ano do evento.');
    if (!/Anais|Proceedings|Atas|Resumos|Caderno|Memórias/i.test(s)) add('aviso', 'Falta o título da publicação do evento, em geral “Anais [...]”.');
    if (!pag) add('aviso', 'Não encontrei as páginas do trabalho. Se os anais informam, inclua: “p. 1-13”.');
  }
  if (tipo === 'site') { if (!temUrl) add('erro', 'Falta o link: “Disponível em: https://...”.'); if (semAno) add('aviso', 'Não encontrei a data da publicação. Se a página informa, inclua. Se não, use a data aproximada entre colchetes: “[2026?]”.'); }
  if (tipo === 'lei') {
    if (!/\b(?:1[89]|20)\d{2}\b/.test(s)) add('erro', 'Falta a data.');
    if (/Relator|Rel\.|Tribunal/i.test(s) && /Recurso|Habeas|Agravo|Apelação|Acórdão|Ação/.test(s) && !/julgado em/i.test(s)) add('aviso', 'A edição de 2025 pede a data do julgamento, depois de “julgado em”, quando ela estiver disponível.');
  }
  if (temUrl && !temDoi && tipo === 'artigo') add('dica', 'Se o artigo tiver DOI, inclua antes do link: “DOI: 10.1000/exemplo”.');
  if (!/[.]\s*$/.test(s)) { add('erro', 'A referência termina com ponto.', s.slice(-18).replace(/[\u0001\u0002]+/g, 'link')); w = w.concat({c: '.', b: false, i: false}); }

  /* devolve os links */
  { const r = []; let k = 0, n = 0; while (k < w.length) { if (/[\u0001\u0002]/.test(w[k].c)) { const c = w[k].c; let z = k; while (z < w.length && w[z].c === c) z++; for (const q of guardados[n++] || '') r.push({c: q, b: false, i: false}); k = z; } else r.push(w[k++]); } w = r; }

  /* destaque do titulo */
  s = txt(w); au = autoria(s); let alvo = null;
  if (tipo === 'livro' || tipo === 'tese') alvo = au.tipo === 'nenhum' ? null : titulo(s, au.fim);
  if (tipo === 'capitulo' && s.includes('In: ')) { const b = s.indexOf('In: ') + 4, a2 = autoria(s.slice(b)); alvo = a2.tipo === 'nenhum' ? null : titulo(s, b + a2.fim); }
  if (tipo === 'artigo') { const m = s.match(/(?:^|[.?!]\s)([^.?!]+?),\s(?:[^.]*?,\s)??(?:ano |v\. |n\. |\d{1,2} (?:jan|fev|mar|abr|maio|jun|jul|ago|set|out|nov|dez)\b)/); if (m) { const ini = m.index + m[0].indexOf(m[1]); let f = ini + m[1].split(',')[0].length; const z = ini + s.slice(ini).search(/,\s(?:ano |v\. |n\. )|$/); if (w[f] && w[f].b) while (f < z && (w[f].b || w[f].i)) f++; alvo = [ini, f]; } }
  if (tipo === 'evento') { const m = s.match(/\b(Anais|Atas|Proceedings)\b/); if (m) alvo = [m.index, m.index + m[1].length]; }
  if (tipo === 'lei') alvo = au.fim ? titulo(s, au.fim) : null;
  const nomeAlvo = alvo ? s.slice(...alvo) : '';
  if (formatado && tipo !== 'site') {
    const est = w.map(x => x.b || x.i);
    if (alvo) {
      const n = est.slice(...alvo).filter(Boolean).length / (alvo[1] - alvo[0]);
      if (n < .6) add('erro', {livro: 'O destaque (negrito) vai no título do livro.', tese: 'O destaque (negrito) vai no título do trabalho.', capitulo: 'O destaque (negrito) vai no título do livro, e o título do capítulo fica sem destaque.', artigo: 'O destaque (negrito) vai no nome da revista, e o título do artigo fica sem destaque.', evento: 'O destaque (negrito) vai em “Anais”.', lei: 'O destaque (negrito) vai no nome da lei ou do ato.'}[tipo], nomeAlvo);
      let fora = 0; w.forEach((x, k) => { if (x.b && (k < alvo[0] - 1 || k > alvo[1]) && /\p{L}/u.test(x.c)) fora++; });
      if (fora > 6 && n >= .6) add('erro', 'Há negrito fora do lugar. Só o título principal leva destaque, e o subtítulo fica sem ele.');
    } else if (au.tipo === 'nenhum' && tipo === 'livro' && w.filter(x => x.b).length > 6) add('aviso', 'Quando a referência começa pelo título, ele não leva negrito: basta a primeira palavra em maiúsculas.');
  }
  if (tipo !== 'site') w = w.map((x, k) => ({...x, b: !!alvo && k >= alvo[0] && k < alvo[1], i: alvo && k >= alvo[0] && k < alvo[1] ? false : x.i}));
  { const m = s.indexOf('et al.'); if (m >= 0) for (let k = 0; k < 6; k++) w[m + k] = {...w[m + k], i: true, b: false}; }
  const ordem = {erro: 0, aviso: 1, dica: 2}; problemas.sort((a, b) => ordem[a.g] - ordem[b.g]);
  return {tipo, original, corrigida: w, mudou: txt(w) !== txt(original), problemas, autores: autoria(txt(w)), destaque: nomeAlvo, erros: problemas.filter(p => p.g === 'erro').length, avisos: problemas.filter(p => p.g === 'aviso').length};
}

/* junta as linhas quebradas de um PDF e separa as referencias */
function separar(d) {
  const linhas = [[]]; for (const x of d) x.c === '\n' ? linhas.push([]) : linhas[linhas.length - 1].push(x);
  const refs = []; let nova = true;
  for (const l of linhas) {
    const t = txt(l).trim(); if (!t) { nova = true; continue; }
    if (/^refer[êe]ncias( bibliogr[áa]ficas)?:?$/i.test(t)) { nova = true; continue; }
    const ant = refs[refs.length - 1], at = ant ? txt(ant).trim() : '';
    const pinta = /^(?:\[?\d+[.\])]\s+)?(?:[\p{Lu}'’-]{2,}|_{3,})/u.test(t) || /^[\p{L}'’ -]{2,40}, \p{Lu}/u.test(t);
    const solto = /^(?:https?:|www\.|Dispon|Acess|DOI|doi|p\. )/.test(t);
    if (ant && !nova && (solto || !/[.]$/.test(at) && !pinta || /[,:;-]$/.test(at) || /\/$/.test(at))) { if (!/(?:\/|https?:\/\/\S*-)$/.test(at)) ant.push({c: ' ', b: false, i: false}); ant.push(...l); }
    else refs.push(l.slice());
    nova = false;
  }
  return refs;
}
const chave = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/^[^\p{L}\d]+/u, '').toLowerCase().replace(/[^a-z0-9 ;]/g, '');
function lista(rs) {
  const a = [], t = rs.map(r => chave(txt(r.corrigida)));
  const o = t.map((k, i) => i).sort((x, y) => t[x].localeCompare(t[y], 'pt-BR'));
  const fora = t.findIndex((k, i) => i && t[i - 1].split(' ')[0].localeCompare(k.split(' ')[0], 'pt-BR') > 0);
  if (fora > 0) a.push({g: 'erro', m: `A lista não está em ordem alfabética. A referência ${fora + 1} deveria vir antes da ${fora}.`});
  t.forEach((k, i) => { const j = t.indexOf(k); if (j < i) a.push({g: 'aviso', m: `As referências ${j + 1} e ${i + 1} parecem repetidas.`}); });
  let ab = 0, ex = 0; for (const r of rs) for (const p of r.autores.autores) /^\p{L}$|^(?:\p{L}\.)+\p{L}$/u.test(p.nomes[0]) ? ab++ : ex++;
  if (ab && ex) a.push({g: 'aviso', m: `Alguns prenomes estão abreviados (${ab}) e outros por extenso (${ex}). Escolha um jeito e use na lista toda.`});
  return {avisos: a, ordem: o};
}
raiz.Verificador = {TIPOS, doc, txt, verificar, separar, lista, tipoDe, autoria};
})(typeof window === 'undefined' ? module.exports : window);
