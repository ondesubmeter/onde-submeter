# Onde Submeter

Posts do Instagram @ondesubmeter. Um merge na `main` que traga algo em `posts/` publica no Instagram: só a dona ou o dono do perfil faz o merge.

- Comandos `gh pr ...` não funcionam nas sessões do Claude. Use a API REST:
  - listar: `gh api 'repos/ondesubmeter/onde-submeter/pulls?state=all&per_page=100' --jq '.[] | [.number,.state,.title,.html_url]'`
  - criar: `gh api repos/ondesubmeter/onde-submeter/pulls -f title='...' -f head=BRANCH -f base=main -F body=@arquivo.md`
- Arte: `python3 arte.py posts/AAAA-MM-DD-N` (lê `dados.json`, grava `imagem.jpg`).
- A lista de chamadas da Faculdade de Educação da Unicamp traz Qualis e links, e serve como ponto de partida: https://portal.fe.unicamp.br/pesquisa/revistas-com-chamadas-abertas/ . Confirme sempre na página da revista.
- Exemplo completo de post e de proposta: pull request de `post-2026-12-18-1`.
