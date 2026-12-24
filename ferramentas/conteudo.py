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
ATUALIZADO = ("23 de dezembro de 2026", "December 23, 2026")
ATUALIZADO_ISO = "2026-12-23"

# Quando houver, preencha e gere de novo.
LINK_TRAILER = ""  # ex.: "https://www.youtube.com/watch?v=..."  O trailer entra na capa, na seção de clipes e no lugar do "peça por e-mail".
LINK_STEAM = ""    # ex.: "https://store.steampowered.com/app/..."  Entra na capa e na ficha técnica.

# ------------------------------------------------------------------ textos para colar
FRASE = (
    "Terror psicológico numa mesa de pebolim. Às 3:33, a partida desce ao inferno.",
    "Psychological horror on a foosball table. At 3:33 a.m., the match goes down to hell.",
)
NOTICIA = (
    "ROD HAND é um jogo de terror em primeira pessoa que se passa em uma noite, num bar de bairro, em 2002. "
    "As lutas são partidas de pebolim. É feito no Brasil por CaduceusJ, com modelos 3D de Ivy, e sai pela "
    "ACTSAN Games para PC.",
    "ROD HAND is a first-person horror game set over one night in a neighborhood bar in Brazil, in 2002. "
    "The fights are foosball matches. It's made in Brazil by CaduceusJ, with 3D models by Ivy, and ACTSAN Games "
    "is publishing it on PC.",
)
# A mesma da página da Steam (limite de 300 caracteres). Mudou lá, mude aqui.
CURTA = (
    "Madrugada de 2002, num botequim de bairro. O campeão de pebolim da casa aceita jogar contra um homem de preto "
    "que sabe o nome de batismo dele, e o adversário de verdade ainda nem chegou. Terror psicológico em primeira "
    "pessoa, jogado numa mesa de pebolim.",
    "Brazil, 2002, late at night in a neighborhood bar. The bar's foosball champion agrees to play a man in black "
    "who knows his given name, and the real opponent hasn't even arrived yet. First-person psychological horror, "
    "played on a foosball table.",
)
COMPLETA = (
    [
        "Uma noite de 2002 no Bar Ponto Final. A TV passa a reprise da final da Copa, e você é o Mão de Haste, "
        "campeão de pebolim da casa no ano anterior. Anda pelo bar, conversa com os fregueses, toma cerveja e fuma "
        "por conta, e aceita os desafios na mesa do canto. A noite avança, e o bar, claro e colorido, fica mais "
        "estranho a cada hora: a TV vira chuvisco, a rua esvazia e a luz esfria e falha. De madrugada, um homem de "
        "preto senta na mesa do meio e oferece uma partida. Ele sabe o seu nome de batismo.",
        "Metade do jogo é pebolim normal, com física de verdade: a bola nunca gruda no pé do boneco, e você corre as "
        "hastes, domina, arma o chute, passa de lado e gira a manopla. A outra metade é com poderes. Uma caixa de aço "
        "surge sobre as hastes e traz gelo do isopor, gole pro santo, o saco do homem do saco e a bola em chamas. "
        "Os lances de perigo ficam em câmera lenta, e não há placar na tela: os gols ficam nas bolinhas do varal da mesa.",
        "Às 3:33, a partida desce ao inferno. Lá, você enfrenta uma criatura encapuzada de quatro braços, que joga com "
        "as quatro hastes de uma vez e tem gente no lugar dos bonecos.",
        "Terminar a história abre mais dois modos. O chaveamento é um campeonato de oito personagens, com a chave "
        "pregada na parede do bar e uma arena para cada fase. A Encruzilhada Infinita é uma caminhada roguelike: três "
        "ruas e três rivais por encruzilhada, partidas a 3 gols e um chefe a cada cinco, até você perder. E a mesa "
        "também recebe dois jogadores, na mesma tela.",
    ],
    [
        "One night in 2002 at Bar Ponto Final. The TV is showing a rerun of the World Cup final, and you are Rod Hand, "
        "the bar's foosball champion from the year before. You walk around the bar, talk to the regulars, drink beer "
        "and smoke on your tab, and take on challenges at the table in the corner. As the night goes on, the bright, "
        "colorful bar gets stranger every hour: the TV turns to static, the street empties out, and the lights go cold "
        "and start to flicker. Late at night, a man in black sits down at the middle table and offers you a match. "
        "He knows your given name.",
        "Half of the game is plain foosball with real physics: the ball never snaps to a player's foot, and you slide "
        "the rods, trap the ball, wind up the shot, pass it sideways and spin the handle. The other half has powers. "
        "A steel box appears over the rods and brings ice from the cooler, a sip for the saint, the Bogeyman's sack "
        "and a ball on fire. Dangerous plays drop into slow motion, and there is no score on screen: goals are counted "
        "on the beads of the table's scoring wire.",
        "At 3:33 a.m., the match goes down to hell. There you face a hooded, four-armed creature that plays all four of "
        "its rods at once, with people where the plastic players should be.",
        "Finishing the story opens two more modes. The tournament is an eight-character championship, with the bracket "
        "pinned to the bar wall and an arena for each round. The Endless Crossroads is a roguelike walk: three roads and "
        "three rivals at every crossroads, matches to 3 goals and a boss every five, until you lose. And the table also "
        "takes two players, on the same screen.",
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
     ("A anunciar. O jogo fica pronto em dezembro de 2026", "To be announced. The game will be complete in December 2026")),
    (("Preço previsto", "Expected price"), ("R$ 15 no Brasil, US$ 4 lá fora", "US$ 4, and R$ 15 in Brazil")),
    (("Jogadores", "Players"),
     ("1, ou 2 na mesma tela. Online nos planos, sem data", "1, or 2 on the same screen. Online play is planned, with no date")),
    (("Duração", "Length"),
     ("Cerca de 1 hora e 20 minutos de história. Uma partida a 7 gols dura uns 3 minutos",
      "About 1 hour 20 minutes of story. A first-to-7 match takes about 3 minutes")),
    (("Controles", "Controls"),
     ("Teclado e mouse, Xbox, PlayStation e Switch, com os ícones certos na tela",
      "Keyboard and mouse, Xbox, PlayStation and Switch controllers, with matching button prompts")),
    (("Idiomas", "Languages"),
     ("Português do Brasil e inglês, em textos e interface", "English and Brazilian Portuguese, text and interface")),
    (("Motor", "Engine"), ("Godot 4.7", "Godot 4.7")),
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
    ("Português e inglês", "English and Portuguese"),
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
      "homem do saco.",
      "Six powers and five attacks come out of a steel box: a frozen rod, a ball on fire, a bony hand, the Bogeyman's sack.")),
    (("Dois modos depois da história", "Two modes after the story"),
     ("Um campeonato de oito personagens, com a chave pregada na parede, e a Encruzilhada Infinita, uma caminhada "
      "roguelike que vai até você perder.",
      "An eight-character tournament, with the bracket pinned to the wall, and the Endless Crossroads, a roguelike walk "
      "that goes on until you lose.")),
    (("Dois jogadores, uma tela", "Two players, one screen"),
     ("1 contra 1 na mesma mesa, com personagem, arena, gols e poderes à escolha.",
      "1 vs 1 at the same table, with your choice of character, arena, goals and powers.")),
    (("Cara de PS1, som próprio", "PS1 looks, its own sound"),
     ("Filtro de tela com pontilhado, poucas cores e grão de filme. Trilha original, com sons gravados de mesa e de bola.",
      "A screen filter with dithering, a short palette and film grain. An original soundtrack, with recorded table and "
      "ball sounds.")),
]

