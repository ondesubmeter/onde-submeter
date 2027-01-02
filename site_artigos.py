"""Paginas fixas do site: Sobre, Fale conosco, Privacidade, Artigos, mapa do site e robots.txt.

gerar_site.py chama paginas() e grava tudo em docs/. Artigo novo: acrescente em ARTIGOS,
com a ilustracao (1200 px de largura, .webp) em docs/artigos/img/, e o assunto em TEMA.
"""
import hashlib
import html
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from site_artigos_novos import NOVOS

# Artigos diarios (motor_artigos.py): um arquivo por dia em site_diarios/, com a ilustracao de mesmo nome do endereco.
for _arq in sorted((Path(__file__).parent / "site_diarios").glob("20*.json")):
    _d = json.loads(_arq.read_text(encoding="utf-8"))
    NOVOS.append((_d["data"], _d["tema"], _d["slug"], _d["titulo"], _d["resumo"], _d["slug"], _d["alt"], _d["texto"]))

URL = "https://ondesubmeter.com.br/"
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()

CSS = """
@view-transition{navigation:auto}
#a1,#a2{flex:1;min-height:0;overflow:auto;font-size:17px;line-height:1.55;outline-offset:-3px}#a1{padding:0 8px 20px 0}#a2{padding:26px 30px 16px 46px}
.qd h1{position:static;width:auto;height:auto;overflow:visible;clip-path:none;font-size:32px}.qd h2{font-size:24px;margin:28px 0 8px;text-wrap:balance}#a1>:is(h1,h2):first-child,#a2>h2:first-child{font-size:32px;margin:0 0 6px}.qd p{margin:0 0 14px}.n{font-weight:600}.pq{font-size:15px}
.gd{list-style:none;margin:0;padding:0 0 4px;display:grid;grid-template-columns:1fr 1fr;gap:14px}.gd a{display:block;height:100%;color:inherit;text-decoration:none;border:3px solid var(--linha);border-radius:10px;overflow:hidden;background:var(--claro)}.gd a[aria-current]{background:#FFC15E;color:#1A1530}.gd a:hover span{text-decoration:underline #FF7A45 3px;text-underline-offset:4px}.gd img{display:block;width:100%;height:62px;object-fit:cover;border-bottom:3px solid var(--linha)}.gd span{display:block;padding:8px 11px 11px;font:400 16.5px/1.18 'Young Serif',serif}
.tp2{background:var(--claro);margin:-26px -30px 18px -46px;padding:18px 26px 16px 46px;border-radius:0 8px 0 0}.tp2 p{font-size:14px;margin:6px 0 0}.tp2 :is(h1,h2){font-size:31px;line-height:1.12;margin:0}
.cp{display:block;width:100%;height:auto;border:3px solid var(--linha);border-radius:10px;margin:0 0 16px}
.qd .ld{font-size:19px;line-height:1.42;font-weight:600;background:var(--claro);padding:16px 18px}.qd :is(#a1,#a2) ul:not(.gd){padding-left:20px;margin:0 0 14px}.qd li{margin-bottom:6px}.gd li{margin:0!important}
.qd :is(#a1,#a2) a:not(.bt){text-underline-offset:3px;overflow-wrap:anywhere}.qd .bt{min-height:44px;padding:7px 18px;margin:2px 8px 8px 0}.qd .bt:hover{background:#FFC15E}
.ex{background:var(--claro);border:2px solid var(--linha);border-radius:8px;padding:14px 16px;margin:0 0 16px}.ex b{display:block}.ex>:last-child{margin:0}
.qd .t{overflow:auto;margin:0 0 16px}.qd table{border-collapse:collapse;font-size:15px;line-height:1.4;width:100%}.qd td,.qd th{border:2px solid var(--linha);padding:7px 9px;text-align:left;vertical-align:top}.qd th{background:var(--claro)}.f{font-size:14.5px;line-height:1.5}
.pp{display:flex;justify-content:space-between;gap:10px;border-top:2px solid light-dark(#CFC6EE,#4B4078);margin:0 30px 8px 46px;font-size:15px;line-height:44px}.pp a{text-decoration:none}.pp a:hover{text-decoration:underline;text-underline-offset:3px}.pp .x{opacity:.4}
.pub{margin:24px 0;padding:10px 0 14px;border-block:2px solid light-dark(#CFC6EE,#4B4078);min-height:140px}.pub small{display:block;font-size:13px;margin:0 0 8px}.pv{height:210px;display:grid;place-items:center;text-align:center;border:2px dashed #8A70DE;background:light-dark(#F5F1FF,#3A3163);font-size:15px}.vb{display:none}.qd #menu{padding-bottom:12px}nav.pp{padding:0;flex-wrap:nowrap}.qd h1+.ld{margin-top:14px}.jr #barra{width:min(1200px,calc(100% - 32px));margin:24px auto 0;border-radius:18px;background:#1A1530;padding:12px 26px 4px;box-sizing:border-box;border:0}.jr #textos{margin-top:24px;margin-bottom:44px}.fixa #abas button{height:96px}.qd #rodape{margin-top:0!important}.qd dl{margin-top:8px}.qd dl a{font-size:15px;overflow-wrap:normal!important}.qd .us{list-style:none;padding:0!important;margin-top:16px!important}
@media(max-width:900px){#a1,#a2{overflow:visible}#a1{padding:0 0 22px}.qd #esq.pg{max-height:none!important}.pp{margin:0 18px 6px 38px}.lista #dir{display:none}.lista .gd a[aria-current]{background:var(--claro);color:inherit}.fixa #abas button{height:46px}.lista #esq{border-radius:0 0 8px 8px}.vb{display:inline-block;font-weight:600;font-size:15px;line-height:40px;margin:-10px 0 6px}.tp2{border-radius:0}.gd img{height:92px}}
@media(max-width:560px){#a2{padding:22px 18px 16px 38px}.tp2{margin:-22px -18px 16px -38px;padding:16px 18px 14px 38px}.tp2 :is(h1,h2){font-size:28px}.gd{gap:12px}.gd img{height:76px}.gd span{font-size:15.5px;padding:8px 9px 10px}.qd table,.qd tbody,.qd tr,.qd :is(td,th){display:block}.qd tr:first-child{display:none}.qd tr{border:2px solid var(--linha);border-radius:8px;margin:0 0 10px;overflow:hidden}.qd td,.qd th{border:0}.qd tr>:first-child{background:var(--claro);font-weight:600}.qd td[data-l]:not(:first-child)::before{content:attr(data-l) ": ";font-weight:600}}
"""

