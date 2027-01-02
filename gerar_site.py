"""Gera o site (pasta docs/) com as chamadas aprovadas que ainda estao abertas.

Uso: python3 gerar_site.py [so-publicadas]
"""
import html
import json
import re
import shutil
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode

import site_artigos

RAIZ = Path(__file__).resolve().parent
SAIDA = RAIZ / "docs"
MODELO = "site_modelo.html"
GRUPOS = {
    "Educação": "educa|ensino",
    "Letras e Linguística": "letras|lingu|literatura|libras",
    "História": "hist[oó]ria|arqueologia",
    "Filosofia": "filosofia",
    "Ciências Sociais": "antropologia|sociologia|socia|pol[ií]tica|geografia|latino|migra|g[eê]nero|direitos",
    "Artes e Comunicação": "arte|cinema|comunica|jornalismo",
    "Religião": "religi",
}


def chamadas(so_publicadas):
    hoje = (datetime.now(timezone.utc) - timedelta(hours=3)).date()
    saida = []
    for arquivo in (RAIZ / "posts").glob("*/dados.json"):
        pasta = arquivo.parent
        if so_publicadas and not (pasta / "publicado.txt").exists():
            continue
        d = json.loads(arquivo.read_text(encoding="utf-8"))
        legenda = (pasta / "legenda.txt").read_text(encoding="utf-8")
        prazo = None
        if d["envio"] != "Fluxo contínuo":
            prazo = datetime.strptime(d["envio"], "%d/%m/%Y").date()
            if prazo < hoje:
                continue
        link = re.search(r"https?://\S+", legenda)
        revista = re.search(r"Revista: (.+)", legenda)
        saida.append({
            **d, "id": pasta.name, "prazo": prazo, "link": link[0] if link else "",
            "revista": revista[1].strip() if revista else "",
            "texto": legenda.split("\n\n")[2].strip(),
        })
    return sorted(saida, key=lambda c: (c["prazo"] or date.max, c["id"])), hoje


def lugar(instituicao):
    """Cidade-sede da instituicao, pela sigla (ou pelo nome) em site_lugares.json."""
    lugares = json.loads((RAIZ / "site_lugares.json").read_text(encoding="utf-8"))
    for sigla in sorted(lugares, key=len, reverse=True):
        if re.search(rf"(?<!\w){re.escape(sigla)}(?!\w)", instituicao, re.I):
            c = lugares[sigla]
            return f"{c['cidade']} ({c['uf']})|{c['x']}|{c['y']}"
    print("Sem cidade no mapa:", instituicao)
    return ""


def d_curta(d):
    return d.strftime("%d/%m")


def ficha(c):
    e = {k: html.escape(str(v)) for k, v in c.items() if v is not None}
    grupos = [g for g, padrao in GRUPOS.items() if re.search(padrao, c["area"].lower())] or ["Outras áreas"]
    c["grupos"] = grupos
    qualis = "Confirmar" if c["qualis"] == "Não informado" else e["qualis"]
    if c["prazo"]:
        envio = f'<span>Envio até {e["envio"]}</span><span class="f"></span>'
    else:
        envio = "<span>Fluxo contínuo</span>"
    acoes = '<button class="sv" type="button" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h14v18l-7-5-7 5z" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></svg><span>Salvar</span></button>'
    if c["prazo"]:
        # Lembrete na agenda do Google, 7 dias antes do prazo (ou no proprio dia).
        dia = max(c["prazo"] - timedelta(days=7), min(c["prazo"], date.today() + timedelta(days=1)))
        agenda = "https://calendar.google.com/calendar/render?" + urlencode({
            "action": "TEMPLATE", "text": f"Prazo {d_curta(c['prazo'])}: {c['titulo']}",
            "dates": f"{dia:%Y%m%d}/{dia + timedelta(days=1):%Y%m%d}",
            "details": f"{c['revista']}. Envio até {c['envio']}. {c['link']}",
        })
        acoes += f'<a href="{html.escape(agenda)}" target="_blank" rel="noopener">Lembrar do prazo</a>'
    revista = f'{e["revista"]}<br>' if c["revista"] != c["titulo"] else ""
    return (
        f'<li id="c-{e["id"]}" data-p="{c["prazo"] or ""}" data-q="{qualis}" data-a="{"|".join(grupos)}" data-l="{html.escape(lugar(c["instituicao"]))}">'
        f'<p class="ar">{e["area"]}</p><h3>{e["titulo"]}</h3>'
        f'<p class="in">{revista}{e["instituicao"]}</p>'
        f'<details><summary>Sobre a chamada</summary><p>{e["texto"]}</p></details>'
        f'<p class="pz">{envio}</p>'
        f'<dl><dt>Qualis</dt><dd>{qualis}</dd><dt>Titulação</dt><dd>{e["titulacao"]}</dd></dl>'
        f'<a class="bt" href="{e["link"]}" target="_blank" rel="noopener">Ver na página da revista</a><div class="ac">{acoes}</div></li>'
    )


