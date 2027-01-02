#!/usr/bin/env python3
"""Motor dos artigos de "Pesquisa em pauta": segundas, quartas e sextas. Cada texto e um arquivo em site_diarios/AAAA-MM-DD.json.

    python3 motor_artigos.py situacao         proximo dia vazio, estoque, titulos ja usados
    python3 motor_artigos.py desenha ARQUIVO  faz a ilustracao (precisa de playwright e pillow)
    python3 motor_artigos.py confere [ARQ]    confere um texto, ou todos; sai com erro se houver problema

Como escrever: site_diarios/COMO_ESCREVER.md. O site mostra cada texto a partir das 8h do dia dele.
"""
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import site_artigos as S

RAIZ = Path(__file__).parent
DIAS = (0, 2, 4)  # segunda, quarta e sexta
ESTOQUE = 6  # textos prontos: duas semanas
PASTA, IMG = RAIZ / "site_diarios", RAIZ / "docs" / "artigos" / "img"
CAMPOS = {"data", "tema", "slug", "titulo", "resumo", "alt", "cena", "texto", "conferencia"}
PROIBIDO = [r"[—–]", r"\bnumas?\b", r"\bnuns?\b", r"não apenas", r"não só", r"mais do que um", r"longe de ser", r"vai além d", r"nesse sentido", r"dessa forma", r"desse modo",
            r"por sua vez", r"diante disso", r"em última análise", r"em suma", r"em síntese", r"vale ressaltar", r"vale destacar", r"é importante destacar", r"cabe mencionar",
            r"\bfundamental\b", r"\bcrucial\b", r"\bessencial\b", r"\brobust[oa]", r"\bjornada\b", r"\balicerce\b", r"\bmosaico\b", r"potencializ", r"ressignific",
            r"sem fins lucrativos", r"inteligência artificial (?:escreveu|gerou) este", r"como modelo de linguagem"]
TAGS = {"p", "h2", "ul", "li", "strong", "em", "b", "a", "table", "tr", "th", "td", "div"}


def limpo(texto):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", texto)).strip()


def sequencias(texto, n=8):
    p = re.findall(r"\w+", limpo(re.split(r"<h2>Fontes?</h2>", texto)[0]).lower())
    return {" ".join(p[i:i + n]) for i in range(len(p) - n + 1)}


def arquivos():
    return sorted(PASTA.glob("20*.json"))


def outros_textos(slug):
    return {a[2]: a[7] for a in S.NOVOS if a[2] != slug} | {a[0]: a[5] for a in S.ARTIGOS if a[0] != slug}


