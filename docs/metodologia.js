/* Descubra a metodologia da sua pesquisa: uma conversa de perguntas simples que termina em uma tabela com o tipo de pesquisa,
   a coleta, a analise e quem citar. Roda inteira no navegador: nada e enviado.
   P: perguntas, na ordem. `se` diz quando a pergunta aparece; `fala` e o comentario depois da resposta.
   tabela(R): monta as linhas. Citacoes e paginas conferidas nos livros em dezembro de 2026. */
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
 thiollent:'THIOLLENT, Michel. <b>Metodologia da pesquisa-ação</b>. São Paulo: Cortez, 2022. E-book.',
 yin:'YIN, Robert K. <b>Estudo de caso</b>: planejamento e métodos. Tradução de Daniel Grassi. 2. ed. Porto Alegre: Bookman, 2001. E-book.',
 flick:'FLICK, Uwe. <b>Uma introdução à pesquisa qualitativa</b>. Tradução de Sandra Netz. 2. ed. Porto Alegre: Bookman, 2004.'};

const TIPOS={biblio:'Pesquisa bibliográfica',docum:'Pesquisa documental',oral:'História oral',campo:'Pesquisa de campo, com entrevistas',caso:'Estudo de caso',etno:'Etnografia',acao:'Pesquisa-ação',levant:'Levantamento',mista:'Pesquisa mista'};
/* respostas de marcar varias ficam em lista: R.fonte=['pessoas','docs'] */
const tem=(R,x)=>(R.fonte||[]).includes(x),sem=R=>(R.fonte||[]).filter(x=>x!=='textos');
function tipo(R){const F=sem(R);if(!R.fonte||!R.fonte.length)return'';if(!F.length)return'biblio';
 if(tem(R,'muitos'))return F.length>1?'mista':'levant';
 if(tem(R,'lugar'))return{longo:'etno',vezes:'caso',acao:'acao'}[R.convivio]||'';
 if(tem(R,'pessoas'))return R.foco==='vida'?'oral':R.foco==='tema'?({sim:'caso',nao:'campo'}[R.mesmo]||''):'';
 return'docum'}