NOTA_GUIAS = ('<p class="nota"><b>Guias à venda.</b> Algumas dicas aparecem em mais de um guia, então escolha o da sua etapa. '
              "A venda é feita pela Hotmart, com 7 dias para pedir reembolso. "
              "Os guias são um direcionamento para a sua pesquisa e não devem ser usados como fonte principal: "
              "consulte os autores citados e as normas do seu curso.</p>")


def guias():
    """Livros em PDF (site_guias.json). So aparecem quando todos tem o link da Hotmart."""
    lista = json.loads((RAIZ / "site_guias.json").read_text(encoding="utf-8"))
    if "previa" not in sys.argv and not all(g["link"] for g in lista):
        return ""
    lista.sort(key=lambda g: (-float(g["preco"].replace(",", ".")), -g["paginas"]))  # do maior preco para o menor
    cartoes = "".join(
        f'<li><img src="guias/{g["id"]}.jpg" width="400" height="600" loading="lazy" alt="Capa: {g["nome"]}"><h3>{g["nome"]}</h3>'
        f'<p>{g["linha"]}<br>{str(g["dicas"])+" dicas" if "dicas" in g else str(g["tabelas"])+" tabelas"}, {g["paginas"]} páginas</p><div><b>R$ {g["preco"]}</b>'
        f'<a class="bt" href="{html.escape(g["link"] or "#estante")}" target="_blank" rel="noopener" aria-label="Ver o {g["nome"]} na Hotmart">Ver guia</a></div></li>'
        for g in lista)
    return cartoes


def main():
    lista, hoje = chamadas("so-publicadas" in sys.argv)
    fichas = "\n".join(ficha(c) for c in lista)
    usados = {g for c in lista for g in c["grupos"]}
    areas = "".join(f"<option>{g}</option>" for g in [*GRUPOS, "Outras áreas"] if g in usados)
    vitrine = guias()
    pagina = (RAIZ / MODELO).read_text(encoding="utf-8")
    gratis = re.search(r"<!--gratis.*?-->(.*?)<!--fim gratis-->", pagina, re.S)
    pagina, gratis = pagina.replace(gratis[0], ""), gratis[1]
    sobre = [x.replace("<h1>", "<h2>").replace("</h1>", "</h2>").replace('"/#', '"#') for x in site_artigos.SOBRE.split("{{vira}}")]  # abre no quadro; a pagina /sobre.html continua
    for marca, valor in (("sobre", sobre[0]), ("sobre2", sobre[1]), ("areas", areas), ("lista", fichas), ("data", hoje.strftime("%d/%m/%Y")),
                         ("textos", site_artigos.jornal(hoje, pagos=vitrine, gratis=gratis)),
                         ("guias_nota", NOTA_GUIAS if vitrine else ""), ("classe", "" if vitrine else " sem-guias")):
        pagina = pagina.replace("{{%s}}" % marca, valor)
    pagina = re.sub(r'<aside class="anuncio".*?</aside>', "", pagina)  # espacos vazios, escondidos, ficam fora do ar
    (SAIDA / "fontes").mkdir(parents=True, exist_ok=True)
    for fonte in (RAIZ / "fontes").iterdir():
        if re.search(r"young-serif|sans-latin-[46]00|LICENCA", fonte.name):
            shutil.copy(fonte, SAIDA / "fontes" / fonte.name)
    (SAIDA / ".nojekyll").touch()
    (SAIDA / "index.html").write_text(pagina, encoding="utf-8")
    site_artigos.paginas(SAIDA, hoje, (RAIZ / MODELO).read_text(encoding="utf-8"))
    print(f"Site gerado com {len(lista)} chamadas.")


if __name__ == "__main__":
    main()
