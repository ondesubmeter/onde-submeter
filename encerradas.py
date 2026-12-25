"""Comenta nos posts cujo prazo já passou: python3 encerradas.py [testar|comentar]

testar      só lê: diz se a chave permite comentar e o que seria comentado hoje
comentar    comenta uma vez em cada post vencido e anota em encerrada.txt
"""
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import publicar as ig

MARCA = "Chamada encerrada em"
MAXIMO = 5  # por dia, para não parecer spam; o resto fica para o dia seguinte


def vencidos(hoje):
    saida = []
    for pasta in Path("posts").iterdir():
        feito, dados = pasta / "publicado.txt", pasta / "dados.json"
        if not (feito.exists() and dados.exists()) or (pasta / "encerrada.txt").exists():
            continue
        achado = re.search(r"ID (\d+)", feito.read_text())
        envio = json.loads(dados.read_text())["envio"]
        if not achado or envio == "Fluxo contínuo":
            continue
        prazo = datetime.strptime(envio, "%d/%m/%Y").date()
        if prazo < hoje:
            saida.append((prazo, pasta, achado[1]))
    return sorted(saida)


def main(acao):
    hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    lista = vencidos(hoje)
    ig.testar()
    if acao == "testar":
        try:
            dadas = [p["permission"] for p in ig.chamar("GET", "me/permissions")["data"] if p["status"] == "granted"]
            print("Permissoes:", ", ".join(sorted(dadas)))
            print("Pode comentar:", "sim" if "instagram_manage_comments" in dadas else "NAO")
            print("Pode apagar:", "sim" if "instagram_manage_contents" in dadas else "NAO")
        except ig.ErroAPI as erro:
            print("Nao deu para ler as permissoes:", erro)
        print(f"Vencidos sem comentario: {len(lista)}")
        return 0
    falhas = 0
    for n, (prazo, pasta, post) in enumerate(lista[:MAXIMO]):
        if n:
            time.sleep(float(os.environ.get("IG_ESPERA", "30")))
        try:
            ig.chamar("GET", post, fields="id")
        except ig.ErroAPI:
            (pasta / "encerrada.txt").write_text("O post não está mais no perfil.\n")
            continue
        try:
            ja = ig.chamar("GET", f"{post}/comments", fields="text", limit=50).get("data", [])
            if not any(MARCA in c.get("text", "") for c in ja):
                ig.chamar("POST", f"{post}/comments",
                          message=f"{MARCA} {prazo:%d/%m/%Y}. As que estão abertas ficam no link da bio.")
            (pasta / "encerrada.txt").write_text(f"Comentado em {hoje:%d/%m/%Y}.\n")
            print("Comentado:", pasta.name)
        except (ig.ErroAPI, RuntimeError, OSError) as erro:
            falhas += 1
            print("Falhou:", pasta.name, erro)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "testar"))
