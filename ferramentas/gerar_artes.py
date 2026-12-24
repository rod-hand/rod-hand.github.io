#!/usr/bin/env python3
"""Refaz todas as artes derivadas do press kit a partir dos originais.

Originais (não são gerados aqui; troque o arquivo e rode de novo):
  02_logos_and_branding/rod_hand_logo_horizontal.png           logo pintada, em uma linha
  02_logos_and_branding/rod_hand_logo_stacked.png              logo pintada, empilhada
  03_key_art_and_thumbnails/rod_hand_key_art_no_logo_1920x1080.png            key art inclinada, com correntes
  03_key_art_and_thumbnails/rod_hand_key_art_no_chains_no_logo_1920x1080.png  a mesma, sem correntes
  03_key_art_and_thumbnails/rod_hand_key_art_front_no_logo_2560x1440.png      key art frontal

Uso:  pip install pillow numpy potracer
      python ferramentas/gerar_artes.py                 refaz tudo
      python ferramentas/gerar_artes.py logo miniaturas  refaz só essas partes
Partes: logo, icone, keyart, banner, capsulas, miniaturas, paleta, compartilhar
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo as C  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
LOGO = RAIZ / "02_logos_and_branding"
ARTE = RAIZ / "03_key_art_and_thumbnails"
FOTO = RAIZ / "01_screenshots"
PRETO = (2, 2, 2)  # o preto da própria key art


def abre(caminho, modo="RGB"):
    return Image.open(caminho).convert(modo)


FILA = ThreadPoolExecutor()  # gravar PNG é a parte lenta: vai em paralelo
PENDENTES = []


def salva(im, caminho):
    def grava():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        im.save(caminho, optimize=True)
        print(f"  {caminho.relative_to(RAIZ)}  {im.width}x{im.height}  {caminho.stat().st_size / 1e6:.2f} MB")
    PENDENTES.append(FILA.submit(grava))


def escala(im, s):
    """A arte é feita de pixels grandes: em ampliação inteira, cada pixel só se repete."""
    tam = (round(im.width * s), round(im.height * s))
    inteiro = s >= 1 and abs(s - round(s)) < 1e-6
    return im.resize(tam, Image.NEAREST if inteiro else Image.LANCZOS)


def tela(w, h, arte, s, x, y):
    t = Image.new("RGB", (w, h), PRETO)
    t.paste(escala(arte, s), (round(x), round(y)))
    return t


def com_logo(t, logo, w, x, y):
    t = t.copy()
    peca = logo.resize((round(w), round(w * logo.height / logo.width)), Image.LANCZOS)
    t.paste(peca, (round(x), round(y)), peca)
    return t


def some(t, de, ate):
    """Escurece a imagem até o preto, da linha `de` até a linha `ate` (nos dois sentidos)."""
    a = np.asarray(t).astype(np.float32)
    k = np.clip((np.arange(a.shape[0]) - de) / (ate - de), 0, 1)
    k = (k * k * (3 - 2 * k))[:, None, None]
    return Image.fromarray((a * (1 - k) + np.array(PRETO) * k).round().astype(np.uint8))


# ---------------------------------------------------------------- logo
def logos(H, E):
    pecas = {"horizontal": 1500, "stacked": 1200}
    for nome, leve in pecas.items():
        original = abre(LOGO / f"rod_hand_logo_{nome}.png", "RGBA")
        salva(original.resize((leve, round(leve * original.height / original.width)), Image.LANCZOS),
              LOGO / f"rod_hand_logo_{nome}_{leve}.png")
        # uma cor só: ficam as letras; saem a sombra preta e a hachura da bola
        a = np.asarray(original).astype(np.float32)
        claro = np.clip((a[..., :3].max(axis=2) - 42) / 40, 0, 1) * (a[..., 3] / 255)
        mascara = Image.fromarray((claro * 255).round().astype(np.uint8))
        corte = mascara.getbbox()
        mascara = mascara.crop(corte)
        for cor, rgb in {"white": (255, 255, 255), "black": (0, 0, 0)}.items():
            im = Image.new("RGBA", mascara.size, rgb + (0,))
            im.putalpha(mascara)
            salva(im, LOGO / f"rod_hand_logo_{nome}_{cor}.png")
        vetor(mascara, LOGO / f"rod_hand_logo_{nome}_one_color.svg")

    # logo da biblioteca da Steam: 1280x720, fundo transparente, só o logotipo
    t = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    h = 720
    w = round(h * E.width / E.height)
    p = E.resize((w, h), Image.LANCZOS)
    t.paste(p, ((1280 - w) // 2, 0), p)
    salva(t, LOGO / "rod_hand_logo_steam_library_1280x720.png")


def vetor(mascara, destino):
    import potrace
    bits = potrace.Bitmap(np.asarray(mascara) > 127)
    caminho = bits.trace(turdsize=12, alphamax=0.9, opttolerance=0.35)
    partes = []
    n = lambda p: f"{p.x:.1f} {p.y:.1f}"
    for curva in caminho:
        partes.append(f"M{n(curva.start_point)}")
        for s in curva.segments:
            partes.append(f"L{n(s.c)}L{n(s.end_point)}" if s.is_corner else f"C{n(s.c1)} {n(s.c2)} {n(s.end_point)}")
        partes.append("Z")
    w, h = mascara.size
    destino.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="ROD HAND">'
                       f'<path fill-rule="evenodd" d="{"".join(partes)}"/></svg>\n', encoding="utf-8")
    print(f"  {destino.relative_to(RAIZ)}  vetor  {destino.stat().st_size / 1e3:.0f} kB")


def bola(horizontal):
    """Recorta a bola ensanguentada, o "O" da logo, com a sombra dela."""
    alfa = horizontal.getchannel("A").point(lambda v: 255 if v > 8 else 0)
    ImageDraw.floodfill(alfa, (610, 420), 128)
    so_ela = alfa.point(lambda v: 255 if v == 128 else 0)
    # um pixel a mais na borda, para não cortar o contorno suave
    so_ela = so_ela.filter(ImageFilter.MaxFilter(3))
    peca = horizontal.copy()
    peca.putalpha(Image.composite(horizontal.getchannel("A"), Image.new("L", horizontal.size, 0), so_ela))
    return peca.crop(so_ela.getbbox())


def icones(H, E):
    peca = bola(H)
    grande = peca.resize((round(960 * peca.width / peca.height), 960), Image.LANCZOS)
    grande = grande.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    t = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    t.paste(grande, ((1024 - grande.width) // 2, 32), grande)
    for lado in (1024, 512, 256, 128, 32):
        salva(t if lado == 1024 else t.resize((lado, lado), Image.LANCZOS), LOGO / f"rod_hand_icon_{lado}.png")
    # foto de perfil: a bola no preto da key art, com folga para o corte redondo
    fundo = Image.new("RGB", (1024, 1024), PRETO)
    menor = peca.resize((round(690 * peca.width / peca.height), 690), Image.LANCZOS)
    menor = menor.filter(ImageFilter.UnsharpMask(radius=1.8, percent=60, threshold=2))
    fundo.paste(menor, ((1024 - menor.width) // 2 + 8, (1024 - 690) // 2 + 6), menor)
    salva(fundo, LOGO / "rod_hand_avatar_1024.png")


# ------------------------------------------------------------ key art
def key_arts(H, E):
    correntes, limpa = abre(ARTE / COM_CORRENTES), abre(ARTE / SEM_CORRENTES)
    frontal = abre(ARTE / "rod_hand_key_art_front_no_logo_2560x1440.png")
    salva(escala(correntes, 2), ARTE / "rod_hand_key_art_no_logo_3840x2160.png")
    salva(escala(limpa, 2), ARTE / "rod_hand_key_art_no_chains_no_logo_3840x2160.png")
    salva(com_logo(escala(correntes, 2), E, 1480, 2280, 60), ARTE / "rod_hand_key_art_3840x2160.png")
    salva(com_logo(correntes, E, 740, 1140, 30), ARTE / "rod_hand_key_art_1920x1080.png")
    salva(com_logo(frontal, H, 1190, 685, 536), ARTE / "rod_hand_key_art_front_2560x1440.png")
    # vertical (Shorts, Reels, TikTok): 250 px livres em cima e 400 px embaixo, onde ficam os botões
    v = some(em_pe(1080, 1920, correntes, .95, -268, 830), 1640, 1856)
    salva(v, ARTE / "rod_hand_key_art_vertical_no_logo_1080x1920.png")
    salva(com_logo(v, E, 900, 90, 282), ARTE / "rod_hand_key_art_vertical_1080x1920.png")


def banners(H, E):
    correntes = abre(ARTE / COM_CORRENTES)
    salva(tela(3840, 1240, correntes, 2, 0, -52), ARTE / "rod_hand_banner_no_logo_3840x1240.png")
    salva(com_logo(tela(1920, 622, correntes, 1, 0, -26), E, 700, 1172, 40), ARTE / "rod_hand_banner_1920x622.png")


def capsulas(H, E):
    c = abre(ARTE / COM_CORRENTES)
    pasta = ARTE / "steam_capsules"
    salva(com_logo(tela(920, 430, c, .575, -184, -22), E, 442, 466, 14), pasta / "rod_hand_capsule_header_920x430.png")
    salva(com_logo(tela(462, 174, c, .32, -152, -14), H, 300, 156, 42), pasta / "rod_hand_capsule_small_462x174.png")
    salva(com_logo(tela(1232, 706, c, .72, -150, -24), E, 575, 645, 18), pasta / "rod_hand_capsule_main_1232x706.png")
    salva(com_logo(em_pe(748, 896, c, .60, -136), H, 690, 29, 48), pasta / "rod_hand_capsule_vertical_748x896.png")
    salva(com_logo(em_pe(600, 900, c, .53, -151), E, 520, 40, 26), pasta / "rod_hand_capsule_library_600x900.png")


def em_pe(w, h, arte, s, x, y=None):
    """Arte encostada embaixo (ou na linha y); o preto do topo se estende para caber a logo."""
    y = round(h - arte.height * s) if y is None else y
    a = np.asarray(tela(w, h, arte, s, x, y)).astype(np.float32)
    linha = np.arange(h)[:, None, None]
    faixa = round(h * .045)
    k = np.clip((linha - y) / faixa, 0, 1)
    a = np.where(linha < y + faixa, a * k + 2 * (1 - k), a)
    return Image.fromarray(a.round().astype(np.uint8))


def miniaturas(H, E):
    """1280x720, com a logo num canto e o resto livre para o rosto e o texto de quem faz o vídeo."""
    pasta = ARTE / "thumbnails"
    foto = lambda n: abre(FOTO / n).resize((1280, 720), Image.LANCZOS)
    gente = abre(pasta / "rod_hand_thumbnail_people_on_the_rods_no_logo_1280x720.png")
    pecas = {
        "first_person": (foto("rod_hand_screenshot_01_first_person_match.png"), 400, 26, 20),
        "cigarette": (foto("rod_hand_screenshot_04_cigarette_on_the_sidewalk.png"), 460, 30, 410),
        "people_on_the_rods": (gente, 400, 22, 452),
        "claw": (foto("rod_hand_screenshot_11_claw_at_the_crossroads.png"), 520, 735, 345),
        "hell": (foto("rod_hand_screenshot_10_the_table_in_hell.jpg"), 470, 20, 20),
    }
    for nome, (base, w, x, y) in pecas.items():
        salva(com_logo(base, E, w, x, y), pasta / f"rod_hand_thumbnail_{nome}_1280x720.png")


def paleta(H, E):
    w, h = 1600, 620
    t = Image.new("RGB", (w, h), (14, 12, 18))
    d = ImageDraw.Draw(t)
    fonte = lambda tam: ImageFont.truetype(str(LOGO / "fontes" / "BarlowCondensed-SemiBold.ttf"), tam)
    lado, folga = 296, 20
    for i, (cor, pt, en) in enumerate(C.CORES):
        x, y = 20 + (i % 5) * (lado + folga), 20 + (i // 5) * 300
        rgb = tuple(int(cor[j:j + 2], 16) for j in (0, 2, 4))
        d.rectangle((x, y, x + lado, y + 190), fill=rgb, outline=(52, 48, 60))
        d.text((x, y + 200), f"#{cor}", font=fonte(38), fill=(221, 218, 225))
        d.text((x, y + 246), f"{pt} · {en}", font=fonte(23), fill=(162, 151, 170))
    salva(t, LOGO / "rod_hand_palette.png")


def compartilhar(H, E):
    """A imagem que aparece quando alguém cola o endereço do site num chat ou numa rede."""
    im = com_logo(tela(1200, 630, abre(ARTE / COM_CORRENTES), .7, -112, -26), E, 492, 692, 10)
    destino = RAIZ / "web" / "rod_hand_og_1200x630.jpg"
    destino.parent.mkdir(exist_ok=True)
    im.save(destino, quality=88, optimize=True, progressive=True)
    print(f"  {destino.relative_to(RAIZ)}  {destino.stat().st_size / 1e3:.0f} kB")


COM_CORRENTES = "rod_hand_key_art_no_logo_1920x1080.png"
SEM_CORRENTES = "rod_hand_key_art_no_chains_no_logo_1920x1080.png"
PARTES = {"logo": logos, "icone": icones, "keyart": key_arts, "banner": banners,
          "capsulas": capsulas, "miniaturas": miniaturas, "paleta": paleta, "compartilhar": compartilhar}

if __name__ == "__main__":
    H = abre(LOGO / "rod_hand_logo_horizontal.png", "RGBA")
    E = abre(LOGO / "rod_hand_logo_stacked.png", "RGBA")
    for parte in sys.argv[1:] or PARTES:
        PARTES[parte](H, E)
    for p in PENDENTES:
        p.result()
