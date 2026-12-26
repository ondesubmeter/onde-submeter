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
/* Depois da correcao, sobra o que so quem escreveu a referencia sabe completar.
   LACUNAS: [mensagem da regra, funcao que marca o lugar vazio no texto, etiquetas de falta]
   CONFERIR: [mensagem da regra, etiqueta], para o que depende de conferir */
const fim=t=>{const m=t.search(/\s*(?:DOI: |Disponível em: )/);return(m<0?t:t.slice(0,m)).replace(/[\s.]+$/,'').length};
const poe=(d,i,s,n=0)=>{const x=[];for(const p of s.split(/(\[[^\]]+\])/))for(const c of p)x.push({c,b:false,i:false,f:p[0]==='['});d.splice(i,n,...x)};
const T=V.txt;
const LACUNAS=[
[/^Falta o trecho “Local/,d=>{const t=T(d).slice(0,fim(T(d))),m=t.match(/[.\]] (\d{4}|\[\d{3}[^\]]*\])$/);if(m){poe(d,t.length-m[1].length,'[cidade]: [editora], ');return['cidade','editora']}
 if(!/\d{4}\]?$/.test(t)){const p=t.slice(V.autoria(t).fim).replace(/^[\s.]+/,'').split(/\. /);if(p.length>1&&/: /.test(p[p.length-1]))return[];if(p.length<2||/\d\. ed$/.test(t)){poe(d,t.length+(/ ed$/.test(t)?1:0),(/ ed$/.test(t)?'':'.')+' [cidade]: [editora]');return['cidade','editora']}}return['cidade ou editora']}],
[/^Falta o ano|^Falta a data\.$/,d=>{poe(d,fim(T(d)),', [ano]');return['ano']}],
[/^A norma não aceita “s\. d\.”/,d=>{const m=T(d).match(/[\[(]?\bs\. ?d\.[\])]?/i);if(m){const f=m.index+m[0].length;poe(d,m.index,f>=d.length?'[ano].':'[ano]',m[0].length)}return['ano aproximado']}],
[/^O ano aparece duas vezes/,d=>{const t=T(d),f=fim(t),m=t.search(/(Tese|Dissertação|Monografia|Trabalho de Conclusão|TCC)\b/);if(/\d{4}$/.test(t.slice(0,f))&&m>0){poe(d,m,'[ano]. ');return['ano da entrega']}poe(d,f,', [ano]');return['ano da defesa']}],
[/^Faltam o volume e o número/,d=>{const t=T(d),f=fim(t);let m=t.slice(0,f).search(/, p\. \d/);if(m<0)m=t.slice(0,f).search(/,\s(?:[\p{Ll}./]+\s)?\d{4}$/u);if(m>0)poe(d,m,', v. [volume], n. [número]');return['volume e número']}],
[/^A norma pede a cidade da revista/,(d,p)=>{const i=T(d).indexOf(p.trecho+',');if(/^p\. /.test(p.trecho))return[];if(p.trecho&&i>=0)poe(d,i+p.trecho.length,', [cidade]');return['cidade da revista']}],
[/^Faltam as páginas do capítulo/,d=>{poe(d,fim(T(d)),'. p. [páginas]');return['páginas do capítulo']}],
[/^Falta a data em que você abriu/,d=>{while(/[.\s]/.test(d[d.length-1].c))d.pop();poe(d,d.length,'. Acesso em: [data].');return['data de acesso']}],
[/^Há data de acesso, mas falta o link/,d=>{const i=T(d).indexOf('Acesso em: ');poe(d,i,'Disponível em: [link]. ');return['link']}],
[/^Falta o link/,d=>{poe(d,fim(T(d)),'. Disponível em: [link]. Acesso em: [data]');return['link','data de acesso']}],
[/^O traço no lugar do nome/,d=>{const m=T(d).match(/^_+\.?/);if(m)poe(d,0,'[autoria].',m[0].length);return['autoria']}],
[/^O tipo de trabalho leva/,()=>['grau e curso']],[/^Falta a instituição/,()=>['instituição']],[/^Falta “In:”/,()=>['“In:”']]];
const CONFERIR=[[/páginas/,'páginas'],[/título da publicação do evento/,'título dos anais'],[/data da publicação/,'data da publicação'],[/data do julgamento/,'data do julgamento'],[/quem assina ou organiza/,'organização do livro'],[/começa pelo sobrenome/,'nome da autoria'],[/Júnior|“de”, “da”/,'sobrenome'],[/et al/,'uso de “et al.”'],[/aspas/,'aspas'],[/O ano vai no fim/,'lugar do ano'],[/data de acesso/i,'data de acesso'],[/negrito/,'negrito']];
/* lugares vazios de uma lista que foi copiada daqui e voltou sem ser completada */
const VAZIO=/\[(cidade|editora|ano|páginas|data|link|volume|número|autoria)\]/g;
function pronta(r){if(r.pronta)return r;const d=r.corrigida.map(x=>({...x})),fa=[],co=[],t0=T(d);
 for(const m of t0.matchAll(VAZIO)){for(let k=0;k<m[0].length;k++)d[m.index+k].f=true;fa.push({t:m[1]==='data'?'data de acesso':m[1],m:''})}
 const ps=V.verificar(r.corrigida,r.tipo).problemas.filter(p=>p.g!=='dica');
 const ordem=LACUNAS.map(l=>l[0]),pos=p=>ordem.findIndex(e=>e.test(p.m));
 for(const p of ps.slice().sort((a,b)=>pos(a)-pos(b))){const l=LACUNAS[pos(p)];
  if(!l){const c=CONFERIR.find(x=>x[0].test(p.m));co.push({t:c?c[1]:'este ponto',m:p.m});continue}
  if(fa.length&&/^(A norma não aceita|Falta o ano|Falta a data em)/.test(p.m)&&VAZIO.test(t0)){VAZIO.lastIndex=0;continue}VAZIO.lastIndex=0;
  for(const t of l[1](d,p))fa.push({t,m:p.m})}
 if(d.length&&d[d.length-1].c!=='.')d.push({c:'.',b:false,i:false});
 r.fa=fa.filter((x,i)=>fa.findIndex(y=>y.t===x.t)===i);r.co=co.filter((x,i)=>co.findIndex(y=>y.t===x.t)===i);r.pronta=d;return r}