TEMAS = {"Publicar": "#E3DBFD", "Escrever": "#DDBDF2", "Seleção": "#CBA9EE", "Orientar": "#A48BEC", "Banca": "#FFC15E"}
TEMA = {"como-ler-uma-chamada-de-artigos": "Publicar", "dossie-chamada-geral-ou-fluxo-continuo": "Publicar",
        "qualis-ainda-serve": "Publicar", "citacao-direta-parafrase-e-apud": "Escrever",
        "como-classificar-a-pesquisa-na-metodologia": "Escrever", "entrevista-da-selecao-de-mestrado": "Seleção",
        "como-escolher-quem-vai-orientar": "Orientar", "qualificacao-para-que-serve": "Banca"}

DATAS = {a[2]: a[0] for a in NOVOS}
TEMA.update({a[2]: a[1] for a in NOVOS})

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
<p>O livro <a href="/livro/quem-vai-me-orientar.pdf">Quem vai me orientar?</a>, gratuito, traz fichas para comparar os nomes, um teste e um acordo para preencher em dupla. As fontes desta divisão de tarefas estão no livro indicado abaixo.</p>"""),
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
# Hora em que os textos entraram no ar (horario de Brasilia). Os outros entram as 8h do dia deles.
HORAS = {"2026-12-28": "17:35", "2026-12-29": "22:56"}


def quando(slug):
    """Data e hora de publicacao: (ISO com fuso, por extenso, curta)."""
    dia = DATAS.get(slug, DATA)
    hora = HORAS.get(dia, "08:00")
    a, m, d = dia.split("-")
    h = f"{int(hora[:2])}h{hora[3:]}".removesuffix("00")
    return f"{dia}T{hora}:00-03:00", f"{int(d)} de {MESES[int(m) - 1]} de {a}, às {h}", f"{d}/{m}/{a}, {h}"

# Numero do bloco "In-article" criado no AdSense (data-ad-slot). Vazio: nenhum anuncio aparece.
BLOCO = ""


def _com_anuncios(texto):
    """Dois anuncios por artigo: depois do primeiro assunto e antes do ultimo."""
    if not BLOCO:
        return texto
    if BLOCO == "previa":
        miolo = '<div class="pv">O anúncio do Google aparece aqui</div>'
    else:
        miolo = ('<ins class="adsbygoogle" style="display:block;text-align:center" data-ad-layout="in-article" data-ad-format="fluid" '
                 f'data-ad-client="ca-pub-7957388668655623" data-ad-slot="{BLOCO}"></ins>'
                 '<script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>')
    bloco = f'<aside class="pub" aria-label="Publicidade"><small>Publicidade</small>{miolo}</aside>'
    partes = texto.split("<h2>")
    ultimo = len(partes) - (2 if partes[-1].startswith(("Fonte", "De onde")) else 1)
    for i in sorted({2, ultimo}, reverse=True):
        partes[i] = bloco + "<h2>" + partes[i]
    return partes[0] + "".join(p if p.startswith("<aside") else "<h2>" + p for p in partes[1:])


def _propaganda(texto, vitrine):
    """Livro gratuito citado no artigo ganha um cartao com a capa, logo depois do paragrafo.
    A frase "O livro <a>Nome</a>, gratuito, faz tal coisa." sai do texto e vira a descricao do cartao;
    escrita de outro jeito, ela fica e o cartao usa a linha da Estante. Os dados vem dos cartoes de site_modelo.html."""
    vistos = set()

    def troca(m):
        par, cartoes = m[0], ""
        for arq in re.findall(r'href="/(livro/[^"]+\.pdf)"', m[0]):
            li = next((x for x in vitrine if f'href="{arq}"' in x), None)
            if not li or arq in vistos:
                continue
            vistos.add(arq)
            pega = lambda r: re.search(r, li)[1]
            nome, linha, conta = pega(r"<h3>(.*?)</h3>"), pega(r"<p>(.*?)<br>") + ".", pega(r"<br>(.*?)</p>")
            frase = re.search(rf'(?:(?<=<p>)|(?<=[.?!] ))O (?:livro )?<a href="/{re.escape(arq)}">[^<]+</a>, gratuito, ([^<]+?\.)(?= |</p>)', par)
            if frase:
                par, linha = par.replace(frase[0], "").replace("  ", " ").replace("<p> ", "<p>").replace(" </p>", "</p>"), frase[1][0].upper() + frase[1][1:]
            baixa = f'href="/{arq}" download="{pega(r'download="([^"]+)"')}"'
            cartoes += (f'<aside class="lv" aria-label="Livro gratuito: {nome}"><a {baixa} tabindex="-1" aria-hidden="true"><img src="/{pega(r'src="([^"]+)"')}" width="480" height="680" loading="lazy" alt=""></a>'
                        f'<div><em>Livro gratuito</em><strong>{nome}</strong><p>{linha}</p><a class="bt" {baixa} aria-label="Baixar grátis: {nome}">{pega(r"(<svg.*?</svg>)")}Baixar grátis</a><small>{conta}, em PDF</small></div></aside>')
        return ("" if par == "<p></p>" else par) + cartoes
    return re.sub(r"<p>(?:(?!</p>).)*?/livro/(?:(?!</p>).)*</p>", troca, texto, flags=re.S)


SOBRE = """<h1>Sobre o Onde Submeter</h1>
<p class="ld">De pesquisadores para pesquisadores, o Onde Submeter é um projeto independente que reúne chamadas abertas de revistas acadêmicas de Humanas em um só lugar.</p>
<h2>Por que ele existe</h2><p>As chamadas ficam espalhadas pelos sites dos periódicos, e é fácil perder um prazo. Aqui, cada uma vira uma ficha com a data de envio e o link da revista. Consultar é gratuito e não pede cadastro.</p>
<h2>Como as chamadas são escolhidas</h2><p>Procuramos revistas que aceitem trabalhos de Humanas e buscamos o prazo e as condições nas páginas delas. Quando um dado não aparece, a ficha avisa. As chamadas vencidas saem da lista todos os dias.</p><p>Não recebemos pagamento das revistas para divulgar uma chamada, nem participamos da avaliação dos artigos. As datas podem mudar, então confira a página da revista antes de enviar.</p>
{{vira}}<h2>Fale conosco</h2>
<dl><dt>E-mail</dt><dd><a href="mailto:ondesubmeter@gmail.com">ondesubmeter@gmail.com</a></dd><dt>Instagram</dt><dd><a href="https://www.instagram.com/ondesubmeter/">@ondesubmeter</a></dd></dl>
<h2>Quer divulgar uma chamada?</h2><p>É gratuito. Mande o link da chamada, o prazo de envio e a titulação exigida.</p><p><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Divulgar%20uma%20chamada">Enviar uma chamada</a><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Corre%C3%A7%C3%A3o%20no%20site">Avisar de um erro</a></p>
<h2>Comprou um guia?</h2><p>O pagamento, a entrega e o reembolso são feitos pela Hotmart, com prazo de 7 dias para desistir da compra. Para dúvidas sobre o conteúdo do guia, escreva para nós.</p>
<h2>Como o projeto se mantém</h2><p>Vendemos cinco <a href="/#estante">guias ilustrados</a>, e o site pode exibir anúncios do Google. Nenhum dos dois influencia as chamadas divulgadas.</p><p class="pq">Usamos o seu e-mail apenas para responder à mensagem. Veja a página de <a href="/privacidade.html">privacidade</a>.</p>"""

AJUDA = """<h1>Antes de enviar seu artigo</h1><dl><dt>Normas</dt><dd>Leia as regras da revista antes de preparar o arquivo.</dd><dt>Prazo</dt><dd>Confira a data na página da revista, porque ela pode mudar.</dd><dt>Qualis</dt><dd>“Confirmar” indica que a informação não foi encontrada na revista.</dd><dt>Taxa</dt><dd>Algumas revistas cobram para publicar. Isso também está nas normas.</dd></dl>
{{vira}}<h2>Os botões das fichas</h2><ul class="us"><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6C9 4 6 4 2 5v14c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1zM12 6v14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg><div><b>Revista</b>Abre a chamada no site da revista.</div></li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 3 3 10l7 3 3 8zM21 3 10 13" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg><div><b>Enviar</b>Manda a chamada para outra pessoa.</div></li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 22h4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg><div><b>Lembrar</b>Cria um aviso no Google Agenda, 7 dias antes.</div></li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h14v18l-7-5-7 5z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></svg><div><b>Salvar</b>Guarda a ficha neste aparelho.</div></li></ul>"""