const jun=(l,m='e')=>l.length<2?l.join(''):l.slice(0,-1).join(', ')+' '+m+' '+l[l.length-1],cap=x=>x?x[0].toUpperCase()+x.slice(1):'';
/* a parte que nao e questionario, na pesquisa mista */
const outra=R=>tem(R,'pessoas')?'as conversas':tem(R,'lugar')?'as visitas':'os documentos';
const e=(...l)=>R=>l.includes(tipo(R));
const P=[
{k:'fonte',varias:1,q:'Imagine o dia da análise. O que vai estar na sua mesa?',o:[['textos','Livros, artigos e teses','de quem já pesquisou o assunto'],['docs','Documentos','cartas, jornais, leis, fotos, vídeos'],['pessoas','Conversas com pessoas','gravadas e transcritas'],['lugar','Anotações de um lugar ou grupo','que eu fui observar'],['muitos','Respostas de um questionário','de muita gente']],
 fala:(v,R)=>{const F=sem(R);return(v.includes('textos')&&F.length?'Livros e artigos entram em toda pesquisa. O que define a sua é o resto do material. ':'')+(!F.length?'Você vai trabalhar com o que outras pessoas já estudaram.':tem(R,'muitos')&&F.length>1?'Números e outro tipo de material juntos: um mostra o tamanho, e o outro ajuda a explicar.':tem(R,'muitos')?'Você quer saber quantos, e em que grupos.':F.length>1?'Mais de uma fonte é bom: uma ajuda a conferir a outra.':F[0]==='docs'?'Esse material ainda não foi analisado, e é você quem vai ler.':'')},
 ajuda:'Pense no que responderia à sua dúvida. Se for “o que já se escreveu sobre isso”, são livros e artigos. Se for “o que essas pessoas acham”, são conversas. Se for “quantas pessoas fazem isso”, é um questionário.'},
{k:'foco',se:R=>tem(R,'pessoas')&&!tem(R,'muitos')&&!tem(R,'lugar'),q:'O que você quer ouvir dessas pessoas?',o:[['vida','Lembranças','a vida delas ou algo que viveram'],['tema','O que pensam ou fazem hoje','sobre um assunto']],
 fala:v=>v==='vida'?'Então a lembrança é o próprio material da pesquisa.':'',
 ajuda:'“Como era estudar aqui nos anos 1980?” pede lembranças. “Como você escolhe os livros para a turma?” pergunta sobre o presente.'},
{k:'mesmo',se:R=>tem(R,'pessoas')&&!tem(R,'muitos')&&!tem(R,'lugar')&&R.foco==='tema',q:'Essas pessoas são todas de um mesmo lugar, que você quer entender a fundo?',o:[['sim','Sim, de um lugar só','uma escola, um grupo, um coletivo'],['nao','Não, de vários lugares']],
 ajuda:'Se a pesquisa perderia o sentido ao trocar de escola, o lugar é o centro dela. Se qualquer professora da rede poderia participar, não é.'},
{k:'convivio',se:R=>tem(R,'lugar')&&!tem(R,'muitos'),q:'Como você vai estar nesse lugar?',o:[['longo','Convivendo','para entender como as pessoas vivem ali'],['vezes','Fazendo algumas visitas','para entender aquele lugar'],['acao','Resolvendo algo com o grupo','para mudar uma situação']],
 ajuda:'Pense no que você quer levar de lá. Se for o modo de vida, é convivência. Se for a resposta a uma pergunta sobre aquele lugar, visitas bastam. Se for uma mudança, é com o grupo.'},
{k:'busca',se:e('biblio'),q:'Como você quer procurar os textos?',o:[['narrativa','Lendo os principais autores','e puxando um texto pelo outro'],['sistematica','Com regras definidas antes','para outra pessoa conseguir repetir'],['estado','Vendo tudo o que saiu em um período','para mostrar o que falta estudar']],
 fala:v=>'Isso tem nome: <b>'+{narrativa:'revisão narrativa',sistematica:'revisão sistemática',estado:'estado da arte'}[v]+'</b>.',
 ajuda:'Para TCC e artigo, ler os principais autores costuma bastar. As regras definidas antes dão mais trabalho e pedem uma segunda pessoa para conferir.'},
{k:'conversa',varias:1,se:e('campo'),q:'Como você prefere conversar?',o:[['um','Com uma pessoa de cada vez'],['grupo','Com várias ao mesmo tempo','para ver como discutem']],
 ajuda:'Se o assunto for íntimo, prefira uma pessoa de cada vez. Se você quer ver as pessoas concordando e discordando, o grupo é melhor.'},
{k:'lista',se:e('levant','mista'),q:'Existe uma lista com todo mundo, para você sortear quem responde?',o:[['sim','Sim, tenho ou consigo'],['nao','Não']],
 fala:v=>v==='sim'?'Com sorteio, você pode falar do grupo todo, com margem de erro.':'Tudo bem. O resultado vai valer para quem respondeu, e isso precisa estar no texto.',
 ajuda:'Pode ser a lista de matrícula de uma escola ou o cadastro de uma associação. Um link espalhado nas redes não conta como sorteio.'},
{k:'ordem',se:e('mista'),q:'O que vem primeiro?',o:R=>[['expl','O questionário',outra(R)+' explicam os números'],['explor',cap(outra(R)),'ajudam a criar o questionário'],['conv','Tudo ao mesmo tempo']],
 ajuda:'Começar pelo questionário costuma ser mais simples: ele mostra o que falta entender, e o resto do material vai atrás disso.'},
{k:'objetivo',varias:1,q:'E o que você quer fazer com esse assunto?',o:[['exploratoria','Conhecer','quase não há estudos sobre ele'],['descritiva','Descrever','mostrar como acontece'],['explicativa','Explicar','mostrar por que acontece']],
 ajuda:'Olhe o começo da sua dúvida. “Como” costuma pedir descrição. “Por que” costuma pedir explicação. Se quase ninguém estudou o assunto, comece por conhecer.'},
{k:'natureza',se:R=>tipo(R)!=='acao',q:'Para que o resultado vai servir, principalmente?',o:[['basica','Para entender melhor o assunto'],['aplicada','Para ajudar a resolver um problema','ex.: mudar o horário da biblioteca']],
 ajuda:'Se alguém vai usar o resultado para mudar uma prática, é a segunda. Se ele ajuda a pensar o tema, sem uso imediato, é a primeira.'},
{k:'olhar',varias:1,se:R=>!e('levant','biblio')(R),q:R=>tipo(R)==='mista'?'Fora os números, no que você vai prestar mais atenção?':'Ao ler esse material, no que você vai prestar mais atenção?',
 o:R=>[['tematica','Nos assuntos que se repetem'],['conteudo','Em separar e agrupar trechos','em categorias, com regras claras'],...(tem(R,'docs')?[['critica','Em quem fez cada documento','para quem e quando']]:[]),...(tipo(R)!=='docum'?[['narrativa','Na história que cada pessoa conta']]:[]),['discurso','No jeito de dizer','as palavras, o que ficou calado']],
 ajuda:'Na dúvida, fique com os assuntos que se repetem: é a escolha mais flexível para quem está começando.'},
{k:'tempo',q:'Última: quanto tempo você tem para fazer a pesquisa?',o:[['curto','Até 3 meses'],['medio','De 3 meses a 1 ano'],['longo','Mais de 1 ano']],
 ajuda:'Conte só o tempo de recolher e analisar o material, sem a escrita. Se ainda não sabe, escolha o menor: é mais seguro.'}];