const falta=r=>pronta(r).fa.length>0;
/* como html(), com os lugares vazios em vermelho */
const vermelho=(d,cor)=>{let h='',k=0;while(k<d.length){let z=k;while(z<d.length&&!!d[z].f===!!d[k].f)z++;const p=html(d.slice(k,z));h+=d[k].f?(cor?`<span style="color:#C62828">${p}</span>`:`<mark>${p}</mark>`):p;k=z}return h};
const etq=(l,c,a)=>l.map(x=>`<span class="${c}"${x.m?` title="${esc(x.m).replace(/"/g,'&quot;')}"`:''}>${a==='Falta'&&/^(páginas|volume e)/.test(x.t)?'Faltam':a} ${esc(x.t)}</span>`).join('');
function item(r,k){pronta(r);const e=etq(r.fa,'fl',"Falta")+etq(r.co,'cf','Conferir');
 return `<li data-k="${k}"><div><p>${vermelho(r.pronta)}</p>${e?`<div class="tg">${e}</div>`:''}</div><button type="button" class="cp" aria-label="Copiar esta referência" title="Copiar esta referência"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="a" d="M9 9h11v11H9zM15 9V4H4v11h5"/><path class="b" d="M4 13l5 5L20 6"/></svg></button></li>`}
async function copiar(bt,ds){const s=bt.querySelector('span'),h=ds.map(d=>'<p>'+vermelho(d,1)+'</p>').join(''),t=ds.map(V.txt).join('\n\n');let ok=true;
 try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([t],{type:'text/plain'})})])}catch(e){
  const f=ev=>{ev.preventDefault();ev.clipboardData.setData('text/html',h);ev.clipboardData.setData('text/plain',t)};document.addEventListener('copy',f);try{ok=document.execCommand('copy')}catch(_){ok=false}document.removeEventListener('copy',f)}
 if(s){const a=s.dataset.a||(s.dataset.a=s.textContent);s.textContent=ok?'Copiado':'Não deu para copiar';setTimeout(()=>s.textContent=a,1800)}else if(ok){bt.classList.add('ok');setTimeout(()=>bt.classList.remove('ok'),1800)}}
function resumo(){const f=vs.filter(falta).length,n=vs.length;$('vsum').textContent=n+(n===1?' referência corrigida':' referências corrigidas')+(f?', '+f+' para completar':'');$('vtodas').hidden=n<2}
function verificar(){refs=V.separar(ler(cx)).filter(d=>V.txt(d).trim().length>7).slice(0,300);$('vav').textContent='';
 if(!refs.length){$('vres').hidden=true;$('vav').textContent='Cole pelo menos uma referência para verificar.';cx.focus();return}
 vs=refs.map(d=>V.verificar(d));resumo();$('vls').innerHTML=vs.map(item).join('');$('vres').hidden=false;const p=$('abnt2');p.scrollTop=0;if(innerWidth<901)p.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
$('vok').onclick=verificar;$('vli').onclick=()=>{cx.innerHTML='';$('vres').hidden=true;$('vav').textContent='';cx.focus()};
$('vex').onclick=()=>{cx.innerHTML='Freire, Paulo. <b>Pedagogia do oprimido</b>. 50ª ed. 2011<br>LUCK, Heloisa. <b>Liderança em gestão escolar</b>. 4. ed. Petrópolis: Vozes, 2010.<br>SILVA, João e SOUZA, Maria. <b>A leitura na escola</b>. Revista Exemplo, Campinas, vol.10, nº 2, pp. 10 – 25, junho de 2020. Disponível em: &lt;https://www.exemplo.com.br/artigo&gt;. Acesso em 10/06/2021';verificar()};
$('vtodas').onclick=e=>copiar(e.currentTarget,V.lista(vs).ordem.map(k=>pronta(vs[k]).pronta));
$('vls').addEventListener('click',e=>{const b=e.target.closest('.cp');if(b)copiar(b,[pronta(vs[b.closest('li').dataset.k]).pronta])});
$('vsaiba').onclick=()=>$('vjan').showModal();$('vfecha').onclick=()=>$('vjan').close();
$('vjan').onclick=e=>{if(e.target===$('vjan')){const r=$('vjan').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('vjan').close()}};
})();
