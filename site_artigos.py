"""Paginas fixas do site: Sobre, Fale conosco, Artigos, mapa do site e robots.txt.

gerar_site.py chama paginas() e grava tudo em docs/. Artigo novo: acrescente em ARTIGOS,
com a ilustracao (1200 px de largura, .webp) em docs/artigos/img/, e atualize a data.
"""
import html
import json
import re

URL = "https://ondesubmeter.com.br/"
MAIL = "ondesubmeter@gmail.com"
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()

LOGO = ('<svg viewBox="0 0 100 130" aria-hidden="true"><path d="M50 127C40 105 5 84 5 49A45 45 0 0 1 95 49C95 84 60 105 50 127Z" fill="#B8A6F5"/>'
        '<path d="M31 21H56L70 35V76H31Z" fill="#1A1530"/><path d="M56 21V35H70Z" fill="#FF7A45"/>'
        '<path d="M39 47H62M39 56H62M39 65H53" stroke="#B8A6F5" stroke-width="4"/></svg>')

CSS = """
@font-face{font-family:'Young Serif';font-display:swap;src:url(/fontes/young-serif-latin-400-normal.woff2)}
@font-face{font-family:'Instrument Sans';font-display:swap;font-weight:400;src:url(/fontes/instrument-sans-latin-400-normal.woff2)}
@font-face{font-family:'Instrument Sans';font-display:swap;font-weight:600;src:url(/fontes/instrument-sans-latin-600-normal.woff2)}
:root{color-scheme:light dark;--ink:light-dark(#1A1530,#F3EFFF);--papel:light-dark(#FCFBFF,#2E2650);--linha:light-dark(#1A1530,#B8A6F5);--claro:light-dark(#E3DBFD,#3A3163)}*{box-sizing:border-box}
body{margin:0;background:light-dark(#B8A6F5,#1A1530);color:var(--ink);font:18px/1.65 'Instrument Sans',system-ui,sans-serif;padding:26px 16px 48px}
.capa{max-width:920px;margin:auto;background:#1A1530;border-radius:18px;padding:16px 18px 18px;box-shadow:12px 14px 0 light-dark(#8A70DE,#0E0A1E)}
header{display:flex;flex-wrap:wrap;align-items:center;gap:2px 22px;margin:0 4px 12px}header a{color:#fff;text-decoration:none;font-size:15px;line-height:40px}header a:hover,header [aria-current]{text-decoration:underline #FF7A45 3px;text-underline-offset:7px}
header .m{font:400 21px/40px 'Young Serif',serif;display:flex;align-items:center;gap:10px;margin-right:auto}header .m:hover{text-decoration:none}header svg{width:26px}
main{background:var(--papel);border-radius:8px;padding:clamp(22px,6vw,56px)}main>*{max-width:66ch}main>.l,main>figure,main>ul.c{max-width:none}
h1,h2,h3{font-family:'Young Serif',serif;font-weight:400;line-height:1.18;margin:0;text-wrap:balance}h1{font-size:clamp(32px,6vw,46px)}h2{font-size:26px;margin:38px 0 10px}h3{font-size:20px}p{margin:0 0 16px}
main a{color:inherit;text-underline-offset:3px;overflow-wrap:anywhere}:focus-visible{outline:3px solid #FF7A45;outline-offset:3px}
.d{font-size:15px;opacity:.8;margin:12px 0 22px}.ld{font-size:20px;line-height:1.5;margin-top:14px}figure{margin:0 0 26px}figure img{display:block;width:100%;height:auto;border:3px solid var(--linha);border-radius:12px}
main ul:not(.c),main ol{padding-left:22px;margin:0 0 16px}main li{margin-bottom:6px}
.ex{background:var(--claro);border:3px solid var(--linha);border-radius:12px;padding:18px 22px;margin:0 0 18px}.ex>:last-child{margin:0}.ex b{display:block}
.t{overflow-x:auto;margin:0 0 20px}table{border-collapse:collapse;width:100%;font-size:16px;line-height:1.45}th,td{text-align:left;vertical-align:top;border:2px solid var(--linha);padding:10px 12px}th{background:var(--claro)}
.bt{display:inline-block;background:#FF7A45;color:#1A1530!important;border:3px solid #1A1530;border-radius:10px;font-weight:600;text-decoration:none;padding:9px 20px;margin:0 8px 10px 0}.bt:hover{background:#FFC15E}
.f{font-size:15px;line-height:1.5}ul.c{list-style:none;padding:0;margin:26px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:22px}ul.c li{margin:0}ul.c a{display:block;height:100%;text-decoration:none;border:3px solid var(--linha);border-radius:14px;overflow:hidden;background:var(--claro)}ul.c a:hover h2{text-decoration:underline #FF7A45 3px;text-underline-offset:5px}ul.c img{display:block;width:100%;height:auto;border-bottom:3px solid var(--linha)}ul.c div{padding:16px 18px 18px}ul.c :is(h2,h3){font-size:21px;margin:0 0 6px}ul.c p{font-size:16px;line-height:1.45;margin:0}
footer{color:#fff;font-size:15px;padding:14px 4px 0;display:flex;flex-wrap:wrap;gap:4px 20px}footer a{color:#fff;line-height:32px}
@media(max-width:560px){header{gap:0 18px}header .m{flex-basis:100%}body{font-size:17px}table,tbody,tr,td,tr>th:first-child{display:block}table{font-size:16px}tr:first-child{display:none}tr{border:2px solid var(--linha);border-radius:10px;margin:0 0 12px;overflow:hidden}th,td{border:0;padding:8px 14px}tr>:first-child{background:var(--claro);font-weight:600}td[data-l]:not(:first-child)::before{content:attr(data-l) ": ";font-weight:600}.ex{padding:16px}}
"""