CONTATO = """<h1>Fale conosco</h1>
<p class="ld">Escreva para <a href="mailto:ondesubmeter@gmail.com">ondesubmeter@gmail.com</a> ou mande mensagem no Instagram, em <a href="https://www.instagram.com/ondesubmeter/">@ondesubmeter</a>.</p>
<h2>Quer divulgar uma chamada?</h2><p>A divulgação é gratuita. Mande o link da chamada na página da revista, o prazo de envio e a titulação exigida. Se houver ementa, inclua também. O site divulga só chamadas de Humanas ou abertas a elas.</p><p><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Divulgar%20uma%20chamada">Enviar uma chamada</a></p>
<h2>Encontrou um erro?</h2><p>Diga o nome da revista e o que está errado, com o link em que você viu a informação certa. O mesmo vale para os livros e os artigos do site: conte em que página está o problema.</p><p><a class="bt" href="mailto:ondesubmeter@gmail.com?subject=Corre%C3%A7%C3%A3o%20no%20site">Avisar de um erro</a></p>
{{vira}}<h2>Comprou um guia?</h2><p>O pagamento e a entrega são feitos pela Hotmart, que também cuida do reembolso, com prazo de 7 dias. Para dúvidas sobre o conteúdo do guia, fale conosco pelo e-mail.</p>
<h2>O que não conseguimos fazer</h2><p>Não representamos as revistas. Dúvidas sobre o andamento de uma submissão, aceite ou parecer devem ir à equipe editorial de cada uma, pelo contato que aparece no site dela. Também não avaliamos nem corrigimos artigos.</p>
<h2>Seus dados</h2><p>Usamos o seu e-mail apenas para responder à mensagem. Os detalhes estão na página de <a href="/privacidade.html">privacidade</a>.</p>"""


