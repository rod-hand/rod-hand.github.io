"""Tudo o que o press kit diz, num lugar só.

Cada texto é um par: (português, inglês). Para mudar qualquer coisa do site, do PDF ou do
presskit_copy.md, mude aqui e rode:  python ferramentas/gerar_site.py

Dentro dos textos:  **negrito**  e  [texto do link](endereço).
"""

SITE = "https://rod-hand.github.io/"
EMAIL = "joaoanisiomn@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jo%C3%A3o-anisio-marinho-da-nobrega-096358204/"
LINKEDIN_NOME = "João Anisio Marinho da Nobrega"
BRASIL_DIRECT = "https://www.controlesvoadores.com.br/post/brasil-direct-2027"
ATUALIZADO = ("2 de janeiro de 2027", "January 2, 2027")
ATUALIZADO_ISO = "2027-01-02"

# Entra na capa, na ficha técnica e na seção de trailers.
LINK_STEAM = "https://store.steampowered.com/app/5774480/Rod_Hand/"
# O trailer que toca na página: (arquivo em 04_trailers_and_gifs, duração em português, em inglês). A versão leve fica em web/clipes/.
TRAILER = ("rod_hand_gameplay_trailer_1920x1080.mp4", "1 minuto", "1 minute")

# ------------------------------------------------------------------ textos para colar
FRASE = (
    "Terror psicológico numa mesa de pebolim. Às 3:33, a partida desce ao inferno.",
    "Psychological horror on a foosball table. At 3:33 a.m., the match goes down to hell.",
)
NOTICIA = (
    "ROD HAND é um jogo de terror em primeira pessoa que se passa em uma noite, num bar de bairro, em 2002. "
    "As lutas são partidas de pebolim. É feito no Brasil por CaduceusJ, com modelos 3D de Ivy, e sai pela "
    "ACTSAN Games para PC, na Steam.",
    "ROD HAND is a first-person horror game set over one night in a neighborhood bar in Brazil, in 2002. "
    "The fights are foosball matches. It's made in Brazil by CaduceusJ, with 3D models by Ivy, and ACTSAN Games "
    "is publishing it on PC, through Steam.",
)
# A mesma da página da Steam (limite de 300 caracteres). Mudou lá, mude aqui.
CURTA = (
    "Entre num boteco de 2002, sente-se à mesa de pebolim e aposte sua alma. Segure as barras, libere poderes amaldiçoados, "
    "sobreviva à sabotagem demoníaca e enfrente as Encruzilhadas Infinitas neste jogo retrô de terror psicológico em "
    "primeira pessoa.",
    "Step into a 2002 dive bar, take your place at the foosball table, and wager your soul. Grip the rods, unleash cursed "
    "powers, survive demonic sabotage, and face the Endless Crossroads in this retro first-person psychological horror game.",
)
COMPLETA = (
    [
        "Uma noite de 2002 no Bar Ponto Final. A TV passa a reprise da final da Copa, e você é o Mão de Haste, "
        "campeão de pebolim da casa no ano anterior. Anda pelo bar, conversa com os fregueses, toma cerveja e fuma "
        "por conta, e aceita os desafios na mesa do canto. A noite avança, e o bar, claro e colorido, fica mais "
        "estranho a cada hora: a TV vira chuvisco, a rua esvazia e a luz esfria e falha. De madrugada, um homem de "
        "preto senta na mesa do meio e oferece uma partida. Ele sabe o seu nome de batismo, e o adversário de verdade "
        "ainda nem chegou.",
        "Metade do jogo é pebolim normal, com física de verdade: a bola nunca gruda no pé do boneco, e você corre as "
        "hastes, domina, arma o chute, passa de lado e gira a manopla. A outra metade é com poderes. Uma caixa de aço "
        "surge sobre as hastes e traz gelo do isopor, gole pro santo, o saco do homem do saco e a bola em chamas. E o "
        "diabo tem os poderes dele, e não vai ter pena de usar. Os lances de perigo ficam em câmera lenta, e não há "
        "placar na tela: os gols ficam nas bolinhas do varal da mesa.",
        "Às 3:33, a partida desce ao inferno. Lá, você enfrenta uma criatura encapuzada de quatro braços, que joga com "
        "as quatro hastes de uma vez e tem gente no lugar dos bonecos. O resto da noite fica para quem jogar.",
        "Terminar a história abre mais dois modos. O chaveamento é um campeonato de oito personagens, com a chave "
        "pregada na parede do bar, confrontos em tampinhas de garrafa e uma arena para cada fase. A Encruzilhada "
        "Infinita é uma caminhada roguelike: três ruas e três rivais por encruzilhada, partidas a 3 gols e um chefe a "
        "cada cinco. A meta é vencer vinte, e dá para seguir até a primeira derrota. E a mesa também recebe dois "
        "jogadores, na mesma tela.",
    ],
    [
        "One night in 2002 at Bar Ponto Final. The TV is showing a rerun of the World Cup final, and you are Rod Hand, "
        "the bar's foosball champion from the year before. You walk around the bar, talk to the regulars, drink beer "
        "and smoke on your tab, and take on challenges at the table in the corner. As the night goes on, the bright, "
        "colorful bar gets stranger every hour: the TV turns to static, the street empties out, and the lights go cold "
        "and start to flicker. Late at night, a man in black sits down at the middle table and offers you a match. "
        "He knows your given name, and your real opponent hasn't even arrived yet.",
        "Half of the game is plain foosball with real physics: the ball never snaps to a player's foot, and you slide "
        "the rods, trap the ball, wind up the shot, pass it sideways and spin the handle. The other half has powers. "
        "A steel box appears over the rods and brings ice from the cooler, a sip for the saint, the Bogeyman's sack "
        "and a ball on fire. And the devil has powers of his own, and he won't hesitate to use them. Dangerous plays "
        "drop into slow motion, and there is no score on screen: goals are counted on the beads of the table's scoring "
        "wire.",
        "At 3:33 a.m., the match goes down to hell. There you face a hooded, four-armed creature that plays all four of "
        "its rods at once, with people where the plastic players should be. The rest of the night is for you to find out.",
        "Finishing the story opens two more modes. The tournament is an eight-character championship, with the bracket "
        "pinned to the bar wall, matchups in bottle caps and an arena for each round. The Endless Crossroads is a "
        "roguelike walk: three roads and three rivals at every crossroads, matches to 3 goals and a boss every five. "
        "The goal is to win twenty, and you can keep walking until your first defeat. And the table also takes two "
        "players, on the same screen.",
    ],
)

# ------------------------------------------------------------------ ficha
FICHA = [
    (("Título", "Title"), ("ROD HAND", "ROD HAND")),
    (("Desenvolvedor", "Developer"), ("CaduceusJ (independente)", "CaduceusJ (independent)")),
    (("Publicadora", "Publisher"), ("ACTSAN Games", "ACTSAN Games")),
    (("Modelagem 3D", "3D modeling"), ("Ivy", "Ivy")),
    (("Origem", "Based in"), ("Brasil", "Brazil")),
    (("Gênero", "Genre"),
     ("Terror psicológico em primeira pessoa, jogado no pebolim",
      "First-person psychological horror, played on a foosball table")),
    (("Plataforma", "Platform"), ("PC (Windows), na Steam", "PC (Windows), on Steam")),
    (("Lançamento", "Release"),
     ("A anunciar", "To be announced")),
    (("Preço previsto", "Expected price"), ("R$ 15 no Brasil, US$ 4 lá fora", "US$ 4, and R$ 15 in Brazil")),
    (("Modos", "Modes"),
     ("História, 1 contra 1 local, chaveamento e Encruzilhada Infinita (roguelike)",
      "Story, local 1v1, tournament and Endless Crossroads (roguelike)")),
    (("Jogadores", "Players"),
     ("1, ou 2 na mesma tela, também pelo Remote Play Together", "1, or 2 on the same screen, also through Remote Play Together")),
    (("Duração", "Length"),
     ("Cerca de 1 hora e 20 minutos de história. Uma partida a 7 gols dura uns 3 minutos",
      "About 1 hour 20 minutes of story. A first-to-7 match takes about 3 minutes")),
    (("Controles", "Controls"),
     ("Teclado e mouse, Xbox, PlayStation e Switch, com os ícones certos na tela",
      "Keyboard and mouse, Xbox, PlayStation and Switch controllers, with matching button prompts")),
    (("Idiomas", "Languages"),
     ("11, em textos e interface: português do Brasil, inglês, espanhol (Espanha e América Latina), francês, alemão, russo, "
      "japonês, coreano e chinês (simplificado e tradicional)",
      "11, text and interface: English, Brazilian Portuguese, Spanish (Spain and Latin America), French, German, Russian, "
      "Japanese, Korean and Chinese (Simplified and Traditional)")),
    (("Requisitos mínimos", "Minimum specs"),
     ("Windows 10, processador de dois núcleos, 8 GB de memória, GTX 970 e 1 GB de espaço",
      "Windows 10, dual-core CPU, 8 GB of RAM, GTX 970 and 1 GB of storage")),
    (("Classificação", "Age rating"),
     ("16 anos no Brasil: violência extrema, linguagem imprópria e medo", "16 in Brazil: extreme violence, strong language and fear")),
    (("Motor", "Engine"), ("Godot 4.8", "Godot 4.8")),
    (("Avisos de conteúdo", "Content warnings"),
     ("Sangue, corpos feridos, álcool e cigarro", "Blood, wounded bodies, alcohol and smoking")),
    (("Reconhecimento", "Recognition"),
     (f"[Semifinalista do Brasil Direct 2027]({BRASIL_DIRECT})", f"[Semifinalist, Brasil Direct 2027]({BRASIL_DIRECT})")),
]
if LINK_STEAM:
    FICHA.insert(1 + next(i for i, linha in enumerate(FICHA) if linha[0][0] == "Plataforma"),
                 (("Página na Steam", "Steam page"), (f"[Abrir na Steam]({LINK_STEAM})", f"[Open on Steam]({LINK_STEAM})")))
