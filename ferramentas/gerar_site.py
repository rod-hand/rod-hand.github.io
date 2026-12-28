#!/usr/bin/env python3
"""Monta o press kit: página em português e em inglês, PDFs, textos e prévias.

Os textos ficam em conteudo.py; a aparência, em estilo.css; o comportamento, em pagina.js; o PDF, em gerar_pdf.py.

Uso:  pip install pillow        (o PDF também precisa do Chrome, do Chromium ou do Edge)
      python ferramentas/gerar_site.py                 faz tudo
      python ferramentas/gerar_site.py paginas         tudo, menos os PDFs: não precisa do navegador
      python ferramentas/gerar_site.py --forcar        grava mesmo que alguém tenha editado o arquivo à mão
Partes: paginas (com os textos e as prévias) e pdf

Não há ZIP para gerar: o botão "Baixar tudo" junta os arquivos no navegador de quem clica.
"""
import base64
import hashlib
import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo as C  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
WEB = RAIZ / "web"
FOTO, LOGO, ARTE, CLIPE = "01_screenshots", "02_logos_and_branding", "03_key_art_and_thumbnails", "04_trailers_and_gifs"
GITHUB = "https://github.com/rod-hand/rod-hand.github.io"
PDFS = ("ROD_HAND_press_kit.pdf", "ROD_HAND_press_kit_EN.pdf")
REGISTRO = AQUI / "gerado.json"
PASTA_FOTO = ("pt_br", "en")
LARGA = f"{ARTE}/steam_capsules/no_logo/rod_hand_library_hero_no_logo_3840x1240.png"
OLHOS = (2104, 336, 2254, 398)  # onde ficam os olhos nessa arte: no topo da página, são o que não apaga
CELULAR = (1540, 0, 1536, 1240)  # o pedaço dela que aparece no celular
DESCREVE_CAPA = ("Um homem de chapéu, com o rosto na sombra e os olhos acesos, do outro lado de uma mesa de pebolim, na hora do chute, e a logo do ROD HAND",
                 "A man in a hat, his face in shadow and his eyes lit, across a foosball table at the moment of the kick, with the ROD HAND logo")


# ================================================================ medidas e formatos
def dims(arq):
    with Image.open(RAIZ / arq) as im:
        return im.size


def tamanho(arq, L=0):
    return peso((RAIZ / arq).stat().st_size, L)


def peso(b, L=0):
    n = f"{min(b / 1e6, 9.9):.1f} MB" if b >= 950_000 else f"{max(1, round(b / 1e3))} kB"
    if b >= 10e6:
        n = f"{round(b / 1e6)} MB"
    return n.replace(".", ",") if L == 0 else n


def e(texto):
    return html.escape(texto, quote=True)


def md(texto):
    """**negrito** e [texto](link), com o resto escapado."""
    s = e(texto)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)


def sem_md(texto):
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", texto))


# ================================================================ prévias em WebP
PREVIAS = {}  # caminho em web/ -> (original, função que prepara a imagem, qualidade)


def previa(arq, larg, pasta, q=76, corta=None):
    """Registra uma prévia e devolve o caminho dela, relativo à raiz."""
    w = min(larg, corta[2] if corta else dims(arq)[0])
    nome = f"web/{pasta}/{Path(arq).stem}{'_crop' if corta and pasta == 'capa' else ''}_{w}.webp"
    if PREVIAS.setdefault(nome, (arq, w, corta, q))[:3] != (arq, w, corta):
        sys.exit(f"duas prévias diferentes com o mesmo nome: {nome}")
    return nome


