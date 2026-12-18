#!/usr/bin/env bash
# Publica N posts da fila, com intervalo em minutos. Uso: publicar_lote.sh 12 25
# Anota cada post no repositorio logo depois do envio, para nunca repetir.
set -u
quantidade="$1"; intervalo="${2:-0}"; falhas=0
git config user.name "Onde Submeter"
git config user.email "actions@users.noreply.github.com"
for ((i = 1; i <= quantidade; i++)); do
  GITHUB_SHA="$(git rev-parse HEAD)"; export GITHUB_SHA
  python3 publicar.py publicar || falhas=$((falhas + 1))
  git add posts
  if ! git diff --cached --quiet; then
    git commit -qm "Marca posts publicados"
    if ! { git pull -q --rebase origin main && git push -q origin HEAD:main; }; then
      echo "Nao consegui anotar o post. Parei para nao repetir."; exit 1
    fi
  fi
  [ "$falhas" -ge 3 ] && { echo "Tres falhas: parei."; exit 1; }
  [ "$i" -lt "$quantidade" ] && sleep "$((intervalo * 60))"
done
[ "$falhas" -eq 0 ]