PRIVACIDADE = """<h1>Privacidade</h1><p class="pq">Atualizada em 23/12/2026.</p>
<p>O Onde Submeter divulga chamadas abertas de revistas acadêmicas. Para consultar o site, você não precisa criar conta nem informar seus dados.</p>
<h2>O que fica no seu aparelho</h2><p>As fichas que você salva ficam guardadas no seu próprio navegador. Nós não recebemos essa lista. Para apagá-la, desmarque as fichas ou limpe os dados do site no navegador.</p>
<h2>Anúncios e cookies</h2><p>O site usa o Google AdSense, serviço de anúncios do Google. O Google e outros fornecedores usam cookies para exibir anúncios com base em visitas anteriores a este e a outros sites. Eles também podem usar o endereço IP e identificadores do navegador para exibir os anúncios e medir seus resultados.</p>
<p>Você pode desativar os anúncios personalizados nas <a href="https://adssettings.google.com/">configurações de anúncios do Google</a>. Para outros fornecedores, use a página <a href="https://www.aboutads.info/choices/">aboutads.info</a>. Também é possível bloquear ou apagar cookies no seu navegador.</p>
<p>O Google explica <a href="https://policies.google.com/technologies/partner-sites?hl=pt-BR">como usa os dados de sites parceiros</a>.</p>
{{vira}}<h2>Hospedagem e outros sites</h2><p>O site fica hospedado no GitHub Pages, que pode registrar dados técnicos de acesso, como o endereço IP, por segurança. A <a href="https://docs.github.com/pt/site-policy/privacy-policies/github-general-privacy-statement">política do GitHub</a> trata desses registros.</p><p>Os botões das fichas levam a páginas de revistas e a serviços como Google Agenda, WhatsApp e Instagram. Cada um segue a própria política de privacidade.</p>
<h2>Se você escrever para nós</h2><p>Usamos seu e-mail apenas para responder à mensagem. Você pode pedir acesso aos seus dados ou a exclusão deles, como prevê a Lei Geral de Proteção de Dados, pelo endereço <a href="mailto:ondesubmeter@gmail.com">ondesubmeter@gmail.com</a>.</p>
<h2>Mudanças nesta página</h2><p>Quando algo mudar, atualizaremos o texto e a data no início desta página.</p>"""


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