def confere(arq):
    erros, d = [], json.loads(arq.read_text(encoding="utf-8"))
    e = erros.append
    if falta := CAMPOS - set(d):
        return [f"faltam os campos {sorted(falta)}"]
    t, puro = d["texto"], limpo(d["texto"])
    corpo = limpo(re.split(r"<h2>Fontes?</h2>", t)[0])
    visivel = " ".join([d["titulo"], d["resumo"], d["alt"], puro])
    if d["data"] != arq.stem:
        e("a data nao e igual ao nome do arquivo")
    if date.fromisoformat(d["data"]).weekday() not in DIAS:
        e("o dia nao e segunda, quarta nem sexta")
    if d["tema"] not in S.TEMAS:
        e(f"tema fora da lista: {list(S.TEMAS)}")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", d["slug"]) or len(d["slug"]) > 75:
        e("slug: so letras minusculas sem acento, numeros e hifens, ate 75")
    slugs, datas = [a[2] for a in S.NOVOS] + [a[0] for a in S.ARTIGOS], [a[0] for a in S.NOVOS if a[2] != d["slug"]]
    if slugs.count(d["slug"]) > 1:
        e("ja existe um texto com esse slug")
    if d["data"] in datas and d["data"] >= "2026-12-30":
        e("ja existe outro texto nesse dia")
    if not 20 <= len(d["titulo"]) <= 75:
        e(f"titulo com {len(d['titulo'])} letras (de 20 a 75)")
    if not 50 <= len(d["resumo"]) <= 160:
        e(f"resumo com {len(d['resumo'])} letras (de 50 a 160)")
    n = len(corpo.split())
    if not 450 <= n <= 900:
        e(f"{n} palavras (de 450 a 900)")
    if not t.startswith('<p class="ld">'):
        e('o texto comeca com <p class="ld">')
    if t.count("<h2>") < 4:
        e("menos de quatro intertitulos")
    if "<table>" not in t and 'class="ex"' not in t:
        e("falta uma tabela ou um exemplo")
    if 'class="ex"' in t and re.search(r"[Ee]xemplo", t) and not re.search(r"inventad|para adaptar|modelo", t, re.I):
        e("exemplo sem o aviso de que e inventado (ou modelo para adaptar)")
    for m in re.finditer(r"<\s*/?\s*([a-z0-9]+)", t):
        if m[1] not in TAGS:
            e(f"etiqueta nao permitida: {m[1]}")
    for tag in TAGS:
        if len(re.findall(rf"<{tag}[ >]", t)) != t.count(f"</{tag}>"):
            e(f"etiqueta {tag} aberta e nao fechada")
    if re.search(r'["\']', re.sub(r"<[^>]+>", " ", t) + d["titulo"] + d["resumo"]):
        e("aspas retas no texto: use “ ” e ’")
    for r in PROIBIDO:
        for m in re.finditer(r, visivel, re.I):
            e(f"expressao vetada: …{visivel[max(0, m.start() - 25):m.end() + 15]}…")
    internos = re.findall(r'href="(/[^"]*)"', t)
    for u in internos:
        m = re.fullmatch(r"/artigos/([\w-]+)\.html", u)
        if m:
            alvo = [a[0] for a in S.NOVOS if a[2] == m[1]]
            if m[1] not in slugs or (alvo and alvo[0] > d["data"]):
                e(f"link para texto que nao estara no ar: {u}")
        elif u.startswith("/livro/") and not (RAIZ / "docs" / u[1:]).exists():
            e(f"arquivo nao existe: {u}")
    if not internos:
        e("nenhum link para o proprio site")
    if any(not u.startswith("https://") for u in re.findall(r'href="([^"/#][^"]*)"', t)):
        e("link de fora sem https")
    citacoes = re.findall(r"“[^”]{12,}” \([^)]*\d{4}[^)]*\)", puro)
    if re.search(r"\([^()]*\d{4}[^()]*\)", corpo) and not re.search(r"<h2>Fontes?</h2>", t):
        e("ha citacao e falta a parte Fonte(s)")
    for c in citacoes:
        if len(re.search(r"“([^”]+)”", c)[1].split()) > 25:
            e(f"citacao longa demais: {c[:60]}")
    conf = d["conferencia"]
    if len(conf) < 2 or any(not {"afirmacao", "fonte"} <= set(c) or len(c["fonte"]) < 8 for c in conf):
        e("conferencia: liste ao menos duas afirmacoes, cada uma com a fonte onde foi conferida")
    if len(conf) < len(citacoes):
        e(f"{len(citacoes)} citacoes e so {len(conf)} conferencias")
    meu = sequencias(t)
    for outro, texto in outros_textos(d["slug"]).items():
        iguais = len(meu & sequencias(texto)) / max(1, len(meu))
        if iguais > .04:
            e(f"{iguais:.0%} do texto repete {outro}")
    if d["data"] >= "2027-01-06":  # todo artigo novo e anunciado em um story
        s = d.get("story", {})
        if set(s) != {"perg", "A", "B"} or len(s["A"]) != 2 or len(s["B"]) != 2:
            e("story: precisa de perg, A e B, com titulo e frase em A e em B")
        else:
            if len(s["perg"]) > 60 or any(len(x[0]) > 26 or len(x[1]) > 75 for x in (s["A"], s["B"])):
                e("story longo demais: perg ate 60 letras, titulos ate 26, frases ate 75")
            if re.search(r"[\"'—–]", " ".join([s["perg"], *s["A"], *s["B"]])):
                e("story com aspas retas ou travessao")
            if not (RAIZ / "stories" / "avisos" / f"{d['data']}-artigo-{d['slug']}" / "1.mp4").exists():
                e(f"falta o video do story: cd stories/artigos && python3 gerar.py grava {d['slug']}")
    img = IMG / f"{d['slug']}.webp"
    if not img.exists():
        e("falta a ilustracao: python3 motor_artigos.py desenha")
    return erros


def situacao():
    hoje = (datetime.now(timezone.utc) - timedelta(hours=3)).date()
    ocupados = {a[0] for a in S.NOVOS}
    dia, estoque = hoje, 0
    while dia.weekday() not in DIAS or dia.isoformat() in ocupados:
        estoque += dia.isoformat() in ocupados
        dia += timedelta(days=1)
    print(f"hoje: {hoje}\nproximo dia vazio: {dia}\ntextos prontos a partir de hoje, sem falha: {estoque} (o limite e {ESTOQUE})")
    print("ha o que fazer hoje:", "sim" if estoque < ESTOQUE else "nao, o estoque esta cheio")
    ultimos = [a[1] for a in sorted(S.NOVOS, key=lambda a: a[0], reverse=True) if a[0] < dia.isoformat()][:8]
    print("assuntos dos ultimos textos, do mais novo ao mais antigo:", ", ".join(ultimos))
    print("titulos ja usados:")
    for a in sorted(S.NOVOS, key=lambda a: a[0]):
        print(" ", a[0], a[1], "|", a[3])
    for a in S.ARTIGOS:
        print("  2026-12-28", S.TEMA[a[0]], "|", a[1])


