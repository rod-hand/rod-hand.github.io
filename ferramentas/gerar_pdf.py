"""Monta os PDFs do press kit: A4, dez páginas, um por idioma. Quem chama é gerar_site.py.

A página é escrita em HTML e impressa pelo Chrome, pelo Chromium ou pelo Edge. Se nenhum for encontrado,
aponte a variável CHROME para o executável.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

import conteudo as C
import gerar_site as S

ESTILO = """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:#040305;color:#cdc8d4;font:400 9.5pt/1.5 Barlow,Arial,sans-serif}
.pag{position:relative;width:210mm;height:297mm;overflow:hidden;background:#040305;padding:17mm 15mm 18mm;break-after:page}
.pag:last-child{break-after:auto}
.corpo + i{display:block}
.pe{position:absolute;left:15mm;right:15mm;bottom:8.5mm;display:flex;justify-content:space-between;font-size:8pt;line-height:1.2;color:#a29aac}
h1,h2,h3,.frase{font-family:"Barlow Condensed","Arial Narrow",Arial,sans-serif;font-weight:600;color:#dcd9e1}
h2{font-size:29pt;line-height:1;margin-bottom:6mm}
h3{font-size:14pt;line-height:1.12}
a{color:#dcd9e1;text-decoration-color:#6b6376;text-underline-offset:.2em}
b{color:#dcd9e1;font-weight:600}
img{display:block;width:100%;height:auto}
ul{list-style:none}
small{font-size:8.2pt;color:#a29aac}
.sub{margin:8mm 0 4mm}
.capa{padding:0;background:#020202}
.capa .arte{position:absolute;left:-72.8mm;top:0;width:355.6mm;height:200mm}
.capa .veu{position:absolute;left:0;right:0;top:158mm;bottom:0;background:linear-gradient(rgba(2,2,2,0),#020202 42mm)}
.capa .fim{position:absolute;left:15mm;right:15mm;bottom:15mm}
.capa .frase{font-size:32pt;line-height:1.06}
.capa .risco{margin:5mm 0 4mm;border-top:.25mm solid #4a4356}
.fatos{display:flex;flex-wrap:wrap;gap:.6mm 0;margin-left:-4mm;clip-path:inset(0 0 0 4mm);color:#a29aac}
.fatos li{position:relative;padding-left:4mm}
.fatos li::before{content:"·";position:absolute;left:0;width:4mm;text-align:center}
.capa .onde{margin-top:3mm}
.steam{display:inline-flex;align-items:center;gap:2.4mm;padding:2.6mm 5mm 3mm;background:#e3a81e;color:#120c02;font:600 15pt/1.1 "Barlow Condensed",Arial,sans-serif;text-decoration:none}
.steam svg{width:5.6mm;height:5.6mm;fill:currentColor}
.steam + span{margin-left:4mm}
.capa .steam{margin-top:5mm}
.dois{display:grid;grid-template-columns:78mm 1fr;gap:10mm;align-items:start}
.comanda{background:#dcd9e1;color:#141118;padding:7mm 6.5mm 6mm}
.comanda h2{color:#141118;font-size:24pt;margin:0 0 3mm;padding-bottom:3.4mm;border-bottom:.5mm solid #141118}
.comanda dl div{display:grid;grid-template-columns:22mm 1fr;gap:3mm;padding:1.75mm 0 1.85mm;border-bottom:.2mm dashed #7d7785;font-size:8.7pt;line-height:1.36}
.comanda dt{color:#4b4453}
.comanda dd{font-weight:600}
.comanda a{color:#141118}
.comanda .total{display:flex;justify-content:space-between;align-items:baseline;padding-top:3.2mm;font:600 15.5pt/1.1 "Barlow Condensed",Arial,sans-serif}
.texto + .texto{margin-top:4.6mm;padding-top:4.2mm;border-top:.2mm solid #2a2532}
.texto h3{margin-bottom:1.2mm}
.texto p + p{margin-top:1.9mm}
.destaques{display:grid;grid-template-columns:1fr 1fr;gap:9mm 9mm}
.destaques li{border-top:.25mm solid #4a4356;padding-top:3.4mm;font-size:10.5pt}
.destaques h3{margin-bottom:1.4mm;font-size:16pt}
.larga{width:210mm;margin:14mm 0 0 -15mm}
.poderes{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:7mm}
.poderes img{margin-bottom:1.6mm}
.poderes h3{font-size:13pt;margin-bottom:.6mm}
.poderes p,.ataques p{font-size:9.2pt;line-height:1.42}
.ataques{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;margin-top:7mm}
.ataques li{border-top:.25mm solid #4a4356;padding-top:2mm}
.ataques h3{font-size:11.5pt}
h3 small{font:400 8.2pt/1.25 Barlow,Arial,sans-serif;color:#a29aac}
.poderes h3 small{margin-left:1.2mm}
.ataques h3 small{display:block}
.caixa{margin-top:6mm;padding-top:3mm;border-top:.25mm solid #4a4356}
.fotos{display:grid;grid-template-columns:1fr 1fr;gap:5.4mm 7mm;margin-top:5mm}
.fotos p{margin-top:1.5mm;font-size:8.8pt;line-height:1.35}
.fotos .grande{grid-column:1/-1}
.fotos.tres{grid-template-columns:repeat(6,1fr);gap:7mm 5mm}
.fotos.tres > div{grid-column:span 2}
.fotos.tres .grande{grid-column:1/-1}
.fotos.tres .meia{grid-column:span 3}
.modo{display:grid;grid-template-columns:66mm 1fr;gap:7mm;align-items:start;padding:4.6mm 0;border-top:.2mm solid #2a2532}
.modo:first-of-type{border-top:0;padding-top:0}
.modo a.f + a.f{display:block;margin-top:2mm}
.modo .fatos{font-size:8.6pt;margin-top:.6mm;margin-bottom:1.8mm}
.modo p{font-size:9pt;line-height:1.46}
.modo p + p{margin-top:1.4mm}
.artes{display:grid;grid-template-columns:1fr 38.2mm;gap:5mm;align-items:start}
.logos{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm}
.logos div{display:grid;place-items:center;height:30mm;padding:4mm;background:#020202;border:.2mm solid #2a2532}
.logos img{max-height:22mm;width:auto;max-width:100%}
.logos .claro{background:#eceaf0}
.regras{display:grid;grid-template-columns:1fr 1fr;gap:9mm;margin-top:7mm}
.regras li{padding:1.5mm 0;border-top:.2mm solid #2a2532;font-size:9pt;line-height:1.4}
.regras ul{margin-top:2.4mm}
.cores{display:grid;grid-template-columns:repeat(4,1fr);gap:2.4mm;margin:2.4mm 0 3mm}
.regras .cores li{border:0;padding:0;font-size:7.4pt;line-height:1.3;color:#a29aac}
.cores i{display:block;height:7.6mm;margin-bottom:1mm;border:.2mm solid #2a2532}
.uso{display:grid;grid-template-columns:repeat(2,1fr);gap:4.6mm 9mm}
.uso > div{border-top:.25mm solid #4a4356;padding-top:2.4mm}
.uso h3{margin-bottom:.8mm}
.gente{display:grid;grid-template-columns:1fr 1fr;gap:9mm;margin-top:8mm}
.gente h2{font-size:22pt;margin-bottom:3mm}
.gente li + li{margin-top:2.6mm}
.contato{margin-top:8mm;padding-top:6mm;border-top:.25mm solid #4a4356}
.contato .email{display:inline-block;font:600 25pt/1.1 "Barlow Condensed",Arial,sans-serif;margin:1.6mm 0 2mm}
.terceiros{margin-top:6mm;font-size:7.4pt;line-height:1.42;color:#a29aac;overflow-wrap:anywhere}
.terceiros h3{font-size:10.5pt;margin-bottom:1mm}
"""

# Se o texto de uma página crescer e chegar no rodapé, o miolo dela encolhe até caber.
CABE = """<script>addEventListener("load", async () => {
await document.fonts.ready;
for (const c of document.querySelectorAll(".corpo")) {
  const fim = c.nextElementSibling, teto = fim.nextElementSibling.getBoundingClientRect().top - 14;
  for (let z = .99; z > .7 && fim.getBoundingClientRect().top > teto; z -= .01) { c.style.zoom = z; c.style.width = 180 / z + "mm"; }
}});</script>"""


def navegador():
    casas = [os.environ.get("CHROME"), "/opt/pw-browsers/chromium", *map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"))]
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(base):
            casas += [Path(os.environ[base]) / x for x in (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")]
    casas.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    achado = next((c for c in casas if c and Path(c).is_file()), None)
    if not achado:
        sys.exit("Não achei o Chrome para fazer o PDF. Aponte a variável CHROME para ele, ou deixe os PDFs como estão: gerar_site.py paginas")
    return str(achado)


class Imagens:
    """Copia cada imagem, já no tamanho de uso, para a pasta temporária. Foto vira JPEG: o PDF guarda o JPEG como está."""
    def __init__(self, pasta):
        self.pasta, self.feitas, self.fila = pasta, {}, ThreadPoolExecutor()

    def __call__(self, arq, larg, corta=None, q=82):
        chave = (arq, larg, corta)
        if chave not in self.feitas:
            with Image.open(S.RAIZ / arq) as im:
                transparente = im.mode in ("RGBA", "LA", "P")
            nome = f"{len(self.feitas):03d}{'.png' if transparente else '.jpg'}"
            self.feitas[chave] = nome
            self.fila.submit(self.faz, arq, larg, corta, q, nome, transparente)
        return self.feitas[chave]

    def faz(self, arq, larg, corta, q, nome, transparente):
        im = Image.open(S.RAIZ / arq).convert("RGBA" if transparente else "RGB")
        if corta:
            x, y, w, h = corta
            im = im.crop((x, y, x + w, y + h))
        if im.width > larg:
            im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
        im.save(self.pasta / nome, **({"optimize": True} if transparente else {"quality": q, "optimize": True}))


def monta(L, img):
    t = lambda par: par[L]
    e, md = S.e, S.md
    site = C.SITE + ("" if L == 0 else "en/")
    folha = [0]

    def pe():
        folha[0] += 1
        return f'</div><i></i><div class="pe"><span>ROD HAND, press kit</span><a href="{site}">{re.sub("^https://|/$", "", site)}</a><span>{folha[0] + 1}</span></div>'

    def figura(arq, larg, alt):
        return f'<a class="f" href="{C.SITE}{arq}"><img src="{img(arq, larg)}" alt="{e(t(alt))}"></a>'

    def foto(n, larg=1100):
        return figura(S.captura(n, L), larg, C.CAPTURAS[n][2])

    H = [f'<!DOCTYPE html><html lang="{("pt-BR", "en")[L]}"><head><meta charset="utf-8"><title>ROD HAND, press kit</title><style>{S.css_fontes()}{ESTILO}</style></head><body>']
    a = H.append

    loja = (f'<a class="steam" href="{C.LINK_STEAM}">{S.STEAM}{t(("Lista de desejos na Steam", "Wishlist on Steam"))}</a>'
            f'<span><a href="{C.LINK_STEAM}">store.steampowered.com/app/5774480</a></span>')

    # ---- 1. capa
    um, dois = t(C.FRASE).split(". ", 1)
    a(f'''<section class="pag capa"><img class="arte" src="{img(f"{S.ARTE}/{C.nome_arte(1)}", 1920, q=86)}" alt="ROD HAND"><div class="veu"></div>
<div class="fim"><p class="frase">{e(um)}.<br>{e(dois)}</p>
<p>{loja}</p>
<div class="risco"></div><ul class="fatos">{"".join(f"<li>{e(t(f))}</li>" for f in C.FATOS_CAPA)}<li>{md(t(C.FICHA[-1][1]))}</li></ul>
<p class="onde"><a href="{site}">{re.sub("^https://|/$", "", site)}</a> &nbsp; <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p></div></section>''')

    # ---- 2. ficha e textos
    a(f'<section class="pag"><div class="corpo"><div class="dois"><div class="comanda"><h2>{t(("Ficha técnica", "Fact sheet"))}</h2><dl>')
    a("".join(f"<div><dt>{e(t(r))}</dt><dd>{md(t(v))}</dd></div>" for r, v in C.FICHA if r[0] != "Preço previsto"))
    a(f'</dl><p class="total"><span>{t(("Preço previsto", "Expected price"))}</span><span>{t(("R$ 15 / US$ 4", "US$ 4 / R$ 15"))}</span></p></div><div>')
    for nome, pars in ((("Em uma frase", "One-liner"), [t(C.FRASE)]), (("Para uma notícia", "For a news post"), [t(C.NOTICIA)]),
                       (("Curta, a mesma da Steam", "Short, same as on Steam"), [t(C.CURTA)]), (("Completa", "Full"), t(C.COMPLETA))):
        a(f'<div class="texto"><h3>{e(t(nome))}</h3>' + "".join(f"<p>{e(p)}</p>" for p in pars) + "</div>")
    a(f"</div></div>{pe()}</section>")

    # ---- 3. destaques
    a(f'<section class="pag"><div class="corpo"><h2>{t(("Destaques", "Features"))}</h2><ul class="destaques">')
    a("".join(f"<li><h3>{e(t(nome))}</h3><p>{e(t(x))}</p></li>" for nome, x in C.DESTAQUES))
    a(f'</ul><img class="larga" src="{img(S.LARGA, 1900)}" alt="">{pe()}</section>')

    # ---- 4. poderes
    a(f'<section class="pag"><div class="corpo"><h2>{t(("Poderes e ataques", "Powers and attacks"))}</h2><p>{e(t(C.SOBRE_PODERES))}</p><div class="fotos tres">')
    a("".join(f"<div>{foto(n, 800)}<p>{e(t(C.CAPTURAS[n][1]))}</p></div>" for n in C.FOTOS_PODERES) + '</div><ul class="poderes">')
    nome = lambda pt, en: e(pt) if L == 0 else f"{e(en)}<small>{e(pt)}</small>"
    for pt, en, placa, x in C.PODERES:
        a(f'<li><img src="{img(f"ferramentas/placas/{placa}.jpg", 440, (208, 138, 440, 200), 86)}" alt=""><h3>{nome(pt, en)}</h3><p>{e(t(x))}</p></li>')
    a('</ul><ul class="ataques">' + "".join(f"<li><h3>{nome(pt, en)}</h3><p>{e(t(x))}</p></li>" for pt, en, x in C.ATAQUES)
      + f'</ul><p class="caixa"><b>{t(("A caixa diabólica.", "The Devil\'s Box."))}</b> {e(t(C.CAIXA_DIABOLICA))}</p>{pe()}</section>')

    # ---- 5 e 6. capturas: a primeira de cada página sai grande
    escolha = (56, 92, 93, 22, 17), (62, 33, 35, 54, 25, 21, 58)
    for parte, fotos in enumerate(escolha):
        a(f'<section class="pag"><div class="corpo"><h2>{t(("Capturas", "Screenshots"))}</h2>')
        if parte == 0:
            a(f'<p>{e(t(C.SOBRE_CAPTURAS))} {t(("Clique numa imagem para abrir o original.", "Click an image to open the original."))}</p>')
        else:
            mais = len(C.CAPTURAS) - sum(map(len, escolha))
            a(f'<p>{t((f"Outras {mais}, separadas por assunto, e os clipes estão em", f"Another {mais}, sorted by subject, and the clips are at"))} <a href="{site}#imagens">{re.sub("^https://|/$", "", site)}</a>.</p>')
        a(f'<div class="fotos{" tres" if parte else ""}">')
        for i, n in enumerate(fotos):
            a(f'<div{"" if i else " class=grande"}>{foto(n, 1000 if i else 1600)}<p>{e(t(C.CAPTURAS[n][1]))}</p></div>')
        a(f"</div>{pe()}</section>")

    # ---- 7. modos
    a(f'<section class="pag"><div class="corpo"><h2>{t(("Modos de jogo", "Game modes"))}</h2><p style="margin:-2mm 0 6mm">{e(t(C.ABRE_MODOS))}</p>')
    for m in C.MODOS:
        fotos = m["fotos"][:2 if len(t(m["texto"])) > 2 else 1]
        a(f'<article class="modo"><div>{"".join(foto(f, 820) for f in fotos)}</div><div><h3>{e(t(m["nome"]))}</h3><ul class="fatos">'
          + "".join(f"<li>{e(t(f))}</li>" for f in m["fatos"]) + "</ul>" + "".join(f"<p>{e(p)}</p>" for p in t(m["texto"])) + "</div></article>")
    a(f"{pe()}</section>")

    # ---- 8 e 9. key art, os outros ângulos e a logo
    G, capa = f"{S.LOGO}/rod_hand_logo", f"{S.ARTE}/{C.nome_arte(1)}"
    em_pe = f"{S.ARTE}/social/with_logo/rod_hand_kick_1080x1920.png"
    a(f'''<section class="pag"><div class="corpo"><h2>{t(("Key art e logo", "Key art & logo"))}</h2><p style="margin:-2mm 0 5mm">{e(t(C.SOBRE_KEYART))}</p>
<div class="artes"><a href="{C.SITE}{capa}"><img src="{img(capa, 1400)}" alt="{e(t(C.ARTES[1][2]))}"></a>{figura(em_pe, 520, C.ARTES[1][2])}</div>
<h3 class="sub">Logo</h3><p style="margin:-2mm 0 4mm">{e(t(C.SOBRE_LOGO))}</p>
<div class="logos"><div><img src="{img(f"{G}_horizontal.png", 700)}" alt=""></div><div><img src="{img(f"{G}_stacked.png", 520)}" alt=""></div>
<div class="claro"><img src="{img(f"{G}_horizontal_dark.png", 700)}" alt=""></div><div><img src="{img(f"{S.LOGO}/rod_hand_icon_512.png", 260)}" alt=""></div></div>
<div class="regras"><div><h3>{t(("Como usar a logo", "How to use the logo"))}</h3><ul>{"".join(f"<li>{e(t(r))}</li>" for r in C.REGRAS_LOGO)}</ul></div>
<div><h3>{t(("Cores", "Colors"))}</h3><ul class="cores">{"".join(f'<li><i style="background:#{c}"></i><b>#{c}</b><br>{e(t((pt, en)))}</li>' for c, pt, en in C.CORES)}</ul>
<h3>{t(("Fontes", "Fonts"))}</h3><p style="font-size:8.8pt;margin-top:1mm">{e(t(C.FONTES))}</p></div></div>{pe()}</section>''')
    a(f'<section class="pag"><div class="corpo"><h2>{t(("Mais artes", "More art"))}</h2><p style="margin:-2mm 0 0">{t(("Outros ângulos da capa e cenas das partidas. Tudo foi fotografado dentro do jogo, com a luz e o filtro de tela dele, e cada arte vem com e sem a logo.", "Other angles of the cover and scenes from the matches. All of it was shot inside the game, with its own lighting and screen filter, and each piece comes with and without the logo."))}</p><div class="fotos tres">')
    todas = (*C.ANGULOS, *C.CENAS)
    meias = -len(todas) % 3 * 2  # quantas saem em fileira de duas, para as outras fecharem em fileiras de três
    a("".join(f"<div{' class=meia' if i < meias else ''}>{figura(f'{S.ARTE}/{C.nome_arte(n)}', 1000, C.ARTES[n][2])}<p>{e(t(C.ARTES[n][1]))}</p></div>" for i, n in enumerate(todas)))
    a(f"</div>{pe()}</section>")

    # ---- 10. imprensa, equipe e contato
    trailer = t(C.SOBRE_TRAILER).replace("{link}", C.LINK_STEAM)
    a(f'<section class="pag"><div class="corpo"><h2>{t(("Para imprensa e criadores", "For press and creators"))}</h2><div class="uso">')
    a("".join(f"<div><h3>{e(t(nm))}</h3><p>{md(t(x) if x else trailer)}</p></div>" for nm, x in C.USO))
    a(f'''</div><div class="gente"><div><h2>{t(("Como surgiu", "How it started"))}</h2><p>{e(t(C.HISTORIA))}</p></div>
<div><h2>{t(("Quem faz", "Who makes it"))}</h2><ul>{"".join(f"<li><b>{nm}</b>, {e(t(p)[0].lower() + t(p)[1:])}. {e(t(x))}</li>" for nm, p, x in C.EQUIPE)}</ul></div></div>
<div class="contato"><p>{e(t(C.CONTATO))}</p><a class="email" href="mailto:{C.EMAIL}">{C.EMAIL}</a><p><a href="{C.LINKEDIN}">LinkedIn: {C.LINKEDIN_NOME}</a></p><p style="margin-top:5mm">{loja}</p></div>
<div class="terceiros"><h3>{t(("Licenças de terceiros", "Third-party licenses"))}</h3>{"<br>".join(e(x) for x in C.TERCEIROS)}<br>{e(t(C.TERCEIROS_FIM))}</div>
{pe()}</section>{CABE}</body></html>''')
    return "\n".join(H)


def grava():
    chrome = navegador()
    reg = json.loads(S.REGISTRO.read_text(encoding="utf-8")) if S.REGISTRO.exists() else {}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        img = Imagens(t)
        paginas = [monta(L, img) for L in (0, 1)]
        img.fila.shutdown()
        # o conteúdo é o mesmo da última vez? Então o PDF também é: não troca o arquivo à toa.
        usadas = hashlib.sha256(b"".join((t / n).read_bytes() for n in sorted(img.feitas.values()))).hexdigest()

        def imprime(L):
            marca = hashlib.sha256((paginas[L] + usadas).encode()).hexdigest()
            alvo = S.RAIZ / S.PDFS[L]
            if alvo.exists() and reg.get(S.PDFS[L]) == marca:
                return f"{S.PDFS[L]}: sem mudança", marca
            (t / f"{L}.html").write_text(paginas[L], encoding="utf-8")
            r = subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", f"--user-data-dir={t / f'perfil{L}'}", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                                f"--print-to-pdf={alvo}", (t / f"{L}.html").as_uri()], capture_output=True, text=True, timeout=120)
            if r.returncode or not alvo.exists():
                sys.exit(f"O navegador não fez {alvo.name}:\n{r.stderr[-600:]}")
            return f"{S.PDFS[L]}: {alvo.stat().st_size / 1e6:.1f} MB", marca

        with ThreadPoolExecutor(2) as fila:
            for L, (recado, marca) in enumerate(fila.map(imprime, (0, 1))):
                reg[S.PDFS[L]] = marca
                print(recado)
    S.REGISTRO.write_text(json.dumps(reg, indent=1, sort_keys=True) + "\n", encoding="utf-8")