const DE=Object.fromEntries(P.map(p=>[p.k,p])),RAMO=['fonte','foco','mesmo','convivio'];
const val=(x,R)=>typeof x==='function'?x(R):x,ops=(p,R)=>val(p.o,R)||[];
/* antes de saber o tipo de pesquisa, a fila ainda nao esta completa */
function fila(R){const f=[];for(const p of P){if(p.se&&!p.se(R))continue;f.push(p.k);if(!(p.k in R)&&RAMO.includes(p.k))break}return f}
const proxima=R=>fila(R).find(k=>!(k in R)||![].concat(R[k]).every(x=>ops(DE[k],R).some(o=>o[0]===x)))||null;

/* ---- tabela: [item, resposta, explicacao] ---- */
function tabela(R){const t=tipo(R),F=sem(R),O=R.objetivo,Z=R.olhar||[],G=R.conversa||[],L=[],usa=new Set(),c=(...r)=>r.forEach(x=>usa.add(x)),li=(a,b,d)=>L.push([a,b,d]);
 const[tq,td]={
  biblio:['Pesquisa bibliográfica: '+{narrativa:'revisão narrativa',sistematica:'revisão sistemática',estado:'estado da arte'}[R.busca],'Parte do “registro disponível, decorrente de pesquisas anteriores” (Severino, 2017, p. 93).'],
  docum:['Pesquisa documental','Para Gil, ela “vale-se de toda sorte de documentos, elaborados com finalidades diversas” (2017, n.p.).'],
  oral:['História oral','Para Alberti, “privilegia a realização de entrevistas com pessoas que participaram de, ou testemunharam, acontecimentos” (2013, n.p.).'],
  campo:['Pesquisa de campo, com '+jun([...(G.includes('um')?['entrevistas']:[]),...(G.includes('grupo')?['grupo focal']:[])]),'Serve para “apreender o que os sujeitos pensam, sabem, representam, fazem e argumentam” (Severino, 2017, p. 95).'],
  caso:['Estudo de caso','Para Gil, é o “estudo profundo e exaustivo de um ou poucos casos” (2017, n.p.).'],
  etno:['Etnografia','Para Angrosino, é “a arte e a ciência de descrever um grupo humano” (2009, p. 30).'],
  acao:['Pesquisa-ação','Acontece em “estreita associação com uma ação ou com a resolução de um problema coletivo” (Thiollent, 2022, p. 20).'],
  levant:['Levantamento','Para Gil, é a “interrogação direta das pessoas cujo comportamento se deseja conhecer” (2017, n.p.).'],
  mista:['Pesquisa mista, com desenho '+{expl:'explanatório sequencial',explor:'exploratório sequencial',conv:'convergente'}[R.ordem],{expl:`O questionário vem primeiro, e ${outra(R)} explicam os números.`,explor:`${cap(outra(R))} vêm primeiro e ajudam a criar o questionário.`,conv:'As partes acontecem juntas, e depois você compara.'}[R.ordem]]}[t];
 ({docum:()=>c('gil'),oral:()=>c('alberti'),campo:()=>c('severino',...(G.includes('grupo')?['flick']:[])),caso:()=>c('gil','yin'),etno:()=>c('angrosino'),acao:()=>c('thiollent'),levant:()=>c('gil'),mista:()=>c('creswell'),biblio:()=>c('severino','gil',...(R.busca==='sistematica'?['costa']:[]))})[t]();
 li('Tipo de pesquisa',tq,td);
 li('Natureza',R.natureza==='basica'&&t!=='acao'?'Básica':'Aplicada',R.natureza==='basica'&&t!=='acao'?'Procura entender melhor o assunto. Básica não quer dizer simples.':'Procura ajudar a resolver um problema prático.');
 li('Abordagem',{levant:'Quantitativa',mista:'Mista'}[t]||'Qualitativa',{levant:'O resultado aparece em números e porcentagens.',mista:'O resultado junta números e interpretações.'}[t]||'O resultado aparece em trechos e interpretações.');
 const od={exploratoria:'Há poucos estudos. Pesquisas assim “servem para preparar o terreno” (Sampieri; Collado; Lucio, 2013, p. 100).',descritiva:'Mostra como a situação acontece.',explicativa:'Mostra por que a situação acontece.'};
 li(O.length>1?'Objetivos':'Objetivo',cap(jun(O.map(x=>({exploratoria:'exploratório',descritiva:'descritivo',explicativa:'explicativo'}[x])))),O.map(x=>od[x]).join(' ')+(O.length>1?' Diga no texto qual é o principal.':''));
 if(O.includes('exploratoria'))c('sampieri');
 const mt={biblio:['Artigos, teses e livros',{narrativa:'Comece por três ou quatro autores centrais e siga as referências deles.',sistematica:'Defina antes as bases, as palavras de busca e o que entra ou sai.',estado:'Escolha um período, como os últimos dez anos, e explique por quê.'}[R.busca]],
  docum:['Um conjunto de documentos','Diga de onde vêm, de que anos são e por que esses, e não outros.'],oral:['Pessoas que viveram o que você estuda','Não há número certo. Muita gente para quando as histórias começam a se repetir.'],
  campo:[G.includes('um')?'Pessoas escolhidas por critérios':'Um ou mais grupos pequenos','Tempo na função, idade ou turno, por exemplo. Escreva o motivo da escolha.'],caso:['Quem conhece bem o lugar','Ouça pessoas com funções diferentes, para não ficar com uma versão só.'],
  etno:['Quem vive ou frequenta o lugar','Diga como você chegou e quem abriu a porta.'],acao:['O próprio grupo','As pessoas ajudam a definir o problema e decidem com você.'],
  levant:R.lista==='sim'?['Pessoas sorteadas','Para um grupo de mil, com erro de 5% e confiança de 95%, são cerca de 278 respostas.']:['Quem aceitar responder','O resultado fala dessas pessoas, e não de todo mundo. Não informe margem de erro.'],
  mista:R.lista==='sim'?['Pessoas sorteadas, no questionário',tem(R,'pessoas')?'Para as conversas, convide oito ou dez pessoas que responderam.':'O sorteio permite falar do grupo todo, com margem de erro.']:['Quem aceitar participar','O resultado fala dessas pessoas, e não de todo mundo.']}[t];
 li(t==='biblio'||t==='docum'?'Material':'Quem participa',...mt);
 const co={biblio:R.busca==='narrativa'?['Leitura com fichas','Anote a ideia principal, um trecho com a página e o que você pensou.']:['Busca registrada em planilha','Anote base, data, palavras usadas e quantos textos apareceram.'],
  docum:['Uma ficha para cada documento','Localização, autoria, data, assunto e um trecho copiado como está.'],oral:['Entrevista gravada, com roteiro de assuntos','Comece com uma pergunta aberta e deixe a pessoa contar.'],
  campo:G.length>1?['Entrevista semiestruturada e grupo focal','Comece pelas entrevistas e leve ao grupo o que apareceu nelas.']:G[0]==='grupo'?['Grupo focal','De seis a dez pessoas, uma para conduzir e outra para anotar.']:['Entrevista semiestruturada','Um roteiro de assuntos, com liberdade para mudar a ordem.'],
  caso:[cap(jun([...(tem(R,'pessoas')?['entrevistas']:[]),...(tem(R,'lugar')?['observação']:[]),...(tem(R,'docs')?['documentos']:[])])),F.length>1?'Compare as fontes entre si e conte quando elas discordarem.':'Yin recomenda usar mais de uma fonte. Tente juntar ao menos outra: conversas, visitas ou documentos.'],
  etno:['Observação participante, com diário de campo','Anote data, lugar e hora, e separe o que viu do que achou.'],acao:['Encontros com registro em ata','Anote o que foi discutido, o que foi decidido e quem ficou de fazer.'],
  levant:['Questionário curto','Teste antes com umas dez pessoas parecidas com as que vão responder.'],mista:[cap(jun(['questionário',...(tem(R,'pessoas')?['entrevistas']:[]),...(tem(R,'lugar')?['observação']:[]),...(tem(R,'docs')?['documentos']:[])])),'Use os mesmos assuntos em todas as partes, para conseguir comparar.']}[t];
 const ex=t==='etno'||t==='acao'?[...(tem(R,'pessoas')?['entrevistas']:[]),...(tem(R,'docs')?['documentos']:[])]:(t==='oral'||t==='campo')&&tem(R,'docs')?['documentos']:[];
 if(ex.length){co[0]+=(/ e /.test(co[0])&&t==='campo'?', mais ':', com apoio de ')+jun(ex);co[1]+=' Use '+(ex.length>1?'esse apoio':ex[0]==='documentos'?'os documentos':'as entrevistas')+' para conferir e completar.'}
 li('Coleta',...co);
 const an={tematica:['análise temática','Temática: marque códigos, junte em temas e dê nome a cada um.','braun'],conteudo:['análise de conteúdo','Conteúdo: agrupe trechos em categorias com definição escrita.','bardin'],critica:['crítica documental','Documentos: pergunte quem produziu, para quem, quando e com que intenção.'],narrativa:['análise narrativa','Narrativa: observe o começo, os personagens, as mudanças e o fim de cada relato.'],discurso:['análise do discurso','Discurso: pergunte quem fala, para quem, em que condições e o que ficou calado.','orlandi']};
 if(t==='levant')li('Análise','Estatística descritiva','Porcentagens e cruzamentos simples: quantos, e em que grupos.');
 else if(t==='biblio')li('Análise','Síntese por assunto','Junte quem concorda, quem discorda, e mostre o que falta.');
 else{const K=Object.keys(an).filter(x=>Z.includes(x)),q=K.filter(x=>x!=='critica').length;for(const x of K)if(an[x][2])c(an[x][2]);
  li(K.length+(t==='mista')>1?'Análises':'Análise',cap(jun([...(t==='mista'?['estatística descritiva']:[]),...K.map(x=>an[x][0])])),(K.length>1||t==='mista'?(t==='mista'?'Números: porcentagens e cruzamentos simples. ':'')+K.map(x=>an[x][1]).join(' '):cap(an[K[0]][1].replace(/^[^:]+: /,'')))+(q>2?' São muitas análises: escolha uma principal e deixe as outras de apoio.':q===2?' Diga qual parte do material passa por cada uma.':''))}
 if(t==='biblio')li('Ética','Sem comitê','Basta citar corretamente tudo o que você usar.');
 else if(t==='docum')li('Ética','Depende do acesso','Material público, basta indicar a fonte. Acervo de família ou de empresa pede autorização por escrito.');
 else{li('Ética','Comitê de Ética e termo de consentimento','Consulte o comitê da sua instituição antes da coleta. Para Humanas existe a Resolução nº 510 (Brasil, 2016), e as regras estão mudando.');c('cns')}
 const cu=R.tempo==='curto';
 li('Tempo',{curto:'Até 3 meses',medio:'De 3 meses a 1 ano',longo:'Mais de 1 ano'}[R.tempo],{
  etno:{curto:'Pouco para uma etnografia. Pense em um estudo de caso com observação.',medio:'Apertado. Vá toda semana e escreva “de inspiração etnográfica”.',longo:'Combina com a convivência que a etnografia pede.'},
  acao:{curto:'Pouco para agir e avaliar. Combine uma ação só, bem pequena.',medio:'Dá para uma ação, com avaliação no fim.',longo:'Dá para repetir a ação depois de avaliar.'},
  oral:{curto:'Fique com poucas entrevistas: transcrever leva muitas horas.',medio:'Dá para entrevistar, transcrever e devolver o texto às pessoas.',longo:'Dá para mais de um encontro com cada pessoa.'},
  mista:{curto:'Pouco para as duas partes. Pense em fazer só uma delas.',medio:'Dá, com questionário curto e a outra parte pequena.',longo:'Dá para fazer as duas partes com calma.'},
  levant:{curto:'Dá, com um questionário de dez minutos. Conte também o tempo do Comitê de Ética.',medio:'Dá para testar, aplicar e insistir com quem não respondeu.',longo:'Dá para repetir o questionário e comparar.'},
  biblio:{curto:R.busca==='narrativa'?'Dá, se o assunto estiver bem recortado.':'Pouco para esse tipo de busca. Reduza o período ou as bases.',medio:'Dá para buscar, escolher e ler com calma.',longo:'Dá para ampliar o período ou os idiomas.'}}[t]?.[R.tempo]||{curto:t==='docum'?'Dá, com um conjunto pequeno e já localizado.':'Dá, com pouca gente. Conte também o tempo do Comitê de Ética.',medio:t==='docum'?'Dá para visitar o acervo e voltar quando faltar algo.':'Combina bem. Separe algumas semanas para o Comitê de Ética.',longo:'Sobra tempo para voltar ao campo ou ao acervo, se faltar algo.'}[R.tempo]);
 li('Cuidado',...{biblio:['Não virar resumo de autores','Faça os textos conversarem entre si.'],docum:['O documento tem um lado','Ele foi escrito por alguém, com um motivo.'],oral:['Lembrança não é prova','Quando ela não combinar com outra fonte, mostre a diferença.'],campo:['Não falar por todo mundo','O que você ouviu vale para quem participou.'],caso:['Não concluir além do caso','Ele ajuda a pensar outros parecidos, sem provar como são.'],etno:['Você também muda o lugar','Conte no texto quem você era ali.'],acao:['Registrar o que deu errado','Sem isso, parece relato de projeto.'],levant:['Número não explica motivo','Ele mostra quantos, e não por quê.'],mista:['Não deixar as partes separadas','Termine com um quadro que junte números e interpretações.']}[t]);
 const ou={biblio:'Se quiser material que ninguém analisou, a pesquisa documental.',docum:'Se quiser ouvir quem viveu aquilo, a história oral.',oral:'Se o que importa for o que pensam hoje, a pesquisa de campo com entrevistas.',campo:'Se escolher um lugar só, o estudo de caso.',caso:'Se puder conviver por mais de um ano, a etnografia.',etno:'Se o tempo encurtar, o estudo de caso.',acao:'Se for só para entender, sem mudar nada, o estudo de caso.',levant:'Se quiser saber os motivos, junte entrevistas e faça uma pesquisa mista.',mista:'Se faltar tempo, fique só com o questionário ou só com a outra parte.'}[t];
 return{t,linhas:L,outro:ou,refs:[...usa].sort((a,b)=>REF[a].localeCompare(REF[b],'pt')).map(r=>REF[r])}}