# ------------------------------------------------------------------ capturas
# (arquivo, legenda, descrição da imagem para quem não a vê)
CAPTURAS = [
    ("rod_hand_screenshot_01_first_person_match.png",
     ("Uma partida em primeira pessoa no Ponto Final", "A first-person match at Ponto Final"),
     ("Mesa de pebolim vista por quem joga. Do outro lado, um homem de camisa preta segura as hastes; atrás dele, uma "
      "parede vermelha com a bandeira do Brasil, uma faixa e uma TV.",
      "A foosball table seen by the player. Across it, a man in a black shirt holds the rods; behind him, a red wall with "
      "the Brazilian flag, a banner and a TV.")),
    ("rod_hand_screenshot_02_inside_the_bar.png",
     ("O Bar Ponto Final por dentro", "Inside Bar Ponto Final"),
     ("Salão de bar com paredes vermelhas e azulejo, bandeirinhas no teto, mesas amarelas de plástico e uma mesa de "
      "pebolim à frente.",
      "A bar with red walls and patterned tiles, bunting on the ceiling, yellow plastic tables and a foosball table up front.")),
    ("rod_hand_screenshot_03_bar_front_at_night.png",
     ("A fachada, de noite", "The bar front at night"),
     ("Fachada do bar com toldo listrado. À direita, um poste ilumina a rua de pedra e um orelhão.",
      "The bar front with a striped awning. To the right, a streetlight falls on the cobbled street and a payphone.")),
    ("rod_hand_screenshot_04_cigarette_on_the_sidewalk.png",
     ("Um cigarro na calçada, de frente para o bar", "A cigarette on the sidewalk, facing the bar"),
     ("Em primeiro plano, a mão do jogador segura um cigarro aceso. Ao fundo, o bar aberto e o casario iluminado.",
      "In the foreground, the player's hand holds a lit cigarette. Behind it, the open bar and the row houses.")),
    ("rod_hand_screenshot_05_goal_on_the_felt.png",
     ("Sem placar na tela: o gol vem carimbado no feltro", "No score on screen: the goal is stamped on the felt"),
     ("A palavra GOL carimbada em branco no meio do campo de pebolim.",
      "The word GOL, goal in Portuguese, stamped in white on the middle of the foosball field.")),
    ("rod_hand_screenshot_06_corner_table.png",
     ("Damião, um dos fregueses, na mesa do canto", "Damião, one of the regulars, at the corner table"),
     ("Um homem curvado sobre a mesa de pebolim, vista na diagonal, com a rua de noite ao fundo.",
      "A man leaning over the foosball table, seen from the corner, with the street at night behind him.")),
    ("rod_hand_screenshot_07_ball_on_fire.png",
     ("Fogo na bola: por seis segundos, ninguém segura", "Ball on fire: for six seconds, nobody can hold it"),
     ("Uma bola em chamas cruza o meio do campo. Num canto da mesa, uma caixa de aço guarda o próximo poder.",
      "A ball in flames crosses midfield. In a corner of the table, a steel box holds the next power.")),
    ("rod_hand_screenshot_08_following_the_soul.png",
     ("A rua vazia, e uma alma para seguir", "The empty street, and a soul to follow"),
     ("Uma figura branca e translúcida no meio de uma rua escura, entre casas fechadas.",
      "A white, translucent figure in the middle of a dark street, between shuttered houses.")),
    ("rod_hand_screenshot_09_red_hot_chains.png",
     ("Correntes em brasa tomam o bar", "Red-hot chains take over the bar"),
     ("Correntes enormes, vermelhas de calor, atravessam o bar bem na frente da câmera.",
      "Huge chains, glowing red with heat, cut across the bar right in front of the camera.")),
    ("rod_hand_screenshot_10_the_table_in_hell.jpg",
     ("3:33. A mesa no inferno", "3:33 a.m. The table in hell"),
     ("Uma criatura encapuzada e enorme se debruça sobre a mesa de pebolim. Atrás dela, um eclipse vermelho.",
      "A huge hooded creature leans over the foosball table. Behind it, a red eclipse.")),
    ("rod_hand_screenshot_11_claw_at_the_crossroads.png",
     ("Encruzilhada Infinita: a garra vem buscar o rival que perdeu", "Endless Crossroads: the claw comes for the rival who lost"),
     ("Uma garra gigante se fecha sobre um homem ajoelhado numa poça vermelha. Uma fileira de postes acesos vai até o horizonte.",
      "A giant claw closes over a man kneeling in a red pool. A row of lit streetlights runs to the horizon.")),
    ("rod_hand_screenshot_12_tournament_at_the_bar.jpg",
     ("O campeonato, com a chave pregada na parede", "The tournament, with the bracket pinned to the wall"),
     ("Folha do 2º Campeonato de Pebolim na parede vermelha, com um círculo de caneta. Ao lado, Seu Bira joga na mesa.",
      "The sheet of the 2nd Foosball Championship on the red wall, with a pen circle. Beside it, Mr. Bira plays at the table.")),
]

