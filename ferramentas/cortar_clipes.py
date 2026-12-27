#!/usr/bin/env python3
r"""Corta trechos das gravações do jogo e deixa cada um pronto para o press kit.

De cada trecho saem o MP4 em alta, um GIF de até 10 MB, uma prévia leve e um quadro parado para a página.
O que aparece na página fica em 04_trailers_and_gifs/clipes.json, que esta ferramenta preenche sozinha.

Uso:  pip install pillow        (e o ffmpeg instalado)
      python ferramentas/cortar_clipes.py lista.txt --pasta "C:\pasta\do\jogo"
      python ferramentas/cortar_clipes.py lista.txt --pasta "C:\pasta\do\jogo" --so save,spin   só esses
      python ferramentas/gerar_site.py                                                           põe na página

A lista é um texto: um trecho por linha, com os campos separados por "|".
  nome | arquivo | começo | duração | legenda em português | legenda em inglês | mês da gravação | opções
Por exemplo:
  slow_motion_save | videos/defesa.mp4 | 0:06.0 | 3.4 | Defesa em câmera lenta | A slow-motion save | 2026-12 | mudo
Opções, separadas por espaço:
  mudo        tira o som          sem_gif     não faz o GIF
  gif=3.0     GIF só dos primeiros 3 segundos          quadro=1.2  instante do quadro parado
Linha que começa com # é comentário. --pasta pode se repetir: o arquivo é procurado em cada pasta.
Para tirar um clipe da página, apague a entrada dele em clipes.json.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "04_trailers_and_gifs"
WEB = RAIZ / "web" / "clipes"
REGISTRO = SAIDA / "clipes.json"
LIMITE_GIF = 10_000_000
TETO = 20_000  # kb/s do MP4: o dobro do que o YouTube pede em 1080p
# a cor vai etiquetada como BT.709, a do vídeo HD: sem isso cada programa adivinha uma e o vermelho muda de tom
ETIQUETA = ("-bsf:v", "h264_metadata=video_full_range_flag=0:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1", "-movflags", "+faststart")
H264 = ("-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p", *ETIQUETA)


def acha_ffmpeg():
    achado = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if not achado:
        try:
            import imageio_ffmpeg
            achado = imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            sys.exit("Não achei o ffmpeg. Instale, ou aponte a variável FFMPEG para o executável.")
    return achado


FFMPEG = acha_ffmpeg()


def ff(*args):
    r = subprocess.run([FFMPEG, "-hide_banner", "-v", "error", "-y", *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-600:])


def le(video):
    """Largura, altura, segundos, se tem som, se já está no formato certo para só copiar, os kb/s da imagem e se a cor não é a do vídeo HD."""
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", str(video)], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    fita = re.search(r"Video: (\w+).*?(\w+)\(?[^,]*, (\d{2,5})x(\d{2,5})", r)
    dura = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r)
    taxa = re.search(r"Video: .*?(\d+) kb/s", r)
    if not fita or not dura:
        raise RuntimeError(f"não é um vídeo que o ffmpeg leia: {video}")
    s = int(dura[1]) * 3600 + int(dura[2]) * 60 + float(dura[3])
    outra_cor = bool(re.search(r"Video: .*\((pc|tv, (bt470bg|smpte170m))\b", r))
    return int(fita[3]), int(fita[4]), s, "Audio:" in r, fita[1] == "h264" and "yuv420p" in r and not outra_cor, int(taxa[1]) if taxa else 0, outra_cor


def segundos(txt):
    total = 0.0
    for parte in txt.strip().split(":"):
        total = total * 60 + float(parte)
    return total


# ---------------------------------------------------------------- GIF
def paleta(quadros, saida):
    """255 cores e uma transparente, escolhidas pela raiz do número de pixels.

    A paleta comum conta pixels: numa cena escura gasta quase tudo no preto e desbota o vermelho e o verde."""
    peso = {}
    for q in quadros[::max(1, len(quadros) // 30)]:
        for n, cor in ImageOps.posterize(Image.open(q).convert("RGB"), 6).getcolors(1 << 24):
            peso[cor] = peso.get(cor, 0) + n
    maior = max(peso.values()) ** .5
    fila = [c for c, n in peso.items() for _ in range(max(1, round(24 * n ** .5 / maior)))]
    amostra = Image.new("RGB", (len(fila), 1))
    amostra.putdata(fila)
    cores = amostra.quantize(255, method=Image.Quantize.MEDIANCUT, kmeans=3).getpalette()[:255 * 3]
    cores += [0] * (255 * 3 - len(cores))
    p = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    p.putdata([tuple(cores[i:i + 3]) + (255,) for i in range(0, 255 * 3, 3)] + [(0, 0, 0, 0)])
    p.save(saida)


def grava_gif(video, base, ini=0.0, dur=None):
    """O jogo desenha em 640x360. O GIF parte daí e dobra cada pixel: fica nítido e não borra."""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        corte = ("-ss", ini) + (("-t", dur) if dur else ())
        w, h, *_ = le(video)
        menor = "scale=640:-2:flags=area" if w >= h else "scale=360:-2:flags=area"
        for fps, dobra in ((20, 2), (15, 2), (20, 1), (15, 1), (10, 1)):
            for velho in t.glob("*.png"):
                velho.unlink()
            ff(*corte, "-i", video, "-vf", f"fps={fps},{menor}", t / "q%05d.png")
            quadros = sorted(t.glob("q*.png"))
            paleta(quadros, t / "paleta.png")
            lado = Image.open(quadros[0]).size
            alvo = SAIDA / f"{base}_{lado[0] * dobra}x{lado[1] * dobra}.gif"
            ff("-framerate", fps, "-i", t / "q%05d.png", "-i", t / "paleta.png", "-filter_complex",
               f"[0]scale=iw*{dobra}:ih*{dobra}:flags=neighbor[a];[a][1]paletteuse=dither=none:diff_mode=rectangle", "-loop", 0, alvo)
            if alvo.stat().st_size <= LIMITE_GIF:
                return alvo
            alvo.unlink()
    raise RuntimeError(f"nem no menor tamanho o GIF de {base} coube em 10 MB; use gif=segundos para encurtar")


# ---------------------------------------------------------------- página
def grava_previa(video, ident, quadro):
    WEB.mkdir(parents=True, exist_ok=True)
    w, h, *_ = le(video)
    menor = "scale=960:-2:flags=area" if w >= h else "scale=540:-2:flags=area"
    ff("-i", video, "-an", "-vf", f"{menor},fps='min(30,source_fps)'", *H264, "-crf", 25, WEB / f"{ident}.mp4")
    with tempfile.TemporaryDirectory() as t:
        ff("-ss", quadro, "-i", video, "-frames:v", 1, "-vf", menor, Path(t) / "q.png")
        Image.open(Path(t) / "q.png").save(WEB / f"{ident}.webp", "WEBP", quality=80, method=6)


def registra(ident, legenda, arquivos, data=""):
    """arquivos: [(rótulo em português, em inglês, caminho)]; o rótulo pode ficar vazio. O primeiro é o vídeo da página."""
    w, h, s, som, *_ = le(arquivos[0][2])
    novo = {"id": ident, "legenda": list(legenda), "data": data, "largura": w, "altura": h, "segundos": round(s, 1), "som": som,
            "arquivos": [[pt, en, Path(a).name] for pt, en, a in arquivos]}
    lista = json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else []
    onde = next((i for i, x in enumerate(lista) if x["id"] == ident), None)
    if onde is None:
        lista.append(novo)
    else:
        lista[onde] = novo
    REGISTRO.write_text(json.dumps(lista, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- lista
def corta(linha, pastas):
    campos = [c.strip() for c in linha.split("|")]
    if len(campos) < 7:
        raise RuntimeError("faltam campos: são sete, separados por |, e as opções")
    nome, arq, ini, dur, pt, en, data = campos[:7]
    op = dict((o.split("=", 1) + [""])[:2] for o in (campos[7].split() if len(campos) > 7 else []))
    if not re.fullmatch(r"[a-z0-9_]+", nome):
        raise RuntimeError("o nome vai no arquivo que a imprensa baixa: só letras minúsculas sem acento, números e _")
    if not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", data):
        raise RuntimeError(f"o mês da gravação se escreve assim: 2026-12 (veio {data!r})")
    origem = next((p / arq for p in pastas if (p / arq).is_file()), None)
    if not origem:
        raise RuntimeError(f"não achei {arq} em: " + ", ".join(map(str, pastas)))
    ini, dur = segundos(ini), float(dur)
    w, h, total, som, copia, taxa, outra_cor = le(origem)
    if ini + dur > total + .1:
        raise RuntimeError(f"o trecho passa do fim do vídeo, que tem {total:.1f} s")
    base = f"rod_hand_clip_{nome}"
    SAIDA.mkdir(exist_ok=True)
    mp4 = SAIDA / f"{base}_{w}x{h}.mp4"
    som = som and "mudo" not in op
    audio = ("-c:a", "aac", "-b:a", "192k") if som else ("-an",)
    if copia and ini < .02 and dur > total - .1 and not som:
        ff("-i", origem, "-c", "copy", "-an", *ETIQUETA, mp4)  # já é o trecho inteiro: não perde nada
    else:
        teto = min(taxa * 2 or TETO, TETO)  # mais que o dobro da fonte é peso sem ganho
        cor = ("-vf", "scale=out_color_matrix=bt709:out_range=tv") if outra_cor else ()
        ff("-ss", ini, "-i", origem, "-t", dur, *cor, *H264, "-crf", 17, "-maxrate", f"{teto}k", "-bufsize", f"{teto * 2}k", *audio, mp4)
    if mp4.stat().st_size > 50e6:
        print(f"  AVISO: {mp4.name} tem {mp4.stat().st_size / 1e6:.0f} MB. O GitHub reclama acima de 50 e recusa acima de 100: corte um trecho menor.")
    arquivos = [("", "", mp4)]
    if "sem_gif" not in op:
        arquivos.append(("", "", grava_gif(mp4, base, 0, float(op["gif"]) if op.get("gif") else None)))
    grava_previa(mp4, nome, float(op.get("quadro") or dur / 2))
    print(f"  {nome}: " + ", ".join(f"{a.name} ({a.stat().st_size / 1e6:.1f} MB)" for _, _, a in arquivos))
    return nome, (pt, en), arquivos, data


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Corta trechos das gravações para o press kit. A explicação completa está no começo do arquivo.")
    ap.add_argument("lista", type=Path)
    ap.add_argument("--pasta", type=Path, action="append", help="onde estão as gravações; pode repetir")
    ap.add_argument("--so", default="", help="nomes separados por vírgula")
    a = ap.parse_args()
    so = {x.strip() for x in a.so.split(",") if x.strip()}
    pastas = a.pasta or [Path.cwd(), a.lista.resolve().parent]
    erros = 0
    linhas = [(n, x) for n, x in enumerate(a.lista.read_text(encoding="utf-8-sig").splitlines(), 1)
              if x.strip() and not x.lstrip().startswith("#") and (not so or x.split("|")[0].strip() in so)]
    with ThreadPoolExecutor(3) as fila:  # o ffmpeg já usa vários núcleos: mais que isto não anda mais depressa
        trabalhos = [(n, x, fila.submit(corta, x, pastas)) for n, x in linhas]
        for n, linha, trabalho in trabalhos:
            try:
                registra(*trabalho.result())  # na ordem da lista, que é a da página
            except (RuntimeError, ValueError) as erro:
                erros += 1
                print(f"  linha {n}, {linha.split('|')[0].strip()}: {erro}", file=sys.stderr)
    sys.exit(f"{erros} trecho(s) não saíram." if erros else 0)