const BANCA={
 biblio:['Por que você não foi a campo?','Porque a pergunta é sobre o que já se estudou. O trabalho mostra o que falta, e isso prepara uma pesquisa de campo.'],
 docum:['Isso não é pesquisa bibliográfica?','Não. Os documentos não analisam o tema. Quem os lê como material de pesquisa, pela primeira vez, é este trabalho.'],
 oral:['E se a pessoa se enganou ao lembrar?','A lembrança é o próprio material. Quando ela não combina com outras fontes, eu mostro a diferença e discuto o motivo.'],
 campo:['Essas entrevistas representam todo mundo?','Não, e o texto diz isso. Elas mostram como estas pessoas entendem o assunto, com detalhes que um questionário não alcança.'],
 caso:['Um caso só prova o quê?','Mostra como a explicação funciona nesta situação e ajuda a pensar outras parecidas, sem dizer quantas são assim.'],
 etno:['Como evitar que seja só a sua opinião?','O diário separa a cena do comentário, e cada interpretação aponta para registros que podem ser conferidos.'],
 acao:['Isso é pesquisa ou é projeto social?','O problema interessa ao grupo, e o método é público: os encontros estão registrados, inclusive o que não deu certo.'],
 levant:['E quem não respondeu?','O texto diz quantas pessoas receberam o questionário e quantas responderam. Os resultados falam de quem respondeu.'],
 mista:['Qual das partes pesa mais?','Depende da pergunta. Os números mostram o tamanho, e a outra parte explica. O texto diz qual delas responde à pergunta principal.']};

