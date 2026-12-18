"""Publica no Instagram as pastas novas de posts/ (imagem.jpg + legenda.txt).

Usa a API do Instagram com login unificado. O token (INSTAGRAM_TOKEN) e o
numero da conta (INSTAGRAM_ID) ficam nos segredos do GitHub, fora do codigo.
Uso: python publicar.py testar | python publicar.py publicar
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = os.environ.get("IG_API", "https://graph.facebook.com/v27.0")
PAUSA = float(os.environ.get("IG_PAUSA", "5"))
POSTS = Path("posts")


class ErroAPI(Exception):
    """A Meta recusou o pedido: nada foi publicado."""


def chamar(metodo, caminho, **dados):
    dados["access_token"] = os.environ["INSTAGRAM_TOKEN"].strip()
    corpo = urllib.parse.urlencode(dados)
    url = f"{API}/{caminho}"
    if metodo == "GET":
        pedido = urllib.request.Request(f"{url}?{corpo}")
    else:
        pedido = urllib.request.Request(url, data=corpo.encode(), method="POST")
    try:
        with urllib.request.urlopen(pedido, timeout=60) as resposta:
            return json.load(resposta)
    except urllib.error.HTTPError as erro:
        texto = erro.read().decode(errors="replace")
        if erro.code >= 500:
            raise RuntimeError(f"Falha no servidor da Meta ({erro.code})") from None
        try:
            texto = json.loads(texto)["error"]["message"]
        except (ValueError, KeyError, TypeError):
            pass
        raise ErroAPI(f"A Meta recusou ({erro.code}): {texto}") from None


def testar():
    conta = os.environ["INSTAGRAM_ID"].strip()
    nome = chamar("GET", conta, fields="username")["username"]
    print(f"Conexao certa: @{nome}")
    return conta


def publicar_pasta(conta, pasta):
    legenda = (pasta / "legenda.txt").read_text(encoding="utf-8").strip()
    if len(legenda) > 2200:
        raise ErroAPI("A legenda passa de 2.200 caracteres")
    endereco = (
        f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/"
        f"{os.environ['GITHUB_SHA']}/{urllib.parse.quote(str(pasta))}/imagem.jpg"
    )
    item = chamar("POST", f"{conta}/media", image_url=endereco, caption=legenda)["id"]
    for _ in range(24):
        estado = chamar("GET", item, fields="status_code")["status_code"]
        if estado == "FINISHED":
            break
        if estado in ("ERROR", "EXPIRED"):
            raise ErroAPI(f"A imagem nao foi aceita ({estado})")
        time.sleep(PAUSA)
    else:
        raise ErroAPI("A imagem demorou demais para ser processada")

    # A marca vem antes do envio: se a conexao cair, o post nao sai em dobro.
    marca = pasta / "publicado.txt"
    marca.write_text("INCERTO: confira no Instagram antes de tentar de novo\n")
    try:
        post = chamar("POST", f"{conta}/media_publish", creation_id=item)["id"]
    except ErroAPI:
        marca.unlink()
        raise
    marca.write_text(f"Publicado. ID {post}\n")
    print(f"Publicado: {pasta.name}")


def main():
    conta = testar()
    if sys.argv[1:] != ["publicar"]:
        return 0
    falhas = 0
    novas = [p.parent for p in sorted(POSTS.glob("*/imagem.jpg"))
             if (p.parent / "legenda.txt").exists()
             and not (p.parent / "publicado.txt").exists()]
    if not novas:
        print("Nenhum post novo")
    for pasta in novas:
        try:
            publicar_pasta(conta, pasta)
        except Exception as erro:
            falhas += 1
            print(f"Falhou: {pasta.name}. {erro}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
