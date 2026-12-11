"""Monta o jornal: capa de primeira página + EPUB pronto pro Kindle.

Uso:
  python3 montar.py edicao.json saida.epub

A capa precisa do Pillow (pip install pillow). Sem ele, o jornal sai sem capa.
O formato do edicao.json está em edicao.exemplo.json, na pasta da skill.
Todo texto é tratado como texto: escreva **assim** pra negrito, e nada de HTML.
"""
import datetime
import html
import io
import json
import os
import re
import sys
import uuid
import zipfile

# ---------- texto ----------

def t(s):
    """Escapa o texto e converte **negrito**."""
    s = html.escape(str(s), quote=True)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


CSS = """
body{font-family:Georgia,serif;line-height:1.45;margin:0 3%}
.mast{text-align:center;border-top:2px solid #000;border-bottom:4px double #000;padding:.4em 0 .3em;margin:0 0 .3em}
.mast h1{font-size:2.1em;margin:0;font-weight:bold}
.mast p{margin:.1em 0;font-size:.8em;text-transform:uppercase;letter-spacing:.08em}
.ed{text-align:center;font-style:italic;font-size:.9em;margin:.2em 0 1em}
.sec{font-size:.75em;font-weight:bold;text-transform:uppercase;letter-spacing:.12em;border-top:3px solid #000;padding-top:.3em;margin:1.6em 0 .2em}
h2{font-size:1.4em;line-height:1.15;margin:.15em 0 .25em;font-weight:bold}
h3{font-size:1.1em;line-height:1.2;margin:1em 0 .2em;font-weight:bold}
.fina{font-style:italic;margin:0 0 .5em}
p{margin:.35em 0;text-align:justify}
.drop:first-letter{float:left;font-size:3.1em;line-height:.85;margin:.05em .08em 0 0;font-weight:bold}
.fonte{font-size:.75em;font-style:italic;text-align:right;margin:.2em 0 .6em}
.box{border:2px solid #000;padding:.4em .7em;margin:.8em 0}
.box p{text-align:left}
table{border-collapse:collapse;width:100%;margin:.4em 0;font-size:.9em}
td,th{border-bottom:1px solid #000;padding:.25em .3em;text-align:left}
th{border-bottom:2px solid #000}
.linha{border-bottom:1px dotted #000;height:1.8em}
.fim{text-align:center;font-size:1.3em;margin:2em 0 1em;font-style:italic}
.capa{text-align:center;margin:0;padding:0}
.capa img{max-width:100%;max-height:100%}
"""


def secao(s):
    out = []
    if s.get("rotulo"):
        out.append(f'<p class="sec">{t(s["rotulo"])}</p>')
    for m in s.get("materias", [s]):
        if m.get("titulo"):
            tag = "h2" if m.get("grande", m is s) else "h3"
            out.append(f"<{tag}>{t(m['titulo'])}</{tag}>")
        if m.get("linha_fina"):
            out.append(f'<p class="fina">{t(m["linha_fina"])}</p>')
        tab = m.get("tabela")
        if tab:
            cab = "".join(f"<th>{t(c)}</th>" for c in tab[0])
            linhas = "".join("<tr>" + "".join(f"<td>{t(c)}</td>" for c in r) + "</tr>" for r in tab[1:])
            out.append(f"<table><tr>{cab}</tr>{linhas}</table>")
        for i, p in enumerate(m.get("paragrafos", [])):
            cls = ' class="drop"' if i == 0 and m.get("letra_grande") else ""
            out.append(f"<p{cls}>{t(p)}</p>")
        if m.get("destaque"):
            out.append(f'<div class="box"><p>{t(m["destaque"])}</p></div>')
        if m.get("fonte"):
            out.append(f'<p class="fonte">{t(m["fonte"])}</p>')
    out.extend(['<div class="linha"></div>'] * int(s.get("linhas_pra_escrever", 0)))
    return "\n".join(out)