/* ---- arquivo do Word: um zip simples, sem compressao ---- */
const TAB=(()=>{const t=[];for(let i=0;i<256;i++){let c=i;for(let k=0;k<8;k++)c=c&1?0xEDB88320^c>>>1:c>>>1;t[i]=c>>>0}return t})();
const crc=b=>{let c=~0;for(const x of b)c=TAB[(c^x)&255]^c>>>8;return~c>>>0};
function zip(arqs){const en=new TextEncoder(),P=[],C=[];let o=0;const u=(a,...l)=>{for(const[x,s]of l)for(let i=0;i<s;i++)a.push(x>>>8*i&255)};
 for(const[nm,s]of arqs){const n=en.encode(nm),d=en.encode(s),k=crc(d),h=[],c=[];const m=[[20,2],[0x800,2],[0,2],[0,2],[0x5A21,2],[k,4],[d.length,4],[d.length,4],[n.length,2],[0,2]];
  u(h,[0x04034b50,4],...m);u(c,[0x02014b50,4],[20,2],...m,[0,2],[0,2],[0,2],[0,4],[o,4]);P.push(Uint8Array.from(h),n,d);C.push(Uint8Array.from(c),n);o+=h.length+n.length+d.length}
 const cd=C.reduce((a,b)=>a+b.length,0),f=[];u(f,[0x06054b50,4],[0,2],[0,2],[arqs.length,2],[arqs.length,2],[cd,4],[o,4],[0,2]);return[...P,...C,Uint8Array.from(f)]}
