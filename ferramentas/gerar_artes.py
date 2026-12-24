#!/usr/bin/env python3
"""Refaz as artes derivadas do press kit a partir dos originais.

Originais (não são gerados aqui; quem traz é o trazer_imagens.py):
  02_logos_and_branding/rod_hand_logo_horizontal.png, _white, _dark   logo em uma linha
  02_logos_and_branding/rod_hand_logo_stacked.png, _white, _dark      logo empilhada
  03_key_art_and_thumbnails/rod_hand_key_art_1920x1080.png            capa, com a logo
  03_key_art_and_thumbnails/rod_hand_key_art_no_logo_1920x1080.png    capa, sem a logo
  03_key_art_and_thumbnails/steam_capsules/rod_hand_library_hero_3840x1240.png  a mesma cena, mais larga
  03_key_art_and_thumbnails/steam_capsules/alternate/                 o segundo conjunto de cápsulas, com outra arte
  as outras key arts, cápsulas e peças para redes

Uso:  pip install pillow numpy potracer
      python ferramentas/gerar_artes.py                refaz tudo
      python ferramentas/gerar_artes.py logo paleta    refaz só essas partes
Partes: logo, icone, faixa, miniatura, capsula, paleta, compartilhar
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
CAPA = ARTE / "rod_hand_key_art_1920x1080.png"
CAPA_SEM_LOGO = ARTE / "rod_hand_key_art_no_logo_1920x1080.png"
LARGA = ARTE / "steam_capsules" / "rod_hand_library_hero_3840x1240.png"
SEGUNDA = ARTE / "steam_capsules" / "alternate" / "rod_hand_alternate_library_hero_3840x1240.png"
PRETO = (4, 4, 3)  # o preto da própria key art


def abre(caminho, modo="RGB"):
    return Image.open(caminho).convert(modo)


def logo(nome):
    """A logo sem a margem transparente do arquivo, para posicionar pelo desenho."""
    im = abre(LOGO / f"rod_hand_logo_{nome}.png", "RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())


FILA = ThreadPoolExecutor()  # gravar PNG é a parte lenta: vai em paralelo
PENDENTES = []


def salva(im, caminho, **opcoes):
    def grava():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        im.save(caminho, optimize=True, **opcoes)
        print(f"  {caminho.relative_to(RAIZ)}  {im.width}x{im.height}  {caminho.stat().st_size / 1e6:.2f} MB")
    PENDENTES.append(FILA.submit(grava))


def com_logo(t, peca, w, x, y):
    t = t.copy()
    p = peca.resize((round(w), round(w * peca.height / peca.width)), Image.LANCZOS)
    t.paste(p, (round(x), round(y)), p)
    return t


# ---------------------------------------------------------------- logo
def logos(H, E):
    for nome, leve in {"horizontal": 1500, "stacked": 1200}.items():
        original = abre(LOGO / f"rod_hand_logo_{nome}.png", "RGBA")
        salva(original.resize((leve, round(leve * original.height / original.width)), Image.LANCZOS),
              LOGO / f"rod_hand_logo_{nome}_{leve}.png")
        # uma cor só: ficam as letras; saem a sombra preta e a hachura da bola
        a = np.asarray(original).astype(np.float32)
        claro = np.clip((a[..., :3].max(axis=2) - 42) / 40, 0, 1) * (a[..., 3] / 255)
        mascara = Image.fromarray((claro * 255).round().astype(np.uint8))
        mascara = mascara.crop(mascara.getbbox())
        im = Image.new("RGBA", mascara.size, (0, 0, 0, 0))
        im.putalpha(mascara)
        salva(im, LOGO / f"rod_hand_logo_{nome}_black.png")
        vetor(mascara, LOGO / f"rod_hand_logo_{nome}_one_color.svg")

    # logo da biblioteca da Steam: 1280x720, fundo transparente, só o logotipo
    t = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    p = E.resize((round(720 * E.width / E.height), 720), Image.LANCZOS)
    t.paste(p, ((1280 - p.width) // 2, 0), p)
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
    peca = bola(abre(LOGO / "rod_hand_logo_horizontal.png", "RGBA"))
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
def faixa(H, E):
    """Para topo de site, loja e newsletter; a versão sem a logo é a da biblioteca da Steam."""
    salva(com_logo(abre(LARGA), E, 880, 120, 110).resize((1920, 620), Image.BOX), ARTE / "rod_hand_banner_1920x620.png")


def miniaturas(H, E):
    """As key arts em JPG: menos de 1 MB cada, para miniatura de vídeo e capa de matéria."""
    for arq in sorted(ARTE.glob("rod_hand_key_art_*1920x1080.png")):
        salva(abre(arq), ARTE / "thumbnails" / f"{arq.stem}.jpg", quality=90, subsampling=0, progressive=True)


def capsula(H, E):
    """A menor cápsula da Steam, nas duas artes. As outras são originais."""
    pasta = ARTE / "steam_capsules"
    for fonte, escala, canto, peca, (w, x, y), nome in (
            (LARGA, .21, (-337, -20), H, (336, 116, 10), pasta / "rod_hand_capsule_small_462x174.png"),
            (SEGUNDA, .19, (-120, -30), E, (236, 10, 10), SEGUNDA.parent / "rod_hand_alternate_capsule_small_462x174.png")):
        t = Image.new("RGB", (462, 174), PRETO)
        im = abre(fonte)
        t.paste(im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS), canto)
        salva(com_logo(t, peca, w, x, y), nome)


def paleta(H, E):
    colunas, lado, alto, folga = 6, 250, 170, 20
    linhas = -(-len(C.CORES) // colunas)
    t = Image.new("RGB", (colunas * (lado + folga) + folga, linhas * (alto + 100) + folga), (14, 12, 18))
    d = ImageDraw.Draw(t)
    fonte = lambda tam: ImageFont.truetype(str(LOGO / "fontes" / "BarlowCondensed-SemiBold.ttf"), tam)
    for i, (cor, pt, en) in enumerate(C.CORES):
        x, y = folga + (i % colunas) * (lado + folga), folga + (i // colunas) * (alto + 100)
        rgb = tuple(int(cor[j:j + 2], 16) for j in (0, 2, 4))
        d.rectangle((x, y, x + lado, y + alto), fill=rgb, outline=(52, 48, 60))
        d.text((x, y + alto + 8), f"#{cor}", font=fonte(34), fill=(220, 217, 225))
        d.text((x, y + alto + 48), f"{pt} · {en}", font=fonte(21), fill=(162, 151, 170))
    salva(t, LOGO / "rod_hand_palette.png")


def compartilhar(H, E):
    """A imagem que aparece quando alguém cola o endereço do site num chat ou numa rede."""
    im = abre(CAPA).crop((0, 44, 1920, 1052)).resize((1200, 630), Image.LANCZOS)
    destino = RAIZ / "web" / "rod_hand_og_1200x630.jpg"
    destino.parent.mkdir(exist_ok=True)
    im.save(destino, quality=88, optimize=True, progressive=True)
    print(f"  {destino.relative_to(RAIZ)}  {destino.stat().st_size / 1e3:.0f} kB")


PARTES = {"logo": logos, "icone": icones, "faixa": faixa, "miniatura": miniaturas, "capsula": capsula, "paleta": paleta, "compartilhar": compartilhar}

if __name__ == "__main__":
    H, E = logo("horizontal"), logo("stacked")
    for parte in sys.argv[1:] or PARTES:
        PARTES[parte](H, E)
    for p in PENDENTES:
        p.result()