def caderno(c, nome_jornal):
    topo = (f'<div class="mast"><h1>{t(nome_jornal)}</h1><p>{t(c.get("data", ""))}</p></div>'
            f'<p class="ed">{t(c.get("subtitulo", ""))}</p>')
    corpo = "\n".join(secao(s) for s in c.get("secoes", []))
    fim = c.get("fim")
    fim_html = f'<p class="fim">{t(fim).replace(chr(10), "<br/>")}</p>' if fim else ""
    return topo + corpo + fim_html


def pagina(titulo, corpo):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="pt-BR" xml:lang="pt-BR">'
            f'<head><title>{t(titulo)}</title><link rel="stylesheet" href="estilo.css"/></head><body>{corpo}</body></html>')

# ---------- capa ----------

LIB = "/usr/share/fonts/truetype/liberation/"
DJV = "/usr/share/fonts/truetype/dejavu/"
FONTES = {
    "titulo": ["/System/Library/Fonts/Supplemental/Didot.ttc:2", "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
               "C:/Windows/Fonts/georgiab.ttf", DJV + "DejaVuSerif-Bold.ttf", LIB + "LiberationSerif-Bold.ttf"],
    "texto": ["/System/Library/Fonts/Supplemental/Georgia.ttf", "C:/Windows/Fonts/georgia.ttf",
              DJV + "DejaVuSerif.ttf", LIB + "LiberationSerif-Regular.ttf"],
    "negrito": ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf", "C:/Windows/Fonts/georgiab.ttf",
                DJV + "DejaVuSerif-Bold.ttf", LIB + "LiberationSerif-Bold.ttf"],
    "italico": ["/System/Library/Fonts/Supplemental/Georgia Italic.ttf", "C:/Windows/Fonts/georgiai.ttf",
                DJV + "DejaVuSerif-Italic.ttf", LIB + "LiberationSerif-Italic.ttf"],
}


def _abrir(lista, tam):
    from PIL import ImageFont
    for c in lista:
        caminho, idx = (c[:-2], c[-1]) if c.endswith((":1", ":2", ":3")) else (c, "0")
        if os.path.exists(caminho):
            try:
                return ImageFont.truetype(caminho, tam, index=int(idx or 0))
            except OSError:
                continue
    return None


def fonte(tipo, tam):
    """Procura a fonte do tipo pedido; se não achar, usa qualquer outra fonte de verdade
    (a fonte padrão do Pillow não tem acento e quebra palavras como "edição")."""
    f = _abrir(FONTES[tipo], tam)
    for outro in ("texto", "titulo", "negrito", "italico"):
        if f is None:
            f = _abrir(FONTES[outro], tam)
    if f is None:
        import glob
        f = _abrir(sorted(glob.glob("/usr/share/fonts/**/*.ttf", recursive=True)), tam)
    if f is None:
        print("Aviso: nenhuma fonte encontrada; a capa pode sair sem acento.", file=sys.stderr)
        from PIL import ImageFont
        return ImageFont.load_default(tam)
    return f


def quebra(d, txt, f, larg):
    linhas, atual = [], ""
    for p in str(txt).split():
        tent = (atual + " " + p).strip()
        if d.textlength(tent, font=f) <= larg or not atual:
            atual = tent
        else:
            linhas.append(atual)
            atual = p
    return linhas + ([atual] if atual else [])