const X=s=>s.replace(/&(?!(amp|lt|gt|quot);)/g,'&amp;');
function word(d){const run=(s,m='')=>`<w:r><w:rPr>${m}</w:rPr><w:t xml:space="preserve">${X(s)}</w:t></w:r>`,rico=h=>{let r='',m='';for(const p of h.split(/(<[^>]+>)/)){if(p==='<b>')m='<w:b/>';else if(p==='<i>')m='<w:i/>';else if(p[0]==='<')m='';else if(p)r+=run(p,m)}return r},par=(r,x='')=>`<w:p><w:pPr>${x}</w:pPr>${r}</w:p>`;
 const cel=(l,w,f)=>`<w:tc><w:tcPr><w:tcW w:w="${w}" w:type="dxa"/>${f?`<w:shd w:val="clear" w:color="auto" w:fill="${f}"/>`:''}</w:tcPr>${l.join('')}</w:tc>`,b=n=>`<w:${n} w:val="single" w:sz="6" w:space="0" w:color="1A1530"/>`;
 const T=`<w:tbl><w:tblPr><w:tblW w:w="9070" w:type="dxa"/><w:tblBorders>${['top','left','bottom','right','insideH','insideV'].map(b).join('')}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="110" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/><w:right w:w="110" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid><w:gridCol w:w="2270"/><w:gridCol w:w="6800"/></w:tblGrid>${d.linhas.map(([a,c,x])=>`<w:tr><w:trPr><w:cantSplit/></w:trPr>${cel([par(run(a,'<w:b/>'))],2270,'E3DBFD')}${cel([par(run(c,'<w:b/>')),par(run(x))],6800)}</w:tr>`).join('')}</w:tbl>`;
 const body=par(run('Minha metodologia','<w:b/><w:sz w:val="32"/>'),'<w:spacing w:after="200"/>')+T+par(run('Outra possibilidade: ','<w:b/>')+run(d.outro),'<w:spacing w:before="240" w:after="240"/>')+par(run('Para ler','<w:b/>'),'<w:spacing w:after="120"/>')+d.refs.map(h=>par(rico(h),'<w:spacing w:after="120"/>')).join('')+par(run('Feito em ondesubmeter.com.br. Confira a tabela com a sua orientação.','<w:sz w:val="18"/>'),'<w:spacing w:before="240"/>');
 const w='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"',H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',pk='http://schemas.openxmlformats.org/package/2006/',of='http://schemas.openxmlformats.org/officeDocument/2006/relationships/',ct='application/vnd.openxmlformats-officedocument.wordprocessingml.';
 return zip([['[Content_Types].xml',`${H}<Types xmlns="${pk}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="${ct}document.main+xml"/><Override PartName="/word/styles.xml" ContentType="${ct}styles+xml"/></Types>`],
  ['_rels/.rels',`${H}<Relationships xmlns="${pk}relationships"><Relationship Id="r1" Type="${of}officeDocument" Target="word/document.xml"/></Relationships>`],
  ['word/_rels/document.xml.rels',`${H}<Relationships xmlns="${pk}relationships"><Relationship Id="r1" Type="${of}styles" Target="styles.xml"/></Relationships>`],
  ['word/styles.xml',`${H}<w:styles ${w}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="pt-BR"/></w:rPr></w:rPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>`],
  ['word/document.xml',`${H}<w:document ${w}><w:body>${body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1418" w:right="1418" w:bottom="1134" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr></w:body></w:document>`]])}
