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
| Trocar ou pôr capturas, logo ou key arts | `trazer_imagens.py`, abaixo |
| Pôr clipes e GIFs do jogo | `cortar_clipes.py`, abaixo |
| Refazer as key arts animadas | `animar_key_art.py` |

O site publica o que estiver na `main`.

## Capturas, logo e key arts

As imagens prontas ficam no acervo do jogo, com nomes curtos e numerados. Este comando traz todas para cá, já com os nomes do kit:

```bash
python ferramentas/trazer_imagens.py "C:\pasta\do\acervo"
```

Imagem nova precisa de uma linha no `conteudo.py`, com o número dela: `CAPTURAS` (nome, legenda e descrição) ou `ARTES`. As capturas da página são as de `PRINCIPAIS`; as outras ficam em `GRUPOS`, por assunto. Enquanto a linha não existir, o comando avisa e deixa a imagem de fora.

Se a logo ou a capa mudou, refaça o que sai delas (versão preta, SVG, ícones, faixa, versões leves em JPG, cápsula pequena, paleta e a imagem que aparece quando alguém compartilha o link) e gere a página:

```bash
python ferramentas/gerar_artes.py
```

```bash
python ferramentas/gerar_site.py
```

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