TAGS = ("Terror psicológico, Esportes, Estratégia, Tabletop, Arcade",
        "Psychological Horror, Sports, Strategy, Tabletop, Arcade")
FATOS_CAPA = [
    ("PC, na Steam", "PC, on Steam"),
    ("Lançamento a anunciar", "Release date to be announced"),
    ("R$ 15 (previsto)", "US$ 4 (expected)"),
    ("1 ou 2 jogadores", "1 or 2 players"),
    ("11 idiomas", "11 languages"),
]

# ------------------------------------------------------------------ destaques
DESTAQUES = [
    (("Pebolim com física de verdade", "Foosball with real physics"),
     ("Dominar, armar, chutar, passar de lado e girar 360°, sem a bola grudar no pé do boneco.",
      "Trap, wind up, shoot, pass sideways and spin 360°, without the ball ever sticking to a player's foot.")),
    (("Nada de placar na tela", "No score on screen"),
     ("Os gols ficam nas bolinhas do varal da mesa, e o aviso de gol é um carimbo no feltro.",
      "Goals are counted on the beads of the table's scoring wire, and a goal is stamped onto the felt.")),
    (("Um boteco brasileiro de 2002", "A Brazilian corner bar in 2002"),
     ("A reprise da final da Copa na TV, cerveja e cigarro na conta, orelhão na calçada e casario colorido na rua.",
      "A rerun of the World Cup final on TV, beer and cigarettes on your tab, a payphone on the sidewalk and colorful "
      "row houses down the street.")),
    (("Às 3:33, a partida desce", "At 3:33 a.m., the match goes down"),
     ("O bar muda aos poucos: a TV vira chuvisco, a rua esvazia, a luz falha. Depois vem o inferno, e uma criatura de "
      "quatro braços que joga com gente no lugar dos bonecos.",
      "The bar changes bit by bit: the TV turns to static, the street empties out, the lights flicker. Then comes hell, "
      "and a four-armed creature that plays with people instead of plastic players.")),
    (("Metade pebolim, metade poderes", "Half foosball, half powers"),
     ("Seis poderes e cinco ataques saem de uma caixa de aço: gelo na haste, fogo na bola, uma mão de osso, o saco do "
      "homem do saco. E o diabo tem os poderes dele.",
      "Six powers and five attacks come out of a steel box: a frozen rod, a ball on fire, a bony hand, the Bogeyman's "
      "sack. And the devil has powers of his own.")),
    (("Dois modos depois da história", "Two modes after the story"),
     ("Um campeonato de oito personagens, com a chave na parede do bar, e a Encruzilhada Infinita, uma caminhada "
      "roguelike de vinte encruzilhadas que pode seguir até a primeira derrota.",
      "An eight-character tournament, with the bracket on the bar wall, and the Endless Crossroads, a roguelike walk of "
      "twenty crossroads that can go on until your first defeat.")),
    (("Dois jogadores, uma tela", "Two players, one screen"),
     ("1 contra 1 na mesma mesa, com personagem, arena, gols e poderes à escolha.",
      "1v1 at the same table, with your choice of character, arena, goals and powers.")),
    (("Cara de PS1, som próprio", "PS1 looks, its own sound"),
     ("Filtro de tela com pontilhado, poucas cores e grão de filme. Trilha original, com sons gravados de mesa e de bola.",
      "A screen filter with dithering, a short palette and film grain. An original soundtrack, with recorded table and "
      "ball sounds.")),
]