raiz.Metodologia={P,DE,TIPOS,tipo,fila,proxima,tabela,word,ops,val,BANCA,REF};
if(typeof document==='undefined')return;

/* ---- tela ---- */
const $=i=>document.getElementById(i),log=$('mlog');if(!log)return;
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches,rolar={behavior:calmo?'auto':'smooth'};
let R={},H=[],at=null,aj=false,tm=0;
const guarda=()=>{try{localStorage.setItem('metodologia3',JSON.stringify({R,H}))}catch{}};
function balao(q,h,novo){const d=document.createElement('p');d.className=q;d.innerHTML=h;log.append(d);if(novo&&!calmo)d.classList.add('ch');log.scrollTop=log.scrollHeight}
const diz=(q,h)=>{if(!h)return;H.push([q,h]);balao(q,h,1)};
function desenha(){const fim=!proxima(R);$('mvaz').hidden=fim;$('mdoc').hidden=$('mbs').hidden=$('mtit').hidden=!fim;if(!fim)return;const d=tabela(R);
 $('mdoc').innerHTML='<table>'+d.linhas.map(([a,b,x])=>`<tr><th scope="row">${a}</th><td><b>${b}</b>${x}</td></tr>`).join('')+`</table><p><b>Outra possibilidade.</b> ${d.outro}</p><h3>Para ler</h3>`+d.refs.map(h=>`<p class="rf">${h}</p>`).join('');$('mdoc').scrollTop=0}
function barra(){const f=fila(R),ok=f.filter(k=>k in R).length,tt=tipo(R)?f.length:7;$('mbar').innerHTML='<i></i>'.repeat(tt);[...$('mbar').children].forEach((x,i)=>x.className=i<ok?'f':'');$('mbar').setAttribute('aria-label',`${ok} de ${tt} perguntas respondidas`)}
function botoes(l){$('mop').replaceChildren(...l.map(([t,s,f,c])=>{const b=document.createElement('button');b.type='button';if(c)b.className=c;b.innerHTML=s?`${t}<small>${s}</small>`:t;b.onclick=f;return b}));const p=$('mop').querySelector('.ns');if(p&&p.previousSibling){const q=document.createElement('i');q.className='qb';p.before(q)}log.scrollTop=log.scrollHeight}
function opcoes(){const p=DE[at],O=ops(p,R),fim=[];
 if(!aj)fim.push(['Não sei, me ajude','',()=>{aj=true;diz('eu','Não sei');bot([val(p.ajuda,R)],opcoes)},'ns']);
 if(fila(R).some(k=>k in R))fim.push(['Voltar','',volta,'ns']);
 if(!p.varias){botoes([...O.map(([v,t,s])=>[t,s,()=>responde(v,t)]),...fim]);return}
 const M=new Set();botoes([...O.map(([v,t,s],i)=>[t,s,()=>{const b=$('mop').children[i],on=!M.has(v);on?M.add(v):M.delete(v);b.setAttribute('aria-pressed',on);$('mop').querySelector('.vai').disabled=!M.size},'mu']),['Continuar','',()=>{const l=O.filter(o=>M.has(o[0]));if(l.length)responde(l.map(o=>o[0]),jun(l.map((o,i)=>i?o[1][0].toLowerCase()+o[1].slice(1):o[1])))},'vai'],...fim]);
 for(const b of $('mop').querySelectorAll('.mu'))b.setAttribute('aria-pressed',false);$('mop').querySelector('.vai').disabled=true}