# (endereco, titulo, resumo, ilustracao, texto alternativo, texto)
ARTIGOS = [
("como-ler-uma-chamada-de-artigos", "Como ler uma chamada de artigos antes de enviar",
 "O que procurar no texto da chamada para não perder tempo com a revista errada.",
 "chamada", "Ilustração de um megafone ao lado de um cartaz de chamada aberta",
 """<p class="ld">Boa parte dos artigos que voltam sem avaliação esbarra em algo que a chamada já dizia. Uma leitura atenta, de uns vinte minutos, evita semanas de espera por uma recusa previsível.</p>
<h2>Comece pela ementa</h2><p>A ementa é o parágrafo que explica o tema e as perguntas que a organização quer discutir. Copie as palavras que se repetem nela. Se duas ou três já aparecem no seu título ou no seu resumo, o artigo tem chance de conversar com o dossiê. Quando nenhuma aparece, o esforço de adaptação costuma ser maior do que escrever para outra revista.</p>
<div class="ex"><b>Um exemplo inventado</b><p>A ementa pede estudos sobre “leitura, infância e biblioteca”. O seu artigo analisa cartas de leitoras adultas de uma revista dos anos 1950. O assunto geral é a leitura, mas faltam a infância e a biblioteca. Melhor guardar o texto para uma chamada sobre imprensa ou história das mulheres.</p></div>
<h2>Vá até os últimos parágrafos</h2><p>É ali que as revistas costumam colocar as exigências que eliminam. Procure por quatro delas:</p>
<ul><li><strong>Titulação.</strong> Algumas só aceitam autoria de doutores, ou pedem que um doutor assine junto.</li><li><strong>Tamanho.</strong> O limite pode vir em páginas, palavras ou caracteres, com ou sem as referências.</li><li><strong>Ineditismo.</strong> Trabalho que saiu em anais de congresso nem sempre é aceito. Se for o seu caso, avise no envio e diga o que mudou.</li><li><strong>Prazo e canal.</strong> Confira se o envio é pelo sistema da revista ou por e-mail, e até que horas do último dia.</li></ul>
<h2>Abra os dois últimos números</h2><p>O texto de apresentação de uma revista é amplo, e quase tudo parece caber nele. O sumário mostra o que ela publica de verdade. Leia os títulos dos dois últimos números e escolha um artigo parecido com o seu para ver como a introdução foi escrita, quantas fontes aparecem e de que tamanho são as seções.</p>
<h2>Antes de apertar o botão</h2><p>Tire o seu nome do arquivo, inclusive das propriedades do documento, porque muitas revistas avaliam sem saber quem escreveu. Depois, confira as referências uma por uma. O nosso <a href="/#abnt">verificador ABNT</a> corrige a forma e aponta em vermelho o que falta.</p>
<p>Um último cuidado: o mesmo artigo só pode estar em uma revista de cada vez. Se a resposta demorar, escreva à editoria antes de procurar outra.</p>
<p><a class="bt" href="/">Ver as chamadas abertas</a></p>"""),
("dossie-chamada-geral-ou-fluxo-continuo", "Dossiê, chamada geral ou fluxo contínuo: o que muda no envio",
 "Três formas de receber artigos, com vantagens e riscos diferentes para quem envia.",
 "fluxo", "Ilustração de uma caixa de correio com a placa aberto o ano inteiro",
 """<p class="ld">As revistas recebem textos de maneiras diferentes, e a escolha entre elas muda o seu calendário. Vale decidir isso antes de formatar a primeira página.</p>
<div class="t"><table><tr><th></th><th>Dossiê temático</th><th>Chamada geral</th><th>Fluxo contínuo</th></tr><tr><th>Tema</th><td>Definido pela organização</td><td>Livre, dentro do escopo</td><td>Livre, dentro do escopo</td></tr><tr><th>Prazo</th><td>Uma data fixa</td><td>Uma data, ligada à próxima edição</td><td>Não há</td></tr><tr><th>Combina com</th><td>Texto que já trata do assunto</td><td>Texto pronto, sem dossiê à vista</td><td>Texto que ainda pede uma revisão calma</td></tr><tr><th>Cuidado</th><td>Pouco espaço para o que só encosta no tema</td><td>A fila pode passar para o número seguinte</td><td>O envio vai ficando para depois</td></tr></table></div>
<h2>Quando o dossiê compensa</h2><p>Um dossiê reúne, em parte de uma edição, artigos sobre o mesmo assunto. Quem estuda aquele tema tende a ler vários de uma vez, e isso ajuda o seu a ser encontrado. A organização também costuma conhecer bem a bibliografia, o que rende pareceres mais específicos. O preço é a data: se o texto ainda está em rascunho a três semanas do fim, talvez seja melhor esperar o próximo.</p>
<h2>Quando a chamada geral resolve</h2><p>Ela serve a quem terminou um artigo e não encontrou um dossiê próximo. Leia o escopo com calma, já que o tema é livre só até onde ele vai. Uma revista de História da Educação aceita muitos assuntos, e ainda assim devolve um texto que não trate de educação.</p>
<h2>O lado perigoso de não ter prazo</h2><p>No fluxo contínuo, a revista recebe artigos o ano inteiro. Algumas também publicam assim, e cada texto entra no ar quando fica pronto. Como nada obriga você a enviar neste mês, é comum que o arquivo passe o semestre parado.</p>
<div class="ex"><b>O que ajuda</b><p>Marque uma data sua, com dia e hora, e conte a alguém. Antes, escreva à revista e pergunte em quanto tempo ela costuma responder. Se você precisa do artigo aceito para uma seleção, essa resposta pesa mais do que a ausência de prazo.</p></div>
<h2>Onde isso aparece no site</h2><p>Nas nossas fichas, as chamadas com data ficam em ordem, da mais próxima à mais distante. As revistas que recebem o ano todo aparecem com a indicação “Fluxo contínuo”. Você pode salvar as fichas que interessam, e elas ficam guardadas no seu navegador.</p>
<p><a class="bt" href="/">Procurar uma revista</a></p>"""),
("qualis-ainda-serve", "O Qualis ainda serve para escolher uma revista?",
 "O que mudou na avaliação da Capes e o que olhar no lugar da letra e do número.",
 "qualis", "Ilustração de uma caixa com fichas A1, A2, B1 e B2 ao lado de um artigo",
 """<p class="ld">Durante anos, a pergunta mais comum antes de um envio foi “qual é o Qualis?”. A classificação continua circulando em editais, embora a Capes tenha mudado a forma de avaliar.</p>
<h2>Para que ele foi criado</h2><p>O Qualis Periódicos classificava as revistas em que docentes e estudantes de pós-graduação publicavam. Servia para avaliar os programas. Como a lista era pública e fácil de consultar, autoras e autores passaram a usá-la para decidir onde publicar, e muitos editais a adotaram como critério.</p>
<h2>O que mudou</h2><p>No ciclo de 2025 a 2028, a avaliação passa a olhar os artigos. Nas palavras de Antonio Gomes de Souza Filho, diretor de Avaliação da Capes, “não teremos mais aquela lista de periódicos” (Schmidt, 2024, n.p.). A última classificação, referente a 2021 a 2024, continua disponível e ainda é pedida em seleções e concursos.</p>
<div class="ex"><b>Se um edital pedir o Qualis</b><p>Veja de qual período e de qual área. A mesma revista pode ter tido classificações diferentes ao longo dos anos. Quando o edital não disser, pergunte por escrito e guarde a resposta.</p></div>
<h2>O que olhar agora</h2><p>A letra e o número nunca disseram se a revista combinava com o seu texto. Quatro perguntas ajudam mais:</p>
<ul><li>O escopo inclui o seu tema, e os últimos números confirmam isso?</li><li>A revista explica como avalia o que recebe e quem compõe a equipe editorial?</li><li>Em que bases ela está indexada, e o que a biblioteca da sua universidade diz dessas bases?</li><li>As edições saem em dia, com os artigos disponíveis para leitura?</li></ul>
<h2>Desconfie da pressa</h2><p>Mensagens que oferecem publicação em poucos dias, com taxa e elogios ao seu trabalho, pedem cuidado. Ter ISSN também não garante qualidade, porque esse número só identifica a revista. Na dúvida, leve o endereço do site à biblioteca ou a quem orienta você.</p>
<p>Por isso as nossas fichas trazem o Qualis quando ele existe, e trazem também o link da revista. A decisão fica melhor quando você abre as duas coisas.</p>
<h2>Fonte</h2><p class="f">SCHMIDT, Sarah. Qualis-periódicos será substituído por classificação com foco nos artigos. <strong>Pesquisa Fapesp</strong>, São Paulo, 26 out. 2024. Disponível em: <a href="https://revistapesquisa.fapesp.br/qualis-periodicos-sera-substituido-por-classificacao-com-foco-nos-artigos/">revistapesquisa.fapesp.br</a>. Acesso em: 26 dez. 2026.</p>"""),
("citacao-direta-parafrase-e-apud", "Citação direta, paráfrase e apud, com exemplos",
 "Como contar a ideia de outra pessoa sem copiar e sem perder a fonte.",
 "parafrase", "Ilustração de um texto lido, um livro fechado e um texto novo",
 """<p class="ld">Citar é mostrar de onde veio uma ideia. A norma da ABNT prevê formas diferentes para isso, e a dúvida costuma aparecer na hora de passar da leitura para a página.</p>
<h2>Citação direta</h2><p>É a “transcrição textual de parte da obra do autor consultado” (ABNT, 2023, p. 1). As palavras são copiadas como estão, com autoria, ano e página. Até três linhas, a citação fica no parágrafo, entre aspas duplas. Com mais de três, vai para um bloco separado, com recuo, letra menor e sem aspas.</p>
<h2>Paráfrase</h2><p>A norma a chama de citação indireta, um “texto baseado na obra do autor consultado” (ABNT, 2023, p. 2). A redação é sua, e a ideia continua sendo de quem escreveu. Trocar algumas palavras por sinônimos e manter a frase no lugar ainda é cópia, mesmo com a fonte indicada.</p>
<div class="ex"><b>O texto lido (inventado para o exemplo)</b><p>“A biblioteca da escola só se torna um lugar de leitura quando os estudantes podem escolher os livros que levam para casa” (Lima, 2020, p. 31).</p><b>Parece paráfrase, mas ainda é cópia</b><p>A biblioteca escolar apenas vira um espaço de leitura quando os alunos podem escolher as obras que levam para casa (Lima, 2020).</p><b>Agora, sim</b><p>Para Lima (2020), poder escolher o que vai na mochila é a condição para que a biblioteca da escola funcione como lugar de leitura.</p></div>
<p>Um jeito que funciona: leia o trecho, feche o livro e explique a ideia em voz alta. Escreva o que você disse. Só então abra de novo, para conferir se o sentido ficou fiel.</p>
<h2>Apud</h2><p>A palavra latina avisa que você cita um texto que leu dentro de outro. Suponha que Rocha, em 2020, transcreva uma frase de Lima, de 1998, e que você só tenha o livro de Rocha. A chamada fica assim: Lima (1998 <em>apud</em> Rocha, 2020, p. 45). Na lista de referências entra Rocha, a obra que você abriu. Se o livro de Lima estiver na biblioteca, prefira ir até ele.</p>
<h2>O descuido que vira plágio</h2><p>Muitos casos começam no caderno. Uma frase é anotada sem aspas em março e, em outubro, parece lembrança sua. Quem lê o capítulo não tem como saber da distração. Ponha aspas em tudo o que copiar, com a página ao lado, no mesmo minuto.</p>
<p>O <a href="/livro/dicionario-da-vida-academica.pdf">Dicionário da vida acadêmica</a>, gratuito, traz mais exemplos desses e de outros termos. Para a lista de referências, use o <a href="/#abnt">verificador ABNT</a>.</p>
<h2>Fonte</h2><p class="f">ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <strong>NBR 10520</strong>: informação e documentação: citações em documentos: apresentação. Rio de Janeiro: ABNT, 2023.</p>"""),
("como-classificar-a-pesquisa-na-metodologia", "Como classificar a pesquisa na metodologia",
 "Natureza, abordagem, objetivos e procedimentos, com frases para adaptar.",
 "metodologia", "Ilustração do verbete metodologia do Dicionário da vida acadêmica",
 """<p class="ld">Básica, qualitativa, descritiva, documental. Os manuais pedem que você classifique a pesquisa, e a lista de nomes assusta mais do que deveria. Cada nome responde a uma pergunta diferente sobre o mesmo trabalho.</p>
<h2>Natureza: para que serve</h2><p>A pesquisa básica quer compreender melhor um assunto, sem prometer uso imediato. A aplicada quer resolver um problema de um lugar ou de um grupo, e é frequente nos mestrados profissionais. O erro comum é marcar “aplicada” porque o tema é útil. Só cabe esse nome quando o trabalho entrega uma solução.</p>
<h2>Abordagem: como responde</h2><p>A qualitativa interpreta sentidos e modos de viver, com menos casos vistos de perto. A quantitativa mede e compara, com cuidado na amostra. Na mista, as duas têm função, e o texto explica o que cada uma acrescentou. Uma tabela no meio do capítulo não transforma a pesquisa em quantitativa.</p>
<h2>Objetivos: até onde vai</h2><div class="t"><table><tr><th>Tipo</th><th>O que faz</th><th>Verbos que combinam</th></tr><tr><td>Exploratória</td><td>Mapeia um tema pouco estudado</td><td>levantar, identificar, mapear, conhecer</td></tr><tr><td>Descritiva</td><td>Mostra com cuidado como algo é ou foi</td><td>descrever, caracterizar, comparar, registrar</td></tr><tr><td>Explicativa</td><td>Procura saber por que algo acontece</td><td>explicar, analisar as causas, verificar a relação</td></tr></table></div><p>Olhe o verbo do seu objetivo geral. Se ele promete explicar e o capítulo só descreve, um dos dois precisa mudar.</p>
<h2>Procedimentos: com que material</h2><p>A pesquisa bibliográfica analisa livros, artigos e teses sobre o assunto. A documental trabalha com cartas, atas, jornais e outros materiais que ainda não receberam tratamento de pesquisa. Há também a de campo, o levantamento por questionário e o estudo de caso. Marque mais de um só quando cada um trouxer material para a análise.</p>
<div class="ex"><b>Um parágrafo pronto para adaptar</b><p>Quanto à natureza, esta pesquisa é básica, pois busca compreender como as leitoras descreviam a escola. A abordagem é qualitativa, porque o interesse está nos sentidos que elas dão ao tema. Quanto aos objetivos, é descritiva, uma vez que procura caracterizar os pedidos feitos nas cartas. Trata-se de uma pesquisa documental, realizada com o acervo da biblioteca municipal.</p></div>
<h2>Se ainda houver dúvida</h2><p>A ferramenta <a href="/#metodologia">Descubra a metodologia da sua pesquisa</a> faz perguntas simples e monta uma tabela com as respostas. O <a href="/livro/checklist-da-metodologia.pdf">Checklist da metodologia</a>, gratuito, percorre 16 itens, com espaço para escrever. Os nomes variam de um manual para outro, então confira quais o seu curso adota e cite o autor em que você se apoiou.</p>"""),
("entrevista-da-selecao-de-mestrado", "Entrevista da seleção de mestrado: como montar uma fala de cinco minutos",
 "Um roteiro em quatro partes para apresentar o projeto sem ler e sem se perder.",
 "banca", "Ilustração de uma mesa de banca com papéis e copos",
 """<p class="ld">Muitas entrevistas começam com um pedido: apresente o seu projeto. Os minutos seguintes orientam as perguntas da banca, e por isso compensa prepará-los com antecedência.</p>
<h2>Leia o edital antes de escrever a fala</h2><p>Procure as palavras “entrevista” e “arguição”. O edital diz quanto tempo você terá, o que será avaliado e o que pode levar. Na seleção de História da UFG de 2026, por exemplo, a apresentação dura de 5 a 10 minutos, e ler um texto pronto leva a nota zero. Na Faculdade de Letras da UFRJ, a fala vai de 5 a 8 minutos.</p>
<h2>As quatro partes</h2><div class="t"><table><tr><th>Parte</th><th>Tempo</th><th>O que dizer</th></tr><tr><td>De onde vem</td><td>1 minuto</td><td>Quem você é, em duas frases, e como chegou ao tema</td></tr><tr><td>A pergunta</td><td>1 minuto</td><td>O problema em uma frase e o recorte: quem, onde e quando</td></tr><tr><td>Como vai fazer</td><td>2 minutos</td><td>O material, os passos e o conceito que ajuda a analisar</td></tr><tr><td>Por que aqui</td><td>1 minuto</td><td>A ligação com a linha de pesquisa e o que você espera descobrir</td></tr></table></div><p>Com três minutos, corte a primeira parte para uma frase. Com dez, dobre o tempo de “Como vai fazer”, que é a que mais rende perguntas.</p>
<div class="ex"><b>Como soa em voz alta (pesquisa inventada)</b><p>“Quero saber o que essas leitoras diziam sobre a escola nas cartas publicadas entre 1950 e 1959. Os estudos que encontrei olham para os artigos da revista. As cartas ficaram de lado. São cerca de 120, na biblioteca estadual. Vou fotografar, registrar data, cidade e assunto, e separar as que tratam de escola.”</p></div>
<h2>Prepare-se para o que vem depois</h2><p>Algumas perguntas se repetem de uma seleção para outra: por que este programa, o que já existe sobre o tema, como você vai conciliar o curso com o trabalho. Escreva respostas curtas e diga em voz alta. Diante de algo que você não sabe, admita e mostre como procuraria. Uma resposta inventada com termos difíceis costuma pesar mais contra você.</p>
<h2>Se for pela internet</h2><p>Teste a câmera e o microfone no programa que será usado e tenha uma segunda conexão, como a do celular. Leia no edital o que acontece se a chamada cair, porque a regra muda muito de um programa para outro.</p>
<p>O livro <a href="/livro/diante-da-banca-de-selecao.pdf">Diante da banca, de seleção</a>, gratuito, reúne 31 perguntas com exemplos de resposta fraca e de resposta que sustenta o projeto.</p>
<h2>De onde vêm as regras citadas</h2><p class="f">Editais de seleção de 2026 do Programa de Pós-Graduação em História da UFG e da Faculdade de Letras da UFRJ, lidos em 28 dez. 2026. As referências completas estão no livro. Confira sempre o edital da sua seleção.</p>"""),
("como-escolher-quem-vai-orientar", "Como escolher quem vai orientar a sua pesquisa",
 "O que observar antes do primeiro e-mail, o que perguntar e o que combinar depois.",
 "orientacao", "Ilustração do verbete orientação do Dicionário da vida acadêmica",
 """<p class="ld">A orientação dura anos, e a escolha muitas vezes é feita em uma tarde, pelo nome mais conhecido da lista. Algumas verificações simples ajudam a decidir melhor.</p>
<h2>Primeiro, o seu tema e o seu jeito</h2><p>Escreva o tema em duas frases, dizendo o que você quer descobrir e com que material. Sem isso, qualquer pessoa parece servir. Depois, lembre de um trabalho que deu certo e de outro que travou. Há quem renda com prazos curtos e encontros frequentes, e há quem precise de espaço. Saber de que ajuda você precisa muda a conversa.</p>
<h2>Leia antes de escrever</h2><p>Escolha um artigo recente de cada nome e anote uma ideia que serviu e uma dúvida. A leitura mostra como a pessoa pensa, e a dúvida costuma virar a melhor frase do primeiro e-mail. No Lattes, veja os temas dos últimos cinco anos e quantas orientações estão em andamento.</p>
<div class="ex"><b>Um primeiro e-mail para adaptar</b><p>Prezada professora [nome], meu nome é [nome], sou formada em [curso] e quero pesquisar [tema em uma frase]. Li o seu artigo [título] e fiquei com uma dúvida sobre [ponto]. Acho que o meu material, [qual], pode conversar com ele. A senhora tem vaga para a seleção de [ano]? Se for possível, gostaria de uma conversa de vinte minutos.</p></div><p>Anexe só uma página, com tema, pergunta, material e duas leituras. E escreva uma mensagem para cada pessoa, porque o texto igual enviado a cinco docentes se reconhece de longe.</p>
<h2>Converse com quem já foi orientado</h2><p>Pergunte por fatos. “Ela responde rápido?” rende menos do que “como foi da última vez?”. Se alguém disser que a pessoa é exigente, peça um exemplo: devolver um capítulo três vezes, com comentários, pode ser justamente o que você procura.</p>
<h2>Combine as regras no primeiro mês</h2><p>Quem vai marcar os encontros, quantos dias antes o texto deve chegar, em quanto tempo volta e por qual canal vocês tiram dúvidas. Trate também de autoria, antes que exista um artigo para assinar. Ao fim da conversa, mande um e-mail com o que ficou combinado.</p>
<div class="t"><table><tr><th>Cabe a quem orienta</th><th>Cabe a quem é orientado</th></tr><tr><td>Reservar tempo para tratar do trabalho</td><td>Marcar reuniões com antecedência</td></tr><tr><td>Devolver os textos no prazo, com comentários úteis</td><td>Entregar o texto revisado</td></tr><tr><td>Explicar o que espera, desde o começo</td><td>Ler o regimento e os editais</td></tr><tr><td>Ouvir opiniões diferentes</td><td>Avisar quando não der para cumprir um prazo</td></tr></table></div>
<p>O livro <a href="/livro/quem-vai-me-orientar.pdf">Quem vai me orientar?</a>, gratuito, traz fichas para comparar os nomes, um teste e um acordo para preencher em dupla. As fontes desta divisão de tarefas estão nele.</p>"""),
("qualificacao-para-que-serve", "Exame de qualificação: para que serve e o que entregar",
 "O que muda de um programa para outro e como aproveitar a leitura da banca.",
 "qualificacao", "Ilustração de uma mesa de banca com uma folha escrita Qualificação",
 """<p class="ld">A qualificação é a banca que lê o trabalho pela metade. Ela pode reprovar, e por isso assusta. Também é a única que chega a tempo de mudar alguma coisa.</p>
<h2>Cada programa tem a sua regra</h2><p>Lemos normas de programas e universidades brasileiras em dezembro de 2026, e as diferenças são grandes. Alguns exemplos:</p>
<div class="t"><table><tr><th>Curso</th><th>Quando</th><th>O que se entrega</th></tr><tr><td>História, UnB</td><td>Mestrado: até o começo do 3º período</td><td>Sumário comentado e projeto; no doutorado, um capítulo pronto</td></tr><tr><td>Letras e Cultura, UCS</td><td>Até o 12º mês no mestrado e o 24º no doutorado</td><td>Introdução e um capítulo; dois no doutorado</td></tr><tr><td>Estudo de Linguagens, Uneb</td><td>4º semestre no mestrado e 5º no doutorado</td><td>Introdução, dois capítulos e plano</td></tr><tr><td>Teoria Literária, Unicamp</td><td>Mestrado: até seis meses antes da defesa</td><td>Redação preliminar da dissertação</td></tr></table></div><p>Procure “qualificação” no regulamento do seu curso e anote o mês-limite, o número de páginas e quantos dias antes o texto deve chegar à banca. O que não estiver escrito, pergunte à secretaria por e-mail.</p>
<h2>Quando marcar</h2><p>Cedo demais, não há o que discutir. Tarde demais, a banca sugere e não sobra tempo de fazer. Um bom sinal é ter um capítulo que outra pessoa consiga ler sem a sua ajuda, de preferência o de análise, porque é nele que o método aparece.</p>
<h2>Leve perguntas</h2><p>A sessão rende mais quando você diz onde está a dúvida. Uma carta de abertura, de uma página, pode contar em que ponto a pesquisa está e o que você quer discutir.</p>
<div class="ex"><b>Como dizer “ainda não sei” (exemplo inventado)</b><p>“Ainda não decidi. Tenho duas saídas: separar as cartas por ano ou por assunto. Estou mais para o assunto. O que a senhora faria?”</p></div>
<p>A frase admite a dúvida e mostra o que você já pensou. “Vou ver isso depois” encerra a conversa sem aproveitar quem leu o texto.</p>
<h2>Depois da banca</h2><p>Peça a alguém para anotar, já que quem está sendo avaliado escuta só uma parte. No dia seguinte, separe o que é exigência do que é sugestão e decida com a orientação. Quando duas pessoas pedem coisas contrárias, escolha a que cabe no prazo e registre o motivo.</p>
<p>O livro <a href="/livro/diante-da-banca-de-qualificacao.pdf">Diante da banca, de qualificação</a>, gratuito, tem 40 perguntas comentadas, modelos de carta e de cronograma, e a lista das normas consultadas.</p>"""),
]
DATA = "2026-12-28"

