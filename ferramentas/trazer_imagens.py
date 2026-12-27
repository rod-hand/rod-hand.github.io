#!/usr/bin/env python3
"""Traz as imagens do acervo do jogo para o press kit, já com os nomes do kit.

No acervo, os nomes são curtos e numerados (02_gol_no_bar.png). No kit, o arquivo diz de que jogo é
(rod_hand_02_gol_no_bar.png), e a captura em inglês tem nome em inglês. Quem casa os dois é o número,
em CAPTURAS e ARTES, no conteudo.py.

Uso:  python ferramentas/trazer_imagens.py "C:\\pasta\\do\\acervo"

A pasta do acervo tem 01_screenshots/pt_br, 01_screenshots/en, 02_logos_and_branding e
03_key_art_and_thumbnails. O que não estiver lá fica como está no kit. Depois, gere de novo:
      python ferramentas/gerar_artes.py
      python ferramentas/gerar_site.py

As capturas de 01_screenshots/steam são cópias das que estão na página da loja: mudou lá, troque aqui à mão.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conteudo as C  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
FOTO, LOGO, ARTE = "01_screenshots", "02_logos_and_branding", "03_key_art_and_thumbnails"
COR = {None: "", "_branca": "_white", "_escura": "_dark"}
SEM = {"with_logo": "", "no_logo": "_no_logo", "wishlist": "_wishlist"}  # o nome diz qual é, mesmo depois de baixado


def captura(m):
    lingua, n = m[1], int(m[2])
    return n in C.CAPTURAS and f"{FOTO}/{lingua}/{C.nome_captura(n, ('pt_br', 'en').index(lingua))}"


def arte(m):
    n = int(m[2])
    return n in C.ARTES and f"{ARTE}/{C.nome_arte(n, m[1] == 'with_logo')}"


REGRAS = [  # (nome no acervo, nome no kit)
    (FOTO + r"/(pt_br|en)/(\d+)_\w+\.png", captura),
    (ARTE + r"/(with_logo|no_logo)/(\d+)_\w+_1920x1080\.png", arte),
    (ARTE + r"/capsulas_steam/(with_logo|no_logo)/(\w+?)_(\d+x\d+)\.png",
     lambda m: f"{ARTE}/steam_capsules/{m[1]}/rod_hand_{m[2]}{SEM[m[1]]}_{m[3]}.png"),
    (ARTE + r"/capsulas_steam/logo_only/library_logo_1280x720\.png",
     lambda m: f"{ARTE}/steam_capsules/logo_only/rod_hand_library_logo_1280x720.png"),
    (ARTE + r"/redes/(with_logo|no_logo|wishlist)/(\w+?)_(\d+x\d+)\.png",
     lambda m: f"{ARTE}/social/{m[1]}/rod_hand_{m[2]}{SEM[m[1]]}_{m[3]}.png"),
    (LOGO + r"/rod_hand_logo_(horizontal|empilhada)(_branca|_escura)?\.png",
     lambda m: f"{LOGO}/rod_hand_logo_{'stacked' if m[1] == 'empilhada' else m[1]}{COR[m[2]]}.png"),
    (LOGO + r"/icones/icone_512\.png", lambda m: f"{LOGO}/rod_hand_icon_black_512.png"),
    (LOGO + r"/icones/favicon_32\.png", lambda m: f"{LOGO}/rod_hand_icon_black_32.png"),
    (LOGO + r"/icones/atalho\.ico", lambda m: f"{LOGO}/rod_hand_icon.ico"),
]


def destino(caminho):
    for padrao, nome in REGRAS:
        m = re.fullmatch(padrao, caminho)
        if m:
            return nome(m)
    return None


def traz(acervo):
    iguais, novos, sem_ficha, de_fora = 0, [], [], []
    for a in sorted(acervo.rglob("*")):
        rel = a.relative_to(acervo).as_posix()
        if not a.is_file() or not rel.startswith((FOTO, LOGO, ARTE)) or a.suffix not in (".png", ".ico", ".jpg"):
            continue
        alvo = destino(rel)
        if alvo is None:
            de_fora.append(rel)
        elif alvo is False:
            sem_ficha.append(rel)
        elif (RAIZ / alvo).exists() and (RAIZ / alvo).read_bytes() == a.read_bytes():
            iguais += 1
        else:
            (RAIZ / alvo).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(a, RAIZ / alvo)
            novos.append(alvo)
    print("\n".join(f"  {x}" for x in novos))
    print(f"{len(novos)} trazidas, {iguais} já eram iguais.")
    if sem_ficha:
        print("Sem nome nem legenda no conteudo.py (CAPTURAS ou ARTES), então ficaram de fora:", *sem_ficha, sep="\n  ")
    if de_fora:
        print("Não entram no kit, que tem a versão dele:", *de_fora, sep="\n  ")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit(__doc__)
    traz(Path(sys.argv[1]))
