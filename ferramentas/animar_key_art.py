#!/usr/bin/env python3
"""Anima as key arts oficiais. Nada é redesenhado: só se mexem a luz, a fumaça, a câmera e o brilho das correntes.

São três peças, todas em loop:
  capa      a luz falha, só os olhos ficam acesos e, quando ela volta, a mesa tombou para o outro lado
  em_pe     o mesmo apagão na capa vertical, para Shorts, Reels e TikTok
  angulos   a cada queda de luz, a câmera reaparece em outra key art

Uso:  pip install pillow numpy opencv-python-headless      (e o ffmpeg instalado)
      python ferramentas/animar_key_art.py                 as três
      python ferramentas/animar_key_art.py angulos         só essa
Depois:  python ferramentas/gerar_site.py

Se a capa mudar, meça de novo os contornos em "as peças": o da frente (haste, bonecos e mesa), o do corpo e os olhos.
"""
import math
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo as C  # noqa: E402
import cortar_clipes as V  # noqa: E402
import gerar_artes as G  # noqa: E402

FPS = 30
# (instante, nível): como lâmpada com mau contato, a luz fica num nível até o próximo instante
APAGA = [(0, .35), (.10, .90), (.25, .14), (.35, .60), (.47, 0)]
ACENDE = [(0, .50), (.10, .25), (.18, 1.06), (.26, 1)]
ESTOURA = [(0, 1.25), (.07, 1)]


def linha(*partes):
    """[(começo, degraus)] vira uma lista só, com o tempo contado do início do loop."""
    return [(0, 1)] + [(comeco + t, nivel) for comeco, degraus in partes for t, nivel in degraus]


def vale(lista, t):
    return next(v for quando, v in reversed(lista) if quando <= t + 1e-6)


def suave(im, sigma):
    return cv2.GaussianBlur(im.astype(np.float32), (0, 0), sigma)


def le(arq):
    return np.asarray(G.abre(arq)).astype(np.float32)


def area(tam, contorno, borda):
    m = np.zeros(tam, np.uint8)
    cv2.fillPoly(m, [np.int32(contorno)], 255)
    return suave(m, borda) / 255