const pede=k=>val(DE[k].q,R)+(DE[k].varias?' <b>Pode marcar mais de uma.</b>':'');
function bot(fs,depois){clearTimeout(tm);botoes([]);fs=fs.filter(Boolean);const pa=()=>{if(!fs.length){guarda();depois();return}const f=fs.shift();if(calmo){diz('bo',f);pa();return}
  balao('bo pt','<i></i><i></i><i></i>');tm=setTimeout(()=>{log.lastChild.remove();diz('bo',f);tm=setTimeout(pa,180)},Math.min(900,320+f.length*5))};pa()}
function pergunta(k,antes=[]){at=k;aj=false;bot([...antes,pede(k)],opcoes)}
function responde(v,t){const p=DE[at];R[at]=v;diz('eu',t);const f=p.fala?p.fala(v,R):'',k=proxima(R);barra();if(k)pergunta(k,[f]);else acaba([f])}
function volta(){const f=fila(R).filter(k=>k in R),k=f[f.length-1];if(!k)return;delete R[k];barra();desenha();diz('eu','Quero voltar');pergunta(k)}
function acaba(antes){at=null;const d=tabela(R);bot([...antes,'Descobrimos! A sua pesquisa combina com: <b>'+TIPOS[d.t].toLowerCase()+'</b>.','A tabela completa está '+(innerWidth>900?'ao lado':'aqui embaixo')+'. Leve para a sua orientação antes de decidir.'],()=>{desenha();final()})}
function final(){const b=BANCA[tipo(R)];botoes([...(innerWidth<901?[['Ver a tabela','',()=>$('met2').scrollIntoView(rolar)]]:[]),
  ['Treinar uma pergunta da banca','',()=>{diz('eu','Quero treinar uma pergunta da banca');bot(['A banca pode perguntar: “'+b[0]+'” Pense na sua resposta.'],()=>botoes([['Ver uma resposta possível','',()=>{diz('eu','Quero ver uma resposta possível');bot(['“'+b[1]+'”'],final)}]]))}],
  ['Quero me aprofundar','',()=>{diz('eu','Quero me aprofundar');bot(['O <a href="livro/checklist-da-metodologia.pdf" download="Checklist da metodologia - Onde Submeter.pdf">Checklist da metodologia</a> é gratuito e mostra item por item o que não pode faltar.','O <a href="https://go.hotmart.com/N109204945P?dp=1" target="_blank" rel="noopener">Metodologia lado a lado</a> (R$ 19,90) compara os métodos em tabelas e mostra textos prontos.'],final)}],
  ['Voltar','',volta,'ns'],['Começar de novo','',zera,'ns']])}
function zera(){clearTimeout(tm);R={};H=[];log.replaceChildren();guarda();comeca()}
function comeca(){barra();desenha();pergunta('fonte',['Oi! Respondendo a umas perguntas simples, você descobre qual metodologia combina com a sua pesquisa.'])}
const cru=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent};
$('mcop').onclick=async ev=>{const b=ev.currentTarget,d=tabela(R),cs='border:1px solid #1A1530;padding:6px 9px;vertical-align:top;text-align:left',h='<table style="border-collapse:collapse">'+d.linhas.map(([a,c,x])=>`<tr><th style="${cs};background:#E3DBFD">${a}</th><td style="${cs}"><b>${c}</b><br>${x}</td></tr>`).join('')+`</table><p><b>Outra possibilidade.</b> ${d.outro}</p><p><b>Para ler</b></p>`+d.refs.map(x=>`<p>${x}</p>`).join(''),t=d.linhas.map(([a,c,x])=>`${a}: ${c}. ${x}`).join('\n')+'\n\nOutra possibilidade. '+d.outro+'\n\nPara ler\n'+d.refs.map(cru).join('\n');let ok=true;
 try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([t],{type:'text/plain'})})])}catch{const f=v=>{v.preventDefault();v.clipboardData.setData('text/html',h);v.clipboardData.setData('text/plain',t)};document.addEventListener('copy',f);try{ok=document.execCommand('copy')}catch{ok=false}document.removeEventListener('copy',f)}
 b.textContent=ok?'Copiada':'Não deu para copiar';setTimeout(()=>b.textContent='Copiar a tabela',1800)};
$('mwd').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(word(tabela(R)),{type:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'}));a.download='Minha metodologia.docx';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000)};
/* a conversa comeca so quando a pagina e aberta */
let ja=false;const abre=()=>{if(ja||$('met').hidden)return;ja=true;let s=null;try{s=JSON.parse(localStorage.getItem('metodologia3'))}catch{}
 if(s&&s.R&&Object.keys(s.R).length&&Array.isArray(s.H)){R=s.R;H=s.H.slice(-60);for(const[q,h]of H)balao(q==='eu'?'eu':'bo',h);barra();desenha();const k=proxima(R);if(k)pergunta(k,['Você parou aqui.']);else final()}else comeca()};
new MutationObserver(abre).observe($('met'),{attributes:true,attributeFilter:['hidden']});abre();
})(typeof window==='undefined'?module.exports:window);
