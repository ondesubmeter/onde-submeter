"""Artigos semanais: cada um entra no site na sua data, as segundas (a acao site.yml roda todo dia as 6h).

(data, assunto, endereco, titulo, resumo, ilustracao, texto alternativo, texto). O story de cada um fica em
stories/avisos/DATA-artigo-nome/.
"""
CNPQ = '<h2>Fonte</h2><p class="f">CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO. <strong>Portaria CNPq nº 2.664, de 6 de março de 2026</strong>. Institui a Política de Integridade na Atividade Científica do CNPq. Brasília, DF: CNPq, 2026.</p>'

NOVOS = [
("2027-01-04", "Escrever", "do-capitulo-ao-artigo", "Do capítulo da dissertação ao artigo",
 "O que cortar, o que explicar de novo e como avisar a revista de onde o texto veio.",
 "recorte", "Ilustração de uma tesoura recortando um trecho de uma página",
 """<p class="ld">O capítulo já está escrito, e parece que basta copiar. Só que ele foi feito para ser lido depois do anterior e antes do próximo. O artigo precisa se explicar do começo ao fim.</p>
<h2>Escolha uma pergunta só</h2><p>Um capítulo costuma responder a várias. Escreva em uma linha a que rende mais e veja que páginas ajudam a respondê-la. O resto fica guardado, e pode virar outro texto.</p>
<div class="ex"><b>Um exemplo inventado</b><p>O capítulo trata das cartas de leitoras de uma revista dos anos 1950: quem escrevia, o que pedia e como a redação respondia. O artigo fica só com uma questão: o que as leitoras diziam sobre o custo de manter uma filha na escola.</p></div>
<h2>O que muda de um para o outro</h2><div class="t"><table><tr><th>Parte</th><th>No capítulo</th><th>No artigo</th></tr><tr><td>Introdução</td><td>Retoma o que veio antes</td><td>Apresenta tema, pergunta e material do zero</td></tr><tr><td>Teoria</td><td>Pode ocupar muitas páginas</td><td>Traz só o conceito que será usado na análise</td></tr><tr><td>Método</td><td>Remete a outro capítulo</td><td>Cabe em um ou dois parágrafos completos</td></tr><tr><td>Conclusão</td><td>Prepara o próximo capítulo</td><td>Responde à pergunta e encerra</td></tr></table></div>
<h2>Ache a revista antes de cortar</h2><p>O limite de páginas muda bastante de uma revista para outra. Escolha a chamada primeiro e corte de acordo com ela. Abra também um artigo publicado ali, para ver quanto espaço os autores dão a cada parte.</p>
<h2>Conte de onde o texto veio</h2><p>Reaproveitar o próprio trabalho é comum, desde que a revista saiba. O CNPq trata como autoplágio a publicação de textos do mesmo autor “sem referência à publicação anterior” (CNPq, 2026, art. 5º). Leia o que a revista diz sobre teses e dissertações já disponíveis em repositórios e ponha uma nota no início do artigo.</p>
<div class="ex"><b>Uma nota para adaptar</b><p>Este artigo retoma, com alterações, parte do capítulo 3 da dissertação [título], defendida em [ano] no Programa de Pós-Graduação em [área] da [universidade].</p></div>
<h2>Leia como quem não leu a dissertação</h2><p>Peça a alguém de fora que leia a primeira página e diga qual é o assunto. Frases como “conforme vimos” e “no capítulo anterior” costumam passar despercebidas por quem escreveu. Procure cada uma antes de enviar.</p>
<p><a class="bt" href="/">Ver as chamadas abertas</a></p>""" + CNPQ),

("2027-01-11", "Publicar", "como-responder-ao-parecer", "Como responder ao parecer da revista",
 "Uma tabela simples para tratar cada comentário, inclusive aqueles de que você discorda.",
 "parecer", "Ilustração de dois textos trocados entre leitores",
 """<p class="ld">O e-mail chega com duas páginas de comentários, e a vontade é fechar o computador. Pedido de mudança, porém, costuma ser boa notícia: a revista continua interessada no artigo.</p>
<h2>Leia hoje, responda depois</h2><p>Leia tudo uma vez e anote o prazo. Espere um ou dois dias para começar. Na segunda leitura, muitos comentários que pareciam duros se mostram simples de resolver, como um dado que faltou ou um parágrafo fora do lugar.</p>
<h2>Monte uma tabela</h2><p>Copie cada comentário em uma linha, com as palavras do parecer. Ao lado, escreva o que você fez e em que página. A editoria consegue conferir em poucos minutos, e você não esquece nada.</p>
<div class="t"><table><tr><th>Comentário</th><th>O que fiz</th><th>Onde</th></tr><tr><td>O critério de escolha das cartas não está claro.</td><td>Expliquei os dois critérios e informei quantas cartas ficaram de fora.</td><td>p. 6</td></tr><tr><td>Faltam estudos recentes sobre imprensa feminina.</td><td>Incluí duas teses e comparei os resultados com os meus.</td><td>p. 3 e 14</td></tr><tr><td>O título promete mais do que o texto entrega.</td><td>Acrescentei o período e o nome da revista ao título.</td><td>p. 1</td></tr></table></div><p>Os comentários acima foram inventados para o exemplo.</p>
<h2>Quando você discorda</h2><p>Discordar é permitido, e pede um motivo. Diga o que entendeu da sugestão, explique a sua escolha e mostre uma fonte ou um trecho do próprio artigo.</p>
<div class="ex"><b>Uma resposta possível</b><p>Agradeço a sugestão de incluir as cartas dos anos 1960. Mantive o recorte em 1959 porque a seção mudou de nome e de responsável no ano seguinte. Acrescentei essa informação na página 5, para que o limite fique claro a quem lê.</p></div>
<h2>Quando os pareceres se contradizem</h2><p>Uma pessoa pede mais teoria, a outra pede menos. Escolha o caminho que melhor serve à pergunta do artigo e conte à editoria por que o escolheu. Se a contradição for grande, escreva antes de refazer o texto e pergunte qual orientação seguir.</p>
<h2>Se vier uma recusa</h2><p>Guarde os comentários. Eles foram feitos por alguém da área e valem para a próxima tentativa. Corrija o que fizer sentido, confira as normas da nova revista e só então envie. Mandar o mesmo arquivo no mesmo dia repete os problemas que já foram apontados.</p>"""),

("2027-01-18", "Escrever", "como-escrever-o-resumo", "Como escrever o resumo de um artigo",
 "Seis frases, na ordem certa, para a parte mais lida do seu trabalho.",
 "resumo", "Ilustração de uma pilha de livros ao lado de uma folha de resumo",
 """<p class="ld">Muita gente vai ler só o resumo do seu artigo. É por ele que a pessoa decide se abre o arquivo, e é ele que aparece nas buscas. Mesmo assim, quase sempre fica para os últimos dez minutos.</p>
<h2>O que a norma pede</h2><p>A ABNT define o resumo como “apresentação concisa dos pontos relevantes de um documento” (ABNT, 2021, p. 1). Para artigos, recomenda de 100 a 250 palavras. Em trabalhos acadêmicos, como a dissertação, o tamanho vai de 150 a 500. O texto vem em um parágrafo só. Se a revista pedir outro limite, vale o dela.</p>
<h2>Seis frases bastam</h2><div class="t"><table><tr><th>Frase</th><th>O que diz</th></tr><tr><td>1</td><td>O tema, com lugar e período</td></tr><tr><td>2</td><td>A pergunta ou o objetivo</td></tr><tr><td>3 e 4</td><td>O material e o modo de analisar</td></tr><tr><td>5 e 6</td><td>O que você descobriu</td></tr></table></div>
<div class="ex"><b>Um resumo inventado, com seis frases</b><p>Nos anos 1950, revistas femininas publicavam cartas de leitoras sobre assuntos da casa e da família. O artigo investiga o que essas leitoras diziam sobre a escola. Foram reunidas 74 cartas publicadas entre 1950 e 1959 em uma revista de circulação nacional. A análise separou os assuntos e observou as respostas da redação. Em 31 cartas, o tema principal é o custo de manter uma filha estudando. As respostas da revista tratavam a escola como gasto a ser adiado, enquanto as leitoras a descreviam como garantia de trabalho.</p></div>
<h2>Conte o final</h2><p>“Os resultados serão discutidos” não informa nada. Quem lê o resumo quer saber o que você encontrou, para decidir se o artigo ajuda na própria pesquisa. Escreva o achado com número, nome ou comparação, sempre que houver.</p>
<h2>O que deixar de fora</h2><p>Citações, notas e siglas sem explicação atrapalham, porque o resumo circula sozinho, longe do texto. A definição de um conceito conhecido também pode sair. Use essas palavras para falar do seu material.</p>
<h2>Depois, as palavras-chave</h2><p>Pense no que digitaria uma pessoa que ainda não conhece o seu trabalho. Evite repetir as palavras do título, que já aparecem na busca, e inclua o período ou o lugar estudado. Elas são separadas por ponto e vírgula, e só os nomes próprios levam maiúscula.</p>
<h2>Fonte</h2><p class="f">ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <strong>NBR 6028</strong>: informação e documentação: resumo, resenha e recensão: apresentação. Rio de Janeiro: ABNT, 2021.</p>"""),

("2027-01-25", "Publicar", "preprint-ahead-of-print-e-versao-final", "Preprint, ahead of print e versão final",
 "As três versões de um artigo, o que cada uma garante e como citar sem errar.",
 "preprint", "Ilustração de uma impressora com a versão 1 de um artigo",
 """<p class="ld">O mesmo artigo pode aparecer na internet em momentos diferentes, com aparência quase igual. Saber em que fase ele está muda o quanto você pode confiar no texto e o modo de citar.</p>
<h2>Três momentos</h2><div class="t"><table><tr><th>Versão</th><th>Passou por avaliação?</th><th>Onde fica</th></tr><tr><td>Preprint</td><td>Não</td><td>Servidores abertos, como o SciELO Preprints</td></tr><tr><td>Ahead of print</td><td>Sim</td><td>Site da revista, ainda sem número fechado</td></tr><tr><td>Versão final</td><td>Sim</td><td>Edição da revista, com volume, número e páginas</td></tr></table></div>
<h2>Preprint</h2><p>É a versão que o próprio autor põe em um servidor aberto. O SciELO Preprints avisa que o texto “não foi revisado por pares” (SciELO Preprints, 2025, n.p.). A vantagem é a rapidez: em poucos dias, outras pessoas podem ler e comentar. O cuidado fica com quem usa, porque os resultados ainda não foram conferidos por ninguém de fora.</p>
<h2>Ahead of print</h2><p>Aqui o artigo já foi aprovado. A revista o coloca no ar antes de fechar o número, com DOI, e o texto espera apenas o volume e as páginas. Para quem publicou, é um alívio, porque ele já pode ser lido e citado.</p>
<h2>Na hora de citar</h2><p>Prefira sempre a versão mais avançada. Se encontrou um preprint, procure o título no site da revista ou em uma base de dados, para ver se já foi publicado. Quando só existir o preprint, informe isso na referência. No ahead of print, indique o que já houver, como o DOI e o ano, e volte à página antes de entregar o trabalho.</p>
<div class="ex"><b>Um hábito que ajuda</b><p>Ao salvar um artigo, escreva a fase no nome do arquivo, como em “lima-2026-preprint”. Meses depois, ninguém lembra de onde veio o PDF.</p></div>
<h2>Antes de publicar um preprint seu</h2><p>Leia a política da revista em que você pretende sair. Algumas aceitam textos já divulgados em servidores, e outras não. Converse também com quem assina o trabalho com você, porque a publicação fica registrada e pode ser encontrada por qualquer pessoa.</p>
<h2>Fonte</h2><p class="f">SCIELO PREPRINTS. <strong>Sobre o servidor</strong>. São Paulo: SciELO, 2025. Disponível em: <a href="https://preprints.scielo.org/index.php/scielo/about">preprints.scielo.org</a>. Acesso em: 26 dez. 2026.</p>"""),

("2027-02-01", "Seleção", "como-recortar-o-tema-do-projeto", "Como recortar o tema do projeto de pesquisa",
 "Do assunto enorme a uma pergunta que cabe em dois anos de mestrado.",
 "projeto", "Ilustração de um quadro com o plano de pesquisa para dois anos",
 """<p class="ld">“Quero estudar a leitura no Brasil.” O interesse é ótimo, e o tema não cabe em nenhum mestrado. Recortar é decidir o que fica de fora, com um motivo que você consiga explicar.</p>
<h2>Tema ainda não é problema</h2><p>Bibliotecas escolares são um tema. “Como os estudantes escolhem os livros em uma biblioteca escolar?” já é um problema de pesquisa, porque pede resposta. Escreva a sua pergunta em uma linha, com ponto de interrogação. Se a resposta for sim ou não, troque o começo por como, por que ou de que maneira.</p>
<h2>Três limites para testar</h2><div class="t"><table><tr><th>Limite</th><th>Pergunta</th><th>Exemplo inventado</th></tr><tr><td>Período</td><td>De quando até quando?</td><td>De 1950 a 1959, enquanto a seção de cartas existiu com esse nome</td></tr><tr><td>Lugar</td><td>Onde?</td><td>Uma revista de circulação nacional, lida no acervo da biblioteca estadual</td></tr><tr><td>Material</td><td>Com quais fontes?</td><td>As cartas publicadas, sem as reportagens</td></tr></table></div><p>Desconfie do “até hoje”. Escolha um ano final e diga o que aconteceu nele.</p>
<h2>Faça a conta do tempo</h2><p>Conte quantas cartas, entrevistas ou documentos o recorte reúne e quanto tempo você leva com um. Se são 400 cartas e cada uma pede meia hora, só a primeira leitura toma 200 horas. O projeto pode ser bom e, ainda assim, não caber na sua semana.</p>
<h2>Justifique a escolha</h2><p>A banca vai perguntar por que esse período e não outro. “Porque gosto” é um começo fraco. Complete a frase “sem esta pesquisa, continuaríamos sem saber...” e junte uma fonte que mostre a lacuna.</p>
<div class="ex"><b>Antes e depois</b><p>Antes: a leitura feminina no Brasil do século XX.</p><p>Depois: o que as leitoras de uma revista dos anos 1950 diziam sobre a escola nas cartas publicadas entre 1950 e 1959.</p></div>
<h2>Leia a linha de pesquisa</h2><p>Um projeto bem recortado também precisa encontrar quem o oriente. Leia a descrição da linha e um trabalho recente de quem faz parte dela. Se o seu recorte conversa com os dois, diga isso no texto, em uma ou duas frases.</p>
<p>Vai para a entrevista? O livro <a href="/livro/diante-da-banca-de-selecao.pdf">Diante da banca, de seleção</a>, gratuito, ajuda a defender essas escolhas em voz alta.</p>"""),

("2027-02-08", "Publicar", "artigo-no-lattes", "Artigo enviado, aceito ou publicado: o que vai para o Lattes",
 "Onde registrar cada fase, sem repetir o mesmo trabalho em dois lugares.",
 "lattes", "Ilustração de um currículo na tela ao lado de uma pasta de comprovantes",
 """<p class="ld">O artigo saiu da sua mão, e bate a vontade de pôr no currículo. O lugar certo depende da fase em que ele está, e uma delas ainda não entra.</p>
<h2>Um artigo, três fases</h2><div class="t"><table><tr><th>Fase</th><th>Onde entra</th><th>O que guardar</th></tr><tr><td>Enviado, sem resposta</td><td>Ainda não entra</td><td>O e-mail de confirmação do envio</td></tr><tr><td>Aceito</td><td>Produções, Produção bibliográfica, Artigos aceitos para publicação</td><td>A carta ou o e-mail de aceite</td></tr><tr><td>Publicado</td><td>Produções, Produção bibliográfica, Artigos completos publicados em periódicos</td><td>O PDF e o endereço com DOI</td></tr></table></div>
<h2>Quando o aceito vira publicado</h2><p>Mude o registro que já existe e acrescente volume e páginas. Criar outro deixa o mesmo trabalho em dois lugares, e quem avalia o currículo percebe. Com o DOI, o Lattes preenche boa parte dos campos. Confira tudo depois, sobretudo a ordem dos nomes.</p>
<h2>E o trabalho de congresso?</h2><p>A fala e o texto são coisas diferentes, e cada uma tem o seu registro. A apresentação vai para “Apresentação de trabalho e palestra”. O texto que saiu nos anais vai para “Trabalhos publicados em anais de eventos”. Se você só assistiu, o lugar é a aba Eventos.</p>
<h2>Resenha conta como artigo?</h2><p>O manual da UFSC manda registrar a resenha em “Outra produção bibliográfica”, mesmo quando ela sai em revista acadêmica. Alguns programas orientam de outro modo, então pergunte à secretaria do seu.</p>
<div class="ex"><b>Antes de fechar a página</b><p>Salvar o item não basta. No fim, clique em “Enviar ao CNPq”. A atualização aparece em até 24 horas. No dia seguinte, abra a página pública e confira.</p></div>
<h2>Guarde o comprovante no mesmo dia</h2><p>O Lattes não recebe documentos, mas concursos e seleções costumam pedi-los. Crie uma pasta por ano e comece o nome do arquivo pela data. Procurar um certificado de quatro anos atrás na véspera de um edital custa uma tarde inteira.</p>
<p>O livro <a href="/livro/onde-isso-entra-no-lattes.pdf">Onde isso entra no Lattes?</a>, gratuito, mostra o caminho de 49 atividades, uma por página.</p>
<h2>Fonte</h2><p class="f">CONSELHO NACIONAL DE DESENVOLVIMENTO CIENTÍFICO E TECNOLÓGICO. <strong>Manual de preenchimento do currículo Lattes</strong>. Brasília, DF: CNPq, [202-]. Os menus foram conferidos em dezembro de 2026. O manual da UFSC está nas fontes do livro.</p>"""),

("2027-02-15", "Escrever", "fichamento-que-ajuda-a-escrever", "Fichamento que ajuda a escrever",
 "Como separar cópia, resumo e ideia sua para não se perder na hora do texto.",
 "fichamento", "Ilustração de três fichas: cópia, resumo e ideia minha",
 """<p class="ld">Você leu o livro inteiro, encheu dez páginas de trechos copiados e, na hora de escrever, não sabe o que fazer com eles. O problema costuma estar no jeito de anotar.</p>
<h2>Copiar parece trabalho</h2><p>Transcrever trechos longos dá a sensação de avanço e adia a parte difícil, que é dizer o que aquilo significa para a sua pesquisa. Um bom fichamento guarda poucas citações e muito do que você pensou enquanto lia.</p>
<h2>Separe três coisas</h2><div class="t"><table><tr><th>O que é</th><th>Como marcar</th><th>Para que serve</th></tr><tr><td>Cópia</td><td>Entre aspas, com a página ao lado</td><td>Virar citação direta</td></tr><tr><td>Resumo</td><td>Com as suas palavras, e a página</td><td>Virar paráfrase, com a fonte</td></tr><tr><td>Ideia sua</td><td>Com uma cor ou a palavra “eu”</td><td>Começar um parágrafo</td></tr></table></div><p>A marca evita que, meses depois, a frase de outra pessoa entre no seu texto como se fosse lembrança sua.</p>
<h2>Uma ficha que rende</h2><div class="ex"><b>Exemplo com um livro inventado</b><p>LIMA, A. <em>Bibliotecas de portas fechadas</em>. 2020.</p><p>Cópia: “a escola ensina a ler, mas esquece de deixar ler” (p. 12).</p><p>Resumo: para a autora, escolher o livro faz parte de aprender a ler (p. 31).</p><p>Eu: isso ajuda a explicar as cartas em que as leitoras pedem sugestões de livros. Usar no capítulo 2.</p></div>
<h2>Termine com uma frase</h2><p>Antes de guardar a ficha, responda em uma linha: para que este texto me serve? Se a resposta não vier, talvez ele não precise entrar no trabalho. Isso também ajuda a decidir o que reler.</p>
<h2>Caderno, planilha ou programa?</h2><p>Qualquer um funciona, desde que você consiga procurar. No caderno, numere as páginas e faça um índice. No computador, use sempre as mesmas palavras para o mesmo assunto. O que não funciona é começar um sistema novo a cada livro.</p>
<h2>Da ficha ao parágrafo</h2><p>Abra só as anotações marcadas como suas e escreva a partir delas. Depois, volte às cópias e aos resumos para apoiar o que você disse. O parágrafo nasce de uma ideia sua, e as fontes entram para sustentá-la.</p>
<p>Para ver a diferença entre citar e parafrasear, leia <a href="/artigos/citacao-direta-parafrase-e-apud.html">Citação direta, paráfrase e apud, com exemplos</a>.</p>"""),

("2027-02-22", "Banca", "o-que-fazer-antes-da-defesa", "O que fazer nas semanas antes da defesa",
 "Reler, conhecer a banca, dividir o tempo da fala e aprender a parar.",
 "defesa", "Ilustração de uma sala de defesa com projeção e um copo de água",
 """<p class="ld">O texto foi entregue, e a defesa está marcada. As semanas que sobram servem para conhecer de novo o próprio trabalho, agora com os olhos de quem vai perguntar.</p>
<h2>Releia como se fosse de outra pessoa</h2><p>Procure os problemas antes da banca. Confira se cada objetivo tem um capítulo que responde a ele, se a pergunta da introdução é a mesma da conclusão e se os números do texto batem com os das tabelas. Cole marcadores nas páginas que você vai querer achar depressa, como a do critério de seleção.</p>
<h2>Achou um erro?</h2><p>Leve uma errata impressa, com quatro colunas: folha, linha, onde se lê, leia-se. Ela serve para número errado, nome trocado ou dado que muda o sentido. Vírgula e digitação você corrige na versão final.</p>
<h2>Leia um texto de cada pessoa da banca</h2><p>Uma hora com o Lattes e um artigo recente já muda a conversa. Você descobre que assuntos interessam a cada uma e consegue prever parte das perguntas.</p>
<h2>Divida o tempo a favor dos resultados</h2><div class="t"><table><tr><th>Parte da fala</th><th>Em 20 minutos</th></tr><tr><td>Abertura e tema</td><td>2 minutos</td></tr><tr><td>Pergunta e objetivos</td><td>2 minutos</td></tr><tr><td>Teoria</td><td>2 minutos</td></tr><tr><td>Método e material</td><td>4 minutos</td></tr><tr><td>Resultados</td><td>7 minutos</td></tr><tr><td>Limites e conclusão</td><td>3 minutos</td></tr></table></div><p>A banca já leu o trabalho. Use a fala para mostrar o que você descobriu. Decida antes que slide pode ser pulado, para não correr no fim.</p>
<h2>Treine a resposta curta</h2><p>Um guia de Gomes e Moreira aconselha: “Quando lhe é colocada uma questão, tome o seu tempo” (Gomes; Moreira, 2013, p. 5). Ouça até o fim, anote uma palavra e responda já na primeira frase. A explicação vem depois. Quando terminar, pare e espere.</p>
<div class="ex"><b>Frases para ter à mão</b><p>“Pode repetir a segunda parte?”</p><p>“Concordo. Vou incluir na versão final.”</p><p>“Entendo. Fiz outra escolha porque...”</p></div>
<h2>Na véspera</h2><p>Teste o arquivo em outro computador, separe água e um exemplar marcado, e durma. Ler um livro novo na última noite traz dúvidas sem tempo de resolvê-las.</p>
<p>O livro <a href="/livro/diante-da-banca-de-defesa.pdf">Diante da banca, de defesa</a>, gratuito, tem 48 perguntas com exemplos de resposta.</p>
<h2>Fonte</h2><p class="f">GOMES, Marta Castilho; MOREIRA, Inês Franco. <strong>Como se preparar para a defesa de uma dissertação de mestrado</strong>. Lisboa: Instituto Superior Técnico, 2013. Acesso em: 28 dez. 2026.</p>"""),
]

from site_artigos_dezembro import DEZEMBRO  # noqa: E402
NOVOS += DEZEMBRO
