"""Stories do @ondesubmeter: chamadas do dia, prazos chegando ao fim e avisos.

preparar  desenha os stories de hoje em stories/AAAA-MM-DD/ e lista em lista.txt
testar    envia o primeiro a Meta sem publicar, para saber se a conta aceita
publicar  publica os de lista.txt que ainda nao sairam, um a um

Avisos avulsos (concursos, datas): stories/avisos/AAAA-MM-DD-nome/ com 1.jpg,
2.jpg ou 1.mp4... e ate.txt (ultimo dia em que ainda fazem sentido, AAAA-MM-DD).
Saem as 9h, no primeiro dia de stories a partir da data da pasta. Com hora.txt
(18), saem na rodada dessa hora, que precisa de um cron em stories.yml.
A variavel HORA diz qual e a rodada; a das 9h e a que leva as chamadas do dia.
"""
import html
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import publicar as ig

RAIZ = Path(__file__).resolve().parent
STORIES = Path("stories")
HORA = os.environ.get("HORA") or "9"
LISTA = "lista.txt" if HORA == "9" else f"lista-{HORA}.txt"
TZ = ZoneInfo("America/Sao_Paulo")
MES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
SEMANA = "segunda terça quarta quinta sexta sábado domingo".split()
PIN = (
    '<svg viewBox="0 0 100 130" width="62"><path d="M50 127C40 105 5 84 5 49A45 45 0 0 1 95 49C95 84 60 105 50 127Z" fill="#1A1530"/>'
    '<path d="M31 21H56L70 35V76H31Z" fill="#FCFBFF"/><path d="M56 21V35H70Z" fill="#FF7A45"/>'
    '<path d="M39 47H62M39 56H62M39 65H53" stroke="#1A1530" stroke-width="4"/></svg>'
)
FONTES = "@font-face{font-family:YS;src:url(fontes/young-serif-latin-400-normal.woff2)}" + "".join(
    f"@font-face{{font-family:IS;font-weight:{w};src:url(fontes/instrument-sans-latin-{w}-normal.woff2)}}" for w in (500, 600, 700)
)
BASE = FONTES + """
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font:500 36px/1.25 IS;color:#1A1530;padding:250px 70px 0;position:relative}
h1{font:400 104px/1.02 YS;letter-spacing:-.01em}.s{font:600 45px/1.25 IS;margin:20px 0 38px}
.m{position:absolute;left:70px;right:70px;top:1590px;display:flex;align-items:center;gap:20px;font:600 36px/1.2 IS}.m b{margin-left:auto;font:400 36px/1 YS}
.f{position:relative;background:#FCFBFF;border:6px solid #1A1530;display:grid;margin-bottom:27px;clip-path:polygon(0 0,calc(100% - 74px) 0,100% 74px,100% 100%,0 100%)}
.f:after{content:"";position:absolute;right:-6px;top:-6px;width:80px;height:80px;background:linear-gradient(45deg,#FF7A45 0 47%,#1A1530 47% 53%,transparent 53%)}
.x{overflow:hidden}.x small{color:#5B3FC0;display:block}.x h2{font:400 48px/1.1 YS;margin:10px 0 8px}
"""
DO_DIA = """
.f{grid-template:1fr 76px/150px 1fr;height:330px}.h{grid-row:1/3;background:#1A1530;color:#FCFBFF;font:400 70px/1 YS;display:grid;place-items:center}
.x{padding:20px 92px 10px 30px}.x small{font:600 32px/1 IS}.x p{font:500 31px/1.2 IS;white-space:nowrap;margin-right:-70px}
.z{background:#FF7A45;padding:0 30px;font:600 36px/76px IS}.z b{font-weight:700;float:right}
"""
DE_PRAZO = """
.f{grid-template-columns:230px 1fr;height:310px}.d{background:#FF7A45;display:flex;flex-direction:column;align-items:center;justify-content:center;border-right:6px solid #1A1530}
.d b{font:400 150px/.95 YS;font-variant-numeric:lining-nums}.d span{font:700 46px/1.1 IS}
.x{padding:24px 88px 14px 32px}.x small{font:700 34px/1 IS}.x p{font:500 31px/1.2 IS}
"""
# Diminui titulo e instituicao ate caberem inteiros. Devolve se tudo coube.
AJUSTE = """() => [...document.querySelectorAll('.x')].every(x => {
  const h = x.querySelector('h2'), p = x.querySelector('p');
  const cabe = () => p.getBoundingClientRect().bottom <= x.getBoundingClientRect().bottom - 10;
  let t = 48, w = 31;
  while (w > 22 && p.scrollWidth > p.clientWidth) p.style.fontSize = --w + 'px';
  while (t > 26 && !cabe()) h.style.fontSize = --t + 'px';
  return cabe() && p.scrollWidth <= p.clientWidth;
}) && document.querySelector('.m').offsetTop - [...document.querySelectorAll('.f')].pop().getBoundingClientRect().bottom > 10"""