# As outras, por assunto. (nome do grupo, [(arquivo, legenda)])
MAIS_CAPTURAS = [
    (("O bar e a rua", "The bar and the street"), [
        ("rod_hand_bar_street.png", ("A rua de casario colorido, com um carro parado", "The street of colorful row houses, with a parked car")),
        ("rod_hand_bar_payphone.jpg", ("O orelhão da rua, debaixo do poste", "The payphone on the street, under the streetlight")),
        ("rod_hand_bar_corner.png", ("A esquina do bar, com o toldo listrado", "The corner of the bar, with its striped awning")),
        ("rod_hand_bar_table_and_rival.jpg", ("A mesa, com um rival à espera do outro lado", "The table, with a rival waiting on the other side")),
        ("rod_hand_bar_counter.png", ("Seu Bira no balcão", "Mr. Bira at the counter")),
        ("rod_hand_bar_felt_level.png", ("Rente ao feltro, com a bola em jogo", "Down at felt level, with the ball in play")),
    ]),
    (("A madrugada", "The small hours"), [
        ("rod_hand_night_soul_at_the_door.png", ("Uma alma na porta do bar vazio", "A soul at the door of the empty bar")),
        ("rod_hand_night_soul_under_the_streetlight.png", ("Do outro lado da rua, debaixo do poste", "Across the street, under the streetlight")),
        ("rod_hand_night_echo_at_the_table.png", ("Um eco sentado à mesa", "An echo sitting at a table")),
        ("rod_hand_night_stain_on_the_wall.png", ("A mancha debaixo da bandeira", "The stain under the flag")),
        ("rod_hand_night_dona_maria.png", ("Dona Maria mostra o pano", "Mrs. Maria holds up the cloth")),
    ]),
    (("Partidas com poderes", "Power matches"), [
        ("rod_hand_powers_steel_box.png", ("A caixa de aço: encoste um boneco nela e o poder é seu", "The steel box: touch it with a player and the power is yours")),
        ("rod_hand_powers_frozen_rod.png", ("A haste do rival, congelada", "The rival's rod, frozen solid")),
        ("rod_hand_powers_bony_hand.png", ("A mão de osso sobe do feltro para devolver a bola", "A bony hand rises from the felt to give the ball back")),
        ("rod_hand_powers_bogeyman_sack.png", ("O saco do homem do saco sobe da mesa", "The Bogeyman's sack rises from the table")),
        ("rod_hand_powers_stolen_rod.png", ("A haste do rival, agora na cor de quem joga", "The rival's rod, now in the player's color")),
        ("rod_hand_powers_rusted_rods.png", ("As hastes do rival, enferrujadas", "The rival's rods, rusted over")),
        ("rod_hand_powers_boxes_in_hell.jpg", ("As caixas de poder na mesa do inferno", "Power boxes on the table in hell")),
        ("rod_hand_powers_fireball_plate.jpg", ("A placa de FOGO NA BOLA!", "The FIREBALL! plate, in the Portuguese version")),
    ]),
    (("Chaveamento e multijogador", "Tournament and multiplayer"), [
        ("rod_hand_tournament_setup.jpg", ("O preparo, com os personagens em tampinhas de garrafa", "The setup, with the characters on bottle caps")),
        ("rod_hand_tournament_bracket_sheet.jpg", ("A chave preenchida a caneta: quem perder paga a rodada", "The bracket, filled in by pen: the loser buys the round")),
        ("rod_hand_tournament_bus_station.jpg", ("Quartas de final na rodoviária", "Quarterfinal at the bus station")),
        ("rod_hand_tournament_slaughterhouse.jpg", ("Semifinal no abatedouro do pesadelo", "Semifinal at the nightmare slaughterhouse")),
        ("rod_hand_tournament_final_billboard.jpg", ("Final na encruzilhada do inferno, anunciada num outdoor", "The final at the crossroads of hell, announced on a billboard")),
        ("rod_hand_tournament_champion.jpg", ("Seu Bira ergue a taça", "Mr. Bira lifts the trophy")),
        ("rod_hand_modes_four_modes.jpg", ("Uma peça no balcão para cada modo", "One piece on the counter for each mode")),
        ("rod_hand_modes_local_1v1.jpg", ("1 contra 1: personagem, arena, gols e poderes", "1 vs 1: character, arena, goals and powers")),
    ]),
    (("Encruzilhada Infinita", "Endless Crossroads"), [
        ("rod_hand_crossroads_three_roads.jpg", ("Três ruas, três rivais, três prêmios", "Three roads, three rivals, three prizes")),
        ("rod_hand_crossroads_table.png", ("A mesa no meio da encruzilhada", "The table in the middle of the crossroads")),
        ("rod_hand_crossroads_claw_from_the_portal.jpg", ("A partida acaba, e o chão se abre", "The match ends, and the ground opens")),
        ("rod_hand_crossroads_claw_takes_the_rival.png", ("A garra leva o rival que perdeu", "The claw takes the rival who lost")),
        ("rod_hand_crossroads_prize.jpg", ("O prêmio: três à mostra, leve um", "The prize: three on display, take one")),
        ("rod_hand_crossroads_trading_altar.jpg", ("O altar das trocas", "The trading altar")),
        ("rod_hand_crossroads_boss_pair.jpg", ("Partida de chefe contra uma dupla", "A boss match against a pair")),
    ]),
]
SOBRE_CAPTURAS = (
    "Tiradas do jogo em novembro e dezembro de 2026, com o filtro de tela do próprio jogo e sem marca d'água. "
    "O jogo ainda está em desenvolvimento.",
    "Taken from the game in November and December 2026, with the game's own screen filter and no watermark. "
    "The game is still in development.",
)

