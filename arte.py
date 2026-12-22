"""Gera posts/<pasta>/imagem.jpg a partir de posts/<pasta>/dados.json.

dados.json: area, titulo, instituicao, envio, qualis, titulacao e, se quiser
escolher o tom do fundo, "fundo" (um dos nomes de TONS). Sem ele, o tom varia
conforme o numero no fim do nome da pasta.
Uso: python3 arte.py posts/2026-12-19-1
"""
import html
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent
CAMPOS = ("area", "titulo", "instituicao", "envio", "qualis", "titulacao")
TONS = {
    "claro": "#E3DBFD",
    "rosado": "#DDBDF2",
    "original": "#B8A6F5",
    "orquidea": "#C08FE0",
    "intenso": "#9A82E8",
}

# Reduz o titulo ate caber; devolve o que ainda estiver fora da folha.
AJUSTE = """() => {
  const h = document.querySelector('h1'), folha = h.parentElement;
  folha.style.gap = '26px';
  const cabe = () => folha.lastElementChild.getBoundingClientRect().bottom <=
    folha.getBoundingClientRect().bottom - 50 &&
    h.offsetHeight <= 4 * 94 * 1.06 + 2 && h.scrollWidth <= h.clientWidth;
  for (let t = 94; t >= 40 && !cabe(); t -= 2) h.style.fontSize = t + 'px';
  const largos = [...folha.querySelectorAll('div')].some(
    e => e.scrollWidth > e.clientWidth + 1);
  return {cabe: cabe() && !largos, letra: h.style.fontSize};
}"""


def main():
    pasta = Path(sys.argv[1])
    dados = json.loads((pasta / "dados.json").read_text(encoding="utf-8"))
    pagina = (RAIZ / "modelo.html").read_text(encoding="utf-8")
    if dados["envio"] == "Fluxo contínuo":
        pagina = pagina.replace("Envio<br>até", "Envio")
    for campo in CAMPOS:
        pagina = pagina.replace("{{%s}}" % campo, html.escape(dados[campo]))
    numero = int((re.findall(r"\d+", pasta.name) or ["0"])[-1])
    tom = dados.get("fundo") or list(TONS)[numero % len(TONS)]
    pagina = pagina.replace("{{fundo}}", TONS[tom])
    temporario = RAIZ / ".arte.html"
    temporario.write_text(pagina, encoding="utf-8")
    try:
        with sync_playwright() as p:
            navegador = p.chromium.launch()
            aba = navegador.new_page(viewport={"width": 1080, "height": 1350})
            aba.goto(temporario.as_uri())
            aba.evaluate("document.fonts.ready.then(() => true)")
            resultado = aba.evaluate(AJUSTE)
            aba.screenshot(path=str(pasta / "imagem.jpg"), type="jpeg", quality=95)
            navegador.close()
    finally:
        temporario.unlink()
    print(f"Arte pronta: {pasta / 'imagem.jpg'} (titulo em {resultado['letra']})")
    if not resultado["cabe"]:
        print("ATENCAO: ha texto fora da folha. Encurte os dados e gere de novo.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