SOBRE = """<h1>Sobre o Onde Submeter</h1>
<p class="ld">O Onde Submeter é um projeto independente que reúne chamadas abertas de revistas acadêmicas de Humanas em um só lugar, com prazo, exigência de titulação e link.</p>
<h2>Por que ele existe</h2><p>As chamadas ficam espalhadas pelos sites dos periódicos, e muita gente só descobre uma depois que o prazo passou. Aqui, cada uma vira uma ficha que pode ser filtrada por área, Qualis e data. O projeto é feito de pesquisadores para pesquisadores, e consultar as chamadas é gratuito, sem cadastro.</p>
<h2>Como as chamadas são escolhidas</h2><p>Procuramos revistas acadêmicas que aceitem trabalhos de Humanas e buscamos o prazo e as condições nas páginas delas. Quando um dado não aparece, a ficha avisa. E cada ficha leva você à página da revista. As chamadas vencidas saem da lista todos os dias.</p><p>Não recebemos pagamento das revistas para divulgar uma chamada, nem participamos da avaliação dos artigos. As datas podem mudar depois da publicação, então confira a página da revista antes de enviar.</p>
<h2>O que mais você encontra</h2><ul><li><a href="/artigos/">Artigos</a> sobre publicação, escrita e vida na pós-graduação.</li><li>Um <a href="/#abnt">verificador de referências</a> pelas regras da ABNT e uma ferramenta para <a href="/#metodologia">descobrir a metodologia da pesquisa</a>.</li><li>Oito <a href="/#guias">livros gratuitos</a> em PDF.</li><li>Dicas e avisos de prazo no Instagram, em <a href="https://www.instagram.com/ondesubmeter/">@ondesubmeter</a>.</li></ul>
<h2>Como o projeto se mantém</h2><p>Vendemos cinco guias ilustrados, pela Hotmart, e o site pode exibir anúncios do Google. Nenhum dos dois influencia as chamadas divulgadas. A página de <a href="/privacidade.html">privacidade</a> explica como funcionam os cookies dos anúncios.</p>
<h2>Erros e correções</h2><p>Se você encontrar um prazo errado, um link quebrado ou uma informação desatualizada, escreva para nós. A correção é feita na própria ficha.</p>
<p><a class="bt" href="/contato.html">Fale conosco</a><a class="bt" href="/">Ver as chamadas</a></p>"""