def dados(pasta):
    return json.loads((pasta / "dados.json").read_text(encoding="utf-8"))


def prazo(d):
    return None if d["envio"] == "Fluxo contínuo" else datetime.strptime(d["envio"], "%d/%m/%Y").date()


def pagina(fundo, titulo, linha, estilo, fichas, rodape):
    return (
        f'<!doctype html><meta charset="utf-8"><style>{BASE}{estilo}</style><body style="background:{fundo}">'
        f'<h1>{titulo}</h1><p class="s">{linha}</p>{fichas}<div class="m">{PIN}{rodape}<b>@ondesubmeter</b></div>'
    )


def do_dia(agora):
    """Posts que ja sairam hoje e os que ainda saem, com a hora de cada um."""
    hoje = agora.date()
    saidas = subprocess.run(
        ["git", "log", "--diff-filter=A", "--format=@%cI", "--name-only", "--since=3 days ago", "--", "posts/*/publicado.txt"],
        capture_output=True, text=True, check=True).stdout
    itens, quando = [], None
    for linha in saidas.splitlines():
        if linha.startswith("@"):
            quando = datetime.fromisoformat(linha[1:]).astimezone(TZ)
        elif linha and quando.date() == hoje and Path(linha).exists():
            itens.append((quando.hour, Path(linha).parent))
    fila = ig.fila()
    for hora, turno in ((8, "manha"), (13, "tarde"), (18, "noite")):
        if hora > agora.hour and fila and ig.e_hora(turno, hoje):
            itens.append((hora, fila.pop(0)))
    return sorted(itens, key=lambda i: i[0])


def html_do_dia(itens, hoje):
    e = html.escape
    fichas = ""
    for hora, pasta in itens:
        d = dados(pasta)
        fichas += (
            f'<div class="f"><div class="h">{hora}h</div><div class="x"><small>{e(d["area"])}</small><h2>{e(d["titulo"])}</h2>'
            f'<p>{e(d["instituicao"])}</p></div><div class="z">'
            + (f'Envio até <b>{e(d["envio"])}</b>' if prazo(d) else "Envio <b>Fluxo contínuo</b>") + "</div></div>")
    titulo = "Chamadas de hoje" if len(itens) > 1 else "Chamada de hoje"
    linha = f"{SEMANA[hoje.weekday()].capitalize()}, {hoje.day} de {MES[hoje.month - 1]}"
    return pagina("#B8A6F5", titulo, linha, DO_DIA, fichas, "O link da revista está na legenda")


def html_prazos(hoje):
    """Chamadas ja publicadas no perfil que vencem nos proximos dez dias."""
    lista = []
    for marca in Path("posts").glob("*/publicado.txt"):
        d = dados(marca.parent)
        if prazo(d) and 0 <= (prazo(d) - hoje).days <= 10:
            lista.append((prazo(d), marca.parent.name, d))
    fichas = ""
    for quando, _, d in sorted(lista, key=lambda i: i[:2])[:3]:
        falta = (quando - hoje).days
        aviso = "É hoje" if not falta else "É amanhã" if falta == 1 else f"Faltam {falta} dias"
        fichas += (
            f'<div class="f"><div class="d"><b>{quando.day}</b><span>{MES[quando.month - 1][:3]}</span></div><div class="x"><small>{aviso}</small>'
            f'<h2>{html.escape(d["titulo"])}</h2><p>{html.escape(d["instituicao"])}</p></div></div>')
    return fichas and pagina("#DDBDF2", "Prazos chegando ao fim", "Confira o que vence nos próximos dias.", DE_PRAZO, fichas, "Os posts estão no perfil")