# ------------------------------------------------------------------ capturas
# O número é o do acervo do jogo, e por isso pula alguns.
# número: ((nome do arquivo em português, em inglês), (legenda, em inglês), (descrição para quem não vê a imagem, em inglês))
CAPTURAS = {
    1: (("homem_de_preto_na_mesa", "man_in_black_at_the_table"),
        ("O Homem de Preto, do outro lado da mesa",
         "The Man in Black, across the table"),
        (
            "O Homem de Preto na mesa da encruzilhada, de noite, com gente no lugar dos bonecos.",
            "The Man in Black at the crossroads table at night, with people in place of the plastic players.",
        )),
    2: (("gol_no_bar", "goal_at_the_bar"),
        ("Sem placar na tela: o gol vem carimbado no feltro",
         "No score on screen: a goal is stamped onto the felt"),
        (
            "Gol no Bar Ponto Final: o carimbo aparece no feltro, na frente do Seu Bira, e o Damião ri ao lado da "
            "mesa.",
            "A goal at Bar Ponto Final: the stamp shows up on the felt in front of Mr. Bira, and Damião laughs "
            "beside the table.",
        )),
    3: (("tres_ruas", "three_roads"),
        ("As três ruas: rival, dificuldade e prêmio em cada placa",
         "The three roads: rival, difficulty and prize on each sign"),
        (
            "As três ruas de uma encruzilhada: cada placa traz o nome do rival, a dificuldade em caveiras e o "
            "prêmio pendurado.",
            "The three roads of a crossroads: each sign carries the rival's name, the difficulty in skulls and the "
            "prize hanging from it.",
        )),
    4: (("a_garra_leva_o_rival", "claw_takes_the_rival"),
        ("A garra leva o rival que perdeu",
         "The claw takes the rival who lost"),
        (
            "Depois da vitória, uma garra gigante sai do chão e leva o Seu Bira.",
            "After the win, a giant claw bursts out of the ground and takes Mr. Bira.",
        )),
    5: (("rodoviaria", "bus_station"),
        ("A rodoviária: o painel anuncia Cícero contra Damião",
         "The bus station: the board announces Cícero vs. Damião"),
        (
            "Partida na rodoviária: o painel troca os horários pelos nomes dos dois, Cícero e Damião, na plataforma "
            "2.",
            "A match at the bus station: the departures board swaps the timetable for the two names, Cícero and "
            "Damião, on platform 2.",
        )),
    6: (("seu_bira_debaixo_da_lua", "mr_bira_under_the_moon"),
        ("O Seu Bira na encruzilhada, debaixo da lua",
         "Mr. Bira at the crossroads, under the moon"),
        (
            "O Seu Bira na mesa da encruzilhada: céu roxo, lua cheia e os postes da estrada.",
            "Mr. Bira at the crossroads table: a purple sky, a full moon and the road's streetlights.",
        )),
    7: (("conversa_no_bar", "talk_at_the_bar"),
        ("Conversa no bar, depois do cochilo",
         "Talk at the bar, after the nap"),
        (
            "Depois do cochilo na mesa do bar, o Seu Bira fala do balcão: “Tá gemendo aí desde que fechou o olho. "
            "Achei que ia te dar um treco.” Lá no fundo, tem alguém sentado.",
            "After a nap at the bar table, Mr. Bira speaks up from the counter: “You've been groanin' since you "
            "shut your eyes. Thought you were gonna have a spell.” Someone is sitting in the back.",
        )),
    9: (("campeonato_quartas", "tournament_quarterfinals"),
        ("Quartas de final decididas, todas por 1 a 0",
         "Quarterfinals settled, 1–0 each"),
        (
            "Fase concluída no chaveamento: as quartas de final decididas por 1 a 0, com o caminho do Cícero em "
            "laranja.",
            "Round cleared in the tournament: the quarterfinals settled 1–0, with Cícero's path in orange.",
        )),
    10: (("plateia_no_bar", "audience_at_the_bar"),
        ("Partida com plateia: a Dona Maria e o Sebastião assistem",
         "A match with an audience: Mrs. Maria and Sebastião watch"),
        (
            "O Homem de Preto joga no bar, com a Dona Maria e o Sebastião de plateia.",
            "The Man in Black plays at the bar, with Mrs. Maria and Sebastião watching.",
        )),
    11: (("bola_em_chamas", "ball_on_fire"),
        ("FOGO NA BOLA!: as hastes do rival não seguram a bola",
         "FIREBALL!: the rival's rods can't hold the ball"),
        (
            "1 contra 1 no bar, com poderes: a bola pega fogo, e as hastes do rival não conseguem segurá-la.",
            "1v1 at the bar, with powers: the ball catches fire, and the rival's rods can't hold it.",
        )),
    12: (("o_gol_vira_boca", "goal_turns_into_a_mouth"),
        ("BOCA!, da caixa diabólica: o gol do rival engole a bola",
         "MOUTH!, from the Devil's Box: the rival's goal swallows the ball"),
        (
            "BOCA!, o poder mais raro da caixa diabólica, na Encruzilhada Infinita: por uns segundos, o gol do "
            "rival vira uma boca com dentes, bem mais larga. Aqui, ela engole a bola na frente do Sebastião.",
            "MOUTH!, the rarest power in the Devil's Box, in the Endless Crossroads: for a few seconds, the rival's "
            "goal turns into a toothed mouth, much wider than before. Here, it swallows the ball in front of "
            "Sebastião.",
        )),
    13: (("arena_do_pesadelo", "nightmare_arena"),
        ("O pesadelo, arena da semifinal",
         "The nightmare, the semifinal arena"),
        (
            "A arena do pesadelo, onde se joga a semifinal do chaveamento: um abatedouro escuro, com uma lâmpada "
            "nua sobre a mesa.",
            "The nightmare arena, where the tournament's semifinal is played: a dark slaughterhouse with a bare "
            "bulb over the table.",
        )),
    15: (("dupla_de_rivais", "pair_of_rivals"),
        ("Rivais em dupla: um na defesa, outro no ataque",
         "Rivals in pairs: one on defense, one on attack"),
        (
            "Uma dupla da Encruzilhada Infinita: o Seu Bira e o Espantalho dividem as hastes, um na defesa e o "
            "outro no ataque.",
            "A pair from the Endless Crossroads: Mr. Bira and the Scarecrow split the rods, one on defense and the "
            "other on attack.",
        )),
    16: (("chefes_em_dupla", "boss_pair"),
        ("Um chefe em dupla: o Homem de Preto e a Dona Maria",
         "A boss pair: the Man in Black and Mrs. Maria"),
        (
            "Um dos chefes da Encruzilhada Infinita vem em dupla: o Homem de Preto e a Dona Maria, sob o eclipse.",
            "One of the Endless Crossroads' bosses comes as a pair: the Man in Black and Mrs. Maria, under the "
            "eclipse.",
        )),
    17: (("rival_encapuzado", "hooded_rival"),
        ("O rival encapuzado joga com as quatro hastes",
         "The hooded rival plays all four rods"),
        (
            "Um dos chefes da Encruzilhada Infinita: o rival encapuzado joga com as quatro hastes ao mesmo tempo, "
            "na chuva, sob o eclipse.",
            "One of the Endless Crossroads' bosses: the hooded rival plays all four rods at the same time, in the "
            "rain, under the eclipse.",
        )),
    18: (("cigarro_no_meio_da_partida", "mid_match_cigarette"),
        ("Um cigarro no meio da partida tira um ponto do rival",
         "A cigarette mid-match takes a point off the rival"),
        (
            "Na Encruzilhada Infinita, um cigarro aceso no meio da partida tira um ponto do rival, uma vez por "
            "partida.",
            "In the Endless Crossroads, a cigarette lit in the middle of the match takes a point off the rival, "
            "once per match.",
        )),
    19: (("cooler_do_premio", "prize_cooler"),
        ("O cooler do prêmio: três itens, e você leva um",
         "The prize cooler: three items, and you take one"),
        (
            "O cooler do prêmio, aberto, com três itens para escolher um. É MINHA! toma a haste do rival mais perto "
            "da bola, e ela joga por você.",
            "The prize cooler, open, with three items to pick from. MINE! takes the rival's rod closest to the "
            "ball, and it plays for you.",
        )),
    21: (("altar_das_trocas", "trading_altar"),
        ("O altar das trocas: cinco cigarros por uma garrafa de amargo",
         "The trading altar: five cigarettes for a bottle of bitters"),
        (
            "O altar das trocas: deixe cinco cigarros e leve uma garrafa de amargo, que anula o primeiro ataque do "
            "rival em cada partida.",
            "The trading altar: leave five cigarettes and take a bottle of bitters, which cancels the rival's first "
            "attack in every match.",
        )),
    22: (("caixa_de_aco", "steel_box"),
        ("A caixa de aço: o boneco que encosta nela leva o poder",
         "The steel box: the player that touches it takes the power"),
        (
            "A caixa de aço com o ponto de interrogação, de perto, com o Seu Bira e o Espantalho do outro lado da "
            "mesa: o boneco que encosta nela leva o poder.",
            "The steel box with the question mark, up close, with Mr. Bira and the Scarecrow across the table: the "
            "foosball player that touches it takes the power.",
        )),
    23: (("matagal_na_chuva", "scrubland_in_the_rain"),
        ("O Seu Bira e a Dona Maria, no matagal, debaixo de chuva",
         "Mr. Bira and Mrs. Maria, out in the scrub, in the rain"),
        (
            "O Seu Bira e a Dona Maria em dupla, numa encruzilhada cercada de mato, debaixo de chuva.",
            "Mr. Bira and Mrs. Maria as a pair, at a crossroads surrounded by scrub, in the rain.",
        )),
    24: (("inferno_na_chuva", "hell_in_the_rain"),
        ("O Sebastião no inferno, debaixo de chuva",
         "Sebastião in hell, in the rain"),
        (
            "O Sebastião na encruzilhada do inferno: eclipse, céu vermelho e chuva.",
            "Sebastião at the crossroads in hell: an eclipse, a red sky and rain.",
        )),
    25: (("poder_congela", "freeze_power"),
        ("CONGELA!: na primeira vez, cada poder chega com a sua placa",
         "FREEZE!: the first time, each power arrives with its sign"),
        (
            "A placa do CONGELA! voa até a tela: na primeira vez em que cada poder é usado, o desenho e o grito "
            "dele aparecem assim.",
            "The FREEZE! sign flies onto the screen: the first time each power is used, its drawing and its cry "
            "show up like this.",
        )),
    26: (("haste_congelada", "frozen_rod"),
        ("A haste do rival, congelada",
         "The rival's rod, frozen"),
        (
            "A haste do rival congelada: por quatro segundos, ela não desliza nem chuta.",
            "The rival's rod, frozen: for four seconds, it neither slides nor kicks.",
        )),
    27: (("poder_homem_do_saco", "bogeyman_power"),
        ("HOMEM DO SACO!: um boneco do rival some por um tempo",
         "BOGEYMAN!: one of the rival's players is gone for a while"),
        (
            "HOMEM DO SACO! contra o rival encapuzado: o saco leva um dos bonecos e só o devolve depois de um tempo.",
            "BOGEYMAN! against the hooded rival: the sack takes one of his foosball players and only gives it back "
            "after a while.",
        )),
    28: (("ataque_ao_contrario", "backwards_attack"),
        ("AO CONTRÁRIO!: o comando do rival fica trocado",
         "BACKWARDS!: the rival's controls are flipped"),
        (
            "AO CONTRÁRIO! contra o rival encapuzado: por quatro segundos, as hastes dele andam para o lado errado.",
            "BACKWARDS! against the hooded rival: for four seconds, his rods move the wrong way.",
        )),
    29: (("pagina_de_itens", "items_page"),
        ("A página de itens: bebidas, poderes, buffs e rival",
         "The items page: drinks, powers, buffs and rival"),
        (
            "A página ITENS, na pausa da Encruzilhada Infinita: os poderes do baralho, os cigarros do maço e a "
            "encruzilhada de agora.",
            "The ITEMS page, on the Endless Crossroads' pause screen: the powers in your deck, the cigarettes in "
            "the pack and the current crossroads.",
        )),
    33: (("seu_bira_no_balcao", "mr_bira_at_the_counter"),
        ("O Seu Bira no balcão do Ponto Final",
         "Mr. Bira behind the Ponto Final counter"),
        (
            "O Seu Bira atrás do balcão do Bar Ponto Final: garrafas na prateleira, salgados na estufa e "
            "bandeirinhas no teto.",
            "Mr. Bira behind the counter of Bar Ponto Final: bottles on the shelves, snacks in the glass case and "
            "bunting overhead.",
        )),
    34: (("mesa_dos_amigos", "friends_table"),
        ("O Cícero e o Damião, na mesa dos amigos",
         "Cícero and Damião, at the friends' table"),
        (
            "O Cícero e o Damião numa mesa do bar, entre garrafas de cerveja e cinzeiros, com a bandeira do Brasil "
            "na parede.",
            "Cícero and Damião at a table in the bar, among beer bottles and ashtrays, with the Brazilian flag on "
            "the wall.",
        )),
    35: (("lanterna_no_bar", "flashlight_in_the_bar"),
        ("O bar no escuro, à luz da lanterna",
         "The bar in the dark, by flashlight"),
        (
            "De madrugada, o bar no escuro: a lanterna na mão, a mesa de pebolim e o Seu Bira parado lá no fundo.",
            "Late at night, the bar in the dark: the flashlight in hand, the foosball table and Mr. Bira standing "
            "still in the back.",
        )),
    36: (("lanterna_no_beco", "flashlight_in_the_alley"),
        ("A lanterna na porta de enrolar",
         "The flashlight on the roll-up door"),
        (
            "A luz da lanterna numa porta de enrolar fechada, no beco.",
            "The flashlight's beam on a closed roll-up door, in the alley.",
        )),
    37: (("alma_na_travessa", "soul_in_the_alley"),
        ("Uma alma de branco na travessa",
         "A soul in white in the alley"),
        (
            "Uma alma de branco na travessa escura, com um vulto na janela acesa.",
            "A soul in white in the dark alley, with a figure in the lit window.",
        )),
    38: (("os_quatro_modos", "four_modes"),
        ("JOGAR: uma peça do balcão para cada modo",
         "PLAY: one piece on the counter for each mode"),
        (
            "A tela JOGAR é um balcão de bar com uma peça para cada modo: a comanda da história, o pebolinho do "
            "multijogador, a taça do chaveamento e a garagem da Encruzilhada Infinita, com a porta de enrolar aberta "
            "para a estrada.",
            "The PLAY screen is a bar counter with one piece for each mode: the story's tab, multiplayer's little "
            "foosball table, the tournament's trophy and the Endless Crossroads garage, with its roll-up door open "
            "onto the road.",
        )),
    39: (("dois_jogadores", "two_players"),
        ("1 contra 1: personagem, arena, gols e poderes",
         "1v1: character, arena, goals and powers"),
        (
            "1 contra 1 na mesma tela: cada jogador escolhe o seu personagem, e a arena, os gols e os poderes ficam "
            "no meio.",
            "1v1 on the same screen: each player picks a character, and the arena, the goals and the powers sit in "
            "the middle.",
        )),
    40: (("campeonato_vs", "tournament_vs"),
        ("A tela de VS, com os retratos em tampinhas de garrafa",
         "The VS screen, with the portraits on bottle caps"),
        (
            "A tela de VS do chaveamento, com os retratos em tampinhas de garrafa: Seu Bira contra Homem de Preto, "
            "nas quartas de final.",
            "The tournament's VS screen, with the portraits on bottle caps: Mr. Bira against the Man in Black, in "
            "the quarterfinals.",
        )),
    41: (("chaveamento", "tournament_bracket"),
        ("A chave depois das quartas, com o caminho do jogador em laranja",
         "The bracket after the quarterfinals, with the player's path in orange"),
        (
            "A chave do campeonato depois das quartas de final, com os placares, o caminho do jogador em laranja e "
            "a taça no meio.",
            "The tournament bracket after the quarterfinals, with the scores, the player's path in orange and the "
            "trophy in the middle.",
        )),
    42: (("campeao", "champion"),
        ("Campeão: a chave completa, com o Cícero no meio",
         "Champion: the full bracket, with Cícero in the middle"),
        (
            "A tela de campeão do chaveamento: a chave completa, com o Cícero no meio e o caminho dele em laranja.",
            "The tournament's champion screen: the full bracket, with Cícero in the middle and his path in orange.",
        )),
    43: (("dificuldade", "difficulty"),
        ("Quatro níveis, de “Jogo quase nunca” a “Mão de Haste”",
         "Four levels, from “I almost never play” to “Rod Hand”"),
        (
            "A escolha da dificuldade: quatro mesinhas de um boneco só, de “Jogo quase nunca” a “Mão de Haste”, a "
            "última rachada e em brasa.",
            "Picking the difficulty: four tiny tables with a single player each, from “I almost never play” to “Rod "
            "Hand”, the last one cracked and glowing like embers.",
        )),
    44: (("fim_da_caminhada", "end_of_the_walk"),
        ("Fim da caminhada, com doze encruzilhadas vencidas",
         "End of the walk, with twelve crossroads won"),
        (
            "FIM DA CAMINHADA: a encruzilhada a que o jogador chegou, as vencidas, o recorde e o código da "
            "caminhada.",
            "END OF THE WALK: the crossroads you reached, the ones you won, your record and the walk's code.",
        )),
    45: (("cigarro_e_lua", "cigarette_and_the_moon"),
        ("Um trago no meio da partida, debaixo da lua",
         "A drag mid-match, under the moon"),
        (
            "Um trago no meio de uma partida da Encruzilhada Infinita, com a lua cheia em cima da mesa e o rival "
            "esperando do outro lado.",
            "A drag in the middle of an Endless Crossroads match, with the full moon over the table and the rival "
            "waiting on the other side.",
        )),
    46: (("homem_de_preto_e_o_eclipse", "man_in_black_and_the_eclipse"),
        ("O Homem de Preto espera a sua jogada, debaixo do eclipse",
         "The Man in Black waits for your move, under the eclipse"),
        (
            "A mesa no inferno: o Homem de Preto segura as hastes, com o eclipse por cima do ombro e corpos "
            "pendurados em volta.",
            "The table in hell: the Man in Black grips the rods, with the eclipse over his shoulder and hanging "
            "bodies all around.",
        )),
    47: (("garra_no_inferno", "claw_in_hell"),
        ("DEVOLVE!, no inferno: a garra deixa a bola no pé do seu boneco",
         "GIVE IT BACK!, in hell: the claw leaves the ball at your player's feet"),
        (
            "DEVOLVE!, no inferno: a garra rasga o feltro, sobe com a bola e a deixa parada no pé do seu boneco, "
            "debaixo do eclipse.",
            "GIVE IT BACK!, in hell: the claw rips through the felt, comes up with the ball and leaves it dead "
            "still at your player's feet, under the eclipse.",
        )),
    48: (("bola_de_olho", "eyeball"),
        ("TROCA!: a bola vira um olho e pula para o outro lado da mesa",
         "SWITCH!: the ball turns into an eye and jumps across the table"),
        (
            "TROCA!, um dos ataques da caixa diabólica: a bola vira um olho arregalado e pula para o outro lado da "
            "mesa, na frente do Homem de Preto.",
            "SWITCH!, one of the Devil's Box attacks: the ball turns into a staring eye and jumps to the other side "
            "of the table, right in front of the Man in Black.",
        )),
    49: (("anzois_na_haste", "hooks_on_the_rod"),
        ("FISGA!: os anzóis arrastam a sua haste até a parede e a prendem lá",
         "HOOKED!: the hooks drag your rod to the wall and hold it there"),
        (
            "FISGA!, um dos ataques da caixa diabólica: os anzóis descem do escuro, pegam os cinco bonecos do seu "
            "meio de campo e arrastam a haste até a parede.",
            "HOOKED!, one of the Devil's Box attacks: hooks drop out of the dark, catch all five of your "
            "midfielders and drag the rod to the wall.",
        )),
    50: (("garra_no_bar", "claw_at_the_bar"),
        ("DEVOLVE!: uma mão de osso traz a bola para o seu meio de campo",
         "GIVE IT BACK!: a bony hand brings the ball to your midfield"),
        (
            "DEVOLVE!, no bar: uma mão ossuda, de unhas compridas, sobe do feltro e solta a bola parada no seu meio "
            "de campo, com o Seu Bira de olho.",
            "GIVE IT BACK!, at the bar: a bony, long-nailed hand rises from the felt and drops the ball dead still "
            "at your midfield, while Mr. Bira keeps watch.",
        )),
    51: (("caixa_partindo", "steel_box_breaking"),
        ("A caixa de aço se parte, e o poder é de quem encostou",
         "The steel box breaks, and the power goes to whoever touched it"),
        (
            "A caixa de aço se parte quando um boneco encosta nela: as chapas voam, os bonecos da haste acendem em "
            "dourado, e o poder que estava dentro fica com quem pegou.",
            "The steel box breaks apart when a foosball player touches it: the plates fly off, the players on that "
            "rod flash gold, and whoever took it keeps the power inside.",
        )),
    52: (("chute_no_bar", "shot_at_the_bar"),
        ("O chute, visto de dentro da mesa",
         "The shot, seen from inside the table"),
        (
            "O chute, visto de dentro da mesa: a bola sai com faísca, o Damião joga do outro lado e o Seu Bira ri "
            "lá atrás.",
            "The shot, seen from inside the table: the ball flies off in a spark, with Damião playing across the "
            "table and Mr. Bira laughing in the back.",
        )),
    53: (("giro_armado", "spin_shot"),
        ("O giro de 360°, pego no meio",
         "The 360° spin, caught halfway"),
        (
            "O giro de 360°, pego no meio: a haste dá a volta inteira, e os bonecos passam de cabeça para baixo "
            "antes de acertar a bola.",
            "The 360° spin, caught halfway: the rod goes all the way around, and the foosball players swing by "
            "upside down before they hit the ball.",
        )),
    54: (("tres_ruas_e_o_caramelo", "three_roads_and_the_dog"),
        ("Três ruas, três rivais e o vira-lata caramelo",
         "Three roads, three rivals and the caramel stray dog"),
        (
            "As três ruas debaixo de um céu cor de âmbar, com o vira-lata caramelo sentado na encruzilhada: "
            "enquanto segue o jogador, ele late antes de cada ataque do rival.",
            "The three roads under an amber sky, with the caramel-colored stray dog sitting at the crossroads: "
            "while it follows you, it barks before each of the rival's attacks.",
        )),
    55: (("bola_em_chamas_no_bar", "ball_on_fire_at_the_bar"),
        ("FOGO NA BOLA!: só falta o goleiro",
         "FIREBALL!: only the goalkeeper left to beat"),
        (
            "FOGO NA BOLA!, no bar: a bola em chamas passa pela zaga do Seu Bira e só falta o goleiro, com o Damião "
            "rindo ao lado da mesa.",
            "FIREBALL!, at the bar: the ball in flames gets past Mr. Bira's defense, with only the goalkeeper left "
            "to beat and Damião laughing beside the table.",
        )),
    56: (("fogo_sob_o_eclipse", "fire_under_the_eclipse"),
        ("FOGO NA BOLA!, no inferno, debaixo do eclipse",
         "FIREBALL!, in hell, under the eclipse"),
        (
            "O Homem de Preto segura as hastes no inferno, debaixo de um eclipse vermelho, enquanto uma bola em "
            "chamas passa pelos bonecos.",
            "The Man in Black holds the rods in hell, under a red eclipse, while a ball on fire rolls past the "
            "players.",
        )),
    57: (("espantalho_e_o_gelo", "scarecrow_and_the_ice"),
        ("O CONGELA! também vale contra você",
         "FREEZE! works against you too"),
        (
            "O CONGELA! também vale contra você: na encruzilhada, de noite, o Espantalho prende no gelo a sua haste "
            "do meio, com a bola bem ao lado dela.",
            "FREEZE! works against you too: at the crossroads, at night, the Scarecrow locks your midfield rod in "
            "ice, with the ball right beside it.",
        )),
    58: (("dupla_e_a_caixa", "pair_and_the_steel_box"),
        ("O Homem de Preto e o Espantalho, com a caixa de aço no campo",
         "The Man in Black and the Scarecrow, with the steel box on the field"),
        (
            "Na Encruzilhada Infinita, o Homem de Preto e o Espantalho dividem as hastes. A caixa de aço apareceu "
            "no seu meio de campo: deslize a haste até um boneco encostar nela, e o poder é seu.",
            "In the Endless Crossroads, the Man in Black and the Scarecrow split the rods. The steel box has shown "
            "up in your midfield: slide the rod until a foosball player touches it, and the power is yours.",
        )),
    59: (("sebastiao_na_garoa", "sebastiao_in_the_drizzle"),
        ("O Sebastião na encruzilhada, debaixo de garoa",
         "Sebastião at the crossroads, in the drizzle"),
        (
            "O Sebastião na mesa da encruzilhada, debaixo de garoa: céu verde, lua cheia e a fileira de postes "
            "sumindo na estrada.",
            "Sebastião at the crossroads table, in the drizzle: a green sky, a full moon and a row of streetlights "
            "fading down the road.",
        )),
    60: (("homem_de_preto_e_a_lua", "man_in_black_and_the_moon"),
        ("O Homem de Preto numa das ruas da encruzilhada",
         "The Man in Black on one of the crossroads' roads"),
        (
            "O Homem de Preto numa das ruas da Encruzilhada Infinita: lua cheia, mato dos dois lados e só a luz dos "
            "postes.",
            "The Man in Black on one of the Endless Crossroads' roads: a full moon, scrub on both sides and nothing "
            "but streetlights.",
        )),
    61: (("damiao_e_seu_bira", "damiao_and_mr_bira"),
        ("A bola salta na frente da lente, no jogo contra o Damião",
         "The ball hops up at the lens, in the match against Damião"),
        (
            "Partida contra o Damião no Bar Ponto Final: a bola salta na frente da lente, e o Seu Bira ri ao lado "
            "da mesa.",
            "A match against Damião at Bar Ponto Final: the ball hops up in front of the lens, and Mr. Bira laughs "
            "beside the table.",
        )),
    62: (("partida_no_bar", "match_at_the_bar"),
        ("A mesa do Ponto Final no meio de uma partida",
         "The Ponto Final table, mid-match"),
        (
            "A mesa do Bar Ponto Final no meio de uma partida: o Damião nas hastes, o Seu Bira de plateia, "
            "bandeirinhas no teto e a faixa “Hoje é dia de final!” na parede.",
            "The Bar Ponto Final table mid-match: Damião on the rods, Mr. Bira watching, bunting overhead and a "
            "banner that reads “Hoje é dia de final!” (“It's final day!”) on the wall.",
        )),
    # As cinco abaixo são as da página da Steam que não estão no acervo: a mesma imagem nas duas línguas, em JPG, como a loja entrega.
    92: (("damiao_at_the_table", "damiao_at_the_table"),
        ("O Damião na mesa do Bar Ponto Final",
         "Damião at the Bar Ponto Final table"),
        (
            "O Damião de pé nas hastes, no Bar Ponto Final: a bandeira do Brasil e a faixa “Hoje é dia de final!” "
            "na parede, a TV ligada e um freguês sentado lá atrás.",
            "Damião standing at the rods in Bar Ponto Final: the Brazilian flag and a banner reading “Hoje é dia de "
            "final!” (“It's final day!”) on the wall, the TV on and a regular sitting in the back.",
        )),
    93: (("goal_stamp", "goal_stamp"),
        ("Sem placar na tela: o gol vem carimbado no feltro",
         "No score on screen: a goal is stamped onto the felt"),
        (
            "A mesa vista por quem joga, na hora do gol: a palavra GOL carimbada no meio do feltro.",
            "The table as the player sees it, right after a goal: the word GOL (“goal”) stamped in the middle of "
            "the felt.",
        )),
    94: (("the_shot", "the_shot"),
        ("O chute sai, e a bola deixa um rastro",
         "The shot goes off, and the ball leaves a trail"),
        (
            "O chute visto de perto: a bola passa entre as hastes e deixa um rastro de luz no feltro.",
            "The shot up close: the ball slips between the rods and leaves a trail of light on the felt.",
        )),
    95: (("frozen_rod_up_close", "frozen_rod_up_close"),
        ("Uma haste congelada, no meio da jogada",
         "A frozen rod, in the middle of a play"),
        (
            "Uma haste inteira virou gelo no meio da mesa, com a bola parada logo atrás dela.",
            "An entire rod has turned to ice in the middle of the table, with the ball sitting right behind it.",
        )),
    96: (("behind_the_goal", "behind_the_goal"),
        ("A mesa vista de trás do gol",
         "The table, seen from behind the goal"),
        (
            "A mesa vista de trás do gol, com o varal de bolinhas na frente e a rua escura do outro lado do bar.",
            "The table seen from behind the goal, with the scoring beads up front and the dark street across the "
            "bar.",
        )),
}
DA_STEAM = [92, 93, 94, 95, 96]  # só na página da loja


