#!/usr/bin/env python3
"""Anima a key art: a luz falha, as correntes saem das costas do Homem de Preto e cravam na mesa.

Usa só as duas key arts oficiais, com e sem correntes. Nada é redesenhado: cada corrente é a diferença
entre as duas imagens, revelada elo por elo. O vídeo fecha em loop.

Uso:  pip install pillow numpy opencv-python-headless      (e o ffmpeg instalado)
      python ferramentas/animar_key_art.py                 os três vídeos, o GIF e as prévias da página
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cortar_clipes as V  # noqa: E402
import gerar_artes as G  # noqa: E402

P = 3            # um pixel do jogo ocupa 3x3 na arte de 1920x1080
FIM = 7.2        # duração do loop, em segundos
PEITO = (295, 150)  # de onde as correntes saem, em pixels do jogo

# (instante, luz): como lâmpada com mau contato, ela fica num nível até o próximo instante
LUZ = [(0, 1), (1.70, .32), (1.80, .95), (1.95, .16), (2.05, .72), (2.20, .03), (2.70, .45), (2.80, .28), (2.87, 1.08), (2.95, 1),
       (4.30, .40), (4.40, .95), (4.55, .11), (4.70, .56), (4.80, .03), (5.08, .50), (5.20, .80), (5.62, 1.15), (5.68, 1), (5.70, 1.15), (5.77, 1)]
SOME = 2.45      # no escuro, tudo volta ao começo
# corrente: (instante em que sai, quanto tempo leva)
SAI = {1: (5.08, .34), 2: (5.10, .36), 3: (5.18, .30), 5: (5.20, .32), 6: (5.26, .36), 4: (5.34, .36)}
CRAVA = {6: 5.62, 4: 5.70}  # as duas que descem na mesa
LOGO = 5.92


def luz(t):
    return next(nivel for quando, nivel in reversed(LUZ) if quando <= t + 1e-6)


class Arte:
    def __init__(self):
        self.com = np.asarray(G.abre(G.ARTE / G.COM_CORRENTES)).astype(np.float32)
        self.sem = np.asarray(G.abre(G.ARTE / G.SEM_CORRENTES)).astype(np.float32)
        h, w = self.com.shape[0] // P, self.com.shape[1] // P
        dif = np.abs(self.com - self.sem).max(2).reshape(h, P, w, P).max((1, 3))
        junto = cv2.morphologyEx((dif > 14).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        n, rotulo, medidas, _ = cv2.connectedComponentsWithStats(junto, connectivity=8)
        # quando cada pixel aparece; o que não é corrente nem marca fica para a hora da cravada
        self.quando = np.full((h, w), min(CRAVA.values()), np.float32)
        for i in range(1, n):
            regiao = cv2.dilate((rotulo == i).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
            if i in SAI:
                inicio, leva = SAI[i]
                passos = self.caminho(regiao, w, h)
                # em degraus de 7 pixels, mais ou menos um elo por vez
                self.quando[regiao] = (inicio + leva * np.floor(passos / 7) * 7 / passos[regiao].max())[regiao]
            else:
                x = medidas[i][0] + medidas[i][2] / 2
                self.quando[regiao] = CRAVA[6] if x < w / 2 else CRAVA[4]

    @staticmethod
    def caminho(regiao, w, h):
        """Distância de cada ponto da corrente até a ponta que sai do peito, medida por dentro da corrente."""
        ys, xs = np.nonzero(regiao)
        k = np.argmin((xs - PEITO[0]) ** 2 + (ys - PEITO[1]) ** 2)
        passos = np.full((h, w), -1.0, np.float32)
        frente = np.zeros((h, w), np.uint8)
        frente[ys[k], xs[k]] = 1
        dentro, visto, n = regiao.astype(np.uint8), frente.copy(), 0
        while frente.any():
            passos[frente > 0] = n
            frente = cv2.dilate(frente, np.ones((3, 3), np.uint8)) & dentro & (1 - visto)
            visto |= frente
            n += 1
        return np.maximum(passos, 0)

    def quadro(self, t):
        """A cena no instante t, sem logo e com a luz cheia."""
        if t >= SOME:
            mostra = self.quando <= t
            mostra = np.repeat(np.repeat(mostra, P, 0), P, 1)[..., None]
            im = np.where(mostra, self.com, self.sem)
        else:
            im = self.com
        return self.respira(im, t)

    def respira(self, im, t):
        """A cabeça sobe um ou dois pixels do jogo e volta. O fundo é preto, então não sobra emenda."""
        sobe = 1 - np.cos(2 * np.pi * t / (FIM / 2))
        x0, x1, y0, y1 = 225 * P, 318 * P, 14 * P, 104 * P
        im = im.copy()
        bloco = im[y0:y1, x0:x1].copy()
        linhas = np.arange(y0, y1) // P
        peso = np.clip((104 - linhas) / 34, 0, 1)  # o pescoço quase não anda
        desvio = np.round(sobe * peso).astype(int) * P
        im[y0:y1, x0:x1] = bloco[np.clip(np.arange(y1 - y0) + desvio, 0, y1 - y0 - 1)]
        return im


def tremor(t):
    """Cada batida empurra a câmera e volta em quatro quadros."""
    dx = dy = 0
    for quando, forca in ((CRAVA[6], 3), (CRAVA[4], 4), (LOGO, 3)):
        idade = (t - quando) * 30
        if 0 <= idade < 5:
            sinal = 1 if int(idade) % 2 == 0 else -1
            dy += sinal * forca * (1 - idade / 5)
            dx += sinal * forca * .4 * (1 - idade / 5)
    return round(dx) * P, round(dy) * P


def empurra(im, dx, dy):
    if not (dx or dy):
        return im
    return cv2.warpAffine(im, np.float32([[1, 0, dx], [0, 1, dy]]), (im.shape[1], im.shape[0]),
                          flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)


class Cena:
    def __init__(self, arte, formato, com_logo=True):
        self.arte, self.formato = arte, formato
        E = G.abre(G.LOGO / "rod_hand_logo_stacked.png", "RGBA")
        self.w, self.h = (1080, 1920) if formato == "em_pe" else (1920, 1080)
        larg, x, y = (900, 90, 282) if formato == "em_pe" else (740, 1140, 30)
        self.logo = None
        if com_logo:
            peca = np.asarray(E.resize((larg, round(larg * E.height / E.width)), Image.LANCZOS)).astype(np.float32)
            self.logo = (peca[..., :3], peca[..., 3:] / 255, x, y)

    def quadro(self, t):
        im = empurra(self.arte.quadro(t), *tremor(t))
        if self.formato == "em_pe":
            im = Image.fromarray(im.astype(np.uint8))
            im = np.asarray(G.some(G.em_pe(1080, 1920, im, .95, -268, 830), 1640, 1856)).astype(np.float32)
        if self.logo and (t < SOME or t >= LOGO):
            cor, alfa, x, y = self.logo
            brilho = 1 + max(0, 1 - (t - LOGO) * 30 / 4) * .7 if t >= LOGO else 1
            h, w = cor.shape[:2]
            im = im.copy()
            im[y:y + h, x:x + w] = im[y:y + h, x:x + w] * (1 - alfa) + np.minimum(cor * brilho, 255) * alfa
        return np.clip(im * luz(t), 0, 255).astype(np.uint8)


def grava(cena, nome, fps=30):
    saida = V.SAIDA / f"{nome}_{cena.w}x{cena.h}.mp4"
    saida.parent.mkdir(exist_ok=True)
    ff = subprocess.Popen([V.FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{cena.w}x{cena.h}", "-r", str(fps),
                           "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                           "-color_trc", "bt709", *V.H264, "-crf", "16", str(saida)], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as fila:
        for q in fila.map(lambda n: cena.quadro(n / fps), range(round(FIM * fps))):
            ff.stdin.write(q.tobytes())
    ff.stdin.close()
    if ff.wait():
        sys.exit(f"o ffmpeg falhou em {saida.name}")
    print(f"  {saida.relative_to(G.RAIZ)}  {saida.stat().st_size / 1e6:.2f} MB")
    return saida


if __name__ == "__main__":
    arte, nome = Arte(), "rod_hand_key_art_animated"
    with ThreadPoolExecutor(3) as fila:
        deitada = fila.submit(grava, Cena(arte, "deitada"), nome)
        sem_logo = fila.submit(grava, Cena(arte, "deitada", False), f"{nome}_no_logo")
        em_pe = fila.submit(grava, Cena(arte, "em_pe"), f"{nome}_vertical")
        deitada, sem_logo, em_pe = deitada.result(), sem_logo.result(), em_pe.result()
        gif = fila.submit(V.grava_gif, deitada, nome)
        fila.submit(V.grava_previa, deitada, "key_art", 0).result()
        fila.submit(V.grava_previa, em_pe, "key_art_vertical", 0).result()
        gif = gif.result()
    print(f"  {gif.relative_to(G.RAIZ)}  {gif.stat().st_size / 1e6:.2f} MB")
    V.registra("key_art", "arte", ("Key art animada", "Animated key art"),
               [("Com a logo", "With logo", deitada), ("Sem a logo", "No logo", sem_logo), ("Com a logo", "With logo", gif)])
    V.registra("key_art_vertical", "arte", ("Key art animada, em pé", "Animated key art, vertical"), [("", "", em_pe)])