# ------------------------------------------------------------------ clipes
# Os clipes ficam em 04_trailers_and_gifs/clipes.json, preenchido por cortar_clipes.py e animar_key_art.py.
SOBRE_CLIPES = (
    "Curtos, em loop e prontos para postar. Todo GIF tem menos de 10 MB. O que saiu do jogo traz o mês da gravação, "
    "porque ele ainda está em desenvolvimento.",
    "Short, looping and ready to post. Every GIF is under 10 MB. Anything recorded from the game shows the month, because "
    "it is still in development.",
)
NOTA_JOGO = ("Gravado do jogo em {mes}", "Recorded from the game in {mes}")
NOTA_ARTE = ("Arte animada, não é cena do jogo", "Animated artwork, not gameplay")
MESES = ("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(),
         "January February March April May June July August September October November December".split())

# ------------------------------------------------------------------ poderes
# (nome em português, nome em inglês, placa, efeito)
PODERES = [
    ("DEVOLVE!", "GIVE IT BACK!", "rod_hand_plate_give_it_back.jpg",
     ("Uma mão de osso pega a bola e a entrega no pé do seu boneco do meio.",
      "A bony hand takes the ball and hands it to your midfield player.")),
    ("É MINHA!", "MINE!", "rod_hand_plate_mine.jpg",
     ("A haste do rival mais perto da bola é sua por seis segundos.",
      "The rival's rod nearest the ball is yours for six seconds.")),
    ("CONGELA!", "FREEZE!", "rod_hand_plate_freeze.jpg",
     ("O gelo do isopor trava uma haste do rival por quatro segundos.",
      "Ice from the cooler locks one of the rival's rods for four seconds.")),
    ("FECHA O GOL!", "SHUTOUT!", "rod_hand_plate_shutout.jpg",
     ("Um gole pro santo põe uma trave fantasma na boca do seu gol.",
      "A sip for the saint puts a ghost bar across your goal.")),
    ("HOMEM DO SACO!", "BOGEYMAN!", "rod_hand_plate_bogeyman.jpg",
     ("Um saco sobe da mesa e leva um boneco do rival por quinze segundos.",
      "A sack rises from the table and takes a rival player for fifteen seconds.")),
    ("PROTEGIDO!", "PROTECTED!", "rod_hand_plate_protected.jpg",
     ("O patuá fica de guarda e barra o próximo ataque.",
      "The charm stands guard and blocks the next attack.")),
]
ATAQUES = [
    ("TRAVA!", "LOCKED!", ("Uma haste do rival para de deslizar.", "One of the rival's rods stops sliding.")),
    ("ENFERRUJA!", "RUST!", ("Duas hastes do rival ficam lentas.", "Two of the rival's rods turn slow.")),
    ("CHUMBO!", "HEAVY!", ("O chute do rival sai fraco.", "The rival's kick comes out weak.")),
    ("FOGO NA BOLA!", "FIREBALL!", ("A bola pega fogo e ninguém segura.", "The ball catches fire and nobody can hold it.")),
    ("AO CONTRÁRIO!", "BACKWARDS!", ("As hastes do rival vão para o lado errado.", "The rival's rods go the wrong way.")),
]
SOBRE_PODERES = (
    "A caixa de aço nasce num ponto que nenhum boneco cobre. Quem desliza a haste até encostar nela leva o que tem "
    "dentro e escolhe a hora de usar. Quem está perdendo tira ataque com mais frequência.",
    "The steel box shows up at a spot no player covers. Slide a rod until it touches the box and you take what's inside, "
    "to use whenever you want. Whoever is losing draws attacks more often.",
)