CONTATO = """<h1>Fale conosco</h1>
<p class="ld">Escreva para <a href="mailto:ondesubmeter@gmail.com">ondesubmeter@gmail.com</a> ou mande mensagem no Instagram, em <a href="https://www.instagram.com/ondesubmeter/">@ondesubmeter</a>.</p>
<h2>Quer divulgar uma chamada?</h2><p>A divulgação é gratuita. Mande o link da chamada na página da revista, o prazo de envio e a titulação exigida. Se houver ementa, inclua também. O site divulga só chamadas de Humanas ou abertas a elas.</p><p><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Divulgar%20uma%20chamada">Enviar uma chamada</a></p>
<h2>Encontrou um erro?</h2><p>Diga o nome da revista e o que está errado, com o link em que você viu a informação certa. O mesmo vale para os livros e os artigos do site: conte em que página está o problema.</p><p><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Corre%C3%A7%C3%A3o%20no%20site">Avisar de um erro</a></p>
<h2>Comprou um guia?</h2><p>O pagamento e a entrega são feitos pela Hotmart, que também cuida do reembolso, com prazo de 7 dias. Para dúvidas sobre o conteúdo do guia, fale conosco pelo e-mail.</p>
<h2>O que não conseguimos fazer</h2><p>Não representamos as revistas. Dúvidas sobre o andamento de uma submissão, aceite ou parecer devem ir à equipe editorial de cada uma, pelo contato que aparece no site dela. Também não avaliamos nem corrigimos artigos.</p>
<h2>Seus dados</h2><p>Usamos o seu e-mail apenas para responder à mensagem. Os detalhes estão na página de <a href="/privacidade.html">privacidade</a>.</p>"""