def _molde(modelo):
    """Tira do modelo da pagina inicial o estilo e o menu, para as paginas ficarem iguais."""
    antes = modelo[:modelo.index('<main id="chamadas">')]
    estilo = "".join(re.findall(r"<style>(.*?)</style>", antes, re.S)) + re.search(r"<style>(\s*#menu\{.*?)</style>", modelo, re.S)[1]
    estilo += re.search(r"#rodape\{.*?(?=@media)", modelo, re.S)[0].replace("var(--m)", "max(16px,calc(50vw - 600px))")
    estilo += re.search(r"/\*portal\*/(.*?)/\*fim do portal\*/", modelo, re.S)[1]
    menu = re.search(r'<nav id="menu".*?</nav>', modelo, re.S)[0]
    menu = menu.replace('href="#chamadas"', 'href="/"').replace('href="#"', 'href="/"').replace('href="#', 'href="/#')
    return estilo.replace("url(fontes/", "url(/fontes/") + CSS, menu


def _abas(itens):
    return "".join(f'<button type="button" style="--c:{cor}" aria-pressed="{str(on).lower()}" {acao}>{nome}</button>' for nome, cor, on, acao in itens)


def _cabeca(molde, caminho, titulo, resumo, imagem, dados):
    e = html.escape
    ld = f'\n<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False)}</script>' if dados else ""
    hora = f'<meta property="article:published_time" content="{dados["datePublished"]}">' if dados else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)} | Onde Submeter</title>