# ------------------------------------------------------------------ modos
MODOS = [
    {
        "id": "modo-historia",
        "nome": ("História", "Story"),
        "fatos": [("1 jogador", "1 player"), ("Cerca de 1h20", "About 1h20"),
                  ("Quatro níveis, de “Jogo quase nunca” a “Mão de Haste”", "Four levels, from “I almost never play” to “Rod Hand”")],
        "texto": (
            ["Uma noite inteira, das 21:30 às 3:33, com o relógio da parede marcando a hora. Entre uma partida e outra, "
             "dá para andar pelo bar, puxar conversa, tomar cerveja e fumar na calçada. O progresso fica em três comandas, "
             "e o papel vai ficando mais surrado e manchado conforme a noite avança."],
            ["One whole night, from 9:30 p.m. to 3:33 a.m., with the clock on the wall keeping the hour. Between matches, "
             "you can walk around the bar, strike up a conversation, have a beer and smoke on the sidewalk. Progress is kept "
             "on three bar tabs, and the paper gets more worn and stained as the night goes on."]),
        "fotos": ["rod_hand_screenshot_02_inside_the_bar.png", "rod_hand_night_dona_maria.png", "rod_hand_night_soul_at_the_door.png"],
    },
    {
        "id": "modo-chaveamento",
        "nome": ("Chaveamento", "Tournament"),
        "fatos": [("8 personagens", "8 characters"), ("Quartas, semifinal e final", "Quarterfinals, semifinal and final"),
                  ("De 1 a 10 gols", "1 to 10 goals"), ("Abre depois da história", "Opens after the story")],
        "texto": (
            ["O 2º Campeonato de Pebolim do Ponto Final: oito personagens, mata-mata, contra o computador. O seu lugar na "
             "chave é sorteado, e o nível sobe um degrau a cada fase. A folha fica pregada na parede do bar, preenchida a "
             "caneta, com um aviso no rodapé: quem perder paga a rodada.",
             "Cada fase tem a sua arena. As quartas são na rodoviária ou no próprio bar; a semifinal, no abatedouro do "
             "pesadelo; a final, na encruzilhada do inferno, sob um outdoor de carne. E, para quem quer sofrer, existe a "
             "caixa diabólica, com ataques bem mais fortes que os outros."],
            ["Ponto Final's 2nd Foosball Championship: eight characters, single elimination, against the computer. Your spot "
             "in the bracket is drawn, and the level goes up a step each round. The sheet stays pinned to the bar wall, "
             "filled in by pen, with a note at the bottom: the loser buys the round.",
             "Each round has its own arena. The quarterfinals are at the bus station or at the bar itself; the semifinal, at "
             "the nightmare slaughterhouse; the final, at the crossroads of hell, under a billboard of flesh. And for those "
             "who want to suffer there is the devil box, with attacks far stronger than the rest."]),
        "fotos": ["rod_hand_tournament_bracket_sheet.jpg", "rod_hand_tournament_bus_station.jpg",
                  "rod_hand_tournament_slaughterhouse.jpg", "rod_hand_tournament_final_billboard.jpg",
                  "rod_hand_tournament_champion.jpg"],
    },
    {
        "id": "modo-encruzilhada",
        "nome": ("Encruzilhada Infinita", "Endless Crossroads"),
        "fatos": [("Roguelike, sem fim", "Roguelike, no end"), ("Partidas a 3 gols", "Matches to 3 goals"),
                  ("17 itens", "17 items"), ("Chefe a cada 5 encruzilhadas", "A boss every 5 crossroads"),
                  ("Abre depois da história", "Opens after the story")],
        "texto": (
            ["Uma estrada que só acaba quando você perde. A cada encruzilhada, três ruas: uma fácil, uma média e uma difícil, "
             "com o nome do rival e o prêmio pendurados na placa. Quanto pior a rua, melhor o prêmio. O rival que perde é levado "
             "por uma garra que sai do chão. Quando quem perde é você, a caminhada acaba, e só o recorde fica gravado.",
             "Você começa com dois poderes sorteados e nenhum cigarro, e joga com o próprio baralho. Vencer abre um cooler com "
             "poderes, melhorias e bebidas, e rende cigarros, que valem troco no altar das trocas, uma capelinha de beira de "
             "estrada. Mais adiante aparecem rivais corrompidos, duplas e, a cada cinco encruzilhadas, um chefe "
             "mais forte que o anterior."],
            ["A road that only ends when you lose. At every crossroads, three roads: one easy, one medium and one hard, with "
             "the rival's name and the prize hanging from the sign. The worse the road, the better the prize. A rival who loses "
             "is dragged away by a claw that comes out of the ground. When you lose, the walk is over, and only your record is "
             "saved.",
             "You start with two random powers and no cigarettes, and you play with your own deck. Winning opens a cooler with "
             "powers, upgrades and drinks, and pays cigarettes, which are good for trades at the altar, a little roadside "
             "chapel. Further on come corrupted rivals, pairs and, every five crossroads, a boss stronger than the last."]),
        "fotos": ["rod_hand_screenshot_11_claw_at_the_crossroads.png", "rod_hand_crossroads_three_roads.jpg",
                  "rod_hand_crossroads_table.png", "rod_hand_crossroads_trading_altar.jpg", "rod_hand_crossroads_boss_pair.jpg"],
    },
    {
        "id": "modo-local",
        "nome": ("1 contra 1 local", "Local 1 vs 1"),
        "fatos": [("2 jogadores, mesma tela", "2 players, same screen"), ("5, 7 ou 10 gols", "5, 7 or 10 goals"),
                  ("Poderes ligados ou não", "Powers on or off")],
        "texto": (
            ["Cada um com o seu aparelho: um controle, ou o teclado com o mouse. Os dois escolhem personagem, arena, gols e "
             "poderes. Três personagens vêm abertos, e terminar a história libera os outros cinco. O multijogador online, "
             "pela Steam, está nos planos, sem data."],
            ["Each player on their own device: a controller, or the keyboard with the mouse. Both pick character, arena, goals "
             "and powers. Three characters come unlocked, and finishing the story opens the other five. Online multiplayer "
             "through Steam is planned, with no date."]),
        "fotos": ["rod_hand_modes_local_1v1.jpg"],
    },
]