def preparar():
    from playwright.sync_api import sync_playwright

    agora = datetime.now(TZ)
    hoje = agora.date()
    destino = STORIES / hoje.isoformat()
    if (destino / LISTA).exists():
        print("Stories de hoje ja preparados")
        return 0
    for antiga in STORIES.glob("20??-??-??"):
        if date.fromisoformat(antiga.name) < hoje - timedelta(days=7):
            shutil.rmtree(antiga)
    destino.mkdir(parents=True, exist_ok=True)
    paginas = []
    itens = do_dia(agora)[-3:] if HORA == "9" else []
    if itens:
        paginas.append(("chamadas", html_do_dia(itens, hoje)))
    if HORA == "9" and hoje.weekday() == 0 and html_prazos(hoje):
        paginas.append(("prazos", html_prazos(hoje)))
    lista = []
    temporario = RAIZ / ".arte.html"
    with sync_playwright() as p:
        aba = p.chromium.launch().new_page(viewport={"width": 1080, "height": 1920})
        for nome, texto in paginas:
            temporario.write_text(texto, encoding="utf-8")
            aba.goto(temporario.as_uri())
            aba.evaluate("document.fonts.ready.then(() => true)")
            if not aba.evaluate(AJUSTE):
                print(f"Texto nao coube, story descartado: {nome}")
                continue
            aba.screenshot(path=str(destino / f"{nome}.jpg"), type="jpeg", quality=92)
            lista.append(f"{destino.as_posix()}/{nome}.jpg")
    temporario.unlink(missing_ok=True)
    atrasado = False
    for aviso in sorted((STORIES / "avisos").glob("20??-??-??-*")):
        ate = date.fromisoformat((aviso / "ate.txt").read_text().strip())
        hora = (aviso / "hora.txt").read_text().strip() if (aviso / "hora.txt").exists() else "9"
        dia = date.fromisoformat(aviso.name[:10])
        if hora == HORA and dia <= hoje <= ate and not (aviso / "publicado.txt").exists():
            # Os do proprio dia saem todos; atrasado, so um por dia.
            if dia < hoje and atrasado:
                continue
            atrasado = atrasado or dia < hoje
            lista += [a.as_posix() for a in sorted(aviso.glob("[0-9].*")) if a.suffix in (".jpg", ".mp4")]
    (destino / LISTA).write_text("".join(f"{a}\n" for a in lista))
    print("\n".join(lista) or "Nenhum story hoje")
    return 0


def enviar(conta, arquivo):
    """Cria o story na Meta e espera ficar pronto. Ainda nao publica."""
    endereco = (f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/"
                f"{os.environ['GITHUB_SHA']}/{urllib.parse.quote(arquivo)}")
    campo = "video_url" if arquivo.endswith(".mp4") else "image_url"
    item = ig.chamar("POST", f"{conta}/media", media_type="STORIES", **{campo: endereco})["id"]
    for _ in range(96 if campo == "video_url" else 24):
        estado = ig.chamar("GET", item, fields="status_code")["status_code"]
        if estado == "FINISHED":
            return item
        if estado in ("ERROR", "EXPIRED"):
            raise ig.ErroAPI(f"O arquivo nao foi aceito ({estado})")
        time.sleep(ig.PAUSA)
    raise ig.ErroAPI("O arquivo demorou demais para ser processada")


def publicar(so_testar=False):
    destino = STORIES / datetime.now(TZ).date().isoformat()
    lista = (destino / LISTA).read_text().split()
    if so_testar and os.environ.get("ARQUIVO"):
        lista = [os.environ["ARQUIVO"]]
    conta = ig.testar()
    if so_testar:
        if lista:
            enviar(conta, lista[0])
            print("A conta aceita stories. Nada foi publicado.")
        return 0
    marca = destino / "publicado.txt"
    feitos = marca.read_text() if marca.exists() else ""
    falhou = False
    for arquivo in lista:
        if arquivo in feitos:
            continue
        try:
            item = enviar(conta, arquivo)
            # A marca vem antes: se a conexao cair, o story nao sai em dobro.
            marca.write_text(feitos + f"{arquivo} INCERTO\n")
            pronto = ig.chamar("POST", f"{conta}/media_publish", creation_id=item)["id"]
        except ig.ErroAPI as erro:
            marca.write_text(feitos)
            falhou = True
            print(f"Falhou: {arquivo}. {erro}")
            if arquivo.startswith("stories/avisos/"):
                break  # nao publica uma sequencia com tela faltando
            continue
        feitos += f"{arquivo} {pronto}\n"
        marca.write_text(feitos)
        if arquivo.startswith("stories/avisos/"):
            (Path(arquivo).parent / "publicado.txt").write_text(f"{destino.name}\n")
        print(f"Publicado: {arquivo}")
    return 1 if falhou else 0


if __name__ == "__main__":
    acao = sys.argv[1]
    sys.exit(preparar() if acao == "preparar" else publicar(acao == "testar"))
