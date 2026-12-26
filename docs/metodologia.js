/* Monte sua metodologia: uma conversa que vira rascunho do capitulo. Roda inteira no navegador: nada e enviado.
   P: perguntas, na ordem. `se` diz quando a pergunta aparece; `fala` e o comentario depois da resposta.
   texto(): monta o rascunho com as respostas. Citacoes e paginas conferidas nos livros em dezembro de 2026. */
(function(raiz){
'use strict';
const REF={
 alberti:'ALBERTI, Verena. <b>Manual de história oral</b>. 3. ed. Rio de Janeiro: Editora FGV, 2013. E-book.',
 angrosino:'ANGROSINO, Michael. <b>Etnografia e observação participante</b>. Porto Alegre: Artmed, 2009.',
 bardin:'BARDIN, Laurence. <b>Análise de conteúdo</b>. Tradução de Luís Antero Reto e Augusto Pinheiro. Lisboa: Edições 70, 1977.',
 cns:'BRASIL. Conselho Nacional de Saúde. <b>Resolução nº 510, de 7 de abril de 2016</b>. Brasília, DF: Conselho Nacional de Saúde, 2016.',
 braun:'BRAUN, Virginia; CLARKE, Victoria. Using thematic analysis in psychology. <b>Qualitative Research in Psychology</b>, v. 3, n. 2, p. 77-101, 2006.',
 costa:'COSTA, Angelo Brandelli; ZOLTOWSKI, Ana Paula Couto. Como escrever um artigo de revisão sistemática. <i>In</i>: KOLLER, Sílvia H.; COUTO, Maria Clara P. de Paula; HOHENDORFF, Jean Von (org.). <b>Manual de produção científica</b>. Porto Alegre: Penso, 2014. p. 55-70.',
 creswell:'CRESWELL, John W.; CRESWELL, J. David. <b>Projeto de pesquisa</b>: métodos qualitativo, quantitativo e misto. 5. ed. Porto Alegre: Penso, 2021. E-book.',
 gil:'GIL, Antonio Carlos. <b>Como elaborar projetos de pesquisa</b>. 6. ed. São Paulo: Atlas, 2017. E-book.',
 orlandi:'ORLANDI, Eni P. <b>Análise de discurso</b>: princípios e procedimentos. 6. ed. Campinas: Pontes, 2005.',
 sampieri:'SAMPIERI, Roberto Hernández; COLLADO, Carlos Fernández; LUCIO, María del Pilar Baptista. <b>Metodologia de pesquisa</b>. 5. ed. Porto Alegre: Penso, 2013.',
 severino:'SEVERINO, Antônio Joaquim. <b>Metodologia do trabalho científico</b>. 2. ed. São Paulo: Cortez, 2017. E-book.',
 thiollent:'THIOLLENT, Michel. <b>Metodologia da pesquisa-ação</b>. São Paulo: Cortez, 2022. E-book.'};

const TIPOS={biblio:'bibliográfica',docum:'documental',oral:'história oral',campo:'pesquisa de campo',caso:'estudo de caso',etno:'etnografia',acao:'pesquisa-ação',levant:'levantamento',mista:'pesquisa mista'};
function tipo(R){switch(R.fonte){case'textos':return'biblio';case'docs':return'docum';case'muitos':return'levant';case'misto':return'mista';
 case'pessoas':return R.foco==='vida'?'oral':R.foco==='tema'?(R.mesmo==='sim'?'caso':R.mesmo==='nao'?'campo':''):'';
 case'lugar':return{longo:'etno',vezes:'caso',acao:'acao'}[R.convivio]||''}return''}
const GENTE=['oral','campo','caso','etno','acao','levant','mista'],gente=R=>GENTE.includes(tipo(R));
const abord=R=>R.abordagem||({levant:'quanti',mista:'mista'}[tipo(R)]||(tipo(R)?'quali':''));

const P=[
{k:'trabalho',q:'Que trabalho você está escrevendo?',o:[['artigo','Artigo'],['tcc','TCC'],['dissertacao','Dissertação'],['tese','Tese'],['projeto','Projeto de pesquisa']],
 fala:(v)=>v==='projeto'?'Como é um projeto, vou escrever no futuro: “serão ouvidas”, “será analisado”.':'',
 ajuda:'Se você ainda vai começar a pesquisa e precisa de aprovação, escolha “Projeto de pesquisa”. Se já está escrevendo os resultados, escolha o tipo do trabalho.'},
{k:'pergunta',livre:1,q:'Qual é a pergunta da sua pesquisa? Escreva do seu jeito, depois você melhora.',dica:'Ex.: Por que os livros emprestados não voltam?',
 fala:()=>'Boa. O método serve para responder a isso, então vamos olhar para ela o tempo todo.',
 ajuda:'Pense no que você quer descobrir e termine com um ponto de interrogação. “A leitura na escola” é um tema. “Por que os estudantes da noite quase não pegam livros?” é uma pergunta.'},
{k:'fonte',q:'De onde vem o material que você vai analisar?',o:[['textos','De livros, artigos e teses','textos de quem já pesquisou'],['docs','De documentos','cartas, jornais, leis, fotos, vídeos'],['pessoas','De conversas com pessoas','entrevistas, grupos'],['lugar','De um lugar ou grupo','indo lá e observando'],['muitos','De um questionário','respostas de muita gente'],['misto','De questionário e conversas','números e falas juntos']],
 fala:v=>({textos:'Então a sua pesquisa é <b>bibliográfica</b>: você trabalha com o que outras pessoas já estudaram.',docs:'Então ela é <b>documental</b>: esse material ainda não foi analisado, e é você quem vai ler.',muitos:'Então é um <b>levantamento</b>: muita gente responde às mesmas perguntas.',misto:'Então é uma <b>pesquisa mista</b>: os números mostram o tamanho, e as conversas ajudam a explicar.'}[v]||''),
 ajuda:'Imagine a sua mesa no dia da análise. Se nela houver artigos e livros, é a primeira opção. Se houver cartas ou jornais antigos, é a segunda. Se houver gravações de conversas, é a terceira.'},
{k:'foco',se:R=>R.fonte==='pessoas',q:'O que você quer ouvir dessas pessoas?',o:[['vida','Lembranças','a vida delas ou algo que viveram'],['tema','O que pensam ou fazem hoje','sobre um assunto']],
 fala:v=>v==='vida'?'Então é <b>história oral</b>: a lembrança é o próprio material da pesquisa.':'',
 ajuda:'“Como era estudar aqui nos anos 1980?” pede lembranças. “Como você escolhe os livros para a turma?” pergunta sobre o presente.'},
{k:'mesmo',se:R=>R.fonte==='pessoas'&&R.foco==='tema',q:'Essas pessoas são todas de um mesmo lugar, que você quer entender a fundo?',o:[['sim','Sim, de um lugar só','uma escola, um grupo, um coletivo'],['nao','Não, de vários lugares']],
 fala:v=>v==='sim'?'Então é um <b>estudo de caso</b>: um lugar, visto por muitos lados.':'Então é uma <b>pesquisa de campo</b> com entrevistas.',
 ajuda:'Se a pesquisa perderia o sentido ao trocar de escola, o lugar é o seu caso. Se qualquer professora da rede poderia participar, não é.'},
{k:'convivio',se:R=>R.fonte==='lugar',q:'Como você vai estar nesse lugar?',o:[['longo','Convivendo por bastante tempo','para entender o modo de vida'],['vezes','Indo algumas vezes','e juntando conversas ou documentos'],['acao','Resolvendo algo junto com o grupo','para mudar uma situação']],
 fala:v=>({longo:'Então é uma <b>etnografia</b>. O tempo de convivência é o que mais conta nela.',vezes:'Então é um <b>estudo de caso</b>: um lugar, visto por muitos lados.',acao:'Então é uma <b>pesquisa-ação</b>: o grupo decide e age com você.'}[v]),
 ajuda:'Pergunte quanto tempo você tem. Com um ano ou mais, a convivência é possível. Com poucos meses, o estudo de caso costuma caber melhor.'},
{k:'abordagem',oculta:1,q:'Qual é a abordagem?',o:[['quali','Qualitativa','sentidos, motivos, modos de fazer'],['quanti','Quantitativa','quantidades e porcentagens'],['mista','Mista','as duas juntas']],
 ajuda:'Se o resultado vai aparecer em trechos e interpretações, é qualitativa. Se vai aparecer em porcentagens, é quantitativa.'},
{k:'objetivo',q:'O que você quer fazer com esse assunto?',o:[['exploratoria','Conhecer','quase não há estudos sobre ele'],['descritiva','Descrever','mostrar como acontece'],['explicativa','Explicar','mostrar por que acontece']],
 fala:v=>'O nome disso é pesquisa <b>'+{exploratoria:'exploratória',descritiva:'descritiva',explicativa:'explicativa'}[v]+'</b>.',
 ajuda:'Olhe o começo da sua pergunta. “Como” costuma pedir descrição. “Por que” costuma pedir explicação. Se quase ninguém estudou o assunto, comece por conhecer. Na dúvida, “descrever” é a escolha mais comum em Humanas.'},
{k:'natureza',q:'Para que o resultado vai servir, principalmente?',o:[['basica','Para entender melhor o assunto'],['aplicada','Para ajudar a resolver um problema','ex.: mudar o horário da biblioteca']],
 fala:v=>v==='basica'?'Isso se chama pesquisa <b>básica</b>. Básica aqui não quer dizer simples.':'Isso se chama pesquisa <b>aplicada</b>.',
 ajuda:'Se alguém vai usar o resultado para mudar uma prática, é aplicada. Se ele ajuda a pensar o tema, sem uso imediato, é básica.'},
{k:'material',livre:1,q:R=>({biblio:'Que textos você vai procurar?',docum:'Que documentos são?'}[tipo(R)]||'Quem participa da pesquisa?'),dica:R=>({biblio:'Ex.: artigos e teses sobre leitura no ensino noturno',docum:'Ex.: cartas de leitoras publicadas em uma revista',levant:'Ex.: estudantes do ensino médio noturno',mista:'Ex.: estudantes do ensino médio noturno',oral:'Ex.: antigas funcionárias da biblioteca',etno:'Ex.: frequentadores da biblioteca do bairro',acao:'Ex.: professoras e a responsável pela biblioteca'}[tipo(R)]||'Ex.: professoras de história da rede municipal'),
 ajuda:R=>({biblio:'Diga o tipo de texto e o assunto. “Artigos e teses sobre evasão escolar” já basta.',docum:'Diga o que é e de onde saiu. “Atas do conselho escolar” já basta.'}[tipo(R)]||'Diga quem são, sem nomes. “Estudantes do primeiro ano de Pedagogia” já basta.')},
{k:'quantos',livre:1,q:R=>({biblio:'Quantos textos entram na análise? Se ainda não sabe, deixe para depois.',docum:'Quantos documentos são, mais ou menos?',levant:'Quantas pessoas respondem ao questionário?',mista:'Quantas pessoas respondem ao questionário e quantas dão entrevista?',etno:'Quantas visitas ou meses de convivência?'}[tipo(R)]||'Quantas pessoas são?'),dica:R=>({biblio:'Ex.: 22 textos',docum:'Ex.: 120 cartas',levant:'Ex.: 300 estudantes',mista:'Ex.: 300 no questionário e 8 nas entrevistas',etno:'Ex.: duas visitas por semana, durante um ano'}[tipo(R)]||'Ex.: 8 pessoas'),
 ajuda:R=>({levant:'Depende do tamanho do grupo todo. Para cerca de mil pessoas, com margem de erro de 5% e confiança de 95%, são perto de 278 respostas, escolhidas por sorteio.',biblio:'Só dá para saber depois da busca. Deixe em branco e volte quando terminar de escolher os textos.',docum:'Um número redondo ajuda. Se ainda não contou, deixe em branco e volte depois.',etno:'Conte quantas vezes por semana e por quanto tempo. Quem lê precisa ter ideia da convivência.'}[tipo(R)]||'Em pesquisa com conversas não há número certo. Muita gente para quando as respostas começam a se repetir. Deixe em branco se ainda não souber.')},
{k:'selecao',q:R=>tipo(R)==='biblio'?'Como você escolhe os textos?':tipo(R)==='docum'?'Como você escolhe os documentos?':'Como essas pessoas são escolhidas?',
 se:R=>!['etno','acao'].includes(tipo(R)),
 o:R=>({biblio:[['criterios','Por critérios que eu defini','tema, período, idioma'],['todos','Leio todos os que encontrar','sobre o tema, na busca feita'],['classicos','Pelos mais citados da área']],docum:[['todos','Uso todos os do período'],['criterios','Por critérios que eu defini','assunto, tipo, estado do papel'],['amostra','Uma parte deles','por exemplo, um a cada dez']],levant:[['sorteio','Por sorteio'],['aceitou','Quem quiser responde'],['cotas','Por grupos','tantos de cada turma ou idade']],mista:[['sorteio','Sorteio no questionário','e convite para as entrevistas'],['aceitou','Quem quiser participa']]}[tipo(R)]||[['criterios','Por critérios que eu defini','tempo no lugar, função, idade'],['indicacao','Uma indica a outra'],['aceitou','Quem quiser participa']]),
 fala:(v,R)=>v==='sorteio'?'Com sorteio, você pode falar do grupo todo, com margem de erro.':v==='aceitou'&&['levant','mista'].includes(tipo(R))?'Tudo bem, e conte isso no texto: o resultado vale para quem respondeu.':v==='indicacao'?'Isso tem nome: <b>bola de neve</b>. Cuidado para não ouvir só um círculo de amigos.':'',
 ajuda:R=>tipo(R)==='levant'?'O sorteio pede uma lista com todo mundo. Sem essa lista, use “quem quiser responde” e avise no texto.':'Definir critérios é o caminho mais comum e o mais fácil de defender. Basta dizer por que esses, e não outros.'},
{k:'local',livre:1,q:R=>({biblio:'Onde você vai buscar os textos?',docum:'Onde esses documentos estão?'}[tipo(R)]||'Onde a pesquisa acontece?'),dica:R=>({biblio:'Ex.: SciELO, Catálogo de Teses da Capes e Google Acadêmico',docum:'Ex.: Arquivo Público Mineiro'}[tipo(R)]||'Ex.: escola estadual de Belém'),
 ajuda:R=>({biblio:'Para Humanas no Brasil, a SciELO e o Catálogo de Teses da Capes são um bom começo.',docum:'Pode ser um arquivo, um museu, um site ou a casa de alguém. Diga o nome.'}[tipo(R)]||'Diga o tipo de lugar e a cidade. Se precisar proteger as pessoas, não escreva o nome da instituição.')},
{k:'periodo',livre:1,q:R=>({biblio:'De que anos são os textos?',docum:'De que anos são os documentos?'}[tipo(R)]||'Em que período a pesquisa acontece?'),dica:R=>['biblio','docum'].includes(tipo(R))?'Ex.: de 2016 a 2026':'Ex.: de março a junho de 2027',
 ajuda:'Escolha um começo e um fim que você consiga explicar: uma lei nova, uma mudança na revista, o ano letivo.'},
{k:'coleta',q:R=>({biblio:'Como você registra o que lê?',docum:'Como você registra o que encontra?'}[tipo(R)]||'Como você recolhe as informações?'),
 se:R=>!['levant','mista'].includes(tipo(R)),
 o:R=>({biblio:[['fichas','Com fichas de leitura'],['planilha','Com uma planilha','autor, método, resultado']],docum:[['ficha','Com uma ficha por documento'],['foto','Fotografando e transcrevendo'],['planilha','Com uma planilha']],etno:[['diario','Com diário de campo'],['diarioe','Diário de campo e entrevistas']],acao:[['atas','Encontros com registro em ata'],['atasd','Encontros, observação e documentos']],caso:[['entobs','Entrevistas e observação'],['entdoc','Entrevistas e documentos'],['tudo','Entrevistas, observação e documentos'],['ent','Só entrevistas']],oral:[['temas','Entrevista com roteiro de assuntos'],['livre','A pessoa conta livremente']]}[tipo(R)]||[['semi','Entrevista com roteiro flexível','semiestruturada'],['estr','As mesmas perguntas para todos','estruturada'],['grupo','Conversa em grupo','grupo focal']]),
 fala:(v)=>v==='semi'||v==='temas'?'Guarde o roteiro: ele entra no apêndice do trabalho.':'',
 ajuda:R=>tipo(R)==='caso'?'No estudo de caso, use mais de uma fonte. Assim uma confere a outra.':['biblio','docum'].includes(tipo(R))?'A planilha ajuda quando há muitos itens. A ficha é melhor para guardar trechos.':'O roteiro flexível é o mais usado em Humanas: você prepara os assuntos e deixa a conversa andar.'},
{k:'ordem',se:R=>tipo(R)==='mista',q:'O que vem primeiro?',o:[['expl','O questionário','as conversas explicam os números'],['explor','As conversas','elas ajudam a criar o questionário'],['conv','Os dois ao mesmo tempo']],
 fala:v=>'Esse desenho se chama <b>'+{expl:'explanatório sequencial',explor:'exploratório sequencial',conv:'convergente'}[v]+'</b>.',
 ajuda:'Começar pelo questionário costuma ser mais simples: ele mostra o que falta entender, e as entrevistas vão atrás disso.'},
{k:'analise',q:'Como você vai analisar tudo isso?',
 o:R=>({biblio:[['sintese','Comparando os textos por assunto'],['conteudo','Análise de conteúdo','trechos agrupados em categorias']],levant:[['estat','Contando e cruzando respostas','estatística descritiva']],mista:[['estatc','Números e análise de conteúdo'],['estatt','Números e análise temática']],docum:[['critica','Perguntando quem fez, para quem e quando','crítica do documento'],['conteudo','Análise de conteúdo','trechos agrupados em categorias'],['tematica','Análise temática','os temas que se repetem'],['discurso','Análise do discurso','como o texto produz sentido']]}[tipo(R)]||[['tematica','Análise temática','os temas que se repetem'],['conteudo','Análise de conteúdo','trechos agrupados em categorias'],['discurso','Análise do discurso','como o dizer produz sentido'],['narrativa','Análise narrativa','como cada pessoa conta']]),
 ajuda:R=>tipo(R)==='levant'?'Para começar, porcentagens e cruzamentos simples resolvem: quantos, e em que grupos.':tipo(R)==='mista'?'As duas servem. A temática é mais leve para quem está começando.':tipo(R)==='biblio'?'Comparar por assunto é o mais simples: junte os autores que concordam, os que discordam, e mostre o que falta.':'A análise temática é a mais flexível para quem está começando. Escolha a do discurso só se a sua orientação trabalha com ela.'},
{k:'etica',q:R=>gente(R)?'A pesquisa já passou pelo Comitê de Ética?':'O acesso a esses documentos é livre?',se:R=>tipo(R)!=='biblio',
 o:R=>gente(R)?[['ok','Sim, foi aprovada'],['vai','Ainda vou enviar']]:[['livre','Sim, qualquer pessoa pode ver'],['pedido','Não, precisei pedir autorização']],
 fala:(v,R)=>v==='vai'?'Envie antes de começar a coleta. O comitê não costuma aprovar o que já foi feito.'+(R.trabalho==='projeto'?'':' Por isso passei o texto para o futuro.'):'',
 ajuda:R=>gente(R)?'Pesquisa com pessoas identificáveis costuma precisar de aprovação antes da coleta. Pergunte ao comitê da sua instituição, porque as regras para Humanas estão mudando.':'Se está em um site aberto ou em um arquivo público, é livre. Se veio de uma família ou de uma empresa, é preciso pedir.'},
{k:'limite',q:'Última: o que a sua pesquisa não vai conseguir mostrar?',
 o:R=>({biblio:[['campo','Como isso acontece na prática'],['idioma','Estudos em outros idiomas']],docum:[['voz','O que ficou fora dos documentos'],['autoria','Quem de fato escreveu']],levant:[['motivo','Os motivos de cada pessoa'],['resto','Quem não respondeu']],mista:[['resto','Quem não respondeu'],['outros','Outros lugares']],oral:[['fato','O fato exato: é a lembrança dele'],['ausentes','Quem não foi encontrado']],etno:[['outros','Outros lugares'],['presenca','O que muda quando eu chego']],acao:[['outros','Outros lugares'],['depois','O que acontece depois que eu sair']]}[tipo(R)]||[['outros','Outros lugares'],['ausentes','Quem não quis participar'],['tempo','Mudanças ao longo dos anos']]),
 livre:1,dica:'Toque em uma opção ou escreva a sua',
 fala:()=>'Contar o limite não enfraquece o trabalho. A banca gosta de ver que você sabe até onde ele vai.',
 ajuda:'Pense em uma pergunta que alguém poderia fazer e que o seu material não responde.'}];
const DE=Object.fromEntries(P.map(p=>[p.k,p]));
const val=(x,R)=>typeof x==='function'?x(R):x;
const vale=(p,R)=>!p.oculta&&(!p.se||p.se(R));
const ops=(p,R)=>val(p.o,R)||[];
/* fila das perguntas: antes de saber o tipo de pesquisa, o caminho ainda nao esta completo */
function fila(R){const f=[];for(const p of P){if(!vale(p,R))continue;f.push(p.k);if(!(p.k in R)&&['fonte','foco','mesmo','convivio'].includes(p.k))break}return f}
const proxima=R=>fila(R).find(k=>!(k in R)||(typeof R[k]==='string'&&R[k]&&!DE[k].livre&&!ops(DE[k],R).some(o=>o[0]===R[k])))||null;

/* ---- texto ---- */
const limpa=s=>String(s).trim().replace(/\s+/g,' ').replace(/[.;,]+$/,'');
const baixa=s=>/^[A-ZÀ-Ý][a-zà-ý]/.test(s)&&!/^\S+ (?:de |da |do |dos |das )?[A-ZÀ-Ý]/.test(s)?s[0].toLowerCase()+s.slice(1):s;
const FEM='escola|biblioteca|universidade|faculdade|associação|comunidade|cidade|igreja|ocupação|aldeia|creche|rede|casa|feira|ong|empresa|fundação|secretaria',MAS='museu|arquivo|bairro|hospital|coletivo|grupo|centro|colégio|terreiro|quilombo|assentamento|instituto|teatro|sindicato|município|acervo|cursinho|cineclube|memorial';
/* poe a preposicao: escola publica vira em uma escola publica, e Arquivo Publico vira no Arquivo Publico */
const onde=s=>{if(/^(em|no|na|nos|nas) /i.test(s))return s[0].toLowerCase()+s.slice(1);const w=s.split(' ')[0],l=w.toLowerCase(),fe=FEM.split('|').includes(l),ma=MAS.split('|').includes(l),nome=/^[A-ZÀ-Ý]/.test(w)&&/^\S+ (?:de |da |do |dos |das )?[A-ZÀ-Ý]/.test(s);
 if(!fe&&!ma)return'em '+s;return nome?(fe?'na ':'no ')+s:(fe?'em uma ':'em um ')+s[0].toLowerCase()+s.slice(1)};
const conta=u=>x=>/^\d+$/.test(x)?x+' '+(x==='1'?u.replace(/s$/,''):u):baixa(x);
const quando=s=>{s=limpa(s).replace(/^(\d{4}) ?(?:-|–|a|até) ?(\d{4})$/i,'de $1 a $2');return/^(de|entre|em|desde|durante|no|na|nos|nas|ao|ano) /i.test(s)?s[0].toLowerCase()+s.slice(1):'em '+s};
function texto(R,tudo){
 const t=tipo(R),fut=R.trabalho==='projeto'||(gente(R)&&R.etica==='vai'),v=(a,b)=>fut?b:a,usa=new Set(),par=[];
 const viu=k=>tudo||k in R;
 /* n: trecho respondido; z: lacuna. Os dois podem ser tocados para mudar */
 const n=(k,s)=>`<mark class="n" data-k="${k}">${s}</mark>`,z=(k,s)=>`<mark class="z" data-k="${k}">[${s}]</mark>`;
 const e=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const L=(k,s,f=x=>x)=>R[k]?n(k,e(f(limpa(R[k])))):z(k,s);
 const O=(k,m,s)=>R[k]&&m[R[k]]!==undefined?n(k,m[R[k]]):z(k,s);
 const c=(r,s)=>{usa.add(r);return s};
 const p=(...x)=>{const s=x.filter(Boolean).join(' ');if(s)par.push(s)};
 const nome={artigo:'Este artigo',tcc:'Este trabalho',dissertacao:'Esta dissertação',tese:'Esta tese',projeto:'Este projeto'}[R.trabalho]||'Este trabalho';
 if('trabalho'in R||viu('pergunta')){let q=R.pergunta?limpa(R.pergunta).replace(/[“”"]/g,''):'';if(q&&!/\?$/.test(q))q+='?';
  if(viu('pergunta'))p(`${n('trabalho',nome)} parte da seguinte pergunta: ${q?n('pergunta',e(q)):z('pergunta','a pergunta da pesquisa')+'.'}`)}
 const cl=[];
 if(viu('natureza'))cl.push(R.natureza==='basica'?`Quanto à natureza, a pesquisa é ${n('natureza','básica')}, porque busca ampliar o conhecimento sobre o tema.`:R.natureza==='aplicada'?`Quanto à natureza, a pesquisa é ${n('natureza','aplicada')}, porque procura contribuir para a solução de um problema prático.`:`Quanto à natureza, a pesquisa é ${z('natureza','básica ou aplicada')}.`);
 if(t){const a=abord(R);cl.push({quali:`A abordagem é ${n('abordagem','qualitativa')}, voltada para sentidos, motivos e modos de fazer.`,quanti:`A abordagem é ${n('abordagem','quantitativa')}, e os resultados ${v('são apresentados','serão apresentados')} em números e porcentagens.`,mista:`A abordagem é ${n('abordagem','mista')}, com dados quantitativos e qualitativos.`}[a])}
 if(viu('objetivo'))cl.push({exploratoria:`Em relação aos objetivos, é ${n('objetivo','exploratória')}, pois há poucos estudos sobre o assunto. Pesquisas assim, segundo Sampieri, Collado e Lucio, “servem para preparar o terreno” (2013, p. 100).`,descritiva:`Em relação aos objetivos, é ${n('objetivo','descritiva')}, pois procura mostrar como a situação acontece.`,explicativa:`Em relação aos objetivos, é ${n('objetivo','explicativa')}, pois procura mostrar por que a situação acontece.`}[R.objetivo]||`Em relação aos objetivos, é ${z('objetivo','exploratória, descritiva ou explicativa')}.`);
 if(R.objetivo==='exploratoria')usa.add('sampieri');
 const k0={pessoas:R.foco==='vida'?'foco':'mesmo',lugar:'convivio'}[R.fonte]||'fonte',N=s=>n(k0,s);
 const pr={
  biblio:()=>c('severino',`O procedimento é a pesquisa ${N('bibliográfica')}, feita a partir do “registro disponível, decorrente de pesquisas anteriores” (Severino, 2017, p. 93).`),
  docum:()=>c('gil',`O procedimento é a pesquisa ${N('documental')}, que, segundo Gil, “vale-se de toda sorte de documentos, elaborados com finalidades diversas” (2017, n.p.).`),
  oral:()=>c('alberti',`O procedimento é a ${N('história oral')}, método que, para Alberti, “privilegia a realização de entrevistas com pessoas que participaram de, ou testemunharam, acontecimentos” (2013, n.p.).`),
  campo:()=>c('severino',`O procedimento é a ${N('pesquisa de campo')}, com entrevistas. Elas permitem, nas palavras de Severino, “apreender o que os sujeitos pensam, sabem, representam, fazem e argumentam” (2017, p. 95).`),
  caso:()=>c('gil',`O procedimento é o ${N('estudo de caso')}, que Gil define como “estudo profundo e exaustivo de um ou poucos casos” (2017, n.p.).`),
  etno:()=>c('angrosino',`O procedimento é a ${N('etnografia')}, definida por Angrosino como “a arte e a ciência de descrever um grupo humano” (2009, p. 30).`),
  acao:()=>c('thiollent',`O procedimento é a ${N('pesquisa-ação')}, realizada, segundo Thiollent, em “estreita associação com uma ação ou com a resolução de um problema coletivo” (2022, p. 20).`),
  levant:()=>c('gil',`O procedimento é o ${N('levantamento')}, que Gil descreve como a “interrogação direta das pessoas cujo comportamento se deseja conhecer” (2017, n.p.).`),
  mista:()=>c('creswell',`O procedimento é a ${N('pesquisa mista')}, que reúne questionário e entrevistas em um mesmo estudo (Creswell; Creswell, 2021).`)}[t];
 if(cl.length)p(...cl);
 const m=[];if(pr)m.push(pr());
 if(t==='mista'&&viu('ordem'))m.push({expl:`O desenho é ${n('ordem','explanatório sequencial')}: quem pesquisa “primeiramente realiza a pesquisa quantitativa, analisa os resultados” (Creswell; Creswell, 2021, n.p.) e depois recorre às entrevistas para explicá-los.`,explor:`O desenho é ${n('ordem','exploratório sequencial')}: as entrevistas ${v('vieram','virão')} primeiro e ${v('ajudaram','ajudarão')} a construir o questionário.`,conv:`O desenho é ${n('ordem','convergente')}: questionário e entrevistas ${v('foram feitos','serão feitos')} no mesmo período, e os resultados ${v('foram comparados','serão comparados')}.`}[R.ordem]||`O desenho é ${z('ordem','o que vem primeiro')}.`);
 p(...m);
 /* material e pessoas */
 const s=[];
 const lo=(a,b)=>viu('local')?` ${a}${R.local?n('local',e((b||onde)(limpa(R.local)))):b?z('local','lugar'):'em '+z('local','lugar')}`:'',pe=(a='')=>viu('periodo')?`${a}${R.periodo?n('periodo',e(quando(R.periodo))):'em '+z('periodo','período')}`:'';
 if(t&&viu('material')){
  if(t==='biblio'){s.push(`A busca${viu('local')?`, feita ${R.local?n('local',e(onde(limpa(R.local)))):'em '+z('local','bases de busca')},`:''} ${v('reuniu','vai reunir')} ${L('material','textos',baixa)}${viu('periodo')?`, com publicação ${pe()}`:''}.`);
   if(viu('quantos'))s.push(`${v('Entraram','Entrarão')} na análise ${L('quantos','número de textos',conta('textos'))}.`)}
  else if(t==='docum'){s.push(`O corpus é formado por ${L('material','documentos',baixa)}${viu('periodo')?`, com datas que vão ${R.periodo&&/^de /.test(quando(R.periodo))?n('periodo',e(quando(R.periodo))):R.periodo?'até '+n('periodo',e(quando(R.periodo).replace(/^em /,''))):'de '+z('periodo','ano')+' a '+z('periodo','ano')}`:''}.`);
   if(viu('quantos'))s.push(`Ao todo, são ${L('quantos','número de documentos',conta('documentos'))}.`);if(viu('local'))s.push(`O material está disponível${lo('')}.`)}
  else{s.push(`${v('Participaram','Participarão')} da pesquisa ${L('material','quem participa',baixa)}.`);
   if(viu('quantos'))s.push(t==='etno'?`A convivência ${v('foi de','será de')} ${L('quantos','tempo e número de visitas',conta('visitas'))}.`:t==='mista'?`O número de participantes ${v('foi este','será este')}: ${L('quantos','questionário e entrevistas',baixa)}.`:`Ao todo, são ${L('quantos','número de pessoas',conta('pessoas'))}.`);
   if(viu('local')||viu('periodo'))s.push(`O trabalho de campo ${v('aconteceu','acontecerá')}${lo('')}${pe(viu('local')?', ':' ')}.`)}}
 if(t&&viu('selecao')&&vale(DE.selecao,R)){const x='selecao',que=t==='biblio'?'os textos':'os documentos';
  s.push(({biblio:{criterios:`A escolha dos textos ${v('seguiu','seguirá')} ${n(x,'critérios definidos antes da leitura')}: ${z(x,'tema, período e idioma')}.`,todos:`${v('Foram lidos','Serão lidos')} ${n(x,'todos os textos encontrados')} sobre o tema.`,classicos:`${v('Foram escolhidos','Serão escolhidos')} ${n(x,'os textos mais citados')} da área.`},docum:{todos:`${v('Foram lidos','Serão lidos')} ${n(x,'todos os documentos do período')}.`,criterios:`A escolha ${v('seguiu','seguirá')} ${n(x,'critérios definidos antes da leitura')}: ${z(x,'assunto e tipo de documento')}.`,amostra:`${v('Foi analisada','Será analisada')} ${n(x,'uma parte dos documentos')}, escolhida assim: ${z(x,'regra da escolha')}.`}}[t]||{criterios:`As pessoas ${v('foram convidadas','serão convidadas')} ${n(x,'conforme critérios definidos antes')}: ${z(x,'tempo no lugar, função ou idade')}.`,indicacao:`As primeiras participantes ${v('indicaram','indicarão')} as seguintes, na técnica conhecida como ${n(x,'bola de neve')}.`,aceitou:`${v('Participou','Participará')} ${n(x,'quem aceitou o convite')}, e por isso os resultados dizem respeito a esse grupo.`,sorteio:t==='mista'?`Quem ${v('respondeu','responder')} ao questionário ${v('foi escolhido','será escolhido')} ${n(x,'por sorteio')}, e as entrevistas ${v('foram feitas','serão feitas')} por convite.`:`As pessoas ${v('foram escolhidas','serão escolhidas')} ${n(x,'por sorteio')}, a partir da lista de ${z(x,'onde está a lista')}.`,cotas:`As pessoas ${v('foram escolhidas','serão escolhidas')} ${n(x,'por cotas')}, com número definido para cada ${z(x,'turma, idade ou turno')}.`})[R[x]]||(t==='biblio'||t==='docum'?`${v('Foram escolhidos','Serão escolhidos')} ${que} por ${z(x,'critérios')}.`:`As pessoas ${v('foram escolhidas','serão escolhidas')} por ${z(x,'critérios')}.`))}
 p(...s);
 /* coleta */
 const o=[],x='coleta';
 if(t&&viu(x)&&vale(DE[x],R)){const g=` As conversas ${v('foram gravadas','serão gravadas')} com autorização e transcritas.`;
  o.push({fichas:`O conteúdo de cada texto ${v('foi registrado','será registrado')} em ${n(x,'fichas de leitura')}.`,planilha:`As informações ${v('foram registradas','serão registradas')} em ${n(x,'uma planilha')}, com ${t==='biblio'?'autoria, ano, método e resultado':'data, tipo, autoria e assunto'} de cada ${t==='biblio'?'texto':'documento'}.`,ficha:`Cada documento ${v('recebeu','receberá')} ${n(x,'uma ficha')}, com localização, autoria, data e assunto.`,foto:`Os documentos ${v('foram','serão')} ${n(x,'fotografados e transcritos')}, com a grafia original.`,
   diario:`As observações ${v('foram registradas','serão registradas')} em ${n(x,'diário de campo')}, com data, horário e descrição das cenas.`,diarioe:`As observações ${v('foram registradas','serão registradas')} em ${n(x,'diário de campo')} e completadas por entrevistas.`+g,
   atas:`O grupo se ${v('reuniu','reunirá')} em ${n(x,'encontros registrados em ata')}, nos quais o problema ${v('foi discutido','será discutido')} e as ações, decididas.`,atasd:`A coleta ${v('reuniu','reunirá')} ${n(x,'encontros registrados em ata, observação e documentos')}.`,
   entobs:`${v('Foram feitas','Serão feitas')} ${n(x,'entrevistas e observação')}, de modo que uma fonte ajude a conferir a outra.`+g,entdoc:`${v('Foram usadas','Serão usadas')} ${n(x,'entrevistas e documentos')}, de modo que uma fonte ajude a conferir a outra.`+g,tudo:`${v('Foram usadas','Serão usadas')} ${n(x,'entrevistas, observação e documentos')}, de modo que uma fonte ajude a conferir a outra.`+g,ent:`${v('Foram feitas','Serão feitas')} ${n(x,'entrevistas semiestruturadas')}, com roteiro no Apêndice A.`+g,
   temas:`As entrevistas ${v('seguiram','seguirão')} ${n(x,'um roteiro de assuntos')}, que está no Apêndice A.`+g,livre:`Nas entrevistas, cada pessoa ${v('contou','contará')} a sua história ${n(x,'livremente')}, a partir de uma pergunta inicial.`+g,
   semi:`As entrevistas ${v('foram','serão')} ${n(x,'semiestruturadas')}, com roteiro no Apêndice A.`+g,estr:`As entrevistas ${v('foram','serão')} ${n(x,'estruturadas')}: todas as pessoas ${v('responderam','responderão')} às mesmas perguntas, na mesma ordem.`+g,grupo:`${v('Foram feitos','Serão feitos')} ${n(x,'grupos focais')}, com uma pessoa na condução e outra no registro.`+g}[R[x]]||`A coleta ${v('foi feita','será feita')} com ${z(x,'instrumento de coleta')}.`)}
 if((t==='levant'||t==='mista')&&viu('selecao')){usa.add('severino');o.push(`O questionário está no Apêndice A e ${v('passou','passará')} por um pré-teste, com “aplicação a um grupo pequeno” (Severino, 2017, p. 96).`+(t==='mista'?` As entrevistas ${v('foram gravadas','serão gravadas')} com autorização e transcritas.`:''))}
 p(...o);
 /* analise */
 if(t&&viu('analise')){const y='analise',te=()=>c('braun',`${n(y,'análise temática')}, conforme Braun e Clarke (2006): leitura do material, criação de códigos, busca e revisão dos temas`),co=()=>c('bardin',`${n(y,'análise de conteúdo')}, que Bardin apresenta como “um conjunto de técnicas de análise das comunicações” (1977, p. 31). Os trechos ${v('foram lidos, codificados e agrupados','serão lidos, codificados e agrupados')} em categorias`),me=t==='docum'?'Os documentos':t==='biblio'?'Os textos':'O material',pa=t==='docum'||t==='biblio'?v('passaram por','passarão por'):v('passou por','passará por');
  const es=`As respostas ${v('foram contadas e cruzadas','serão contadas e cruzadas')} com ${n(y,'estatística descritiva')}, e os resultados aparecem em tabelas, com totais e porcentagens.`;
  const A={sintese:()=>`Os textos ${v('foram comparados','serão comparados')} ${n(y,'por assunto')}, com atenção ao que os autores têm em comum, ao que discordam e ao que ainda falta estudar.`,conteudo:()=>`${me} ${pa} ${co()}.`,tematica:()=>`${me} ${pa} ${te()}.`,
   discurso:()=>c('orlandi',`${me} ${pa} ${n(y,'análise do discurso')} de linha francesa. Para Orlandi, “o discurso é efeito de sentidos entre locutores” (2005, p. 21), e por isso a leitura considera quem fala, para quem e em que condições.`),
   narrativa:()=>`O material ${pa} ${n(y,'análise narrativa')}, que observa como cada pessoa organiza o que conta: o começo, os personagens, as mudanças e o fim.`,
   critica:()=>c('severino',`Os documentos ${v('foram tratados','serão tratados')} como “ainda matéria-prima” (Severino, 2017, p. 93) e ${pa} ${n(y,'crítica documental')}: quem produziu, para quem, quando e com que intenção.`),
   estat:()=>es,estatc:()=>es+` As entrevistas ${v('passaram por','passarão por')} ${co()}. No fim, um quadro ${v('reuniu','reunirá')} números e falas sobre cada assunto.`,estatt:()=>es+` As entrevistas ${v('passaram por','passarão por')} ${te()}. No fim, um quadro ${v('reuniu','reunirá')} números e falas sobre cada assunto.`};
  p(A[R[y]]?A[R[y]]():`O material ${pa} ${z(y,'tipo de análise')}.`)}
 /* etica e limites */
 const h=[];
 if(t&&t!=='biblio'&&viu('etica')){const w='etica';
  if(gente(R)){usa.add('cns');h.push(R[w]==='ok'?`A pesquisa ${n(w,'foi aprovada pelo Comitê de Ética em Pesquisa')}, com parecer nº ${z(w,'número')}, e segue a Resolução nº 510 (Brasil, 2016).`:R[w]==='vai'?`A pesquisa ${n(w,'será enviada ao Comitê de Ética em Pesquisa')} antes da coleta e segue a Resolução nº 510 (Brasil, 2016).`:`Em relação à ética, a pesquisa ${z(w,'situação no Comitê de Ética')} e segue a Resolução nº 510 (Brasil, 2016).`,`Quem ${v('participou','participar')} ${v('recebeu','receberá')} um termo de consentimento, ${t==='oral'?`e os nomes só ${v('aparecem','aparecerão')} com autorização`:`e os nomes ${v('foram trocados','serão trocados')} por códigos`}.`)}
  else h.push(R[w]==='livre'?`O material é ${n(w,'de acesso público')}, e a fonte de cada documento está indicada.`:R[w]==='pedido'?`O uso dos documentos ${n(w,'foi autorizado')} por ${z(w,'quem autorizou')}.`:`O acesso aos documentos é ${z(w,'livre ou autorizado')}.`)}
 if(t&&viu('limite')){const g='limite',lm={campo:'mostrar como a situação acontece na prática, porque trabalha com o que já foi escrito',idioma:'alcançar estudos publicados em outros idiomas',voz:'mostrar o que ficou fora dos documentos',autoria:'confirmar quem escreveu cada documento',motivo:'mostrar os motivos de cada pessoa, porque o questionário recolhe respostas curtas',resto:'falar por quem não respondeu',outros:'falar por outros lugares, embora ajude a pensar situações parecidas',fato:'reconstituir o fato exato, porque trabalha com a lembrança dele',ausentes:'incluir quem não foi encontrado ou não quis participar',presenca:'separar por inteiro o que acontece ali do que muda com a presença de quem pesquisa',depois:'acompanhar o que acontece depois do fim do trabalho',tempo:'acompanhar mudanças ao longo dos anos'};
  h.push(R[g]?lm[R[g]]?`Como limite, a pesquisa não ${v('consegue','conseguirá')} ${n(g,lm[R[g]])}.`:`Como limite, a pesquisa não ${v('mostra','mostrará')} ${n(g,e(baixa(limpa(R[g]))))}.`:`Como limite, a pesquisa não mostra ${z(g,'o que fica de fora')}.`)}
 p(...h);
 return{par,refs:[...usa].sort((a,b)=>REF[a].localeCompare(REF[b],'pt')).map(r=>REF[r]),faltam:(par.join(' ').match(/class="z"/g)||[]).length}}

const BANCA={
 biblio:['Por que você não foi a campo?','Porque a pergunta é sobre o que já se estudou. O trabalho mostra o que falta, e isso prepara uma pesquisa de campo.'],
 docum:['Isso não é pesquisa bibliográfica?','Não. Os documentos não analisam o tema. Quem os lê como material de pesquisa, pela primeira vez, é este trabalho.'],
 oral:['E se a pessoa se enganou ao lembrar?','A lembrança é o próprio material. Quando ela não combina com outras fontes, eu mostro a diferença e discuto o motivo.'],
 campo:['Essas entrevistas representam todo mundo?','Não, e o texto diz isso. Elas mostram como estas pessoas entendem o assunto, com detalhes que um questionário não alcança.'],
 caso:['Um caso só prova o quê?','Mostra como a explicação funciona nesta situação e ajuda a pensar outras parecidas, sem dizer quantas são assim.'],
 etno:['Como evitar que seja só a sua opinião?','O diário separa a cena do comentário, e cada interpretação aponta para registros que podem ser conferidos.'],
 acao:['Isso é pesquisa ou é projeto social?','O problema interessa ao grupo, e o método é público: os encontros estão registrados, inclusive o que não deu certo.'],
 levant:['E quem não respondeu?','O texto diz quantas pessoas receberam o questionário e quantas responderam. Os resultados falam de quem respondeu.'],
 mista:['Qual das partes pesa mais?','Depende da pergunta. Os números mostram o tamanho, e as conversas explicam. O texto diz qual delas responde à pergunta principal.']};

/* ---- arquivo do Word: um zip simples, sem compressao ---- */
const TAB=(()=>{const t=[];for(let i=0;i<256;i++){let c=i;for(let k=0;k<8;k++)c=c&1?0xEDB88320^c>>>1:c>>>1;t[i]=c>>>0}return t})();
const crc=b=>{let c=~0;for(const x of b)c=TAB[(c^x)&255]^c>>>8;return~c>>>0};
function zip(arqs){const en=new TextEncoder(),P=[],C=[];let o=0;const u=(a,...l)=>{for(const[x,s]of l)for(let i=0;i<s;i++)a.push(x>>>8*i&255)};
 for(const[nm,s]of arqs){const n=en.encode(nm),d=en.encode(s),k=crc(d),h=[],c=[];const m=[[20,2],[0x800,2],[0,2],[0,2],[0x5A21,2],[k,4],[d.length,4],[d.length,4],[n.length,2],[0,2]];
  u(h,[0x04034b50,4],...m);u(c,[0x02014b50,4],[20,2],...m,[0,2],[0,2],[0,2],[0,4],[o,4]);P.push(Uint8Array.from(h),n,d);C.push(Uint8Array.from(c),n);o+=h.length+n.length+d.length}
 const cd=C.reduce((a,b)=>a+b.length,0),f=[];u(f,[0x06054b50,4],[0,2],[0,2],[arqs.length,2],[arqs.length,2],[cd,4],[o,4],[0,2]);return[...P,...C,Uint8Array.from(f)]}
function word(d){const X=s=>s.replace(/&(?!(amp|lt|gt|quot);)/g,'&amp;');
 const runs=h=>{let r='',b=0,i=0,z=0;for(const p of h.split(/(<[^>]+>)/)){if(!p)continue;if(p[0]==='<'){if(p==='<b>')b=1;else if(p==='</b>')b=0;else if(p==='<i>')i=1;else if(p==='</i>')i=0;else if(/class="z"/.test(p))z=1;else if(p==='</mark>')z=0;continue}
  r+=`<w:r><w:rPr>${b?'<w:b/>':''}${i?'<w:i/>':''}${z?'<w:color w:val="C62828"/>':''}</w:rPr><w:t xml:space="preserve">${X(p)}</w:t></w:r>`}return r};
 const pr=(h,x)=>`<w:p><w:pPr>${x}</w:pPr>${runs(h)}</w:p>`;
 const body=pr('<b>METODOLOGIA</b>','<w:spacing w:after="240" w:line="360" w:lineRule="auto"/>')+d.par.map(h=>pr(h,'<w:spacing w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:firstLine="709"/><w:jc w:val="both"/>')).join('')+(d.refs.length?pr('<b>REFERÊNCIAS</b>','<w:spacing w:before="480" w:after="240"/>')+d.refs.map(h=>pr(h,'<w:spacing w:after="240"/>')).join(''):'');
 const w='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"',H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',pk='http://schemas.openxmlformats.org/package/2006/',of='http://schemas.openxmlformats.org/officeDocument/2006/relationships/',ct='application/vnd.openxmlformats-officedocument.wordprocessingml.';
 return zip([['[Content_Types].xml',`${H}<Types xmlns="${pk}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="${ct}document.main+xml"/><Override PartName="/word/styles.xml" ContentType="${ct}styles+xml"/></Types>`],
  ['_rels/.rels',`${H}<Relationships xmlns="${pk}relationships"><Relationship Id="r1" Type="${of}officeDocument" Target="word/document.xml"/></Relationships>`],
  ['word/_rels/document.xml.rels',`${H}<Relationships xmlns="${pk}relationships"><Relationship Id="r1" Type="${of}styles" Target="styles.xml"/></Relationships>`],
  ['word/styles.xml',`${H}<w:styles ${w}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="pt-BR"/></w:rPr></w:rPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>`],
  ['word/document.xml',`${H}<w:document ${w}><w:body>${body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1701" w:right="1134" w:bottom="1134" w:left="1701" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr></w:body></w:document>`]])}
raiz.Metodologia={P,DE,TIPOS,tipo,fila,proxima,texto,word,ops,val,BANCA,REF};
if(typeof document==='undefined')return;

/* ---- tela ---- */
const $=i=>document.getElementById(i),log=$('mlog');if(!log)return;
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches,plano=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim();
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
let R={},H=[],at=null,aj=false,fimd=false,tm=0;
const guarda=()=>{try{localStorage.setItem('metodologia',JSON.stringify({R,H}))}catch{}};
function balao(q,h,novo){const d=document.createElement('p');d.className=q;d.innerHTML=h;log.append(d);if(novo&&!calmo)d.classList.add('ch');log.scrollTop=log.scrollHeight}
const diz=(q,h)=>{if(!h)return;H.push([q,h]);balao(q,h,1)};
const saida=()=>{const d=texto(R,fimd);return d};
function desenha(k){const d=saida(),tem=d.par.length>0;$('mvaz').hidden=tem;$('mdoc').hidden=$('mbs').hidden=!tem;if(!tem)return;
 $('mdoc').innerHTML=d.par.map(h=>`<p>${h}</p>`).join('')+(d.refs.length?'<h3>Referências</h3>'+d.refs.map(h=>`<p class="rf">${h}</p>`).join(''):'');
 for(const m of $('mdoc').querySelectorAll('mark')){m.tabIndex=0;m.setAttribute('role','button');m.title='Toque para mudar esta parte'}
 $('mfal').textContent=d.faltam?(d.faltam===1?'Falta completar 1 parte em vermelho.':`Faltam completar ${d.faltam} partes em vermelho.`):fimd?'Tudo preenchido. Agora troque pelas suas palavras.':'';if(!k)$('mdoc').scrollTop=0;
 const a=k&&$('mdoc').querySelector(`mark[data-k="${k}"]`);if(a&&innerWidth>900)$('mdoc').scrollTop=a.offsetTop-$('mdoc').offsetTop-120}
function barra(){const f=fila(R),ok=f.filter(k=>k in R).length,tt=tipo(R)?f.length:Math.max(14,f.length);$('mbar').innerHTML='<i></i>'.repeat(tt);[...$('mbar').children].forEach((e,i)=>e.className=i<ok||fimd?'f':'');$('mbar').setAttribute('aria-label',`${ok} de ${tt} perguntas respondidas`)}
function botoes(l){$('mop').replaceChildren(...l.map(([t,s,f,c])=>{const b=document.createElement('button');b.type='button';if(c)b.className=c;b.innerHTML=s?`${t}<small>${s}</small>`:t;b.onclick=f;return b}))}
function campo(p){const c=$('mtx');$('mform').hidden=!p;if(p){c.placeholder=p.livre?val(p.dica,R)||'Escreva aqui':'Toque em uma resposta ou escreva';c.value=''}}
function opcoes(){const p=DE[at],l=ops(p,R).map(([v,t,s])=>[t,s,()=>responde(v,t)]);
 l.push(aj?['Deixar para depois','',()=>responde('','Vou deixar para depois'),'ns']:['Não sei, me ajude','',()=>{aj=true;diz('eu','Não sei');bot([val(p.ajuda,R)],opcoes)},'ns']);
 if(H.filter(h=>h[0]==='eu').length&&!fimd)l.push(['Voltar','',volta,'ns']);botoes(l);campo(p);if(p.livre&&!ops(p,R).length&&innerWidth>900&&document.activeElement&&$('met').contains(document.activeElement))$('mtx').focus({preventScroll:true});log.scrollTop=log.scrollHeight}
function bot(fs,depois){clearTimeout(tm);botoes([]);$('mform').hidden=true;fs=fs.filter(Boolean);const pa=()=>{if(!fs.length){guarda();depois();return}const f=fs.shift();if(calmo){diz('bo',f);pa();return}
  balao('bo pt','<i></i><i></i><i></i>');tm=setTimeout(()=>{log.lastChild.remove();diz('bo',f);tm=setTimeout(pa,180)},Math.min(900,320+f.length*5))};pa()}
function pergunta(k,antes=[]){at=k;aj=false;bot([...antes,val(DE[k].q,R)],opcoes)}
function segue(antes){const k=proxima(R);barra();desenha(at);if(k){pergunta(k,antes);return}acaba(antes)}
function responde(v,t){const p=DE[at],era=tipo(R);R[at]=v;diz('eu',esc(t));if(!v&&!p.livre&&['fonte','foco','mesmo','convivio'].includes(at)){delete R[at];bot(['Esta eu preciso saber para continuar, porque ela muda todas as outras. Escolha a mais parecida: dá para trocar depois.'],opcoes);return}
 const f=v&&p.fala?p.fala(v,R):'';if(era&&era!==tipo(R)&&tipo(R)){for(const k of['material','quantos','selecao','local','periodo','coleta','ordem','analise','etica','limite','abordagem'])delete R[k];fimd=false;segue([f,'Como o tipo de pesquisa mudou, vou refazer as perguntas seguintes.']);return}
 segue([f])}
function volta(){const f=fila(R).filter(k=>k in R&&k!==at);if(!f.length)return;const k=f[f.length-1];delete R[k];fimd=false;barra();desenha(k);diz('eu','Quero voltar');pergunta(k)}
function muda(k){if(k==='trabalho'||DE[k]){fimd=fimd&&true;const p=DE[k];diz('eu','Quero mudar uma parte');at=k;aj=false;bot(['Vamos mudar esta parte. '+val(p.q,R)],opcoes);if(innerWidth<901)$('met').scrollIntoView({behavior:calmo?'auto':'smooth'})}}
function acaba(antes){const d0=fimd;fimd=true;at=null;barra();desenha();const d=saida();
 bot([...antes,d0?'Pronto, mudei no texto.':'Terminamos! O rascunho está '+(innerWidth>900?'ao lado':'aqui embaixo')+'. Toque em qualquer parte colorida para mudar.',d0?'':d.faltam?'O que está em vermelho só você sabe completar. E troque as minhas frases pelas suas: a metodologia precisa ter a sua voz.':'Agora troque as minhas frases pelas suas: a metodologia precisa ter a sua voz.'],final)}
function final(){campo(null);const b=BANCA[tipo(R)];const desce=()=>{log.scrollTop=log.scrollHeight};botoes([...(innerWidth<901?[['Ver o meu texto','',()=>$('met2').scrollIntoView({behavior:calmo?'auto':'smooth'})]]:[]),['Treinar uma pergunta da banca','',()=>{diz('eu','Quero treinar uma pergunta da banca');bot(['A banca pode perguntar: “'+b[0]+'” Pense na sua resposta.'],()=>{botoes([['Ver uma resposta possível','',()=>{diz('eu','Quero ver uma resposta possível');bot(['“'+b[1]+'”'],final)}]]);log.scrollTop=log.scrollHeight})}],
  ['Quero me aprofundar','',()=>{diz('eu','Quero me aprofundar');bot(['O <a href="livro/checklist-da-metodologia.pdf" download="Checklist da metodologia - Onde Submeter.pdf">Checklist da metodologia</a> é gratuito e mostra item por item o que não pode faltar.','O <a href="https://go.hotmart.com/N109204945P?dp=1" target="_blank" rel="noopener">Metodologia lado a lado</a> (R$ 19,90) compara os métodos em tabelas, com um capítulo para cada um.'],final)}],['Começar de novo','',zera,'ns']]);desce()}
function zera(){clearTimeout(tm);R={};H=[];fimd=false;log.replaceChildren();guarda();comeca()}
function comeca(){barra();desenha();pergunta('trabalho',['Oi! Vou fazer umas perguntas simples e, com as suas respostas, monto um rascunho da sua metodologia.'])}
$('mform').onsubmit=e=>{e.preventDefault();const p=DE[at],s=$('mtx').value.trim();if(!s||!p)return;const l=ops(p,R),b=plano(s);
 if(/^(nao sei|sei la|nao entendi|me ajude|ajuda)$/.test(b)){$('mop').querySelector('.ns').click();return}
 const a=l.find(o=>plano(o[1])===b)||(b.length>3&&l.find(o=>plano(o[1]+' '+(o[2]||'')).includes(b)))||l.find(o=>{const w=plano(o[1]).split(' ').filter(x=>x.length>4);return w.length&&w.some(x=>b.split(' ').includes(x))});
 if(l.length&&!(p.livre&&!(a&&plano(a[1])===b))){if(a)responde(a[0],s);else{diz('eu',esc(s));bot(['Não consegui ligar isso a uma das respostas. Toque na mais parecida, e depois você ajusta no texto.'],opcoes)}return}
 responde(s.slice(0,400),s.slice(0,400))};
$('mdoc').addEventListener('click',e=>{const m=e.target.closest('mark');if(m)muda(m.dataset.k)});
$('mdoc').addEventListener('keydown',e=>{const m=e.target.closest('mark');if(m&&(e.key==='Enter'||e.key===' ')){e.preventDefault();muda(m.dataset.k)}});
const pinta=h=>h.replace(/<mark class="z"[^>]*>/g,'<span style="color:#C62828">').replace(/<mark class="n"[^>]*>/g,'<span>').replace(/<\/mark>/g,'</span>'),cru=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent};
$('mcop').onclick=async e=>{const b=e.currentTarget,d=saida(),h=d.par.map(x=>`<p>${pinta(x)}</p>`).join('')+(d.refs.length?'<p><b>REFERÊNCIAS</b></p>'+d.refs.map(x=>`<p>${x}</p>`).join(''):''),t=d.par.map(cru).join('\n\n')+(d.refs.length?'\n\nREFERÊNCIAS\n\n'+d.refs.map(cru).join('\n\n'):'');let ok=true;
 try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([t],{type:'text/plain'})})])}catch{const f=v=>{v.preventDefault();v.clipboardData.setData('text/html',h);v.clipboardData.setData('text/plain',t)};document.addEventListener('copy',f);try{ok=document.execCommand('copy')}catch{ok=false}document.removeEventListener('copy',f)}
 b.textContent=ok?'Copiado':'Não deu para copiar';setTimeout(()=>b.textContent='Copiar o texto',1800)};
$('mwd').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(word(saida()),{type:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'}));a.download='Minha metodologia.docx';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000)};
/* comeca so quando a pagina e aberta */
let ja=false;const abre=()=>{if(ja||$('met').hidden)return;ja=true;let s=null;try{s=JSON.parse(localStorage.getItem('metodologia'))}catch{}
 if(s&&s.R&&Object.keys(s.R).length&&Array.isArray(s.H)){R=s.R;H=s.H.slice(-60);for(const[q,h]of H)balao(q==='eu'?'eu':'bo',h);fimd=!proxima(R);barra();desenha();const k=proxima(R);if(k){at=k;aj=false;bot(['Você parou aqui. '+val(DE[k].q,R)],opcoes)}else final()}else comeca()};
new MutationObserver(abre).observe($('met'),{attributes:true,attributeFilter:['hidden']});abre();
})(typeof window==='undefined'?module.exports:window);