CORES = {"lilas": "#E3DBFD", "rosa": "#DDBDF2", "roxo": "#B8A6F5", "verde": "#C9E4D6", "amarelo": "#FFC15E", "pessego": "#FFD9A8", "coral": "#FFB79B"}


def desenha(arq):
    """Mesa, uma placa com poucas palavras e de um a tres objetos de stories/editorias/icones.json."""
    from io import BytesIO

    from PIL import Image
    from playwright.sync_api import sync_playwright
    d = json.loads(arq.read_text(encoding="utf-8"))
    c, icones = d["cena"], json.loads((RAIZ / "stories" / "editorias" / "icones.json").read_text(encoding="utf-8"))
    linhas, itens = c["placa"][:3], c["icones"][:3]
    T, P, O = "#1A1530", "#FCFBFF", "#FF7A45"
    largo = max(300, len(linhas[0]) * 28 + 130, max(len(x) for x in linhas) * 25 + 84)
    alto = 100 + 66 * len(linhas)
    tam = {1: 300, 2: 236, 3: 190}[len(itens)]
    vao = 34
    total = largo + sum(tam + vao for _ in itens)
    esc = min(1.75, 1060 / total, 415 / (alto + 70), 390 / tam)
    x = (1200 - total * esc) / 2
    placa = (f'<g transform="translate({x} {480 - (alto + 70) * esc}) scale({esc})"><path d="M{largo * .28} {alto}V{alto + 70}M{largo * .72} {alto}V{alto + 70}" stroke-width="12"/>'
             f'<path d="M12 14H{largo + 12}V{alto + 14}H12Z" fill="{T}"/><rect width="{largo}" height="{alto}" rx="12" fill="{P}"/>'
             f'<path d="M{largo - 58} 0L{largo} 58H{largo - 58}Z" fill="{O}"/>'
             + "".join(f'<text x="42" y="{92 + 66 * i}" font-size="{50 if not i else 42}">{linha}</text>' for i, linha in enumerate(linhas)) + "</g>")
    x += (largo + vao) * esc
    figuras = ""
    for nome in itens:
        t = tam * esc
        figuras += f'<svg x="{x}" y="{484 - t}" width="{t}" height="{t}" viewBox="0 0 100 100" overflow="visible" stroke="none" stroke-width="1">{icones[nome]}</svg>'
        x += (tam + vao) * esc
    pagina = (f'<style>@font-face{{font-family:YS;src:url({(RAIZ / "fontes" / "young-serif-latin-400-normal.woff2").as_uri()})}}body{{margin:0}}text{{font-family:YS;fill:{T};stroke:none}}</style>'
              f'<svg width="1200" height="570" viewBox="0 0 1200 570" stroke="{T}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" fill="none">'
              f'<rect width="1200" height="570" fill="{CORES[c["fundo"]]}" stroke="none"/><path d="M-9 480H1209V580H-9Z" fill="#C68863"/><path d="M0 512H1200"/>{placa}{figuras}</svg>')
    tmp = PASTA / "_cena.html"
    tmp.write_text(pagina, encoding="utf-8")
    with sync_playwright() as p:
        nav = p.chromium.launch(args=["--allow-file-access-from-files"])
        g = nav.new_page(viewport={"width": 1200, "height": 570})
        g.goto(tmp.as_uri())
        g.wait_for_timeout(400)
        foto = g.screenshot()
        nav.close()
    tmp.unlink()
    Image.open(BytesIO(foto)).convert("RGB").save(IMG / f"{d['slug']}.webp", quality=88)
    print("ilustracao em", (IMG / f"{d['slug']}.webp").relative_to(RAIZ))


if __name__ == "__main__":
    acao, alvo = (sys.argv[1:] + ["", ""])[:2]
    acao = acao or "situacao"
    if acao == "situacao":
        situacao()
    elif acao == "desenha":
        desenha(Path(alvo).resolve())
    elif acao == "confere":
        ruim = 0
        for arq in [Path(alvo).resolve()] if alvo else arquivos():
            erros = confere(arq)
            ruim += bool(erros)
            print("OK  " if not erros else "ERRO", arq.name, *("\n     " + x for x in erros))
        sys.exit(bool(ruim))