def faz_previas():
    def faz(item):
        nome, (arq, w, corta, q) = item
        saida, entrada = RAIZ / nome, RAIZ / arq
        if saida.exists() and saida.stat().st_mtime >= entrada.stat().st_mtime:
            return 0
        im = Image.open(entrada)
        im = im.convert("RGBA" if im.mode in ("RGBA", "P", "LA") else "RGB")
        if corta:
            x, y, cw, ch = corta
            im = im.crop((x, y, x + cw, y + ch))
        if im.width != w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        saida.parent.mkdir(parents=True, exist_ok=True)
        im.save(saida, "WEBP", quality=q, method=6)
        return 1

    with ThreadPoolExecutor() as fila:
        feitas = sum(fila.map(faz, PREVIAS.items()))
    sobra = [p for p in WEB.rglob("*") if p.is_file() and p.relative_to(RAIZ).as_posix() not in PREVIAS
             and p.name != "rod_hand_og_1200x630.jpg" and p.parent != WEB / "clipes"]
    for p in sobra:
        p.unlink()
    for d in sorted((d for d in WEB.rglob("*") if d.is_dir()), reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    total = sum(p.stat().st_size for p in WEB.rglob("*") if p.is_file())
    print(f"prévias: {feitas} novas, {len(sobra)} velhas apagadas, {total / 1e6:.1f} MB em web/")


def sem_margem(arq):
    """O retângulo que o desenho ocupa dentro do arquivo: x, y, largura, altura."""
    with Image.open(RAIZ / arq) as im:
        x0, y0, x1, y1 = im.convert("RGBA").getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    return x0, y0, x1 - x0, y1 - y0


# ================================================================ clipes e pacotes
def clipes():
    """Os clipes de clipes.json que têm todos os arquivos no lugar."""
    reg = RAIZ / CLIPE / "clipes.json"
    bons = []
    for c in json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else []:
        usa = [f"{CLIPE}/{a}" for *_, a in c["arquivos"]] + [f"web/clipes/{c['id']}.{x}" for x in ("mp4", "webp")]
        falta = [a for a in usa if not (RAIZ / a).exists()]
        if falta:
            print(f"AVISO: o clipe {c['id']} ficou fora da página. Falta: {', '.join(falta)}")
        else:
            bons.append(c)
    return bons


def captura(n, L):
    return f"{FOTO}/{'steam' if n in C.DA_STEAM else PASTA_FOTO[L]}/{C.nome_captura(n, L)}"


def pacotes(L):
    """O que entra em cada ZIP da página: {nome do pacote: [(arquivo, nome dentro do ZIP)]}. As capturas vão no idioma dela."""
    def pasta(p):
        return [(a.relative_to(RAIZ).as_posix(),) * 2 for a in sorted((RAIZ / p).rglob("*")) if a.is_file() and a.suffix not in (".md", ".json")]
    todas = [(captura(n, L),) * 2 for n in C.CAPTURAS]
    videos = [(f"{CLIPE}/{C.TRAILER[0]}",) * 2] + [(f"{CLIPE}/{a}",) * 2 for c in clipes() for *_, a in c["arquivos"]]
    return {
        "press_kit": [("LICENSE", "LICENSE.txt"), ("presskit_copy.md", "rod_hand_texts.txt"), (PDFS[L],) * 2] + todas + pasta(LOGO) + pasta(ARTE) + videos,
        "screenshots": [(captura(n, L),) * 2 for n in C.PRINCIPAIS], "all_screenshots": todas,
        "logos": pasta(LOGO), "key_art": pasta(ARTE), "clips": videos,
    }


# ================================================================ pedaços da página
def ocupa(estreita, media, larga, corte=760):
    """Quanto a imagem ocupa na tela: % até `corte`, % até 1340 px e, daí para cima, largura fixa em px."""
    return f"(max-width:{corte}px) {estreita}vw, (max-width:1340px) {media}vw, {larga}px"


class Pagina:
    def __init__(self, L):
        self.L = L
        self.base = "" if L == 0 else "../"
        self.pacotes = pacotes(L)

    def t(self, par):
        return par[self.L]

    def u(self, caminho):
        return self.base + caminho

    def dados(self, arq):
        w, h = dims(arq)
        return f"{Path(arq).suffix[1:].upper()}, {w}x{h}, {tamanho(arq, self.L)}"

    # ---- fotos
    def foto(self, n, sizes, legenda=True, baixar=True, larguras=(640, 1280)):
        cam = captura(n, self.L)
        w, h = dims(cam)
        leg, alt = (self.t(par) for par in C.CAPTURAS[n][1:])
        nomes = [previa(cam, x, "capturas") for x in larguras]
        grande = previa(cam, 1920, "capturas", 72)
        conj = ", ".join(f"{self.u(n)} {n.rsplit('_', 1)[1][:-5]}w" for n in nomes)
        link = f'<a class="baixar" href="{self.u(cam)}" download>{self.t(("Baixar", "Download"))} {self.dados(cam)}</a>' if baixar else ""
        cap = f"<figcaption>{e(leg)}{link}</figcaption>" if legenda else ""
        return (f'<figure class="foto"><a class="ver" href="{self.u(cam)}" data-visor="{self.u(grande)}" data-legenda="{e(leg)}" '
                f'data-dados="{self.dados(cam)}"><img src="{self.u(nomes[0])}" srcset="{conj}" sizes="{sizes}" width="{w}" '
                f'height="{h}" loading="lazy" decoding="async" alt="{e(alt)}"></a>{cap}</figure>')

    # ---- artes
    def arte(self, arq, titulo, links, classe="", sizes=ocupa(90, 33, 435), larg=(640, 1280), pasta="arte", estilo="", alt=None):
        w, h = dims(arq)
        nomes = list(dict.fromkeys(previa(arq, x, pasta, 78) for x in larg))
        conj = ", ".join(f"{self.u(n)} {n.rsplit('_', 1)[1][:-5]}w" for n in nomes)
        tit = self.t(titulo)
        return (f'<figure class="arte {classe}"{estilo}><a class="ver" href="{self.u(arq)}" data-visor="{self.u(nomes[-1])}" '
                f'data-legenda="{e(tit)}" data-dados="{self.dados(arq)}"><img src="{self.u(nomes[0])}" srcset="{conj}" '
                f'sizes="{sizes}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(self.t(alt) if alt else tit)}"></a>'
                f'<figcaption><b>{e(tit)}</b>{self.links(links)}</figcaption></figure>')

    def links(self, links):
        """Cada link é (rótulo, arquivo) e mostra as medidas; um arquivo sozinho mostra só o formato e o peso."""
        itens = []
        for link in links:
            if isinstance(link, str):
                itens.append(f'<a href="{self.u(link)}" download>{Path(link).suffix[1:].upper()}, {tamanho(link, self.L)}</a>')
                continue
            rotulo, arq = link
            r = self.t(rotulo) if rotulo else ""
            w, h = dims(arq)
            info = f"{w}x{h}"
            itens.append(f'<a href="{self.u(arq)}" download title="{Path(arq).suffix[1:].upper()}, {tamanho(arq, self.L)}">'
                         f'{e((r + " " + info).strip())}</a>')
        return f'<span class="links">{"".join(itens)}</span>'

    def marca(self, arq, titulo, links, chao="", larga=False, larg=900, alt=None):
        corte = sem_margem(arq)
        w, h = corte[2:]
        n = previa(arq, larg, "logo", 88, corte)
        tit = self.t(titulo)
        return (f'<figure class="marca{" larga" if larga else ""}"><div class="chao {chao}"><img src="{self.u(n)}" width="{w}" height="{h}" '
                f'loading="lazy" decoding="async" alt="{e(self.t(alt) if alt else tit)}"></div><figcaption><b class="nome-arte">{e(tit)}</b>'
                f'{self.links(links)}</figcaption></figure>')

    def zip(self, nome, rotulo, cheio=False):
        """Com JavaScript, o navegador junta os arquivos; sem ele, o link leva ao ZIP ou à pasta no GitHub."""
        arqs = self.pacotes[nome]
        total = peso(sum((RAIZ / a).stat().st_size for a, _ in arqs if (RAIZ / a).exists()), self.L)
        plano_b = {"press_kit": f"{GITHUB}/archive/refs/heads/main.zip", "screenshots": f"{GITHUB}/tree/main/{FOTO}/{PASTA_FOTO[self.L]}",
                   "all_screenshots": f"{GITHUB}/tree/main/{FOTO}/{PASTA_FOTO[self.L]}", "logos": f"{GITHUB}/tree/main/{LOGO}",
                   "key_art": f"{GITHUB}/tree/main/{ARTE}", "clips": f"{GITHUB}/tree/main/{CLIPE}"}[nome]
        return (f'<a class="botao{" cheio" if cheio else ""}" href="{plano_b}" data-zip="{nome}"><span>{e(self.t(rotulo))}</span> '
                f"<small>ZIP, {total}</small></a>")

    # ---- clipes
    def clipe(self, c, maior=False):
        ano, mes = c["data"].split("-")
        nota = tuple(n.format(mes=C.MESES[i][int(mes) - 1] + (" de ", " ")[i] + ano) for i, n in enumerate(C.NOTA_JOGO))
        if not c["som"]:
            nota = tuple(a + b for a, b in zip(nota, C.NOTA_MUDO))
        w, h, leg = c["largura"], c["altura"], self.t(c["legenda"])
        itens = []
        for pt, en, a in c["arquivos"]:
            med = re.search(r"_(\d+x\d+)\.\w+$", a)
            info = f'{Path(a).suffix[1:].upper()} {med[1] if med else ""}, {tamanho(f"{CLIPE}/{a}", self.L)}'
            rot = self.t((pt, en))
            itens.append(f'<a href="{self.u(f"{CLIPE}/{a}")}" download>{e(f"{rot}: {info}" if rot else info)}</a>')
        video, quadro = (self.u(f"web/clipes/{c['id']}.{x}") for x in ("mp4", "webp"))
        atributos = f'src="{video}" width="{w}" height="{h}" muted loop playsinline preload="none"'
        # o quadro parado é uma imagem à parte: o poster do vídeo o navegador baixaria já na abertura. Sem JavaScript, vale o de <noscript>.
        return (f'<figure class="clipe{" maior" if maior else ""}" style="--r:{w / h:.3f}"><div class="tela">'
                f'<img src="{quadro}" width="{w}" height="{h}" loading="lazy" decoding="async" alt=""><video {atributos}></video>'
                f'<noscript><video {atributos} poster="{quadro}" controls aria-label="{e(leg)}"></video></noscript>'
                f'<button class="tocar" type="button" data-nome="{e(leg)}" aria-label="{e(self.t(("Tocar", "Play")))}: {e(leg)}"></button></div>'
                f'<figcaption><b>{e(leg)}</b><small>{e(self.t(nota))}</small><span class="links">{"".join(itens)}</span></figcaption></figure>')

    def steam(self, rotulo):
        """O botão da página na loja: o único amarelo do site, para saltar aos olhos."""
        return f'<a class="botao cheio steam" href="{e(C.LINK_STEAM)}">{STEAM}<span>{rotulo}</span></a>'

    def copia(self, alvo, quem):
        rot = self.t(("Copiar", "Copy"))
        return (f'<button class="copiar" type="button" data-copia="{e(alvo)}" aria-label="{rot}: {e(quem)}">{rot}</button>')


# o símbolo da Steam vem do Simple Icons (CC0)
STEAM = ("""<svg class="simbolo" viewBox="0 0 24 24" aria-hidden="true"><path d="M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658c.545-.371 1.203-.59 1.912-.59.063 0 .125.004.188.006l2.861-4.142V8.91c0-2.495 2.028-4.524 4.524-4.524 2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396-1.635 0-3.016-1.173-3.331-2.727L.436 15.27C1.862 20.307 6.486 24 11.979 24c6.627 0 11.999-5.373 11.999-12S18.605 0 11.979 0zM7.54 18.21l-1.473-.61c.262.543.714.999 1.314 1.25 1.297.539 2.793-.076 3.332-1.375.263-.63.264-1.319.005-1.949s-.75-1.121-1.377-1.383c-.624-.26-1.29-.249-1.878-.03l1.523.63c.956.4 1.409 1.5 1.009 2.455-.397.957-1.497 1.41-2.454 1.012H7.54zm11.415-9.303c0-1.662-1.353-3.015-3.015-3.015-1.665 0-3.015 1.353-3.015 3.015 0 1.665 1.35 3.015 3.015 3.015 1.663 0 3.015-1.35 3.015-3.015zm-5.273-.005c0-1.252 1.013-2.266 2.265-2.266 1.249 0 2.266 1.014 2.266 2.266 0 1.251-1.017 2.265-2.266 2.265-1.253 0-2.265-1.014-2.265-2.265z"/></svg>""")

BONECO = ('<span class="boneco" aria-hidden="true"><svg viewBox="0 0 19 40"><path d="M6.5 0h6l1 1.5v5L12.3 8H6.7L5.5 6.5v-5z" fill="#4a3018"/>'
          '<path d="M3 8.6 5 7.6h9l2 1 .6 9-2.4 3.4H4.8L2.4 17.6z" fill="#e3a81e"/><path d="M12.2 7.6H14l2 1 .6 9-2.4 3.4h-2.4z" fill="#a8740f"/>'
          '<path d="M4.8 21h9.4l.4 9H4.4z" fill="#f0d692"/><path d="M12 21h2.2l.4 9h-2.4z" fill="#b99a58"/>'
          '<path d="M3.6 30h11.8l1 3.2v5.3H2.6v-5.3z" fill="#2c2733"/><path d="M3.6 30h11.8l.4 1.2H3.2z" fill="#5a5266"/>'
          '<path d="M1.6 13.2h15.8v3.4H1.6z" fill="#8b879c"/><path d="M1.6 13.6h15.8v1.1H1.6z" fill="#dddae1"/></svg></span>')

NAV = [("descricao", ("Ficha", "Fact sheet")), ("destaques", ("Destaques", "Features")), ("imagens", ("Capturas", "Screenshots")),
       ("video", ("Trailer e GIFs", "Trailer & GIFs")),
       ("marca", ("Key art e logo", "Key art & logo")), ("modos", ("Modos de jogo", "Game modes")), ("uso", ("Uso", "Usage")),
       ("contato", ("Contato", "Contact"))]


def css_fontes():
    regras = []
    for familia, peso, arq in (("Barlow", 400, "barlow-latin-400-normal"), ("Barlow", 600, "barlow-latin-600-normal"),
                               ("Barlow Condensed", 600, "barlow-condensed-latin-600-normal")):
        dado = base64.b64encode((AQUI / "fontes_web" / f"{arq}.woff2").read_bytes()).decode()
        regras.append(f'@font-face{{font-family:"{familia}";font-weight:{peso};font-display:swap;'
                      f'src:url(data:font/woff2;base64,{dado}) format("woff2")}}')
    return "\n".join(regras)


def enxuga(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return re.sub(r"\s*\n\s*", "\n", css).strip()


# ================================================================ a página
def monta(L):
    P = Pagina(L)
    t, u = P.t, P.u
    outra = 1 - L
    endereco = (C.SITE, C.SITE + "en/")
    aqui = endereco[L]
    titulo = ("ROD HAND: press kit", "ROD HAND: press kit")[L]
    resumo = t((
        "Press kit do ROD HAND, terror psicológico em primeira pessoa numa mesa de pebolim: ficha, textos, capturas em alta, "
        "key art, logo e contato.",
        "ROD HAND press kit, first-person psychological horror on a foosball table: fact sheet, texts, full-size screenshots, "
        "key art, logo and contact."))
    capa = [previa(LARGA, w, "capa", 74) for w in (1280, 1920, 2880, 3840)]
    capa_cel = [previa(LARGA, w, "capa", 74, CELULAR) for w in (800, 1536)]
    conj = lambda ns: ", ".join(f"{u(n)} {n.rsplit('_', 1)[1][:-5]}w" for n in ns)
    tam_capa = "max(100vw, 127vh)"  # em tela alta, a arte passa da largura e as pontas ficam de fora
    empilhada, branca = f"{LOGO}/rod_hand_logo_stacked.png", f"{LOGO}/rod_hand_logo_horizontal_white.png"
    corte_e, corte_b = sem_margem(empilhada), sem_margem(branca)
    logo_capa = [previa(empilhada, w, "logo", 88, corte_e) for w in (600, 900, 1200)]
    logo_barra = previa(branca, 360, "logo", 88, corte_b)
    # a mesma imagem duas vezes: a de cima, recortada nos olhos, continua acesa quando a luz falha
    recorte = lambda x, y, w, h: "inset(" + " ".join(f"{100 * v:.2f}%" for v in (
        (OLHOS[1] - y) / h, 1 - (OLHOS[2] - x) / w, 1 - (OLHOS[3] - y) / h, (OLHOS[0] - x) / w)) + ")"
    cena = lambda classe, extra="": (f'<picture><source media="(max-width:760px)" srcset="{conj(capa_cel)}" sizes="100vw">'
                                     f'<img class="{classe}" src="{u(capa[1])}" srcset="{conj(capa)}" sizes="{tam_capa}" width="3840" height="1240" alt=""{extra}></picture>')
    trailer_txt = t(C.SOBRE_TRAILER).replace("{link}", C.LINK_STEAM)

    dados = {
        "@context": "https://schema.org", "@type": "VideoGame", "name": "ROD HAND", "url": aqui, "description": t(C.CURTA),
        "image": C.SITE + "web/rod_hand_og_1200x630.jpg", "genre": ["Psychological horror", "Sports", "Strategy"],
        "gamePlatform": "PC (Windows)", "operatingSystem": "Windows", "applicationCategory": "Game",
        "playMode": ["SinglePlayer", "MultiPlayer"], "inLanguage": ["pt-BR", "en", "es-ES", "es-419", "fr", "de", "ru", "ja", "ko", "zh-Hans", "zh-Hant"],
        "author": {"@type": "Person", "name": "CaduceusJ"}, "publisher": {"@type": "Organization", "name": "ACTSAN Games"},
    }
    dados["sameAs"] = [C.LINK_STEAM]
    dados["trailer"] = {"@type": "VideoObject", "name": t(("Trailer de gameplay do ROD HAND", "ROD HAND gameplay trailer")), "description": t(C.CURTA),
                        "contentUrl": f"{C.SITE}{CLIPE}/{C.TRAILER[0]}", "thumbnailUrl": C.SITE + "web/rod_hand_og_1200x630.jpg",
                        "uploadDate": C.ATUALIZADO_ISO, "duration": "PT1M"}
    falas = {"idioma": ("pt", "en")[L], "raiz": P.base, "copiado": t(("Copiado", "Copied")), "falhou": t(("Não copiou", "Copy failed")),
             "tocar": t(("Tocar", "Play")), "pausar": t(("Pausar", "Pause")), "juntando": t(("Juntando os arquivos", "Gathering the files")),
             "pronto": t(("Pronto, confira os downloads", "Done, check your downloads"))}
    # o ZIP inteiro vai escrito por extenso; os outros são uma pasta dele, ou uma lista curta
    zips = {n: [[a, x] if a != x else a for a, x in P.pacotes[n]] for n in ("press_kit", "screenshots")}
    zips.update(all_screenshots=f"{FOTO}/", logos=LOGO + "/", key_art=ARTE + "/", clips=CLIPE + "/")
    tem_clipes = clipes()

    # No endereço principal vale a escolha guardada; ?lang= continua funcionando nos dois.
    troca_lingua = ("(function(){var d=document.documentElement,k='rodhand-presskit-idioma',q=new URLSearchParams(location.search).get('lang'),s=null;"
                    "d.className='js';if(q!=='en'&&q!=='pt')q=null;try{q?localStorage.setItem(k,q):s=localStorage.getItem(k)}catch(e){}"
                    + ("if((q||s)==='en')location.replace('en/'+(location.protocol==='file:'?'index.html':'')+location.hash)" if L == 0 else
                       "if(q==='pt')location.replace('../'+(location.protocol==='file:'?'index.html':'')+location.hash)")
                    # A barra que oferece a outra língua entra antes da primeira pintura, para a página não pular.
                    + ";var l=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||''];if(!q&&!s&&"
                    + ("!l.some(function(x){return/^pt/i.test(x)})" if L == 0 else "/^pt/i.test(l[0])") + ")d.className+=' outra'})()")

    H = []
    a = H.append
    a(f"""<!DOCTYPE html>
<html lang="{('pt-BR', 'en')[L]}">
<head>
<meta charset="utf-8">
<!-- Página gerada por ferramentas/gerar_site.py. Para mudar um texto, edite ferramentas/conteudo.py e gere de novo. -->
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{e(resumo)}">
<script>{troca_lingua}</script>
<link rel="canonical" href="{aqui}">
<link rel="alternate" hreflang="pt-BR" href="{endereco[0]}">
<link rel="alternate" hreflang="en" href="{endereco[1]}">
<link rel="alternate" hreflang="x-default" href="{endereco[1]}">
<meta name="theme-color" content="#040305">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ROD HAND">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{e(t(C.FRASE))}">
<meta property="og:url" content="{aqui}">
<meta property="og:locale" content="{('pt_BR', 'en_US')[L]}">
<meta property="og:locale:alternate" content="{('pt_BR', 'en_US')[outra]}">
<meta property="og:image" content="{C.SITE}web/rod_hand_og_1200x630.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t(DESCREVE_CAPA))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{C.SITE}web/rod_hand_og_1200x630.jpg">
<meta name="twitter:image:alt" content="{e(t(DESCREVE_CAPA))}">
<link rel="icon" type="image/png" sizes="32x32" href="{u(LOGO + '/rod_hand_icon_black_32.png')}">
<link rel="icon" type="image/png" sizes="512x512" href="{u(LOGO + '/rod_hand_icon_black_512.png')}">
<link rel="apple-touch-icon" href="{u(LOGO + '/rod_hand_icon_black_512.png')}">
<link rel="preload" as="image" fetchpriority="high" media="(max-width:760px)" href="{u(capa_cel[0])}" imagesrcset="{conj(capa_cel)}" imagesizes="100vw">
<link rel="preload" as="image" fetchpriority="high" media="(min-width:760.1px)" href="{u(capa[1])}" imagesrcset="{conj(capa)}" imagesizes="{tam_capa}">
<style>
{css_fontes()}
{enxuga((AQUI / 'estilo.css').read_text(encoding='utf-8'))}
</style>
<script>/* a fonte já vem na página; pedir agora evita que o texto apareça antes em outra letra e pule */
if(document.fonts)['400 1em Barlow','600 1em Barlow','600 1em "Barlow Condensed"'].forEach(function(f){{document.fonts.load(f)}})</script>
<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False)}</script>
</head>
<body>
<a class="pular" href="#conteudo">{t(('Pular para o conteúdo', 'Skip to content'))}</a>
<aside class="outra-lingua" lang="{('en', 'pt-BR')[L]}" aria-label="{('Language', 'Idioma')[L]}"><div class="lar">{('This press kit is also in English.', 'Este press kit também está em português.')[L]}
<a data-pagina data-idioma="{('en', 'pt')[L]}" href="{('en/', '../')[L]}">{('Read it in English', 'Ler em português')[L]}</a></div></aside>
<header class="topo">
<div class="topo-linha">
<a class="topo-logo" href="#topo"><img src="{u(logo_barra)}" width="{corte_b[2]}" height="{corte_b[3]}" alt="ROD HAND, {t(('voltar ao topo', 'back to top'))}"></a>
<div class="topo-fim">
<div class="idiomas" role="group" aria-label="{t(('Idioma', 'Language'))}">""")
    for i, sigla, nome, alvo in ((0, "PT", "Português", "../"), (1, "EN", "English", "en/")):
        if i == L:
            a(f'<span aria-current="true">{sigla}<span class="oculto">, {nome}</span></span>')
        else:
            a(f'<a data-pagina data-idioma="{sigla.lower()}" lang="{("pt-BR", "en")[i]}" hreflang="{("pt-BR", "en")[i]}" href="{alvo}">{sigla}<span class="oculto">, {nome}</span></a>')
    a(f"""</div>
{P.steam(t(('<span class="largo">Ver na </span>Steam', '<span class="largo">View on </span>Steam')))}
</div></div>
<nav class="haste" aria-label="{t(('Seções', 'Sections'))}"><ul>""")
    a("".join(f'<li><a href="#{i}">{e(t(n))}</a></li>' for i, n in NAV))
    a(f"""</ul>{BONECO}</nav>
</header>
<main>
<section class="capa" id="topo">
<div class="capa-arte" aria-hidden="true" style="--olhos:{recorte(0, 0, *dims(LARGA))};--olhos-cel:{recorte(*CELULAR)}"><div class="capa-cena">
{cena('capa-luz', ' fetchpriority="high"')}
{cena('capa-olhos')}
</div></div>
<h1 class="capa-logo"><img src="{u(logo_capa[1])}" srcset="{conj(logo_capa)}" sizes="(max-width:760px) 74vw, 28vw" width="{corte_e[2]}" height="{corte_e[3]}" alt="ROD HAND"><span class="oculto"> press kit</span></h1>
<div class="capa-texto"><div class="lar">
<p class="frase">{quebra(t(C.FRASE))}</p>
<div class="capa-acoes">
{P.steam(t(('Lista de desejos na Steam', 'Wishlist on Steam')))}
{P.zip('press_kit', ('Baixar tudo', 'Download all'), True)}
<a class="botao" href="#video">{t(("Ver o trailer", "Watch the trailer"))}</a>
<a class="botao" href="{u(PDFS[L])}">{t(('Ver em PDF', 'View as PDF'))} <small>{tamanho(PDFS[L], L)}</small></a>
<a class="botao" href="#contato">{t(('Falar com a gente', 'Get in touch'))}</a>
</div>
<div class="capa-fatos"><ul>{"".join(f"<li>{e(t(f))}</li>" for f in C.FATOS_CAPA)}<li>{md(t(C.FICHA[-1][1]))}</li></ul></div>
</div></div>
</section>
<div id="conteudo"></div>""")

    # ---------------------------------------------------------------- ficha e textos
    a(f"""<section class="bloco" id="descricao"><div class="lar ficha-e-textos">
<div class="comanda">
<div class="comanda-topo"><h2>{t(('Ficha técnica', 'Fact sheet'))}</h2><p>Bar Ponto Final<br>{t(('Comanda nº 333', 'Tab no. 333'))}</p></div>
<dl>""")
    for rot, val in C.FICHA[1:]:
        if rot[0] == "Preço previsto":
            continue
        a(f"<div><dt>{e(t(rot))}</dt><dd>{md(t(val))}</dd></div>")
    a(f'<div><dt>Tags</dt><dd>{e(t(C.TAGS))}</dd></div>')
    a(f'<div><dt>{t(("Contato", "Contact"))}</dt><dd><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></dd></div>')
    a(f"""</dl>
<p class="total"><span>{t(('Total, preço previsto', 'Total, expected price'))}</span><span>{t(('R$ 15 / US$ 4', 'US$ 4 / R$ 15'))}</span></p>
</div>
<div class="textos">
<h2>{t(('Textos para usar', 'Ready-to-use texts'))}</h2>""")
    prontos = [
        ("frase", ("Em uma frase", "One-liner"), [t(C.FRASE)]),
        ("noticia", ("Para uma notícia", "For a news post"), [t(C.NOTICIA)]),
        ("curta", ("Curta, a mesma da Steam", "Short, same as on Steam"), [t(C.CURTA)]),
        ("completa", ("Completa", "Full"), t(C.COMPLETA)),
    ]
    for ident, nome, pars in prontos:
        a(f'<article class="texto-pronto" id="texto-{ident}"><header><h3>{e(t(nome))}</h3>{P.copia("#texto-" + ident, t(nome))}</header>'
          + "".join(f"<p data-linha>{e(p)}</p>" for p in pars) + "</article>")
    a("</div></div></section>")

    # ---------------------------------------------------------------- destaques
    a(f"""<section class="bloco" id="destaques"><div class="lar">
<div class="titulo"><h2>{t(('Destaques', 'Features'))}</h2>{P.copia('#lista-destaques', t(('destaques', 'features')))}</div>
<ul class="destaques" id="lista-destaques">""")
    for nome, txt in C.DESTAQUES:
        a(f'<li data-linha="{e(t(nome))}. {e(t(txt))}"><h3>{e(t(nome))}</h3><p>{e(t(txt))}</p></li>')
    a("</ul></div></section>")

    # ---------------------------------------------------------------- capturas
    n_mais = sum(len(f) for _, f in C.GRUPOS)
    outra_pagina = f'<a data-pagina data-idioma="{("en", "pt")[L]}" data-ancora href="{("en/", "../")[L]}#imagens">'
    outro_idioma = re.sub(r"<a [^>]*>", outra_pagina, md(t(C.OUTRO_IDIOMA)))
    a(f"""<section class="bloco" id="imagens"><div class="lar">
<div class="titulo"><h2>{t(('Capturas', 'Screenshots'))}</h2><div class="botoes">{P.zip('screenshots', (f'Baixar estas {len(C.PRINCIPAIS)}', f'Download these {len(C.PRINCIPAIS)}'))}{P.zip('all_screenshots', (f'Baixar todas as {len(C.CAPTURAS)}', f'Download all {len(C.CAPTURAS)}'))}</div></div>
<p class="intro">{e(t(C.SOBRE_CAPTURAS))} {outro_idioma}</p>
<div class="grade" data-serie>""")
    for i, n in enumerate(C.PRINCIPAIS):
        a(P.foto(n, ocupa(90, 46, 608) if i % 5 < 2 else ocupa(90, 33, 435)))
    a(f"""</div>
<div class="mais"><h3>{t((f'Mais {n_mais} capturas, por assunto', f'{n_mais} more, by subject'))}</h3>""")
    for nome, fotos in C.GRUPOS:
        a(f'<details><summary>{e(t(nome))} <span>{len(fotos)} {t(("capturas", "screenshots"))}</span></summary><div class="grade-4" data-serie>')
        a("".join(P.foto(n, ocupa(44, 30, 295)) for n in fotos))
        a("</div></details>")
    a("</div></div></section>")

    # ---------------------------------------------------------------- trailer, clipes e GIFs
    email = f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a>'
    trailer_txt = md(trailer_txt).replace(C.EMAIL, email)
    a(f"""<section class="bloco" id="video"><div class="lar">
<div class="titulo"><h2>{t(('Trailer, clipes e GIFs', 'Trailer, clips and GIFs'))}</h2>{P.zip('clips', ('Baixar trailer e clipes', 'Download trailer and clips'))}</div>""")
    arq = f"{CLIPE}/{C.TRAILER[0]}"
    nome = t((f"Trailer de gameplay, {C.TRAILER[1]}", f"Gameplay trailer, {C.TRAILER[2]}"))
    a(f'''<figure class="trailer"><video src="{u('web/clipes/gameplay_trailer.mp4')}" width="1920" height="1080" controls playsinline preload="none" poster="{u('web/clipes/gameplay_trailer.webp')}" aria-label="{e(nome)}"></video>
<figcaption><b>{e(nome)}</b><span class="links"><a href="{u(arq)}" download>MP4 1920x1080, {tamanho(arq, L)}</a></span><p>{trailer_txt}</p></figcaption></figure>''')
    maiores = (0, 4, 2)[len(tem_clipes) % 3]  # três por fileira; quando não fecha a conta, as primeiras levam dois e nenhuma fica com buraco
    a(f'<div class="sub"><h3>{t(("Clipes e GIFs", "Clips and GIFs"))}</h3></div><p class="intro">{e(t(C.SOBRE_CLIPES))}</p>')
    a('<div class="clipes">' + "".join(P.clipe(c, n < maiores) for n, c in enumerate(tem_clipes)) + "</div>")
    a("</div></section>")

    # ---------------------------------------------------------------- faixa da Steam
    vitrine = f"{ARTE}/steam_capsules/with_logo/rod_hand_header_capsule_920x430.png"
    a(f"""<section class="bloco na-steam" id="steam"><div class="lar">
<a class="vitrine" href="{e(C.LINK_STEAM)}" tabindex="-1" aria-hidden="true"><img src="{u(previa(vitrine, 920, 'arte', 82))}" width="920" height="430" loading="lazy" decoding="async" alt=""></a>
<div><h2>{t(("ROD HAND está na Steam", "ROD HAND is on Steam"))}</h2>
<p>{e(t(C.CHAMADA_STEAM))}</p>
{P.steam(t(("Lista de desejos na Steam", "Wishlist on Steam")))}
<p class="endereco"><a href="{e(C.LINK_STEAM)}">store.steampowered.com/app/5774480</a>{P.copia(C.LINK_STEAM, t(("link da Steam", "Steam link")))}</p></div>
</div></section>""")

    # ---------------------------------------------------------------- key art e logo
    com, sem = ("Com a logo", "With logo"), ("Sem a logo", "No logo")
    da_arte = lambda n, logo=True: f"{ARTE}/{C.nome_arte(n, logo)}"
    leve = lambda n: f"{ARTE}/thumbnails/{Path(da_arte(n)).stem}.jpg"
    # as versões de uma peça: with_logo/rod_hand_x_1x1.png, no_logo/rod_hand_x_no_logo_1x1.png e wishlist/rod_hand_x_wishlist_1x1.png
    versao = lambda pasta, nome, tam, qual: f"{ARTE}/{pasta}/{qual}/rod_hand_{nome}{'' if qual == 'with_logo' else '_' + qual}_{tam}.png"
    capsula = lambda nome, tam, qual="with_logo": versao("steam_capsules", nome, tam, qual)
    rede = lambda nome, tam, qual="with_logo": versao("social", nome, tam, qual)
    a(f"""<section class="bloco" id="marca"><div class="lar">
<div class="titulo"><h2>{t(('Key art e logo', 'Key art &amp; logo'))}</h2>{P.zip('key_art', ('Baixar as artes', 'Download the art'))}</div>
<p class="intro">{e(t(C.SOBRE_KEYART))}</p>
<div class="artes" data-serie>""")
    a(P.arte(da_arte(1), C.ARTES[1][1], [(com, da_arte(1)), (sem, da_arte(1, False)), (("Em JPG", "As JPG"), leve(1))],
             "principal", ocupa(93, 60, 775, 980), (960, 1920), alt=C.ARTES[1][2]))
    a(P.arte(rede("kick", "1080x1920"), ("Em pé, para capa e stories", "Vertical, for covers and stories"),
             [(com, rede("kick", "1080x1920")), (sem, rede("kick", "1080x1920", "no_logo"))], "em-pe", ocupa(93, 34, 440, 980), larg=(640, 1080), alt=C.ARTES[1][2]))
    a(P.arte(capsula("event_header", "1920x622"), ("Panorâmica, para topo de site", "Wide, for site headers"),
             [(com, capsula("event_header", "1920x622")), (sem, capsula("event_header", "1920x622", "no_logo")), (("Sem a logo, grande", "No logo, large"), LARGA)],
             "faixa", ocupa(93, 60, 775, 980), (960, 1920), alt=C.ARTES[1][2]))
    a("</div>")
    for ident, nome, sobre, quais in (("angulos", ("Outros ângulos da capa", "Other angles of the cover"), C.SOBRE_ANGULOS, C.ANGULOS),
                                      ("cenas", ("Cenas do jogo", "Scenes from the game"), C.SOBRE_CENAS, C.CENAS)):
        a(f'<div class="sub" id="{ident}"><h3>{e(t(nome))}</h3></div><p class="intro">{e(t(sobre))}</p><div class="grade angulos" data-serie>')
        for i, n in enumerate(quais):
            a(P.arte(da_arte(n), C.ARTES[n][1], [(com, da_arte(n)), (sem, da_arte(n, False)), (("Em JPG", "As JPG"), leve(n))],
                     sizes=ocupa(44, 46, 608) if i % 5 < 2 else ocupa(44, 33, 435), alt=C.ARTES[n][2]))
        a("</div>")
    formatos = ((("Deitada", "Landscape"), "1920x1080", 1.778), (("Quadrada", "Square"), "1080x1080", 1), (("Retrato", "Portrait"), "1080x1350", .8), (("Em pé", "Vertical"), "1080x1920", .5625))
    fileira = lambda arte: "".join(P.arte(rede(arte, tam), nome, [(com, rede(arte, tam)), (sem, rede(arte, tam, "no_logo")), (("Wishlist", "Wishlist"), rede(arte, tam, "wishlist"))],
                                          sizes=ocupa(46, 32, 400, 980), estilo=f' style="--r:{r}"', alt=C.ARTES[1 if arte == "kick" else 6][2]) for nome, tam, r in formatos)
    a(f'<div class="sub"><h3>{t(("Para redes", "Social media"))}</h3><p>{t(("Cada formato sai com a logo, sem a logo e com a chamada WISHLIST TODAY", "Each format comes with the logo, without it and with a WISHLIST TODAY line"))}</p></div><div class="fila" data-serie>')
    a(fileira("kick"))
    avatar = rede("avatar", "1024x1024", "no_logo")
    a(P.arte(avatar, ("Perfil e capas de canal", "Avatar and channel headers"),
             [(("Perfil", "Avatar"), avatar), (("X", "X"), rede("x_header", "1500x500")), (("YouTube", "YouTube"), rede("youtube_banner", "2560x1440"))],
             sizes=ocupa(46, 20, 226, 980), estilo=' style="--r:1"', alt=C.ARTES[7][2]))
    a(f'''</div><details><summary>{t(("Segunda versão, com ele debruçado na mesa", "Second version, leaning over the table"))} <span>{len(formatos)} {t(("formatos", "formats"))}</span></summary>
<div class="fila" data-serie>{fileira("leaning")}</div></details>''')
    a(f'<div class="sub"><h3>{t(("Cápsulas da Steam", "Steam capsules"))}</h3><p>{t(("As mesmas da loja, para curadores e listas", "The same as in the store, for curators and lists"))}</p></div>')
    fileira = lambda quais: '<div class="fila" data-serie>' + "".join(
        P.arte(capsula(arq, tam), nome, [(com, capsula(arq, tam)), (sem, capsula(arq, tam, "no_logo"))], sizes=ocupa(46, 29, 383, 980),
               estilo=f' style="--r:{int(tam.split("x")[0]) / int(tam.split("x")[1]):.3f}"', alt=C.ARTES[1][2]) for nome, arq, tam in quais) + "</div>"
    outras = ((("Pacote", "Bundle"), "bundle_header", "707x232"), (("Biblioteca, deitada", "Library header"), "library_header", "920x430"),
              (("Capa de evento", "Event cover"), "event_cover", "800x450"), (("Transmissão", "Broadcast"), "broadcast_right", "199x433"))
    a(fileira(((("Cabeçalho", "Header"), "header_capsule", "920x430"), (("Pequena", "Small"), "small_capsule", "462x174"), (("Principal", "Main"), "main_capsule", "1232x706"),
               (("Vertical", "Vertical"), "vertical_capsule", "748x896"), (("Biblioteca", "Library"), "library_capsule", "600x900"))))
    a(f'<details><summary>{t(("Os outros tamanhos", "The other sizes"))} <span>{len(outras)} {t(("cápsulas", "capsules"))}</span></summary>{fileira(outras)}</details>')

    G = f"{LOGO}/rod_hand_logo"
    em_linha, em_duas = ("Horizontal", "Horizontal"), ("Empilhada", "Stacked")
    a(f"""<div class="sub" id="logo"><h3>Logo</h3>{P.zip('logos', ('Baixar as logos', 'Download the logos'))}</div>
<p class="intro">{e(t(C.SOBRE_LOGO))}</p>
<div class="marcas">""")
    a(P.marca(f"{G}_horizontal.png", em_linha, [(None, f"{G}_horizontal.png"), (None, f"{G}_horizontal_1500.png")], larga=True, larg=1200, alt=("Logo do ROD HAND em uma linha", "ROD HAND logo on one line")))
    a(P.marca(f"{G}_stacked.png", em_duas, [(None, f"{G}_stacked.png"), (None, f"{G}_stacked_1200.png"), (("Biblioteca da Steam", "Steam library"), f"{ARTE}/steam_capsules/logo_only/rod_hand_library_logo_1280x720.png")],
              larga=True, larg=900, alt=("Logo do ROD HAND em duas linhas", "ROD HAND logo on two lines")))
    a(P.marca(f"{G}_horizontal_white.png", ("Branca, para fundo escuro ou uma cor", "White, for dark or one-color backgrounds"),
              [(em_linha, f"{G}_horizontal_white.png"), (em_duas, f"{G}_stacked_white.png")], "vermelho"))
    a(P.marca(f"{G}_horizontal_dark.png", ("Escura, para fundo claro", "Dark, for light backgrounds"),
              [(em_linha, f"{G}_horizontal_dark.png"), (em_duas, f"{G}_stacked_dark.png")], "claro"))
    a(P.marca(f"{LOGO}/rod_hand_icon_1024.png", ("Ícone", "Icon"),
              [(None, f"{LOGO}/rod_hand_icon_{n}.png") for n in (1024, 512, 256, 128)]
              + [(("Fundo preto", "Black background"), f"{LOGO}/rod_hand_icon_black_512.png")], larg=512,
              alt=("Ícone do ROD HAND: uma bola de pebolim manchada de sangue", "ROD HAND icon: a blood-stained foosball ball")))
    D = f"{LOGO}/desenvolvedor/caduceusj_logo"
    a(P.marca(f"{D}.png", ("CaduceusJ, desenvolvedor", "CaduceusJ, developer"), [(("Transparente", "Transparent"), f"{D}.png"), (("Fundo branco", "White background"), f"{D}_fundo_branco.png")], "claro", larg=882))
    A = f"{LOGO}/publicadora/actsan_games_logo"
    a(P.marca(f"{A}_dark_bg.png", ("ACTSAN Games, publicadora", "ACTSAN Games, publisher"),
              [(("Fundo escuro", "Dark background"), f"{A}_dark_bg.png"), (("Branca", "White"), f"{A}_white.png"), (("Fundo claro", "Light background"), f"{A}_light_bg.png")], larg=600))
    a("</div>")
    a(f"""<div class="regras"><div><h3>{t(('Como usar a logo', 'How to use the logo'))}</h3><ul>""")
    a("".join(f"<li>{e(t(r))}</li>" for r in C.REGRAS_LOGO))
    a(f"""</ul></div><div><h3>{t(('Cores', 'Colors'))}</h3><ul class="cores">""")
    for cor, pt, en in C.CORES:
        a(f'<li><button type="button" data-copia="#{cor}"><i style="background:#{cor}"></i><span class="oculto">{t(("Copiar", "Copy"))} </span><b class="copiar-rotulo">#{cor}</b><span class="oculto">, </span>{e(t((pt, en)))}</button></li>')
    a(f'</ul><h3>{t(("Fontes", "Fonts"))}</h3><p>{e(t(C.FONTES))}</p></div></div></div></section>')

    # ---------------------------------------------------------------- modos e poderes
    a(f"""<section class="bloco" id="modos"><div class="lar">
<div class="abre-modos"><div class="titulo"><h2>{t(('Modos de jogo', 'Game modes'))}</h2><p>{e(t(C.ABRE_MODOS))}</p></div>{P.foto(C.FOTO_MODOS, ocupa(93, 53, 685, 980), legenda=False)}</div>""")
    for m in C.MODOS:
        fotos = "".join(P.foto(f, ocupa(93, 53, 685, 980) if i == 0 else ocupa(46, 26, 336, 980), legenda=False) for i, f in enumerate(m["fotos"]))
        a(f'<article class="modo" id="{m["id"]}"><div class="modo-texto"><h3>{e(t(m["nome"]))}</h3><ul class="fatos">'
          + "".join(f"<li>{e(t(f))}</li>" for f in m["fatos"]) + "</ul>" + "".join(f"<p>{e(p)}</p>" for p in t(m["texto"]))
          + f'</div><div class="mosaico" data-serie>{fotos}</div></article>')
    a(f"""</div></section>
<section class="bloco" id="poderes"><div class="lar">
<div class="titulo"><h2>{t(('Poderes e ataques', 'Powers and attacks'))}</h2></div>
<div class="grade tres" data-serie>{"".join(P.foto(n, ocupa(90, 33, 435), baixar=False) for n in C.FOTOS_PODERES)}</div>
<p class="intro">{e(t(C.SOBRE_PODERES))}</p>
<ul class="poderes">""")
    for pt, en, placa, efeito in C.PODERES:
        n = previa(f"ferramentas/placas/{placa}.jpg", 440, "placas", 84, (208, 138, 440, 200))
        nome = f"{e(pt)}" if L == 0 else f'{e(en)} <small lang="pt-BR">{e(pt)}</small>'
        a(f'<li><img src="{u(n)}" width="440" height="200" loading="lazy" decoding="async" alt="{t((f"Placa do poder {pt}", f"The {pt} plate"))}">'
          f'<h3 class="nome-poder">{nome}</h3><p>{e(t(efeito))}</p></li>')
    a(f"""</ul>
<div class="sub"><h3>{t(('Cinco ataques', 'Five attacks'))}</h3></div>
<ul class="ataques">""")
    for pt, en, efeito in C.ATAQUES:
        nome = f"{e(pt)}" if L == 0 else f'{e(en)} <small lang="pt-BR">{e(pt)}</small>'
        a(f'<li><h4 class="nome-poder">{nome}</h4><p>{e(t(efeito))}</p></li>')
    a(f"""</ul>
<div class="caixa-diabolica"><h3>{t(('A caixa diabólica', "The Devil's Box"))}</h3><p>{e(t(C.CAIXA_DIABOLICA))}</p></div>
</div></section>""")

    # ---------------------------------------------------------------- uso
    a(f"""<section class="bloco" id="uso"><div class="lar">
<div class="titulo"><h2>{t(('Para imprensa e criadores', 'For press and creators'))}</h2></div>
<div class="uso">""")
    for nome, txt in C.USO:
        corpo = trailer_txt if txt is None else md(t(txt))
        a(f"<div><h3>{e(t(nome))}</h3><p>{corpo}</p></div>")
    a("</div></div></section>")

    # ---------------------------------------------------------------- equipe e história
    caduceus = previa(f"{D}.png", 400, "logo", 90)
    actsan = previa(f"{A}_dark_bg.png", 300, "logo", 88)
    selos = {"CaduceusJ": f'<img src="{u(caduceus)}" width="882" height="264" loading="lazy" alt="" class="claro-escuro">',
             "ACTSAN Games": f'<img src="{u(actsan)}" width="{dims(A + "_dark_bg.png")[0]}" height="{dims(A + "_dark_bg.png")[1]}" loading="lazy" alt="">'}
    a(f"""<section class="bloco" id="equipe"><div class="lar gente">
<div id="historia"><h2>{t(('Como surgiu', 'How it started'))}</h2><p>{e(t(C.HISTORIA))}</p></div>
<div><h2>{t(('Quem faz', 'Who makes it'))}</h2><ul class="pessoas">""")
    for nome, papel, txt in C.EQUIPE:
        a(f'<li><div class="selo">{selos.get(nome) or f"<b>{nome}</b>"}</div><div><h3>{nome}</h3><em>{e(t(papel))}</em><p>{e(t(txt))}</p></div></li>')
    a("</ul></div></div></section>")

    # ---------------------------------------------------------------- contato e rodapé
    fundo = previa(captura(37, L), 1280, "capturas")
    a(f"""<section class="bloco contato" id="contato"><img class="fundo" src="{u(fundo)}" width="1280" height="720" loading="lazy" decoding="async" alt="">
<div class="lar"><h2>{t(('Contato', 'Contact'))}</h2>
<p>{e(t(C.CONTATO))}</p>
<a class="email" href="mailto:{C.EMAIL}">{C.EMAIL}</a>
<div class="contato-links">{P.copia(C.EMAIL, 'e-mail')}<a href="{e(C.LINK_STEAM)}">{t(('ROD HAND na Steam', 'ROD HAND on Steam'))}</a><a href="{C.LINKEDIN}">LinkedIn: {C.LINKEDIN_NOME}</a><a href="{u('presskit_copy.md')}" download="rod_hand_texts.txt">{t(('Todos os textos num arquivo só', 'All the texts in one file'))}</a></div>
</div></section>
</main>
<footer class="rodape"><div class="lar">
<details id="terceiros"><summary>{t(('Licenças de terceiros', 'Third-party licenses'))}</summary><ul class="corpo">""")
    for linha in C.TERCEIROS:
        com_links = re.sub(r"(?<![/\w])((?:https?://|creativecommons\.org/)[^\s)]+)",
                           lambda m: f'<a href="{m[1] if m[1].startswith("http") else "https://" + m[1]}">{m[1]}</a>', html.escape(linha, quote=False))
        a(f"<li>{com_links}</li>")
    a(f"""<li>{e(t(C.TERCEIROS_FIM))}</li></ul></details>
<details><summary>{t(('O que mudou no kit', 'What changed in the kit'))}</summary><dl class="corpo">""")
    a("".join(f"<dt>{e(t(d))}</dt><dd>{e(t(x))}</dd>" for d, x in C.NOVIDADES))
    a(f"""</dl></details>
<div class="rodape-fim"><p>ROD HAND © 2026 CaduceusJ. {t(('Publicado pela ACTSAN Games.', 'Published by ACTSAN Games.'))}</p>
<p><a href="{e(C.LINK_STEAM)}">{t(('Página na Steam', 'Steam page'))}</a></p><p><a href="{GITHUB}/blob/main/LICENSE">{t(('Condições de uso', 'Terms of use'))}</a></p><p>{t(('Atualizado em', 'Updated on'))} <time datetime="{C.ATUALIZADO_ISO}">{t(C.ATUALIZADO)}</time></p></div>
</div></footer>
<dialog id="visor" aria-label="{t(('Imagem ampliada', 'Enlarged image'))}"><div class="visor-foto"><img src="data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA=" alt=""></div>
<div class="visor-barra"><p><span class="visor-legenda"></span><small class="visor-conta"></small></p>
<button type="button" class="visor-passa visor-antes">{t(('Anterior', 'Previous'))}</button><button type="button" class="visor-passa visor-depois">{t(('Próxima', 'Next'))}</button>
<a class="visor-baixar" href="#" download>{t(('Baixar original', 'Download original'))}</a><button type="button" class="visor-fecha" autofocus>{t(('Fechar', 'Close'))}</button></div></dialog>
<div class="oculto" id="aviso" role="status"></div>
<script type="application/json" id="falas">{json.dumps(falas, ensure_ascii=False)}</script>
<script type="application/json" id="zips">{json.dumps(zips, separators=(",", ":"))}</script>
<script>
{(AQUI / 'pagina.js').read_text(encoding='utf-8').strip()}
</script>
</body>
</html>
""")
    return "\n".join(H)


def quebra(frase):
    """A frase de efeito tem dois períodos: um por linha."""
    um, dois = frase.split(". ", 1)
    return f"{e(um)}. <br>{e(dois)}"


# ================================================================ arquivos de texto
def copia_md():
    """presskit_copy.md: todos os textos do kit, em português e depois em inglês, para colar onde precisar."""
    partes = ["# ROD HAND: textos do press kit / press kit texts\n",
              f"{C.SITE} · {C.EMAIL}\nSteam: {C.LINK_STEAM}\n\nPortuguês primeiro, inglês depois. / Portuguese first, English below.\n"]
    for L in (0, 1):
        t = lambda par: par[L]  # noqa: B023
        a = partes.append
        a(f"\n---\n\n# {t(('PORTUGUÊS', 'ENGLISH'))}\n")
        a(f"## {t(('Ficha técnica', 'Fact sheet'))}\n")
        a("\n".join(f"- {t(r)}: {sem_md(t(v))}" for r, v in C.FICHA) + f"\n- Tags: {t(C.TAGS)}\n- {t(('Contato', 'Contact'))}: {C.EMAIL}\n")
        for nome, pars in ((("Em uma frase", "One-liner"), [t(C.FRASE)]), (("Para uma notícia", "For a news post"), [t(C.NOTICIA)]),
                           (("Curta, a mesma da Steam", "Short, same as on Steam"), [t(C.CURTA)]), (("Completa", "Full"), t(C.COMPLETA))):
            a(f"## {t(nome)}\n\n" + "\n\n".join(pars) + "\n")
        a(f"## {t(('Destaques', 'Features'))}\n\n" + "\n".join(f"- {t(n)}. {t(x)}" for n, x in C.DESTAQUES) + "\n")
        a(f"## {t(('Modos de jogo', 'Game modes'))}\n\n{t(C.ABRE_MODOS)}\n")
        for m in C.MODOS:
            a(f"### {t(m['nome'])}\n\n{' · '.join(t(f) for f in m['fatos'])}\n\n" + "\n\n".join(t(m["texto"])) + "\n")
        a(f"## {t(('Poderes e ataques', 'Powers and attacks'))}\n\n{t(C.SOBRE_PODERES)}\n")
        nome = lambda pt, en: pt if L == 0 else f"{en} ({pt})"  # noqa: B023
        a("\n".join([f"- {nome(pt, en)} {t(x)}" for pt, en, _, x in C.PODERES] + [f"- {nome(pt, en)} {t(x)}" for pt, en, x in C.ATAQUES]) + f"\n\n{t(C.CAIXA_DIABOLICA)}\n")
        a(f"## {t(('Como surgiu', 'How it started'))}\n\n{t(C.HISTORIA)}\n")
        a(f"## {t(('Quem faz', 'Who makes it'))}\n\n" + "\n".join(f"- {n}, {t(p)[0].lower() + t(p)[1:]}. {t(x)}" for n, p, x in C.EQUIPE) + "\n")
        a(f"## {t(('Para imprensa e criadores', 'For press and creators'))}\n")
        trailer = t(C.SOBRE_TRAILER).replace("{link}", C.LINK_STEAM)
        a("\n".join(f"- {t(n)}: {sem_md(t(x) if x else trailer)}" for n, x in C.USO) + "\n")
        a(f"## {t(('Contato', 'Contact'))}\n\n{t(C.CONTATO)}\n\n{C.EMAIL}\nLinkedIn: {C.LINKEDIN_NOME}, {C.LINKEDIN}\n")
    partes.append("\n---\n\n## Licenças de terceiros / Third-party licenses\n\n" + "\n".join(f"- {x}" for x in C.TERCEIROS) + "\n- " + " / ".join(C.TERCEIROS_FIM) + "\n")
    return "\n".join(partes)


def lista_md():
    """01_screenshots/shot_list.md: o que há na pasta de capturas, com a legenda e a descrição de cada uma."""
    linhas = ["# Capturas / Screenshots\n"]
    for L in (0, 1):
        t = lambda par: par[L]  # noqa: B023
        linhas.append(f"## {t(('Português', 'English'))}\n\n{t(C.SOBRE_CAPTURAS)}\n")
        for nome, fotos in [(("As doze principais", "The main twelve"), C.PRINCIPAIS), *C.GRUPOS]:
            linhas.append(f"### {t(nome)}\n\n| {t(('Arquivo', 'File'))} | {t(('Legenda', 'Caption'))} | {t(('Descrição', 'Description'))} |\n|---|---|---|\n" + "\n".join(
                f"| [`{C.nome_captura(n, L)}`]({captura(n, L).split('/', 1)[1]}) | {t(C.CAPTURAS[n][1])} | {t(C.CAPTURAS[n][2])} |" for n in fotos) + "\n")
    return "\n".join(linhas)


def nao_achei():
    """404.html: quem chega por um endereço antigo encontra o caminho."""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ROD HAND: página não encontrada / page not found</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" sizes="32x32" href="/{LOGO}/rod_hand_icon_black_32.png">
<style>
{css_fontes()}
body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#040305;color:#cdc8d4;font:400 18px/1.6 Barlow,Arial,sans-serif}}
main{{padding:40px 24px;max-width:620px}}
img{{display:block;width:min(420px,78vw);height:auto;margin-bottom:34px}}
h1,p{{margin:0}}
h1{{font:600 34px/1.1 "Barlow Condensed","Arial Narrow",Arial,sans-serif;color:#dddae1}}
p{{margin:8px 0 30px}}
a{{color:#dddae1;text-underline-offset:.22em}}
:focus-visible{{outline:3px solid #e3a81e;outline-offset:3px}}
</style>
</head>
<body>
<main>
<img src="/{LOGO}/rod_hand_logo_stacked_1200.png" width="1200" height="{dims(f"{LOGO}/rod_hand_logo_stacked_1200.png")[1]}" alt="ROD HAND">
<h1>Esta página não existe mais</h1>
<p>O press kit foi reorganizado. <a href="/">Ir para o press kit</a></p>
<div lang="en"><h1>This page is gone</h1>
<p>The press kit has been reorganized. <a href="/en/">Go to the press kit</a></p></div>
</main>
</body>
</html>
"""


def mapa():
    pares = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{C.SITE}{x}"/>' for h, x in (("pt-BR", ""), ("en", "en/"), ("x-default", "en/")))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "".join(f"<url><loc>{C.SITE}{x}</loc><lastmod>{C.ATUALIZADO_ISO}</lastmod>{pares}</url>\n" for x in ("", "en/")) + "</urlset>\n")


# ================================================================ gravar sem atropelar edição à mão
def grava(caminho, texto, forcar):
    alvo = RAIZ / caminho
    reg = json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}
    marca = lambda b: hashlib.sha256(b).hexdigest()
    if alvo.exists() and caminho in reg and marca(alvo.read_bytes()) != reg[caminho] and not forcar:
        sys.exit(f"PAREI: {caminho} foi editado à mão depois da última geração.\n"
                 f"Passe a mudança para ferramentas/conteudo.py e rode de novo com --forcar.")
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_bytes(texto.encode("utf-8"))
    reg[caminho] = marca(alvo.read_bytes())
    REGISTRO.write_text(json.dumps(reg, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{caminho}: {alvo.stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    pedidos = [x for x in sys.argv[1:] if not x.startswith("--")] or ["pdf", "paginas"]
    forcar = "--forcar" in sys.argv
    if "paginas" in pedidos:  # antes de tudo: o texto entra na conta do ZIP
        grava("presskit_copy.md", copia_md(), forcar)
        grava(f"{FOTO}/shot_list.md", lista_md(), forcar)
        grava("404.html", nao_achei(), forcar)
        grava("sitemap.xml", mapa(), forcar)
        grava("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {C.SITE}sitemap.xml\n", forcar)
    if "pdf" in pedidos:
        import gerar_pdf
        gerar_pdf.grava()
    paginas = [monta(0), monta(1)]  # também registra as prévias que a página usa
    if "paginas" in pedidos:
        faz_previas()
        grava("index.html", paginas[0], forcar)
        grava("en/index.html", paginas[1], forcar)