class Fumaca:
    """Nuvens que andam devagar. Duas se revezam, cada uma recomeçando quando está invisível: o loop fecha sem salto."""
    def __init__(self, tam, dura, anda=(26, -8)):
        self.h, self.w = tam[0] // 4, tam[1] // 4
        self.dura, self.anda, self.folga = dura, anda, 48
        sorte = np.random.default_rng(333)

        def nuvem():
            soma = 0
            for n, peso in ((6, 1), (13, .6), (27, .3)):
                grade = sorte.normal(0, 1, (max(3, n * self.h // self.w) + 3, n + 3)).astype(np.float32)
                soma = soma + peso * cv2.resize(grade, (self.w + 2 * self.folga, self.h + 2 * self.folga), interpolation=cv2.INTER_CUBIC)
            return soma / soma.std()
        self.nuvens = nuvem(), nuvem()

    def em(self, t):
        soma, norma = 0, 0
        for k, nuvem in enumerate(self.nuvens):
            fase = (t / self.dura + k / 2) % 1
            peso = math.sin(math.pi * fase) ** 2
            dx, dy = ((fase - .5) * self.dura * v / 4 for v in self.anda)
            soma = soma + peso * cv2.warpAffine(nuvem, np.float32([[1, 0, dx - self.folga], [0, 1, dy - self.folga]]), (self.w, self.h),
                                                borderMode=cv2.BORDER_REFLECT)
            norma += peso ** 2
        return cv2.resize(soma / norma ** .5, (self.w * 4, self.h * 4), interpolation=cv2.INTER_LINEAR)


class Planos:
    """Uma key art em três planos: a frente anda de lado, o corpo respira e o fundo só tem a fumaça."""
    def __init__(self, im, frente, corpo, olhos, logo=(), sem_brasa=()):
        self.im = im
        h, w = tam = im.shape[:2]
        self.frente, self.corpo = area(tam, frente, 9), area(tam, corpo, 20)
        self.y, self.x = np.mgrid[0:h, 0:w].astype(np.float32)
        self.beira = np.clip(np.minimum(self.x, w - 1 - self.x) / 110, 0, 1)  # junto da borda nada anda, para não faltar imagem
        letras = np.zeros(tam, np.float32)
        if logo:
            letras = suave(cv2.dilate(mascara_da_logo(tam, *logo), np.ones((5, 5), np.uint8)), 2) / 255
        self.ar = (1 - self.frente) * (1 - letras)
        r, g, b = (im[..., n] for n in range(3))
        brasa = np.clip((r - 1.9 * np.maximum(g, b) - 6) / 34, 0, 1) * (1 - letras)
        for x0, y0, x1, y1 in sem_brasa:
            brasa[y0:y1, x0:x1] = 0
        self.brasa = suave(brasa, 1.2)
        self.olhos = np.zeros(tam, np.uint8)
        for x, y in olhos:
            cv2.circle(self.olhos, (x, y), 19, 255, -1)
        self.olhos = suave(self.olhos, 3)[..., None] / 255

    def quadro(self, t, dura, fumaca):
        volta = 2 * math.pi * t / dura
        lado, sobe, respira = 9 * math.sin(volta), 2.5 * math.sin(2 * volta), 1.5 * (1 - math.cos(2 * volta))
        atras = self.corpo * (1 - self.frente)
        im = cv2.remap(self.im, self.x - self.beira * (self.frente * lado - atras * lado * .3), self.y - self.beira * self.frente * sobe + atras * respira,
                       cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        ganho = 1 + np.clip(.17 * fumaca.em(t), -.4, .4) * self.ar
        ganho += self.brasa * (.16 + .16 * np.sin(2 * volta - self.x / 240))
        return im * ganho[..., None]


class Cena:
    """tomadas e olhos: listas (instante, valor), como a luz. O golpe empurra a câmera e volta em quatro quadros."""
    def __init__(self, dura, luz, tomadas, olhos=(), golpe=None):
        self.dura, self.luz, self.tomadas, self.olhos, self.golpe = dura, luz, tomadas, [(0, 1), *olhos], golpe
        self.h, self.w = tomadas[0][1].im.shape[:2]
        self.fumaca = Fumaca((self.h, self.w), dura)

    def quadro(self, t, parado=False):
        plano = vale(self.tomadas, t)
        im = plano.im if parado else plano.quadro(t, self.dura, self.fumaca)
        nivel = vale(self.luz, t)
        saida = im * nivel
        if nivel < 1 and vale(self.olhos, t):  # eles têm luz própria
            saida += (im - saida) * plano.olhos
        if not parado and self.golpe is not None and 0 <= (idade := round((t - self.golpe) * FPS)) < 5:
            forca = (1, -1)[idade % 2] * 11 * (1 - idade / 5)
            saida = cv2.warpAffine(saida, np.float32([[1, 0, forca * .4], [0, 1, forca]]), (self.w, self.h), borderMode=cv2.BORDER_REPLICATE)
        return np.clip(saida + .5, 0, 255).astype(np.uint8)


class Sequencia:
    """Uma key art por vez, com a câmera chegando perto (ou se afastando) devagar de um ponto dela."""
    def __init__(self, cada, luz, artes):
        self.cada, self.dura, self.luz, self.artes = cada, cada * len(artes), luz, artes
        self.h, self.w = artes[0][0].shape[:2]

    def quadro(self, t, parado=False):
        im, (fx, fy, sentido) = self.artes[int(t / self.cada + 1e-6)]
        nivel = vale(self.luz, t)
        if not parado and nivel:
            ido = (t % self.cada) / self.cada
            z = 1 + .05 * (ido if sentido > 0 else 1 - ido)
            im = cv2.warpAffine(im, np.float32([[z, 0, fx * self.w * (1 - z)], [0, z, fy * self.h * (1 - z)]]), (self.w, self.h),
                                flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        return np.clip(im * nivel + .5, 0, 255).astype(np.uint8)


def grava(cena, nome):
    saida = V.SAIDA / f"{nome}_{cena.w}x{cena.h}.mp4"
    saida.parent.mkdir(exist_ok=True)
    ff = subprocess.Popen([V.FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cena.w}x{cena.h}", "-r", str(FPS),
                           "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                           "-color_trc", "bt709", *V.H264, "-crf", "19", str(saida)], stdin=subprocess.PIPE)
    total = round(cena.dura * FPS)
    with ThreadPoolExecutor(4) as fila:
        for bloco in range(0, total, 8):  # de oito em oito, para os quadros prontos não encherem a memória
            for q in fila.map(lambda n: cena.quadro(n / FPS), range(bloco, min(bloco + 8, total))):
                ff.stdin.write(q.tobytes())
    ff.stdin.close()
    if ff.wait():
        sys.exit(f"o ffmpeg falhou em {saida.name}")
    print(f"  {saida.relative_to(G.RAIZ)}  {saida.stat().st_size / 1e6:.2f} MB")
    return saida


def grava_gif(cena, nome):
    """No GIF, a câmera e a fumaça ficam paradas: só a luz muda, e ele sai grande, nítido e leve."""
    with tempfile.TemporaryDirectory() as pasta:
        pasta = Path(pasta)
        for largura, fps in ((960, 15), (800, 15), (640, 15), (640, 10)):
            tam = largura, round(largura * cena.h / cena.w)
            quadros = [Image.fromarray(cena.quadro(n / fps, parado=True)).resize(tam, Image.LANCZOS) for n in range(round(cena.dura * fps))]
            for n, q in enumerate(quadros):
                q.save(pasta / f"q{n:05}.png", compress_level=1)
            V.paleta([pasta / f"q{n:05}.png" for n in range(len(quadros))], pasta / "paleta.png")
            alvo = V.SAIDA / f"{nome}_{tam[0]}x{tam[1]}.gif"
            V.ff("-framerate", fps, "-i", pasta / "q%05d.png", "-i", pasta / "paleta.png", "-filter_complex",
                 "[0][1]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", 0, alvo)
            if alvo.stat().st_size <= V.LIMITE_GIF:
                return alvo
            alvo.unlink()
            for velho in pasta.glob("q*.png"):
                velho.unlink()
    raise RuntimeError(f"nem no menor tamanho o GIF de {nome} coube em 10 MB")


# ---------------------------------------------------------------- a cena sem a logo
def mascara_da_logo(tam, qual, largura, x, y):
    peca = G.logo(qual)
    t = Image.new("L", (tam[1], tam[0]), 0)
    t.paste(peca.resize((largura, round(largura * peca.height / peca.width)), Image.LANCZOS).getchannel("A"), (x, y))
    return np.asarray(t)


def tapa(im, buraco):
    """Preenche o buraco com a passagem mais lisa entre as bordas dele, do grosso para o fino."""
    h, w = buraco.shape
    menor = min(h, w) <= 24
    if menor:
        x = np.broadcast_to(im[~buraco].mean(0), im.shape)
    else:
        q = w // 2, h // 2
        peso = cv2.resize((~buraco).astype(np.float32), q, interpolation=cv2.INTER_AREA)
        metade = cv2.resize(np.where(buraco[..., None], 0, im).astype(np.float32), q, interpolation=cv2.INTER_AREA) / np.maximum(peso, 1e-3)[..., None]
        x = cv2.resize(tapa(metade, peso < .05), (w, h), interpolation=cv2.INTER_CUBIC)
    for _ in range(800 if menor else 80):
        x = np.where(buraco[..., None], cv2.blur(x.astype(np.float32), (3, 3), borderType=cv2.BORDER_REFLECT_101), im)
    return x.astype(np.float32)


def sem_logo(com):
    """Tira a logo de uma arte que a tem no mesmo lugar da capa: desfaz a sombra atrás das letras e cobre só o traço delas, na fumaça."""
    ate = 600  # a sombra acaba antes disso
    traco = cv2.dilate((mascara_da_logo(com.shape[:2], *LOGO_DA_CAPA) > 2).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))[:ate] > 0
    a, b = (suave(np.where(traco, 0, le(x)[:ate].mean(2)), 7) for x in (G.CAPA, G.CAPA_SEM_LOGO))
    sombra = np.where(b > 2, a / np.maximum(b, .01), 1).astype(np.float32)
    sombra = np.clip(suave(tapa(np.repeat(sombra[..., None], 3, 2), traco | (b < 6)), 8), .1, 1)
    im = com.copy()
    im[:ate] /= sombra
    fora = np.maximum(suave(~traco, 3), .02)[..., None]
    liso = tapa(suave(np.where(traco[..., None], 0, im[:ate]), 3) / fora, traco)
    grao = np.random.default_rng(3).normal(0, 1.9, (*liso.shape[:2], 1)).astype(np.float32) * np.clip(liso.mean(2, keepdims=True) / 60, .25, 1.1)
    peso = suave(cv2.dilate(traco.astype(np.uint8), np.ones((3, 3), np.uint8)), 1.6)[..., None]
    im[:ate] = im[:ate] * (1 - peso) + (liso + grao) * peso
    return np.clip(im, 0, 255)


# ---------------------------------------------------------------- as peças
LOGO_DA_CAPA = "horizontal", 998, 461, 41  # qual logo, largura, x e y
CHUTE = dict(
    frente=[(-40, 803), (236, 770), (240, 735), (300, 725), (304, 688), (376, 682), (396, 715), (410, 745), (930, 670), (930, 632), (955, 618), (957, 596),
            (1014, 592), (1018, 620), (1062, 620), (1074, 650), (1535, 580), (1524, 545), (1530, 513), (1600, 512), (1606, 535), (1656, 532), (1690, 565),
            (1960, 520), (1960, 1120), (-40, 1120)],
    corpo=[(796, 425), (1014, 425), (1020, 625), (1260, 725), (1260, 1080), (600, 1080), (600, 745), (800, 660)],
    olhos=[(883, 557), (931, 549)], sem_brasa=[(1515, 500, 1920, 880)])
ANTES = dict(
    frente=[(-40, 582), (186, 612), (188, 594), (245, 584), (250, 540), (322, 545), (324, 600), (346, 632), (780, 692), (782, 672), (828, 664), (834, 615),
            (890, 616), (894, 664), (916, 692), (914, 712), (1424, 785), (1428, 766), (1462, 748), (1458, 698), (1530, 700), (1532, 748), (1572, 778),
            (1575, 803), (1960, 860), (1960, 1120), (-40, 1120)],
    corpo=[(900, 420), (1118, 420), (1110, 620), (1300, 720), (1300, 1080), (640, 1080), (640, 700), (900, 650)],
    olhos=[(982, 548), (1035, 556)], sem_brasa=[(1405, 690, 1585, 1080)])
VERTICAL = dict(
    frente=[(-40, 1420), (95, 1398), (100, 1372), (130, 1362), (134, 1337), (176, 1334), (182, 1362), (206, 1375), (208, 1390), (596, 1345), (594, 1320),
            (612, 1308), (614, 1277), (660, 1277), (664, 1306), (698, 1310), (702, 1332), (1064, 1290), (1064, 1236), (1120, 1230), (1120, 1960), (-40, 1960)],
    corpo=[(376, 880), (632, 880), (628, 1110), (900, 1240), (900, 1920), (180, 1920), (180, 1240), (400, 1120)],
    olhos=[(472, 1033), (530, 1024)], sem_brasa=[(1050, 1200, 1080, 1320)])


def cena_da_capa(com_logo):
    logo = LOGO_DA_CAPA if com_logo else ()
    chute = Planos(le(G.CAPA if com_logo else G.CAPA_SEM_LOGO), logo=logo, **CHUTE)
    antes = le(G.ARTE / C.nome_arte(2))
    antes = Planos(antes if com_logo else sem_logo(antes), logo=logo, **ANTES)
    return Cena(8.0, linha((2.0, APAGA), (3.72, ACENDE), (5.6, APAGA), (6.95, ESTOURA)), [(0, chute), (3.1, antes), (6.56, chute)],
                [(2.78, 0), (2.86, 1), (3.02, 0), (3.24, 1), (6.24, 0), (6.32, 1), (6.46, 0), (6.66, 1)], 6.95)


def capa():
    nome = "rod_hand_key_art_animated"
    cena = cena_da_capa(True)
    com, gif = grava(cena, nome), grava_gif(cena, nome)
    sem = grava(cena_da_capa(False), f"{nome}_no_logo")
    V.grava_previa(com, "key_art", 0)
    return "key_art", ("A luz falha, e só os olhos continuam acesos", "The light fails, and only the eyes stay lit"), [("Com a logo", "With logo", com), ("Sem a logo", "No logo", sem), ("Com a logo", "With logo", gif)]


def em_pe():
    arte = Planos(le(G.ARTE / "social/rod_hand_social_1080x1920.png"), logo=("stacked", 907, 86, 104), **VERTICAL)
    cena = Cena(5.4, linha((2.2, APAGA), (4.0, ESTOURA)), [(0, arte)], [(3.0, 0), (3.08, 1), (3.3, 0), (3.6, 1)], 4.0)
    video = grava(cena, "rod_hand_key_art_animated_vertical")
    V.grava_previa(video, "key_art_vertical", 0)
    return "key_art_vertical", ("Em pé, para Shorts, Reels e TikTok", "Vertical, for Shorts, Reels and TikTok"), [("", "", video)]


def angulos():
    # número da arte e para onde a câmera vai: x e y, de 0 a 1, e se ela chega perto (1) ou se afasta (-1)
    # uma fria, uma quente, e a capa fecha a volta
    ordem = [(4, .5, .3, 1), (19, .72, .62, 1), (15, .72, .58, 1), (3, .68, .3, -1), (5, .48, .4, -1), (12, .4, .5, 1), (9, .5, .4, 1), (11, .5, .4, -1),
             (10, .28, .8, 1), (6, .6, .35, -1), (8, .62, .25, 1), (1, .48, .5, 1)]
    cada = 1.4
    pisca = [(-.48, .12), (-.38, 1), (-.18, 0)]  # antes de cada troca
    luz = [(0, 1)] + [(n * cada + cada + t, v) for n in range(len(ordem)) for t, v in [*pisca, (0, 1)]]
    cena = Sequencia(cada, luz, [(le(G.ARTE / C.nome_arte(k)), (x, y, s)) for k, x, y, s in ordem])
    nome = "rod_hand_key_arts_sequence"
    video, gif = grava(cena, nome), grava_gif(cena, nome)
    V.grava_previa(video, "key_arts_sequence", 0)
    return "key_arts_sequence", ("As key arts em sequência", "The key arts in sequence"), [("", "", video), ("", "", gif)]


PECAS = {"capa": capa, "angulos": angulos, "em_pe": em_pe}

if __name__ == "__main__":
    for ident, legenda, arquivos in (PECAS[nome]() for nome in sys.argv[1:] or PECAS):
        V.registra(ident, "arte", legenda, arquivos)
        print(f"  {ident}: " + ", ".join(f"{a.name} ({a.stat().st_size / 1e6:.1f} MB)" for *_, a in arquivos))
