#!/usr/bin/env python3
"""Refaz as artes derivadas do press kit a partir dos originais.

Originais (não são gerados aqui; quem traz é o trazer_imagens.py):
  02_logos_and_branding/rod_hand_logo_horizontal.png e rod_hand_logo_stacked.png     a logo
  03_key_art_and_thumbnails/with_logo, no_logo, steam_capsules, social               as key arts, as cápsulas e as peças para redes

Uso:  pip install pillow
      python ferramentas/gerar_artes.py                refaz tudo
      python ferramentas/gerar_artes.py logo paleta    refaz só essas partes
Partes: logo, icone, miniatura, paleta, compartilhar
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo as C  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
LOGO = RAIZ / "02_logos_and_branding"
ARTE = RAIZ / "03_key_art_and_thumbnails"
CAPA = ARTE / C.nome_arte(1)


def abre(caminho, modo="RGB"):
    return Image.open(caminho).convert(modo)


FILA = ThreadPoolExecutor()  # gravar PNG é a parte lenta: vai em paralelo
PENDENTES = []


def salva(im, caminho, **opcoes):
    def grava():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        im.save(caminho, optimize=True, **opcoes)
        print(f"  {caminho.relative_to(RAIZ)}  {im.width}x{im.height}  {caminho.stat().st_size / 1e6:.2f} MB")
    PENDENTES.append(FILA.submit(grava))


# ---------------------------------------------------------------- logo
def logos():
    """A logo em tamanho de uso, mais leve que o original."""
    for nome, leve in {"horizontal": 1500, "stacked": 1200}.items():
        original = abre(LOGO / f"rod_hand_logo_{nome}.png", "RGBA")
        salva(original.resize((leve, round(leve * original.height / original.width)), Image.LANCZOS), LOGO / f"rod_hand_logo_{nome}_{leve}.png")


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


def icones():
    peca = bola(abre(LOGO / "rod_hand_logo_horizontal.png", "RGBA"))
    grande = peca.resize((round(960 * peca.width / peca.height), 960), Image.LANCZOS)
    grande = grande.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    t = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    t.paste(grande, ((1024 - grande.width) // 2, 32), grande)
    for lado in (1024, 512, 256, 128, 32):
        salva(t if lado == 1024 else t.resize((lado, lado), Image.LANCZOS), LOGO / f"rod_hand_icon_{lado}.png")


# ------------------------------------------------------------ key art
def miniaturas():
    """As key arts em JPG: menos de 1 MB cada, para miniatura de vídeo e capa de matéria."""
    for arq in sorted((ARTE / "with_logo").glob("*.png")):
        salva(abre(arq), ARTE / "thumbnails" / f"{arq.stem}.jpg", quality=85, subsampling=0, progressive=True)


def paleta():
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


def compartilhar():
    """A imagem que aparece quando alguém cola o endereço do site num chat ou numa rede."""
    im = abre(CAPA).crop((0, 24, 1920, 1032)).resize((1200, 630), Image.LANCZOS)
    destino = RAIZ / "web" / "rod_hand_og_1200x630.jpg"
    destino.parent.mkdir(exist_ok=True)
    im.save(destino, quality=88, optimize=True, progressive=True)
    print(f"  {destino.relative_to(RAIZ)}  {destino.stat().st_size / 1e3:.0f} kB")


PARTES = {"logo": logos, "icone": icones, "miniatura": miniaturas, "paleta": paleta, "compartilhar": compartilhar}

if __name__ == "__main__":
    for parte in sys.argv[1:] or PARTES:
        PARTES[parte]()
    for p in PENDENTES:
        p.result()
