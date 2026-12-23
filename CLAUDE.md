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
- Site (https://ondesubmeter.github.io/onde-submeter/): `python3 gerar_site.py` junta `site_modelo.html` e os posts da `main` em `docs/index.html`, que não vai para o repositório. A ação `site.yml` o publica a cada mudança na `main` e todo dia às 6h. Instituição nova sem cidade: acrescente em `site_lugares.json`. A etiqueta “Próxima atualização” mostra sempre o próximo dia 20. Os temas das estatísticas ficam na lista `TEMAS` do modelo.