def nome_captura(n, L):
    if n in DA_STEAM:
        return f"rod_hand_steam_{CAPTURAS[n][0][L]}.jpg"
    return f"rod_hand_{n:02}_{CAPTURAS[n][0][L]}.png"


# As que abrem a seção, nesta ordem. A página monta fileiras de duas e de três.
# Em 27/12/2026, as nove da página da Steam estavam todas aqui: 56, 92 a 96, 21, 25 e 54. A página da loja mudou depois disso.
PRINCIPAIS = [56, 92, 93, 94, 22, 17, 54, 25, 21, 96, 33, 95]
# As outras, por assunto.
GRUPOS = [
    (("O bar e a madrugada", "The bar and the small hours"), [7, 34, 35, 37, 36]),
    (("Partidas no bar", "Matches at the bar"), [62, 61, 52, 53, 2, 10]),
    (("Partidas com poderes", "Power matches"), [57, 50, 51, 55, 11, 12, 47, 48, 49, 26, 27, 28]),
    (("Chaveamento, 1 contra 1 e menus", "Tournament, 1v1 and menus"), [40, 41, 42, 9, 5, 13, 39, 38, 43]),
    (("Encruzilhada Infinita", "Endless Crossroads"), [60, 1, 58, 15, 6, 45, 59, 23, 16, 46, 18, 24, 4, 3, 19, 29, 44]),
]
SOBRE_CAPTURAS = (
    "São 61. Todas saíram do jogo rodando, em dezembro de 2026 e janeiro de 2027, com a luz e o filtro de tela dele: 1920x1080, "
    "sem retoque e sem marca d'água. Em boa parte das partidas, a câmera é livre e a bola e as hastes foram postas em posição. "
    "O jogo ainda está em desenvolvimento.",
    "There are 61. All of them came from the running game, in December 2026 and January 2027, with its own lighting and screen "
    "filter: 1920x1080, no retouching and no watermark. In many of the matches the camera is free, and the ball and the rods "
    "were set in position. The game is still in development.",
)
OUTRO_IDIOMA = (
    "Precisa das mesmas capturas com o jogo em inglês? Estão na [página em inglês]({link}).",
    "Need the same screenshots with the game in Portuguese? They are on the [Portuguese page]({link}).",
)

