"""Publica no Instagram o proximo post da fila, um por vez.

A fila sao as pastas de posts/ na main (dados.json, imagem.jpg e legenda.txt)
que ainda nao tem publicado.txt. Entrar na main e a aprovacao do post.

Usa a API do Instagram com login unificado. O token (INSTAGRAM_TOKEN) e o
numero da conta (INSTAGRAM_ID) ficam nos segredos do GitHub, fora do codigo.
Uso: python publicar.py testar
     python publicar.py publicar            (publica ja)
     python publicar.py publicar manha|noite (so se a agenda.json previr)
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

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


def fila(turno=""):
    """Posts aprovados e ainda nao publicados, do prazo mais curto ao mais longo.

    Revistas de fluxo continuo (sem prazo) vao para o fim da fila de manha e
    para o comeco a noite, para alternar os dois tipos.
    """
    hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    posts = []
    for imagem in POSTS.glob("*/imagem.jpg"):
        pasta = imagem.parent
        if (pasta / "publicado.txt").exists() or not (pasta / "legenda.txt").exists():
            continue
        dados = json.loads((pasta / "dados.json").read_text(encoding="utf-8"))
        if dados["envio"] == "Fluxo contínuo":
            prazo = date.min if turno == "noite" else date.max
            posts.append((prazo, pasta.name, pasta))
            continue
        prazo = datetime.strptime(dados["envio"], "%d/%m/%Y").date()
        if prazo < hoje:
            print(f"Pulado, prazo vencido: {pasta.name}")
            continue
        posts.append((prazo, pasta.name, pasta))
    return [pasta for _, _, pasta in sorted(posts)]


def e_hora(turno, hoje):
    """Diz se a agenda (agenda.json) preve post neste dia e turno."""
    agenda = json.loads(Path("agenda.json").read_text(encoding="utf-8"))
    if hoje.isoformat() in agenda["dias_sem_post"]:
        return False
    for periodo in agenda["dois_por_dia"]:
        if periodo["de"] <= hoje.isoformat() <= periodo["ate"]:
            return True
    return turno == "manha" and hoje.isoweekday() in agenda["dias_normais"]


def main():
    conta = testar()
    turno = sys.argv[2] if len(sys.argv) > 2 else ""
    posts = fila(turno)
    print(f"Na fila: {len(posts)}")
    if sys.argv[1:2] != ["publicar"]:
        return 0
    if turno:
        hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
        if not e_hora(turno, hoje):
            print("Sem post previsto para agora")
            return 0
    falhou = False
    for pasta in posts:
        try:
            publicar_pasta(conta, pasta)
            break  # um post por vez
        except ErroAPI as erro:
            falhou = True
            print(f"Falhou: {pasta.name}. {erro}")  # nada saiu: tenta o seguinte
    return 1 if falhou else 0


if __name__ == "__main__":
    sys.exit(main())
