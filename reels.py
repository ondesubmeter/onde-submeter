"""Publica no Instagram o reels da semana (feed e aba Reels), um por vez.

Cada pasta de reels/ tem o nome AAAA-MM-DD-assunto, com video.mp4, capa.jpg e
legenda.txt. Sai na data da pasta; se falhar, vale tentar por mais seis dias.
Uso: python reels.py testar     (envia o proximo a Meta, sem publicar)
     python reels.py publicar
"""
import os
import sys
import time
import urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import publicar as ig

REELS = Path("reels")


def pendentes():
    return [p for p in sorted(REELS.glob("20??-??-??-*")) if not (p / "publicado.txt").exists()]


def enviar(conta, pasta):
    legenda = (pasta / "legenda.txt").read_text(encoding="utf-8").strip()
    if len(legenda) > 2200:
        raise ig.ErroAPI("A legenda passa de 2.200 caracteres")
    base = (f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/"
            f"{os.environ['GITHUB_SHA']}/{urllib.parse.quote(pasta.as_posix())}")
    item = ig.chamar("POST", f"{conta}/media", media_type="REELS", video_url=f"{base}/video.mp4",
                     cover_url=f"{base}/capa.jpg", caption=legenda, share_to_feed="true")["id"]
    for _ in range(120):
        estado = ig.chamar("GET", item, fields="status_code")["status_code"]
        if estado == "FINISHED":
            return item
        if estado in ("ERROR", "EXPIRED"):
            raise ig.ErroAPI(f"O video nao foi aceito ({estado})")
        time.sleep(ig.PAUSA)
    raise ig.ErroAPI("O video demorou demais para ser processado")


def main():
    conta = ig.testar()
    lista = pendentes()
    print(f"Reels na fila: {len(lista)}")
    if sys.argv[1:2] != ["publicar"]:
        if lista:
            enviar(conta, lista[0])
            print(f"A conta aceita o reels {lista[0].name}. Nada foi publicado.")
        return 0
    hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    for pasta in lista:
        dia = date.fromisoformat(pasta.name[:10])
        if not dia <= hoje <= dia + timedelta(days=6):
            continue
        item = enviar(conta, pasta)
        # A marca vem antes: se a conexao cair, o reels nao sai em dobro.
        marca = pasta / "publicado.txt"
        marca.write_text("INCERTO: confira no Instagram antes de tentar de novo\n")
        try:
            pronto = ig.chamar("POST", f"{conta}/media_publish", creation_id=item)["id"]
        except ig.ErroAPI:
            marca.unlink()
            raise
        marca.write_text(f"Publicado em {hoje}. ID {pronto}\n")
        print(f"Publicado: {pasta.name}")
        return 0
    print("Nenhum reels para hoje")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ig.ErroAPI as erro:
        print(f"Falhou. {erro}")
        sys.exit(1)