# ------------------------------------------------------------------ clipes
# Os clipes ficam em 04_trailers_and_gifs/clipes.json, preenchido por cortar_clipes.py.
SOBRE_CLIPES = (
    "Curtos, em loop e prontos para postar. Os quatro primeiros são os da página da Steam, e os outros saíram dos trailers. "
    "Todo GIF tem menos de 10 MB, e a interface está em inglês.",
    "Short, looping and ready to post. The first four are the ones on the Steam page, and the rest come from the trailers. "
    "Every GIF is under 10 MB, and the interface is in English.",
)
NOTA_JOGO = ("Gravado do jogo em {mes}", "Recorded from the game in {mes}")
NOTA_MUDO = (", sem som", ", no sound")
MESES = ("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(),
         "January February March April May June July August September October November December".split())

# ------------------------------------------------------------------ poderes
# (nome em português, nome em inglês, placa em ferramentas/placas/, efeito)
PODERES = [
    ("DEVOLVE!", "GIVE IT BACK!", "give_it_back",
     ("Uma mão de osso sobe do feltro, pega a bola e a entrega parada no pé do seu boneco do meio.",
      "A bony hand rises from the felt, takes the ball and sets it down at your midfield player's foot.")),
    ("É MINHA!", "MINE!", "mine",
     ("A haste do rival mais perto da bola é sua por seis segundos.",
      "The rival's rod nearest the ball is yours for six seconds.")),
    ("CONGELA!", "FREEZE!", "freeze",
     ("O gelo do isopor prende a haste do rival mais perto da bola por quatro segundos: ela não desliza nem chuta.",
      "Ice from the cooler locks the rival's rod nearest the ball for four seconds: it neither slides nor kicks.")),
    ("FECHA O GOL!", "SHUTOUT!", "shutout",
     ("Um gole pro santo põe uma trave fantasma na boca do seu gol, até a primeira bola bater nela ou por doze segundos.",
      "A sip for the saint puts a ghost bar across your goal, until the first ball hits it or for twelve seconds.")),
    ("HOMEM DO SACO!", "BOGEYMAN!", "bogeyman",
     ("Um saco sobe da mesa e leva um boneco do rival por quinze segundos, nunca o goleiro. Um gol traz o boneco de volta.",
      "A sack rises from the table and takes a rival player for fifteen seconds, never the goalkeeper. A goal brings the "
      "player back.")),
    ("PROTEGIDO!", "PROTECTED!", "protected",
     ("O patuá fica de guarda e barra o próximo ataque antes que ele pegue.",
      "The charm stands guard and blocks the next attack before it lands.")),
]
ATAQUES = [
    ("TRAVA!", "LOCKED!", ("Uma haste do rival para de deslizar por seis segundos.", "One of the rival's rods stops sliding for six seconds.")),
    ("ENFERRUJA!", "RUST!", ("Duas hastes do rival ficam lentas por seis segundos.", "Two of the rival's rods turn slow for six seconds.")),
    ("CHUMBO!", "HEAVY!", ("O chute do rival sai fraco por seis segundos.", "The rival's kick comes out weak for six seconds.")),
    ("FOGO NA BOLA!", "FIREBALL!", ("A bola pega fogo, e por seis segundos ninguém segura.", "The ball catches fire, and for six seconds nobody can hold it.")),
    ("AO CONTRÁRIO!", "BACKWARDS!", ("Por quatro segundos, as hastes do rival vão para o lado errado.", "For four seconds, the rival's rods go the wrong way.")),
]
SOBRE_PODERES = (
    "A caixa de aço nasce num ponto que nenhum boneco cobre. Quem desliza a haste até encostar nela leva o que tem dentro "
    "e escolhe a hora de usar. Poder ajuda quem usa, ataque atrapalha o outro lado, e quem está perdendo tira ataque com "
    "mais frequência. Na primeira vez, cada um chega com uma placa como estas.",
    "The steel box shows up at a spot no player covers. Slide a rod until it touches the box and you take what's inside, "
    "to use whenever you want. Powers help whoever uses them, attacks hamper the other side, and whoever is losing draws "
    "attacks more often. The first time, each one arrives with a sign like these, shown here in the Portuguese version.",
)
CAIXA_DIABOLICA = (
    "E o diabo tem os poderes dele, e não vai ter pena de usar. No chaveamento e na Encruzilhada Infinita, algumas caixas "
    "nascem vestidas de diabo e trazem efeitos bem mais fortes. No mais raro, BOCA!, o gol do rival vira uma boca com "
    "dentes, muito mais larga.",
    "And the devil has powers of his own, and he won't hesitate to use them. In the tournament and in the Endless "
    "Crossroads, some boxes spawn dressed as the devil and carry far stronger effects. In the rarest, MOUTH!, the rival's "
    "goal turns into a toothed mouth, much wider than before.",
)
FOTOS_PODERES = [57, 50, 12]