# ------------------------------------------------------------------ marca
SOBRE_KEYART = (
    "O Homem de Preto na cabeceira da mesa, com correntes de espinhos e os três bonecos da haste. É a imagem principal do "
    "jogo: use esta quando só couber uma.",
    "The Man in Black at the head of the table, with barbed chains and the three players on the rod. It is the game's main "
    "image: use this one when there is room for only one.",
)
SOBRE_LOGO = (
    "Letras recortadas em papel claro, machucadas e manchadas de sangue. No lugar do O, a bola do pebolim.",
    "Letters cut out of pale paper, bruised and stained with blood. In place of the O, the foosball ball.",
)
REGRAS_LOGO = [
    ("Prefira a versão pintada, sobre preto ou sobre um trecho escuro da imagem.",
     "Use the painted version whenever you can, on black or on a dark area of the image."),
    ("Em fundo claro, em impressão ou em tamanho muito pequeno, use a de uma cor.",
     "On light backgrounds, in print or at very small sizes, use the one-color version."),
    ("Deixe em volta dela um respiro do tamanho da bola.",
     "Keep clear space around it the size of the ball."),
    ("Não estique, não gire, não troque as cores e não ponha efeito por cima.",
     "Don't stretch it, rotate it, recolor it or put effects on top."),
    ("No texto, o nome se escreve em maiúsculas e com espaço: ROD HAND.",
     "In text, the name is written in capitals, with a space: ROD HAND."),
]
CORES = [  # medidas na logo pintada e na key art
    ("DDDAE1", "Papel", "Paper"), ("B5AEB9", "Papel na sombra", "Shaded paper"), ("8B879C", "Hematoma", "Bruise"),
    ("6F3338", "Sangue seco", "Dried blood"), ("010101", "Preto da sombra", "Shadow black"),
    ("48B515", "Boneco verde", "Green player"), ("BF800D", "Boneco amarelo", "Yellow player"),
    ("8B0B04", "Boneco vermelho", "Red player"), ("43692E", "Feltro", "Felt"), ("BC6E1D", "Madeira", "Wood"),
]
FONTES = (
    "A interface do jogo usa Barlow Condensed, Oswald e Tinos, e esta página usa Barlow. Todas têm licença SIL Open Font "
    "License 1.1. As letras da logo são pintadas: não existe uma fonte igual.",
    "The game's interface uses Barlow Condensed, Oswald and Tinos, and this page uses Barlow. All are under the SIL Open "
    "Font License 1.1. The letters in the logo are painted: there is no matching font.",
)

