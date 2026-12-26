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
/* o que continua faltando depois da correcao: so quem escreveu a referencia sabe completar */
const resta=r=>r.resta||(r.resta=V.verificar(r.corrigida,r.tipo).problemas.filter(p=>p.g!=='dica'));
const falta=r=>resta(r).some(p=>p.g==='erro');
const igual=r=>html(r.original)===html(r.corrigida);
function cartao(r,k){const l=resta(r),f=falta(r),t=f?'Falta completar':igual(r)?'Já estava certa':'Corrigida';
 return `<article class="r ${f?'ver':'certa'}" data-k="${k}"><header><b>${k+1}. ${t}</b><label>Tipo: <select aria-label="Tipo da referência ${k+1}">${Object.entries(V.TIPOS).map(([a,b])=>`<option value="${a}"${a===r.tipo?' selected':''}>${b}</option>`).join('')}</select></label></header><div class="c"><p>${html(r.corrigida)}</p>`+
 (l.length?`<details><summary>${f?'Ver o que falta':'Ver o que conferir'}</summary><ul>${l.map(p=>`<li>${esc(p.m)}</li>`).join('')}</ul></details>`:'')+'<button type="button" class="cp">Copiar</button></div></article>'}
async function copiar(bt,ds){bt=bt.querySelector('span')||bt;const h=ds.map(d=>'<p>'+html(d)+'</p>').join(''),t=ds.map(V.txt).join('\n\n');let ok=true;
 try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([t],{type:'text/plain'})})])}catch(e){
  const f=ev=>{ev.preventDefault();ev.clipboardData.setData('text/html',h);ev.clipboardData.setData('text/plain',t)};document.addEventListener('copy',f);try{ok=document.execCommand('copy')}catch(_){ok=false}document.removeEventListener('copy',f)}
 const a=bt.dataset.a||(bt.dataset.a=bt.textContent);bt.textContent=ok?'Copiado':'Não deu para copiar';setTimeout(()=>bt.textContent=a,1800)}
function resumo(){const f=vs.filter(falta).length,n=vs.length;
 $('vsum').textContent=n===1?(f?'1 referência para completar':igual(vs[0])?'1 referência certa':'1 referência corrigida'):f===n?n+' referências para completar':(n-f)+(n-f===1?' referência pronta':' referências prontas')+(f?' e '+f+' para completar':'');
 $('vtodas').hidden=n<2}
function verificar(){refs=V.separar(ler(cx)).filter(d=>V.txt(d).trim().length>7).slice(0,300);$('vav').textContent='';
 if(!refs.length){$('vres').hidden=true;$('vav').textContent='Cole pelo menos uma referência para verificar.';cx.focus();return}
 vs=refs.map(d=>V.verificar(d));resumo();$('vls').innerHTML=vs.map(cartao).join('');$('vres').hidden=false;const p=$('abnt2');p.scrollTop=0;if(innerWidth<901)p.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
$('vok').onclick=verificar;$('vli').onclick=()=>{cx.innerHTML='';$('vres').hidden=true;$('vav').textContent='';cx.focus()};
$('vex').onclick=()=>{cx.innerHTML='Freire, Paulo. <b>Pedagogia do oprimido</b>. 50ª ed. Rio de Janeiro: Paz e Terra, 2011<br>LUCK, Heloisa. <b>Liderança em gestão escolar</b>. 4. ed. Petrópolis: Vozes, 2010.<br>SILVA, João e SOUZA, Maria. <b>A leitura na escola</b>. Revista Exemplo, Campinas, vol.10, nº 2, pp. 10 – 25, junho de 2020. Disponível em: &lt;https://www.exemplo.com.br/artigo&gt;. Acesso em 10/06/2021';verificar()};
$('vtodas').onclick=e=>copiar(e.currentTarget,V.lista(vs).ordem.map(k=>vs[k].corrigida));
$('vls').addEventListener('click',e=>{const b=e.target.closest('.cp');if(b)copiar(b,[vs[b.closest('.r').dataset.k].corrigida])});
$('vls').addEventListener('change',e=>{const s=e.target.closest('select');if(!s)return;const a=s.closest('.r'),k=+a.dataset.k;vs[k]=V.verificar(refs[k],s.value);a.outerHTML=cartao(vs[k],k);resumo();document.querySelector(`.r[data-k="${k}"] select`).focus()});
$('vsaiba').onclick=()=>$('vjan').showModal();$('vfecha').onclick=()=>$('vjan').close();
$('vjan').onclick=e=>{if(e.target===$('vjan')){const r=$('vjan').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('vjan').close()}};
})();
