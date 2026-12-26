/* Verificador ABNT dentro do site: le o texto colado, chama as regras de verificador.js e mostra o resultado. */
(function(){
const V=Verificador,$=i=>document.getElementById(i),cx=$('vtxt'),esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const BL=/^(P|DIV|LI|H[1-6]|TR|BLOCKQUOTE|SECTION|ARTICLE|UL|OL|TABLE)$/;
function ler(no){const o=[];(function anda(n,b,i){
 if(n.nodeType===3){for(const c of n.data)o.push({c,b,i});return}
 if(n.nodeType!==1||/^(STYLE|SCRIPT|HEAD|META|TITLE)$/.test(n.tagName))return;
 if(n.tagName==='BR'){o.push({c:'\n',b:false,i:false});return}
 if(/^(B|STRONG)$/.test(n.tagName))b=true;if(/^(I|EM)$/.test(n.tagName))i=true;
 const s=n.style||{};if(s.fontWeight)b=s.fontWeight==='bold'||+s.fontWeight>=600;if(s.fontStyle)i=s.fontStyle==='italic';
 const bl=BL.test(n.tagName)&&n!==no,q=()=>{if(o.length&&o[o.length-1].c!=='\n')o.push({c:'\n',b:false,i:false})};
 if(bl)q();n.childNodes.forEach(x=>anda(x,b,i));if(bl)q()})(no,false,false);return o}
const html=d=>{let r='',b=0,i=0;for(const x of d){if(b&&!x.b){r+=i?'</i></b>':'</b>';if(i)i=0;b=0}if(i&&!x.i){r+='</i>';i=0}if(x.b&&!b){if(i){r+='</i>';i=0}r+='<b>';b=1}if(x.i&&!i){r+='<i>';i=1}r+=x.c==='\n'?'<br>':esc(x.c)}return r+(i?'</i>':'')+(b?'</b>':'')};
cx.addEventListener('paste',e=>{const h=e.clipboardData.getData('text/html'),t=e.clipboardData.getData('text/plain');if(!h&&!t)return;e.preventDefault();
 let d;if(h){const p=new DOMParser().parseFromString(h,'text/html');d=ler(p.body);
  /* no HTML do Word e de sites, a quebra de linha do codigo vale como espaco */
  if(/\n/.test(t)===false&&t)d=d.map(x=>x.c==='\n'?{...x,c:' '}:x);else{const p2=new DOMParser().parseFromString(h.replace(/\r?\n/g,' '),'text/html');d=ler(p2.body)}}else d=V.doc(t.replace(/\r/g,''));
 while(d.length&&/\s/.test(d[d.length-1].c))d.pop();while(d.length&&/\s/.test(d[0].c))d.shift();document.execCommand('insertHTML',false,html(d))});
let refs=[],vs=[];
const nome=r=>r.erros?(r.erros===1?'1 erro':r.erros+' erros'):r.avisos?'Para conferir':'Nada a corrigir';
const cla=r=>r.erros?'erro':r.avisos?'ver':'certa';
function cartao(r,k){const falta=r.problemas.some(p=>/^(Falta|A norma pede|A norma não aceita|O ano aparece|Não encontrei|A referência começa|O tipo de trabalho)/.test(p.m));
 return `<article class="r ${cla(r)}" data-k="${k}"><header><b>${k+1}. ${nome(r)}</b><label>Tipo: <select aria-label="Tipo da referência ${k+1}">${Object.entries(V.TIPOS).map(([a,b])=>`<option value="${a}"${a===r.tipo?' selected':''}>${b}</option>`).join('')}</select></label></header><div class="c"><p class="or">${html(r.original)}</p>`+
 (r.problemas.length?`<ul>${r.problemas.map(p=>`<li>${p.g==='erro'?'':p.g==='aviso'?'<b>Confira:</b> ':'<b>Dica:</b> '}${esc(p.m)}${p.trecho?`<q>${esc(p.trecho)}</q>`:''}</li>`).join('')}</ul>`:'')+
 (r.problemas.length||r.destaque&&!r.original.some(x=>x.b||x.i)?`<div class="co"><strong class="k">${falta?'Versão corrigida, com partes para você completar':'Versão corrigida'}</strong><p>${html(r.corrigida)}</p><button type="button" class="cp">Copiar</button></div>`:'')+'</div></article>'}
async function copiar(bt,ds){const h=ds.map(d=>'<p>'+html(d)+'</p>').join(''),t=ds.map(V.txt).join('\n\n');let ok=true;
 try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([t],{type:'text/plain'})})])}catch(e){
  const f=ev=>{ev.preventDefault();ev.clipboardData.setData('text/html',h);ev.clipboardData.setData('text/plain',t)};document.addEventListener('copy',f);try{ok=document.execCommand('copy')}catch(_){ok=false}document.removeEventListener('copy',f)}
 const a=bt.dataset.a||(bt.dataset.a=bt.textContent);bt.textContent=ok?'Copiado':'Não deu para copiar';setTimeout(()=>bt.textContent=a,1800)}