def _menu(atual):
    itens = (("/", "Chamadas"), ("/artigos/", "Artigos"), ("/sobre.html", "Sobre"), ("/contato.html", "Fale conosco"))
    aqui = ' aria-current="page"'
    return "".join(f'<a href="{e}"{aqui if e == atual else ""}>{n}</a>' for e, n in itens)


def _rotulos(texto):
    """No celular cada linha da tabela vira um bloco: a celula leva o nome da coluna."""
    def tabela(m):
        linhas = re.findall(r"<tr>.*?</tr>", m[0])
        nomes = re.findall(r"<th>(.*?)</th>", linhas[0])
        def linha(l):
            n = iter(nomes)
            return re.sub(r"<(th|td)>", lambda c: f'<{c[1]} data-l="{next(n)}">', l)
        return "<table>" + linhas[0] + "".join(map(linha, linhas[1:])) + "</table>"
    return re.sub(r"<table>.*?</table>", tabela, texto, flags=re.S)


def _pagina(caminho, titulo, resumo, corpo, atual, imagem="capa.png", dados=None):
    e = html.escape
    ld = f'\n<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False)}</script>' if dados else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)} | Onde Submeter</title>
<meta name="description" content="{e(resumo)}">
<link rel="canonical" href="{URL}{caminho}"><link rel="icon" href="/icone.svg" type="image/svg+xml">
<meta property="og:type" content="{'article' if dados else 'website'}"><meta property="og:url" content="{URL}{caminho}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(resumo)}"><meta property="og:image" content="{URL}{imagem}"><meta name="twitter:card" content="summary_large_image">{ld}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7957388668655623"
     crossorigin="anonymous"></script>