# ------------------------------------------------------------------ modos
ABRE_MODOS = (
    "A opção JOGAR do menu é um balcão de bar com uma peça para cada modo: a comanda é a história; o pebolinho, o 1 contra 1; "
    "a taça de 2001, o chaveamento; e a garagem, a Encruzilhada Infinita. As duas últimas ficam presas por correntes e "
    "cadeado até você terminar a história.",
    "PLAY, in the menu, is a bar counter with one piece for each mode: the tab is the story; the little foosball table, "
    "local 1v1; the 2001 trophy, the tournament; and the garage, the Endless Crossroads. The last two stay chained and "
    "padlocked until you finish the story.",
)
FOTO_MODOS = 38
MODOS = [
    {
        "id": "modo-historia",
        "nome": ("História", "Story"),
        "fatos": [("1 jogador", "1 player"), ("Cerca de 1h20", "About 1h20"), ("Quatro níveis de dificuldade", "Four difficulty levels")],
        "texto": (
            ["Uma noite inteira, das 21:30 às 3:33, com o relógio da parede marcando a hora. Entre uma partida e outra, "
             "dá para andar pelo bar, puxar conversa, tomar cerveja e fumar na calçada.",
             "O progresso fica em três comandas, e o papel vai ficando mais surrado e manchado conforme a noite avança. A "
             "dificuldade vai de “Jogo quase nunca” a “Mão de Haste”, cada nível numa mesinha de um boneco só. A última vem "
             "rachada e em brasa."],
            ["One whole night, from 9:30 p.m. to 3:33 a.m., with the clock on the wall keeping the hour. Between matches, "
             "you can walk around the bar, strike up a conversation, have a beer and smoke on the sidewalk.",
             "Progress is kept on three bar tabs, and the paper gets more worn and stained as the night goes on. The "
             "difficulty runs from “I almost never play” to “Rod Hand”, each level on a tiny table with a single player. The "
             "last one comes cracked and glowing like embers."]),
        "fotos": [33, 7, 35, 37, 43],
    },
    {
        "id": "modo-chaveamento",
        "nome": ("Chaveamento", "Tournament"),
        "fatos": [("8 personagens", "8 characters"), ("Quartas, semifinal e final", "Quarterfinals, semifinal and final"),
                  ("De 1 a 10 gols", "1 to 10 goals"), ("Abre depois da história", "Opens after the story")],
        "texto": (
            ["O campeonato do Ponto Final: oito personagens, mata-mata, contra o computador. O seu lugar na chave é "
             "sorteado, e o nível sobe um degrau a cada fase. As telas são feitas do que se acha num boteco: tampinhas de "
             "garrafa sobre o feltro e, entre uma fase e outra, a chave inteira, com a taça de 2001 girando no meio.",
             "Cada fase tem a sua arena. As quartas são na rodoviária ou no próprio bar; a semifinal, no abatedouro do "
             "pesadelo; a final, na encruzilhada do inferno, onde um outdoor de carne mostra os dois nomes. E, para quem "
             "quer sofrer, dá para ligar a caixa diabólica."],
            ["Ponto Final's championship: eight characters, single elimination, against the computer. Your spot in the "
             "bracket is drawn, and the level goes up a step each round. The screens are built from what you find in a "
             "corner bar: bottle caps on the felt and, between rounds, the whole bracket, with the 2001 trophy spinning in "
             "the middle.",
             "Each round has its own arena. The quarterfinals are at the bus station or at the bar itself; the semifinal, at "
             "the nightmare slaughterhouse; the final, at the crossroads of hell, where a billboard of flesh shows the two "
             "names. And for those who want to suffer, the Devil's Box can be switched on."]),
        "fotos": [41, 42, 40, 5, 13],
    },
    {
        "id": "modo-encruzilhada",
        "nome": ("Encruzilhada Infinita", "Endless Crossroads"),
        "fatos": [("Roguelike", "Roguelike"), ("Vinte encruzilhadas, e dá para seguir", "Twenty crossroads, and you can keep going"),
                  ("Partidas a 3 gols", "Matches to 3 goals"), ("Chefe a cada cinco", "A boss every five"),
                  ("Abre depois da história", "Opens after the story")],
        "texto": (
            ["Em cada encruzilhada, três ruas: uma fácil, uma média e uma difícil, com o nome do rival e o prêmio pendurados na "
             "placa. Quanto pior a rua, melhor o prêmio. Você começa com dois poderes sorteados e um cigarro, e joga com o "
             "próprio baralho. Uma vez por partida, um cigarro aceso tira um ponto do rival.",
             "O rival que perde é levado por uma garra que sai do chão, e no lugar dele fica um cooler, com poderes, melhorias "
             "e bebidas. Vencer também rende cigarros, que valem troco no altar das trocas, uma capelinha de beira de "
             "estrada. Mais adiante aparecem duplas, rivais corrompidos, um chefe a cada cinco encruzilhadas e, com sorte, "
             "um vira-lata caramelo que late antes de cada ataque.",
             "A estrada começa no asfalto, vira terra e mato e termina no inferno. A meta são vinte encruzilhadas, e quem "
             "chega lá pode seguir viagem. A primeira derrota encerra a caminhada, e só o recorde fica gravado."],
            ["At every crossroads, three roads: one easy, one medium and one hard, with the rival's name and the prize hanging "
             "from the sign. The worse the road, the better the prize. You start with two random powers and one cigarette, "
             "and you play with your own deck. Once per match, lighting a cigarette takes a point off the rival.",
             "A rival who loses is dragged away by a claw that comes out of the ground, and a cooler is left behind, with "
             "powers, upgrades and drinks. Winning also pays cigarettes, good for trades at the altar, a little roadside "
             "chapel. Further on come pairs, corrupted rivals, a boss every five crossroads and, with some luck, a caramel "
             "stray dog that barks before each attack.",
             "The road starts on asphalt, turns to dirt and scrub, and ends in hell. The goal is twenty crossroads, and "
             "whoever gets there can keep walking. The first defeat ends the walk, and only your record is saved."]),
        "fotos": [54, 19, 21, 58, 4],
    },
    {
        "id": "modo-local",
        "nome": ("1 contra 1 local", "Local 1v1"),
        "fatos": [("2 jogadores, mesma tela", "2 players, same screen"), ("4 arenas", "4 arenas"), ("5, 7 ou 10 gols", "5, 7 or 10 goals"),
                  ("Poderes ligados ou não", "Powers on or off")],
        "texto": (
            ["Cada um com o seu aparelho: um controle, ou o teclado com o mouse. Os dois escolhem personagem, arena, gols e "
             "poderes: o jogador 1 é o verde, e o 2, o azul. Três personagens vêm abertos, e terminar a história libera os "
             "outros cinco."],
            ["Each player on their own device: a controller, or the keyboard with the mouse. Both pick character, arena, goals "
             "and powers: player 1 is green, and player 2 is blue. Three characters come unlocked, and finishing the story "
             "opens the other five."]),
        "fotos": [39],
    },
]

