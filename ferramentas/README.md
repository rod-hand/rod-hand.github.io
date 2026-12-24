# Como mexer no press kit

As duas páginas, os PDFs, o `presskit_copy.md` e a lista de capturas saem de um arquivo só, `conteudo.py`. Depois de mudar um texto lá, gere de novo:

```bash
pip install pillow
python ferramentas/gerar_site.py
```

O PDF usa o Chrome, o Chromium ou o Edge. Sem navegador, `python ferramentas/gerar_site.py paginas` faz o resto.

Não edite `index.html`, `en/index.html` nem os textos gerados à mão: a próxima geração apagaria a mudança. O gerador percebe quando isso aconteceu e para antes de gravar.

## O que mudar, e onde

| Quero | Onde |
|---|---|
| Mudar um texto, em português ou inglês | `conteudo.py`: cada texto é um par (português, inglês) |
| Pôr o link do trailer | `LINK_TRAILER`, no começo do `conteudo.py` |
| Pôr a página da Steam | `LINK_STEAM`, logo abaixo |
| Trocar a data de atualização | `ATUALIZADO` e `ATUALIZADO_ISO`; conte a mudança em `NOVIDADES` |
| Trocar ou pôr uma captura | Ponha o arquivo em `01_screenshots/` ou `01_screenshots/more/` e a legenda em `CAPTURAS` ou `MAIS_CAPTURAS` |
| Pôr clipes e GIFs do jogo | `cortar_clipes.py`, abaixo |
| Trocar a logo ou a key art | Troque o original e rode `gerar_artes.py`; os originais estão listados no começo dele |
| Refazer a key art animada | `animar_key_art.py` |

O site publica o que estiver na `main`.

## Clipes e GIFs

Escreva uma lista, um trecho por linha:

```
nome | arquivo | começo | duração | legenda em português | legenda em inglês | mês da gravação | opções
slow_motion_save | videos/defesa.mp4 | 0:06.0 | 3.4 | Defesa em câmera lenta | A slow-motion save | 2026-12 | mudo
```

Depois corte e gere a página. Precisa do ffmpeg:

```bash
python ferramentas/cortar_clipes.py lista.txt --pasta "C:\pasta\das\gravacoes"
```

```bash
python ferramentas/gerar_site.py
```

De cada trecho saem o MP4 em alta, um GIF de até 10 MB e a prévia da página. As opções (sem som, sem GIF, GIF mais curto, quadro parado) estão explicadas no começo do `cortar_clipes.py`. Para tirar um clipe da página, apague a entrada dele em `04_trailers_and_gifs/clipes.json`.

## Os botões de baixar

Não há ZIP guardado aqui. O botão junta os arquivos no navegador de quem clica, então o pacote está sempre igual ao site e o repositório não cresce a cada mudança. Se isso falhar, o botão leva aos arquivos no GitHub. O link que baixa tudo sem abrir a página é https://github.com/rod-hand/rod-hand.github.io/archive/refs/heads/main.zip.
