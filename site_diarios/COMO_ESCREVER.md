# Artigos de “Pesquisa em pauta”

Três artigos por semana, às segundas, quartas e sextas, no ar às 8h. Em 30/12/2026, a pessoa escreveu no chat: “deixe tres por semana então, não precisa da minha aprovação, pode ir postando”. Só publique o que passar em tudo o que está aqui. **Na dúvida sobre um fato, tire o fato. Se não houver um texto bom, não publique: um dia sem artigo é melhor do que um artigo fraco ou errado.**

## Por que o rigor

O Google pune páginas feitas em quantidade só para aparecer na busca e que não acrescentam nada a quem lê. Cada texto precisa resolver uma dúvida real, com algo que não esteja em qualquer site: comparação de normas lidas na fonte, modelo pronto, tabela, exemplo passo a passo.

## Passos

1. `git fetch` e ramo novo a partir de `origin/main`.
2. `python3 motor_artigos.py situacao`: mostra o próximo dia vazio, o estoque e os títulos já usados. Se ele disser que o estoque está cheio, pare.
3. Escolha o tema. Primeiro, veja se há novidade oficial dos últimos dias que mude a vida de quem pesquisa em Humanas (Capes, CNPq, ABNT, SciELO, universidades, comitês de ética). Só use se a página oficial abrir e confirmar data e conteúdo. Sem novidade, pegue a primeira pauta livre de `pautas.md`, sem repetir o assunto (Publicar, Escrever...) do texto anterior.
4. Confira os fatos na fonte. Os livros gratuitos em `docs/livro/` já foram conferidos em dezembro de 2026 e podem ser lidos com `pdftotext -layout`. Para regra, prazo, edital ou número, abra a página oficial e anote o endereço e a data. Citação direta: até 25 palavras, copiada da fonte, com página ou n.p. Sem fonte aberta por você, não cite. Não use dado de blog.
5. Escreva `site_diarios/AAAA-MM-DD.json`, com os mesmos campos dos que já existem (use um como molde). Em `conferencia`, liste cada citação, número e regra, com o lugar em que foi conferido.
6. `python3 motor_artigos.py desenha ARQUIVO` e abra a imagem em `docs/artigos/img/`: nada cortado, nada sobreposto.
7. Story que anuncia o artigo (pedido no chat em 02/01/2027: todo artigo novo tem um). No mesmo JSON, escreva `"story": {"perg": "...", "A": ["título", "frase"], "B": ["título", "frase"]}`: uma situação ou dúvida que o texto resolve (até 60 letras) e duas coisas curtas que estão no próprio artigo (títulos até 26 letras, frases até 75). Nada que não esteja no texto. Depois, `cd stories/artigos && python3 gerar.py ver SLUG`, abra `previa.png` (nada cortado) e rode `python3 gerar.py grava SLUG`. O vídeo fica em `stories/avisos/AAAA-MM-DD-artigo-SLUG/` e sai sozinho às 9h do dia do artigo. Precisa de ffmpeg e numpy.
8. `python3 motor_artigos.py confere ARQUIVO`: só siga com OK. Corrija o texto; não afrouxe a conferência.
9. Releia o texto inteiro como quem não é da área. Depois confira de novo cada item de `conferencia`.
10. `python3 gerar_site.py` precisa terminar sem erro.
11. Risque a pauta usada em `pautas.md` (troque `- [ ]` por `- [x]`). Quando restarem menos de 15 livres, acrescente dez.
12. Commit, envio do ramo, proposta pela API REST e merge (o texto só aparece às 8h do dia dele). O commit deve ter apenas o texto, a ilustração, `pautas.md` e a pasta do story (`1.mp4`, `ate.txt` e `hora.txt`).

## Como escrever

- 500 a 700 palavras, com começo que mostra uma situação de quem pesquisa; o parágrafo de abertura leva `class="ld"`.
- Quatro intertítulos ou mais, uma tabela ou um exemplo. Exemplo inventado traz a palavra “inventado”; modelo traz “para adaptar”.
- Linguagem simples e direta, frases de tamanhos variados, tom de colega. Trate por “você”. Evite marcar o gênero de quem lê.
- Sem travessões, sem aspas retas, “em uma” e nunca “numa”. Sem pergunta retórica, sem elogio vazio, sem “não é X, é Y”, sem conectores automáticos e sem listas de três quando der para usar duas ou quatro.
- Ao menos um link para outro artigo que já esteja no ar e, quando couber, para o livro gratuito ou a ferramenta do assunto. Não anuncie os guias pagos. O livro citado vira um cartão com a capa: escreva a citação em uma frase só, no padrão `O livro <a href="/livro/arquivo.pdf">Nome</a>, gratuito, faz tal coisa.` (sem outra oração antes). Essa frase sai do parágrafo, e o resto precisa fazer sentido sem ela.
- Referências em ABNT no fim, em `<h2>Fonte</h2>` ou `<h2>Fontes</h2>`, com `class="f"`.
- Saúde mental, assédio e ética: cuidado redobrado e indicação de onde pedir ajuda. Nada de política partidária.
- Nunca copie trechos de outros sites nem reaproveite parágrafos dos artigos daqui.

## Etiquetas aceitas no texto

`p`, `h2`, `ul`, `li`, `strong`, `em`, `b`, `a`, `table`, `tr`, `th`, `td`, `div`. Tabela dentro de `<div class="t">`; exemplo em `<div class="ex">`.

## Ilustração (`cena`)

`fundo`: lilas, rosa, roxo, verde, amarelo, pessego ou coral (varie em relação aos últimos). `placa`: uma ou duas linhas curtas, até 14 letras cada. `icones`: de um a três nomes de `stories/editorias/icones.json`.