# ------------------------------------------------------------------ marca
# número no acervo: (nome do arquivo, (título, em inglês), (descrição para quem não vê a imagem, em inglês))
ARTES = {
    1: ("the_kick", ("Key art principal", "Main key art"),
        ("No escuro, do outro lado da mesa de pebolim, um homem de chapéu, com o rosto na sombra e os olhos acesos, entre "
         "correntes vermelhas. À frente, três bonecos numa haste, e o amarelo chuta a bola.",
         "In the dark, across the foosball table, a man in a hat, his face in shadow and his eyes lit, among red chains. Up "
         "front, three players on a rod, and the yellow one kicks the ball.")),
    2: ("the_kick_head_on", ("O chute, de frente", "The kick, head-on"),
        ("O boneco amarelo encosta na bola, de frente para quem olha, com o Homem de Preto logo atrás.",
         "The yellow player meets the ball, facing the viewer, with the Man in Black right behind.")),
    3: ("ball_at_the_lens", ("A bola na lente", "The ball at the lens"),
        ("A bola voa na direção de quem olha. Atrás dela, os bonecos e os olhos acesos do Homem de Preto.",
         "The ball flies toward the viewer. Behind it, the players and the lit eyes of the Man in Black.")),
    4: ("red_player_kick", ("O chute do vermelho", "The red player's kick"),
        ("O boneco vermelho com a bola no pé, e o Homem de Preto entre as correntes, do outro lado.",
         "The red player with the ball at its foot, and the Man in Black among the chains on the far side.")),
    5: ("green_player_kick", ("O chute do verde", "The green player's kick"),
        ("O boneco verde com a bola no pé, com a mesa tombada para o outro lado.",
         "The green player with the ball at its foot, with the table tilted the other way.")),
    6: ("leaning_over_the_table", ("Debruçado na mesa", "Leaning over the table"),
        ("O Homem de Preto com as duas mãos na borda da mesa, debruçado sobre o campo.",
         "The Man in Black with both hands on the edge of the table, leaning over the field.")),
    7: ("the_eyes", ("Os olhos", "The eyes"),
        ("O Homem de Preto no escuro: o chapéu, os dois olhos acesos e as correntes em volta.",
         "The Man in Black in the dark: the hat, two lit eyes and the chains around him.")),
    8: ("hand_on_the_rail", ("A mão na borda", "Hand on the rail"),
        ("A mão do Homem de Preto na borda da mesa, em primeiro plano, e os olhos dele acesos no escuro.",
         "The Man in Black's hand on the table's rail, up close, and his eyes lit in the dark.")),
    9: ("fire_under_the_eclipse", ("Fogo debaixo do eclipse", "Fire under the eclipse"),
        ("O Homem de Preto nas hastes, no inferno, com o eclipse vermelho atrás. Uma bola em chamas passa entre os bonecos.",
         "The Man in Black at the rods, in hell, with the red eclipse behind him. A ball on fire rolls between the players.")),
    10: ("scarecrow_and_the_ice", ("O Espantalho e o gelo", "The Scarecrow and the ice"),
         ("O Espantalho na mesa, de noite, debaixo da lua cheia. Uma haste inteira virou gelo.",
          "The Scarecrow at the table, at night, under a full moon. An entire rod has turned to ice.")),
    11: ("rival_duo", ("A dupla", "The duo"),
         ("O Seu Bira e o Espantalho lado a lado nas hastes, com os postes da estrada ao fundo.",
          "Mr. Bira and the Scarecrow side by side at the rods, with the road's streetlights behind them.")),
    12: ("sebastiao_in_the_rain", ("O Sebastião na chuva", "Sebastião in the rain"),
         ("O Sebastião nas hastes, debaixo de chuva, com o céu verde e a lua cheia.",
          "Sebastião at the rods, in the rain, under a green sky and a full moon.")),
    13: ("man_in_black_and_the_moon", ("O Homem de Preto e a lua", "The Man in Black and the moon"),
         ("O Homem de Preto na mesa da encruzilhada, entre a lua cheia e a luz dos postes.",
          "The Man in Black at the crossroads table, between the full moon and the streetlights.")),
    14: ("the_goal_grows_teeth", ("O gol cria dentes", "The goal grows teeth"),
         ("O gol virou uma boca cheia de dentes, com a bola dentro. O Sebastião olha do outro lado.",
          "The goal has become a mouth full of teeth, with the ball inside. Sebastião watches from the far side.")),
    15: ("damiao_kick", ("O chute do Damião", "Damião's kick"),
         ("No Bar Ponto Final, o Damião chuta, e a bola salta para perto de quem olha. O Seu Bira ri atrás.",
          "At Bar Ponto Final, Damião shoots, and the ball jumps toward the viewer. Mr. Bira laughs behind him.")),
    16: ("the_claw", ("A garra", "The claw"),
         ("Uma garra gigante sai do chão e agarra o Seu Bira, debaixo de um céu roxo.",
          "A giant claw bursts out of the ground and grabs Mr. Bira, under a purple sky.")),
}


def nome_arte(n, logo=True):
    """O caminho dentro da pasta das artes: with_logo/... ou no_logo/..."""
    return f"{'with_logo' if logo else 'no_logo'}/rod_hand_key_art_{n:02}_{ARTES[n][0]}{'' if logo else '_no_logo'}_1920x1080.png"