def desenhar_icone(im, d, tipo, cx, cy, r, TINTA, PAPEL):
    """Sol ou lua em traço, no estilo de ilustração de jornal."""
    import math
    w = max(6, r // 10)
    if tipo == "sol":
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=TINTA, width=w)
        for k in range(12):
            a = k * math.pi / 6
            d.line((cx + math.cos(a) * (r * 1.35), cy + math.sin(a) * (r * 1.35),
                    cx + math.cos(a) * (r * 1.9), cy + math.sin(a) * (r * 1.9)), fill=TINTA, width=w)
    elif tipo == "lua":
        from PIL import Image, ImageChops, ImageDraw, ImageFilter
        m = Image.new("L", im.size, 0)
        md = ImageDraw.Draw(m)
        md.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        ox, oy, rc = cx + r * 0.55, cy - r * 0.35, r * 0.95
        md.ellipse((ox - rc, oy - rc, ox + rc, oy + rc), fill=0)
        dentro = m.filter(ImageFilter.MinFilter(2 * w + 1))
        borda = ImageChops.subtract(m, dentro)
        im.paste(TINTA, (0, 0), borda)
        for sx, sy, sr in ((1.35, -0.95, 0.16), (1.7, -0.15, 0.1), (1.15, 0.75, 0.12)):
            x, y, e = cx + r * sx, cy + r * sy, r * sr
            d.line((x - e, y, x + e, y), fill=TINTA, width=max(4, w // 2))
            d.line((x, y - e, x, y + e), fill=TINTA, width=max(4, w // 2))


def fazer_capa(capa, nome_jornal):
    """Duas opções de capa (a pessoa escolhe na configuração):
    estilo "manchetes": primeira página de jornal, com manchete, chamadas e um ícone pequeno;
    estilo "icone": nome, data e um sol (manhã) ou uma lua (noite) grande, sem notícia.
    icone: "sol", "lua" ou "nenhum"."""
    from PIL import Image, ImageDraw
    W, H, M = 1600, 2560, 110
    PAPEL, TINTA, CINZA = 246, 18, 110
    im = Image.new("L", (W, H), PAPEL)
    d = ImageDraw.Draw(im)
    estilo = capa.get("estilo", "manchetes")
    icone = capa.get("icone", "sol")

    def centro(y, txt, f, cor=TINTA):
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=cor)

    d.line((M, 150, W - M, 150), fill=TINTA, width=4)
    y = 185
    for tam in (190, 160, 130, 110, 90):
        ftit = fonte("titulo", tam)
        linhas = quebra(d, nome_jornal, ftit, W - 2 * M)
        if len(linhas) <= 2 and all(d.textlength(l, font=ftit) <= W - 2 * M for l in linhas):
            break
    for l in linhas[:2]:
        centro(y + (190 - tam) // 2, l, ftit); y += int(tam * 1.08)
    y = max(y + 30, 640)
    d.line((M, y, W - M, y), fill=TINTA, width=10)
    d.line((M, y + 20, W - M, y + 20), fill=TINTA, width=3)
    centro(y + 50, capa.get("data", "").upper(), fonte("texto", 40))
    centro(y + 110, capa.get("local", ""), fonte("italico", 40), CINZA)
    y += 185
    d.line((M, y, W - M, y), fill=TINTA, width=3)

    if estilo == "icone":
        topo, base = y, H - 300
        if capa.get("edicao"):
            fe = fonte("italico", 72)
            centro(base - 140, capa["edicao"], fe)
        if icone in ("sol", "lua"):
            desenhar_icone(im, d, icone, W // 2 - (70 if icone == "lua" else 0), (topo + base - 140) // 2, 300, TINTA, PAPEL)
    else:
        y += 45
        fm = fonte("titulo", 116)
        for l in quebra(d, capa.get("manchete", ""), fm, W - 2 * M)[:3]:
            centro(y, l, fm); y += 132
        y += 20
        fi = fonte("italico", 46)
        for l in quebra(d, capa.get("linha_fina", ""), fi, W - 2 * M - 120)[:3]:
            centro(y, l, fi, 60); y += 60
        if icone in ("sol", "lua"):
            cy, r = y + 150, 75
            desenhar_icone(im, d, icone, W // 2, cy, r, TINTA, PAPEL)
            y = cy + r + 130
        else:
            y += 60
        d.line((M, y, W - M, y), fill=TINTA, width=6)
        y += 40
        colw = (W - 2 * M - 60) / 2
        fr, fc = fonte("negrito", 34), fonte("negrito", 48)
        chamadas = capa.get("chamadas", [])[:4]
        for i, (rot, txt) in enumerate(chamadas):
            x = M + (i % 2) * (colw + 60)
            yy = y + (i // 2) * 280
            d.text((x, yy), str(rot).upper(), font=fr, fill=CINZA)
            ly = yy + 50
            for l in quebra(d, txt, fc, colw)[:3]:
                d.text((x, ly), l, font=fc, fill=TINTA); ly += 60
        if chamadas:
            d.line((W / 2, y, W / 2, y + (250 if len(chamadas) <= 2 else 500)), fill=TINTA, width=2)

    yb = H - 175
    d.line((M, yb - 30, W - M, yb - 30), fill=TINTA, width=6)
    if capa.get("tempo"):
        d.text((M, yb), "TEMPO", font=fonte("negrito", 38), fill=CINZA)
        d.text((M, yb + 50), capa["tempo"], font=fonte("texto", 60), fill=TINTA)
    desp = capa.get("despedida", "")
    fd = fonte("italico", 54)
    xd = W - M - d.textlength(desp, font=fd) if capa.get("tempo") else (W - d.textlength(desp, font=fd)) / 2
    d.text((xd, yb + 56), desp, font=fd, fill=TINTA)
    # menor e com poucos tons de cinza: arquivo leve pra mandar por e-mail
    pequena = im.resize((800, 1280), Image.LANCZOS).quantize(8)
    buf = io.BytesIO()
    pequena.save(buf, "PNG", optimize=True)
    return buf.getvalue()

# ---------- epub ----------

def montar(edicao, saida):
    nome = edicao.get("nome_jornal", "O Jornal")
    titulo = edicao.get("titulo", nome)
    capa_png = None
    if edicao.get("capa"):
        try:
            capa_png = fazer_capa(edicao["capa"], nome)
        except ImportError:
            print("Aviso: sem o Pillow (pip install pillow), o jornal sai sem capa.", file=sys.stderr)
    paginas = []
    if capa_png:
        paginas.append(("capa", "Capa", '<div class="capa"><img src="capa.png" alt="Capa"/></div>'))
    for i, c in enumerate(edicao.get("cadernos", [])):
        paginas.append((f"caderno{i + 1}", c.get("subtitulo", f"Caderno {i + 1}"), caderno(c, nome)))
    uid = uuid.uuid4()
    agora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    itens = "".join(f'<item id="{i}" href="{i}.xhtml" media-type="application/xhtml+xml"/>' for i, _, _ in paginas)
    capa_item = '<item id="capa-img" href="capa.png" media-type="image/png" properties="cover-image"/>' if capa_png else ""
    capa_meta = '<meta name="cover" content="capa-img"/>' if capa_png else ""
    espinha = "".join('<itemref idref="%s"/>' % i for i, _, _ in paginas)
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="pt-BR">'
           f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:{uid}</dc:identifier>'
           f'<dc:title>{t(titulo)}</dc:title><dc:creator>{t(nome)}</dc:creator><dc:language>pt-BR</dc:language>'
           f'<meta property="dcterms:modified">{agora}</meta>{capa_meta}</metadata>'
           f'<manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'
           f'<item id="css" href="estilo.css" media-type="text/css"/>{capa_item}{itens}</manifest>'
           f'<spine>{espinha}</spine></package>')
    nav = pagina("Sumário", '<nav epub:type="toc"><h1>Sumário</h1><ol>'
                 + "".join(f'<li><a href="{i}.xhtml">{t(n)}</a></li>' for i, n, _ in paginas if i != "capa")
                 + "</ol></nav>")
    container = ('<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                 '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                 '</rootfiles></container>')
    D = zipfile.ZIP_DEFLATED
    with zipfile.ZipFile(saida, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=D)
        z.writestr("OEBPS/content.opf", opf, compress_type=D)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=D)
        z.writestr("OEBPS/estilo.css", CSS, compress_type=D)
        if capa_png:
            z.writestr("OEBPS/capa.png", capa_png, compress_type=zipfile.ZIP_STORED)
        for i, n, corpo in paginas:
            z.writestr(f"OEBPS/{i}.xhtml", pagina(n, corpo), compress_type=D)
    print(f"Pronto: {saida} ({os.path.getsize(saida) // 1024} KB){'' if capa_png else ', sem capa'}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        montar(json.load(f), sys.argv[2])