<style>{CSS}</style></head><body><div class="capa"><header><a class="m" href="/">{LOGO}Onde Submeter</a>{_menu(atual)}</header>
<main>{_rotulos(corpo)}</main>
<footer><a href="/">Chamadas abertas</a><a href="/artigos/">Artigos</a><a href="/sobre.html">Sobre</a><a href="/contato.html">Fale conosco</a><a href="/privacidade.html">Privacidade</a><a href="https://www.instagram.com/ondesubmeter/">Instagram</a></footer></div></body></html>
"""


def _cartao(a, nivel="h2"):
    return (f'<li><a href="/artigos/{a[0]}.html"><img src="/artigos/img/{a[3]}.webp" width="1200" height="570" loading="lazy" alt="">'
            f'<div><{nivel}>{a[1]}</{nivel}><p>{a[2]}</p></div></a></li>')


def cartoes(n=4):
    """Cartoes que aparecem na pagina inicial."""
    return "".join(_cartao(a, "h3") for a in ARTIGOS[:n])


def paginas(saida, hoje):
    a, m, d = DATA.split("-")
    data = f"{int(d)} de {MESES[int(m) - 1]} de {a}"
    feitas = {"": hoje.isoformat(), "sobre.html": DATA, "contato.html": DATA, "privacidade.html": DATA, "artigos/": DATA}
    (saida / "artigos").mkdir(exist_ok=True)
    (saida / "sobre.html").write_text(_pagina("sobre.html", "Sobre o projeto", "Quem somos, como as chamadas são escolhidas e conferidas e como o Onde Submeter se mantém.", SOBRE, "/sobre.html"), encoding="utf-8")
    (saida / "contato.html").write_text(_pagina("contato.html", "Fale conosco", "E-mail e Instagram do Onde Submeter, para divulgar uma chamada, avisar de um erro ou tirar dúvidas.", CONTATO, "/contato.html"), encoding="utf-8")
    lista = "".join(_cartao(x) for x in ARTIGOS)
    (saida / "artigos" / "index.html").write_text(_pagina("artigos/", "Artigos", "Textos sobre publicação de artigos, metodologia, seleção e orientação para quem pesquisa em Humanas.", f'<h1>Artigos</h1><p class="ld">Textos curtos sobre publicação, escrita e vida na pós-graduação, com exemplos para adaptar.</p><ul class="c">{lista}</ul>', "/artigos/"), encoding="utf-8")
    for i, x in enumerate(ARTIGOS):
        slug, titulo, resumo, img, alt, texto = x
        outros = "".join(_cartao(ARTIGOS[(i + k) % len(ARTIGOS)], "h3") for k in (1, 2))
        corpo = (f'<h1>{titulo}</h1><p class="d">Equipe do Onde Submeter, {data}</p>'
                 f'<figure><img src="/artigos/img/{img}.webp" width="1200" height="570" alt="{alt}"></figure>{texto}'
                 f'<h2>Leia também</h2><ul class="c">{outros}</ul>')
        autor = {"@type": "Organization", "name": "Onde Submeter", "url": URL}
        dados = {"@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": resumo, "image": f"{URL}artigos/img/{img}.webp",
                 "datePublished": DATA, "dateModified": DATA, "inLanguage": "pt-BR", "author": autor, "publisher": autor, "mainEntityOfPage": f"{URL}artigos/{slug}.html"}
        (saida / "artigos" / f"{slug}.html").write_text(_pagina(f"artigos/{slug}.html", titulo, resumo, corpo, "/artigos/", f"artigos/img/{img}.webp", dados), encoding="utf-8")
        feitas[f"artigos/{slug}.html"] = DATA
    mapa = "".join(f"<url><loc>{URL}{c}</loc><lastmod>{q}</lastmod></url>\n" for c, q in feitas.items())
    (saida / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{mapa}</urlset>\n', encoding="utf-8")
    (saida / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    for x in ARTIGOS:
        print(x[0], len(re.sub(r"<[^>]+>", " ", x[5]).split()), "palavras")