function resumo(){const c=vs.filter(r=>cla(r)==='certa').length,e=vs.filter(r=>r.erros).length,v=vs.length-c-e,l=V.lista(vs),p=[];
 if(e)p.push(e===1?'1 com erro':e+' com erros');if(v)p.push(v+' para conferir');if(c)p.push(c===1?'1 certa':c+' certas');
 $('vsum').textContent=(vs.length===1?'1 referência: ':vs.length+' referências: ')+p.join(', ').replace(/, ([^,]*)$/,' e $1');
 const g=l.avisos.slice();if(!refs.some(d=>d.some(x=>x.b||x.i)))g.push({g:'aviso',m:'O texto veio sem negrito, então não deu para conferir o destaque. Na versão corrigida, o título certo já está em negrito.'});
 $('vger').innerHTML=g.map(x=>`<li>${esc(x.m)}</li>`).join('');$('vger').hidden=!g.length;$('vtodas').hidden=vs.length<2;return l}
function verificar(){refs=V.separar(ler(cx)).filter(d=>V.txt(d).trim().length>7).slice(0,300);$('vav').textContent='';
 if(!refs.length){$('vres').hidden=true;$('vav').textContent='Cole pelo menos uma referência para verificar.';cx.focus();return}
 vs=refs.map(d=>V.verificar(d));resumo();$('vls').innerHTML=vs.map(cartao).join('');$('vres').hidden=false;const p=$('abnt2');p.scrollTop=0;if(innerWidth<901)p.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
$('vok').onclick=verificar;$('vli').onclick=()=>{cx.innerHTML='';$('vres').hidden=true;$('vav').textContent='';cx.focus()};
$('vex').onclick=()=>{cx.innerHTML='Freire, Paulo. <b>Pedagogia do oprimido</b>. 50ª ed. Rio de Janeiro: Paz e Terra, 2011<br>LUCK, Heloisa. <b>Liderança em gestão escolar</b>. 4. ed. Petrópolis: Vozes, 2010.<br>SILVA, João e SOUZA, Maria. <b>A leitura na escola</b>. Revista Exemplo, Campinas, vol.10, nº 2, pp. 10 – 25, junho de 2020. Disponível em: &lt;https://www.exemplo.com.br/artigo&gt;. Acesso em 10/06/2021';verificar()};
$('vtodas').onclick=e=>copiar(e.currentTarget,V.lista(vs).ordem.map(k=>vs[k].corrigida));
$('vls').addEventListener('click',e=>{const b=e.target.closest('.cp');if(b)copiar(b,[vs[b.closest('.r').dataset.k].corrigida])});
$('vls').addEventListener('change',e=>{const s=e.target.closest('select');if(!s)return;const a=s.closest('.r'),k=+a.dataset.k;vs[k]=V.verificar(refs[k],s.value);a.outerHTML=cartao(vs[k],k);resumo();document.querySelector(`.r[data-k="${k}"] select`).focus()});
})();