SOBRE_KEYART = (
    "A capa do jogo, a mesma da página da Steam: o Homem de Preto do outro lado da mesa e o boneco amarelo na hora do chute. "
    "Quando só couber uma imagem, use esta.",
    "The game's cover, the same as on the Steam page: the Man in Black across the table and the yellow player at the moment of "
    "the kick. When there is room for only one image, use this one.",
)
ANGULOS = [2, 3, 6, 7, 8, 4, 5]
SOBRE_ANGULOS = (
    "A cena da capa, com a câmera solta. Como todas as artes daqui, foi fotografada dentro do jogo, só com a luz e o filtro de "
    "tela dele. Cada uma vem com e sem a logo.",
    "The cover scene, with a loose camera. Like all the art here, it was shot inside the game, with nothing but its own lighting "
    "and screen filter. Each one comes with and without the logo.",
)
CENAS = [14, 9, 10, 13, 11, 12, 15, 16]
SOBRE_CENAS = (
    "Rivais e lances das partidas, para quando a matéria é sobre o jogo em si.",
    "Rivals and moments from the matches, for when the article is about the game itself.",
)
SOBRE_LOGO = (
    "Desenhada à mão: letras claras e manchadas, com a bola do pebolim suja de sangue no lugar do O.",
    "Drawn by hand: pale, stained letters, with the bloodied foosball in place of the O.",
)
REGRAS_LOGO = [
    ("Em fundo escuro, use a pintada. Em fundo claro, a escura.",
     "On dark backgrounds, use the painted version. On light ones, use the dark version."),
    ("Em impressão de uma cor ou em tamanho muito pequeno, use a branca ou a escura.",
     "In one-color printing or at very small sizes, use the white or the dark version."),
    ("Deixe em volta dela um respiro do tamanho da bola.",
     "Keep clear space around it the size of the ball."),
    ("Não estique, não gire, não troque as cores e não ponha efeito por cima.",
     "Don't stretch it, rotate it, recolor it or put effects on top."),
    ("No texto, o nome se escreve em maiúsculas e com espaço: ROD HAND.",
     "In text, the name is written in capitals, with a space: ROD HAND."),
]
CORES = [
    ("020202", "Breu", "Pitch black"), ("DCD9E1", "Osso da logo", "Logo bone"), ("70343A", "Sangue da logo", "Logo blood"),
    ("8B1A01", "Parede do bar", "Bar wall"), ("A60501", "Céu do inferno", "Hell sky"), ("622103", "Madeira da mesa", "Table wood"),
    ("FED101", "Amarelo do bar", "Bar yellow"), ("FDF8D5", "Luz do poste", "Streetlight"), ("3D712A", "Feltro aceso", "Lit felt"),
    ("164F11", "Feltro", "Felt"), ("420655", "Céu roxo", "Purple sky"), ("02031F", "Noite", "Night"),
]
FONTES = (
    "A interface do jogo usa Barlow Condensed, Oswald e Tinos, e esta página usa Barlow. Todas têm licença SIL Open Font "
    "License 1.1. As letras da logo são desenhadas: não existe uma fonte igual.",
    "The game's interface uses Barlow Condensed, Oswald and Tinos, and this page uses Barlow. All are under the SIL Open "
    "Font License 1.1. The letters in the logo are drawn: there is no matching font.",
)

# ------------------------------------------------------------------ imprensa e criadores
USO = [
    (("Pode usar", "Free to use"),
     ("As capturas, os clipes, a logo, as key arts e os textos são livres para matérias, análises, vídeos, transmissões e outras "
      "divulgações do ROD HAND. Só não podem ser vendidos, usados em outro produto nem alterados de um jeito que engane "
      "sobre o jogo.",
      "The screenshots, clips, logo, key art and texts are free to use in articles, reviews, videos, streams and other coverage of "
      "ROD HAND. They just can't be sold, used in another product or altered in a way that misrepresents the game.")),
    (("Trailer, clipes e build", "Trailer, clips and build"), None),  # é o SOBRE_TRAILER
    (("Como citar", "How to credit"),
     ("Nome do jogo: **ROD HAND**. Crédito das imagens: **CaduceusJ / ACTSAN Games**.",
      "Name of the game: **ROD HAND**. Image credit: **CaduceusJ / ACTSAN Games**.")),
    (("Avisos de conteúdo", "Content warnings"),
     ("Sangue, corpos feridos, álcool e cigarro. As capturas do inferno e da madrugada são as mais fortes.",
      "Blood, wounded bodies, alcohol and smoking. The hell and small-hours screenshots are the strongest.")),
    (("O fim da história", "The ending"),
     ("Se você jogou uma build, deixe o fim da história fora da matéria ou do vídeo até o lançamento. Ele é de quem joga.",
      "If you played a build, please leave the end of the story out of your article or video until release. It belongs to "
      "the players.")),
    (("Música", "Music"),
     ("A trilha é original, composta por CaduceusJ.", "The soundtrack is original, composed by CaduceusJ.")),
]
CHAMADA_STEAM = (
    "Coloque o jogo na lista de desejos, e a Steam avisa quando ele sair.",
    "Add the game to your wishlist, and Steam will let you know when it comes out.",
)
SOBRE_TRAILER = (
    "O trailer de gameplay, de 1 minuto, vem no press kit. O outro, de 4min22 e narrado em inglês, está na "
    "[página da Steam]({link}). Para receber o arquivo dele, outros clipes ou uma build, escreva para " + EMAIL + ".",
    "The 1-minute gameplay trailer comes with the press kit. The other one, 4:22 and narrated in English, is on the "
    "[Steam page]({link}). To get its file, more clips or a build, write to " + EMAIL + ".",
)

# ------------------------------------------------------------------ gente
HISTORIA = (
    "ROD HAND começou em agosto de 2026 como um protótipo de pebolim: uma mesa, a física da bola, o controle das hastes e "
    "um rival de computador. Em volta da mesa cresceu o Bar Ponto Final, um botequim brasileiro de 2002 montado peça por "
    "peça, depois a rua de casario colorido e, por fim, a noite inteira.",
    "ROD HAND started in August 2026 as a foosball prototype: one table, the ball physics, the rod controls and a computer "
    "opponent. Bar Ponto Final grew around that table, a Brazilian corner bar from 2002 built piece by piece, then the "
    "street of colorful row houses and, finally, the whole night.",
)
EQUIPE = [
    ("CaduceusJ", ("Designer, programador e músico", "Designer, programmer and musician"),
     ("Desenvolvedor independente brasileiro. O jogo junta duas coisas que todo brasileiro reconhece, o pebolim de bar e a "
      "madrugada de boteco, com o terror psicológico em primeira pessoa.",
      "Independent developer from Brazil. The game brings together two things every Brazilian knows, bar foosball and the "
      "small hours at a corner bar, with first-person psychological horror.")),
    ("Ivy", ("Modelos 3D", "3D models"),
     ("Modelagem 3D geral do jogo.", "General 3D modeling for the game.")),
    ("ACTSAN Games", ("Publicadora", "Publisher"),
     ("Publica o jogo no PC, pela Steam.", "Publishing the game on PC, through Steam.")),
]
CONTATO = (
    "Imprensa, criadores de conteúdo de terror e parceiros de divulgação: peça uma build, clipes ou uma conversa.",
    "Press, horror content creators and marketing partners: ask for a build, clips or a conversation.",
)

# Os créditos que o jogo mostra na tela de créditos, copiados sem mudança.
TERCEIROS = [
    '"Dirty Plastic Chairs & Tables (For Unity)" (https://skfb.ly/oOsNQ) by CHEESE ARG 3D — CC BY 4.0 (creativecommons.org/licenses/by/4.0)',
    '"Characters_psx" (https://skfb.ly/pDKMG) by Elbolillo — CC BY 4.0 (creativecommons.org/licenses/by/4.0)',
    '"Bath & Hygiene" (https://sketchfab.com/3d-models/bath-hygiene-208f434fab0f4d918afd4dc1e27ed9ac) by Elbolillo — CC BY 4.0 (creativecommons.org/licenses/by/4.0)',
    '"PSX Dog" (https://mcsteeg.itch.io/psx-dog) by McSteeg',
    '"PSX Skull" (https://starkcrafts.itch.io/psx-skull) by Stark Crafts',
]
TERCEIROS_FIM = (
    "Rijusans — GGBotNet (OFL 1.1) · Input Prompts — Kenney (CC0) · animações — Mixamo (Adobe)",
    "Rijusans — GGBotNet (OFL 1.1) · Input Prompts — Kenney (CC0) · animations — Mixamo (Adobe)",
)

NOVIDADES = [
    (("2 de janeiro de 2027", "January 2, 2027"),
     ("Novas capturas do inferno, com o Homem de Preto debaixo do eclipse, e uma key art da mesma cena. As telas JOGAR e de "
      "dificuldade foram trocadas pelas atuais. 61 capturas ao todo.",
      "New screenshots from hell, with the Man in Black under the eclipse, and key art from the same scene. The PLAY and "
      "difficulty screens were swapped for the current ones. 61 screenshots in total.")),
    (("27 de dezembro de 2026", "December 27, 2026"),
     ("Link da página na Steam, trailer de gameplay para baixar e clipes novos. Logo nova. Key arts, cápsulas e peças para redes "
      "refeitas dentro do jogo, com a luz dele. 57 capturas, incluindo as da Steam. Página em inglês com endereço próprio.",
      "Link to the Steam page, gameplay trailer to download and new clips. New logo. Key art, capsules and social media art "
      "redone inside the game, with its own lighting. 57 screenshots, including the Steam ones. An English page with its own "
      "address.")),
    (("16 de dezembro de 2026", "December 16, 2026"),
     ("Chaveamento, Encruzilhada Infinita e a semifinal do Brasil Direct 2027 entram no kit.",
      "The tournament, the Endless Crossroads and the Brasil Direct 2027 semifinal join the kit.")),
]