<meta name="description" content="{e(resumo)}">
<link rel="canonical" href="{URL}{caminho}"><link rel="icon" href="/icone.svg" type="image/svg+xml">
<meta property="og:type" content="{'article' if dados else 'website'}"><meta property="og:url" content="{URL}{caminho}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(resumo)}"><meta property="og:image" content="{URL}{imagem}">{hora}<meta name="twitter:card" content="summary_large_image">{ld}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7957388668655623"
     crossorigin="anonymous"></script>
<link rel="stylesheet" href="/quadro.css?v={hashlib.md5(molde[0].encode()).hexdigest()[:8]}"></head>"""


RODAPE = '<footer id="rodape"><a href="/artigos/">Artigos</a><a href="/sobre.html">Sobre o projeto</a><a href="/contato.html">Fale conosco</a><a href="/ajuda.html">Ajuda</a><a href="/privacidade.html">Privacidade</a><a href="https://www.instagram.com/ondesubmeter/">Instagram</a></footer>'


def _pagina(molde, caminho, titulo, resumo, esq, dir_, abas, atual, classe=""):
    """Paginas fixas, dentro do quadro."""
    menu = molde[1].replace(f'href="{atual}"', f'href="{atual}" aria-current="page"')
    return _cabeca(molde, caminho, titulo, resumo, "capa.png", None) + f"""<body class="sem-anuncio qd {classe}">
<main><div class="b" id="barra">{menu}</div><div class="b" id="fichario"><div id="capa"{' class="info"' if classe else ''}>
<div class="pg" id="esq"><div id="a1" tabindex="0">{_rotulos(esq)}</div></div>
<div class="pg" id="dir"><div id="a2" tabindex="0">{_rotulos(dir_)}</div></div>
<div id="aneis"></div><div id="abas" role="group" aria-label="Divisórias">{abas}</div></div></div></main>
{RODAPE}</body></html>
"""


def _pagina_texto(molde, caminho, titulo, resumo, miolo, imagem="capa.png", dados=None):
    """Lista de artigos e materias: menu no alto e a caixa branca."""
    return _cabeca(molde, caminho, titulo, resumo, imagem, dados) + f"""<body class="sem-anuncio jr">
