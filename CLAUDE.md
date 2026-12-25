# Onde Submeter

Posts do Instagram @ondesubmeter. O merge de uma proposta na `main` aprova os posts e os coloca na fila: a decisão é sempre da dona ou do dono do perfil, que faz o merge no GitHub ou responde "ok" no chat à proposta apresentada ali (veja "Aprovação pelo chat" em `PREPARAR_LOTE.md`). Nunca envie `posts/` direto à `main`.

- A ação do GitHub publica um post da fila às segundas, quartas e sextas, às 8h, do prazo mais curto ao mais longo, e pula os vencidos. Nos períodos de `dois_por_dia` em `agenda.json`, publica todo dia às 8h e às 18h; nos de `tres_por_dia`, às 8h, às 13h e às 18h. `dias_sem_post` suspende o dia. A opção `lote` da ação publica vários posts em sequência: só use quando a pessoa pedir no chat. `dados.json` precisa ter `envio` em DD/MM/AAAA ou exatamente `Fluxo contínuo`, que fica no fim da fila.
- Para montar um lote, siga `PREPARAR_LOTE.md`.
- Comandos `gh pr ...` não funcionam nas sessões do Claude. Use a API REST:
  - listar: `gh api 'repos/ondesubmeter/onde-submeter/pulls?state=all&per_page=100' --jq '.[] | [.number,.state,.title,.html_url]'`
  - criar: `gh api repos/ondesubmeter/onde-submeter/pulls -f title='...' -f head=BRANCH -f base=main -F body=@arquivo.md`
- Arte: `python3 arte.py posts/AAAA-MM-DD-N` (lê `dados.json`, grava `imagem.jpg`).
- A lista de chamadas da Faculdade de Educação da Unicamp traz Qualis e links, e serve como ponto de partida: https://portal.fe.unicamp.br/pesquisa/revistas-com-chamadas-abertas/ . Confirme sempre na página da revista.
- Exemplo completo de post e de proposta: pasta `posts/2026-12-18-1` e pull request 1.
- Site (https://ondesubmeter.com.br/): `python3 gerar_site.py` junta `site_modelo.html` e os posts da `main` em `docs/index.html`, que não vai para o repositório. A ação `site.yml` o publica a cada mudança na `main` e todo dia às 6h. Instituição nova sem cidade: acrescente em `site_lugares.json`. A etiqueta “Próxima atualização” mostra sempre o próximo dia 20. Os temas das estatísticas ficam na lista `TEMAS` do modelo.
- Stories: `story.py` e a ação `stories.yml`, todo dia às 9h. Publica as chamadas do dia e, às segundas, os prazos que vencem em até dez dias. A dona ou o dono do perfil autorizou esses dois tipos no chat em 24/12/2026. Avisos avulsos (concursos para docentes de Humanas) ficam em `stories/avisos/AAAA-MM-DD-nome/` (1.jpg, 2.jpg ou 1.mp4..., `ate.txt` e, para sair às 18h em vez das 9h, `hora.txt`, com um cron próprio em `stories.yml`), com dados conferidos no edital oficial, e saem na data da pasta. Os vídeos das datas de 2027 (59, um por data ou profissão de Humanas) já estão ali, a pedido no chat em 24/12/2026.
- Chamadas vencidas: `encerradas.py` e a ação `encerradas.yml`, todo dia por volta das 10h, comentam uma vez em cada post cujo prazo passou (até cinco por dia) e anotam em `encerrada.txt`. Autorizado no chat em 24/12/2026. Se o prazo for prorrogado, corrija `envio` em `dados.json`.