# ------------------------------------------------------------------ imprensa e criadores
USO = [
    (("Pode usar", "Free to use"),
     ("As capturas, os clipes, a logo, a key art e os textos são livres para matérias, análises, vídeos, transmissões e outras "
      "divulgações do ROD HAND. Só não podem ser vendidos, usados em outro produto nem alterados de um jeito que engane "
      "sobre o jogo.",
      "The screenshots, clips, logo, key art and texts are free to use in articles, reviews, videos, streams and other coverage of "
      "ROD HAND. They just can't be sold, used in another product or altered in a way that misrepresents the game.")),
    (("Trailer, clipes e build", "Trailer, clips and build"), None),  # escrito a partir de LINK_TRAILER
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
SEM_TRAILER = (
    f"O trailer ainda não tem link público. Para receber o trailer, clipes de jogo ou uma build, escreva para {EMAIL}.",
    f"The trailer has no public link yet. To get the trailer, gameplay clips or a build, write to {EMAIL}.",
)
COM_TRAILER = (
    "[Ver o trailer]({link}). Para receber o arquivo de vídeo, clipes de jogo ou uma build, escreva para " + EMAIL + ".",
    "[Watch the trailer]({link}). To get the video file, gameplay clips or a build, write to " + EMAIL + ".",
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
    "Imprensa, criadores de conteúdo de terror e parceiros de divulgação: peça a build, o trailer ou uma conversa.",
    "Press, horror content creators and marketing partners: ask for the build, the trailer or a conversation.",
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
    (("23 de dezembro de 2026", "December 23, 2026"),
     ("Logo nova, key art com a câmera inclinada, clipes e GIFs, cápsulas nos tamanhos atuais da Steam, miniaturas para "
      "vídeo, capturas novas da Encruzilhada Infinita e do chaveamento, pacotes em ZIP e página em inglês com endereço próprio.",
      "New logo, key art with a tilted camera, clips and GIFs, capsules in Steam's current sizes, video thumbnails, new "
      "Endless Crossroads and tournament screenshots, ZIP packages and an English page with its own address.")),
    (("16 de dezembro de 2026", "December 16, 2026"),
     ("Chaveamento, Encruzilhada Infinita e a semifinal do Brasil Direct 2027 entram no kit.",
      "The tournament, the Endless Crossroads and the Brasil Direct 2027 semifinal join the kit.")),
]