<header class="b" id="barra">{molde[1]}</header><main id="textos">{miolo}</main>
{RODAPE}<script src="/portal.js"></script></body></html>
"""


def no_ar(hoje):
    """Cada texto entra as 8h da sua data, e o mais recente fica em primeiro."""
    agora = datetime.now(timezone.utc) - timedelta(hours=3)
    if hoje == agora.date() and agora.hour < 8:
        hoje -= timedelta(days=1)
    novos = sorted((a for a in NOVOS if a[0] <= hoje.isoformat()), key=lambda a: a[0], reverse=True)
    return [a[2:] for a in novos] + ARTIGOS


def _selo(a):
    return f'<i style="background:{TEMAS[TEMA[a[0]]]}">{TEMA[a[0]]}</i>'


def _item(a, classe="", foto=True, selo=True, resumo=True):
    """Um texto na caixa branca: leva sempre a data e a hora de publicacao."""
    iso, _, curta = quando(a[0])
    figura = f'<img src="/artigos/img/{a[3]}.webp" width="1200" height="570" loading="lazy" alt="">' if foto else ""
    return (f'<a{f" class={chr(34)}{classe}{chr(34)}" if classe else ""} href="/artigos/{a[0]}.html" data-t="{TEMA[a[0]]}">{figura}{_selo(a) if selo else ""}'
            f'<h3>{a[1]}</h3>{f"<p>{a[2]}</p>" if resumo else ""}<time datetime="{iso}">{curta}</time></a>')


def _topo(lista, h="h2"):
    iso, extenso, _ = quando(lista[0][0])
    temas = "".join(f'<a href="/artigos/#{n}" data-v="{n}" style="--c:{c}">{n}</a>' for n, c in TEMAS.items())
    return (f'<div class="topo"><{h} class="nome"><a href="/artigos/" data-v="">Pesquisa em pauta</a></{h}><span>Atualizado em <time datetime="{iso}">{extenso}</time></span></div>'
            f'<nav class="as" aria-label="Assuntos dos artigos"><a href="/artigos/" data-v="" style="--c:#FCFBFF">Início</a>{temas}<a class="td" href="/artigos/#Todos" data-v="Todos">Todos os textos</a></nav>')


SETAS = ('<div class="st"><button type="button" data-d="-1" aria-label="Anteriores"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4L7 12L15 20"/></svg></button>'
         '<button type="button" data-d="1" aria-label="Próximos"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4L17 12L9 20"/></svg></button></div>')


def _livros(pagos, gratis):
    """Estante: capas grandes em uma linha so, primeiro os guias a venda e depois os livros gratuitos; so na pagina inicial."""
    if not pagos + gratis:
        return ""
    return (f'<section class="est" aria-label="Estante"><div class="cab"><h3 class="tt"><b>Estante</b></h3>{SETAS}</div><div class="tr">'
            f'<ul class="pagos" id="estante" aria-label="Guias à venda">{pagos}</ul><ul class="gratis" id="livro" aria-label="Livros gratuitos">{gratis}</ul></div></section>')


def jornal(hoje, h="h2", limite=60, pagos="", gratis=""):
    """Caixa branca "Pesquisa em pauta": artigos em destaque, guias e livros gratuitos
    em um carrossel e outro igual para cada assunto (docs/portal.js). Assuntos, lista e materias abrem nela mesma.
    Todos os links ficam no codigo da pagina, para o Google."""
    lista = no_ar(hoje)
    mais = '<p class="qt mais"><a class="vt" href="/artigos/#Todos">Ver os textos mais antigos</a></p>' if len(lista) > limite else ""
    livros = _livros(pagos, gratis)
    frente = lista[:5]                  # sempre os cinco mais novos, passando sozinhos
    slides = "".join(_item(x, "mn").replace("<i ", '<span class="tx"><i ', 1).replace("</time></a>", "</time></span></a>") for x in frente)
    pontos = "".join(f'<button type="button" aria-label="Destaque {n} de {len(frente)}"></button>' for n in range(1, len(frente) + 1))
    destaques = (f'<section class="man" aria-label="Destaques"><div class="pe"><div class="pts">{pontos}</div><button type="button" class="pz" hidden>Pausar</button>{SETAS}</div>'
                 f'<div class="tr">{slides}</div></section>')
    blocos = ""
    for nome, cor in TEMAS.items():
        do_tema = [x for x in lista if TEMA[x[0]] == nome]
        if not do_tema:
            continue
        n = len(do_tema)
        sem_frente = [x for x in do_tema if x not in frente]
        if len(sem_frente) >= 3:        # nao repete o destaque, a nao ser que a fileira ficasse com buraco
            do_tema = sem_frente
        blocos += (f'<section class="fl" style="--c:{cor}" aria-label="{nome}"><div class="cab"><h3 class="tt"><a href="/artigos/#{nome}" data-v="{nome}">{nome}</a></h3>'
                   f'<a class="vt" href="/artigos/#{nome}" data-v="{nome}">{f"Ver os {n}" if n > 1 else "Ver"}</a>{SETAS}</div>'
                   f'<div class="tr">{"".join(_item(x, selo=False) for x in do_tema[:12])}</div></section>')
    return (_topo(lista, h) + f'<div id="capa-jornal">{destaques}{livros}<div class="fls">{blocos}</div></div>'
            f'<div id="lista-jornal" hidden><p class="qt" role="status"></p><div class="gd3">{"".join(_item(x) for x in lista[:limite])}</div>{mais}</div><div id="materia" hidden></div>')


def _materia(a, lista, vitrine=()):
    """A materia, com data, hora e sugestoes embaixo: primeiro do mesmo assunto, depois as mais recentes."""
    slug, titulo, resumo, img, alt, texto = a
    iso, extenso, _ = quando(slug)
    minutos = max(1, round(len(re.sub(r"<[^>]+>", " ", texto).split()) / 200))
    outros = [x for x in lista if x[0] != slug]
    mesmo = [x for x in outros if TEMA[x[0]] == TEMA[slug]][:3]
    sugestoes = (mesmo + [x for x in outros if x not in mesmo])[:6]
    return (f'<article class="mat"><a class="vt" href="/artigos/" data-v="">← Voltar para os textos</a>{_selo(a)}<h1>{titulo}</h1><p class="rs">{resumo}</p>'
            f'<p class="qd-hora"><b>Equipe do Onde Submeter</b><span>Publicado em <time datetime="{iso}">{extenso}</time></span><span>{minutos} min de leitura</span></p>'
            f'<img class="cp" src="/artigos/img/{img}.webp" width="1200" height="570" alt="{alt}"><div class="corpo">{_propaganda(_rotulos(_com_anuncios(texto)), vitrine)}</div></article>'
            f'<section class="sug"><h2 class="tt">Leia também</h2><div class="gd3">{"".join(_item(x) for x in sugestoes)}</div></section>')


def paginas(saida, hoje, modelo):
    ARTIGOS_HOJE = no_ar(hoje)
    ultima = DATAS.get(ARTIGOS_HOJE[0][0], DATA)
    molde = _molde(modelo)
    vitrine = re.findall(r'<li class="livro">.*?</li>', modelo, re.S)
    (saida / "quadro.css").write_text(molde[0], encoding="utf-8")
    (saida / "artigos").mkdir(exist_ok=True)
    feitas = {"": hoje.isoformat(), "artigos/": ultima}

    fixas = (("sobre.html", "Sobre", "Sobre o projeto", "Quem somos, como as chamadas são escolhidas e como o Onde Submeter se mantém.", SOBRE, "#E3DBFD"),
             ("contato.html", "Contato", "Fale conosco", "E-mail e Instagram do Onde Submeter, para divulgar uma chamada, avisar de um erro ou tirar dúvidas.", CONTATO, "#DDBDF2"),
             ("privacidade.html", "Privacidade", "Privacidade", "Quais dados o site Onde Submeter usa, como funcionam os cookies dos anúncios do Google e como desativar a personalização.", PRIVACIDADE, "#CBA9EE"),
             ("ajuda.html", "Ajuda", "Antes de enviar seu artigo", "O que conferir antes do envio e para que serve cada botão das fichas do Onde Submeter.", AJUDA, "#FFC15E"))
    for arq, _, titulo, resumo, texto, _ in fixas:
        esq, dir_ = texto.split("{{vira}}")
        abas = _abas((n, c, x == arq, f"onclick=\"location.href='/{x}'\"") for x, n, _, _, _, c in fixas)
        (saida / arq).write_text(_pagina(molde, arq, titulo, resumo, esq, dir_, abas, "/sobre.html", "fixa"), encoding="utf-8")
        feitas[arq] = DATA

    autor = {"@type": "Organization", "name": "Onde Submeter", "url": URL}
    (saida / "artigos" / "index.html").write_text(_pagina_texto(
        molde, "artigos/", "Pesquisa em pauta: artigos", "Textos sobre publicação de artigos, metodologia, seleção e orientação para quem pesquisa em Humanas.",
        jornal(hoje, "h1", 9999)), encoding="utf-8")
    for a in ARTIGOS_HOJE:
        slug, titulo, resumo, img = a[:4]
        iso = quando(slug)[0]
        dados = {"@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": resumo, "image": f"{URL}artigos/img/{img}.webp",
                 "datePublished": iso, "dateModified": iso, "inLanguage": "pt-BR", "author": autor, "publisher": autor, "mainEntityOfPage": f"{URL}artigos/{slug}.html"}
        (saida / "artigos" / f"{slug}.html").write_text(_pagina_texto(
            molde, f"artigos/{slug}.html", titulo, resumo, _topo(ARTIGOS_HOJE, "p") + f'<div id="materia">{_materia(a, ARTIGOS_HOJE, vitrine)}</div>',
            f"artigos/img/{img}.webp", dados), encoding="utf-8")
        feitas[f"artigos/{slug}.html"] = iso[:10]
    mapa = "".join(f"<url><loc>{URL}{c}</loc><lastmod>{q}</lastmod></url>\n" for c, q in feitas.items())
    (saida / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{mapa}</urlset>\n', encoding="utf-8")
    (saida / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    for x in ARTIGOS:
        print(x[0], len(re.sub(r"<[^>]+>", " ", x[5]).split()), "palavras")
