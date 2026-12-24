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
     ("A anunciar. O jogo fica pronto em dezembro de 2026", "To be announced. The game will be complete in December 2026")),
    (("Preço previsto", "Expected price"), ("R$ 15 no Brasil, US$ 4 lá fora", "US$ 4, and R$ 15 in Brazil")),
    (("Modos", "Modes"),
     ("História, 1 contra 1 local, chaveamento e Encruzilhada Infinita (roguelike)",
      "Story, local 1v1, tournament and Endless Crossroads (roguelike)")),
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
        ("O Homem de Preto, do outro lado da mesa", "The Man in Black, across the table"),
        ("O Homem de Preto na mesa da encruzilhada, de noite, com gente no lugar dos bonecos.",
         "The Man in Black at the crossroads table at night, with people in place of the plastic players.")),
    2: (("gol_no_bar", "goal_at_the_bar"),
        ("Sem placar na tela: o gol vem carimbado no feltro", "No score on screen: a goal is stamped onto the felt"),
        ("Gol no Bar Ponto Final: o carimbo aparece no feltro, na frente do Seu Bira, e o Damião ri ao lado da mesa.",
         "A goal at Bar Ponto Final: the stamp shows up on the felt in front of Mr. Bira, and Damião laughs beside the "
         "table.")),
    3: (("tres_ruas", "three_roads"),
        ("As três ruas: rival, dificuldade e prêmio em cada placa", "The three roads: rival, difficulty and prize on each sign"),
        ("As três ruas de uma encruzilhada: cada placa traz o nome do rival, a dificuldade em caveiras e o prêmio "
          "pendurado.",
         "The three roads of a crossroads: each sign carries the rival's name, the difficulty in skulls and the prize "
         "hanging from it.")),
    4: (("a_garra_leva_o_rival", "claw_takes_the_rival"),
        ("A garra leva o rival que perdeu", "The claw takes the rival who lost"),
        ("Depois da vitória, uma garra gigante sai do chão e leva o Seu Bira.",
         "After the win, a giant claw bursts out of the ground and takes Mr. Bira.")),
    5: (("rodoviaria", "bus_station"),
        ("A rodoviária: o painel anuncia Cícero contra Damião", "The bus station: the board announces Cícero vs. Damião"),
        ("Partida na rodoviária: o painel troca os horários pelos nomes dos dois, Cícero e Damião, na plataforma 2.",
         "A match at the bus station: the departures board swaps the timetable for the two names, Cícero and Damião, on "
         "platform 2.")),
    6: (("seu_bira_debaixo_da_lua", "mr_bira_under_the_moon"),
        ("O Seu Bira na encruzilhada, debaixo da lua", "Mr. Bira at the crossroads, under the moon"),
        ("O Seu Bira na mesa da encruzilhada: céu roxo, lua cheia e os postes da estrada.",
         "Mr. Bira at the crossroads table: a purple sky, a full moon and the road's streetlights.")),
    8: (("escolha_do_poder", "choosing_a_power"),
        ("É MINHA!: uma haste do rival passa a jogar por você", "MINE!: one of the rival's rods plays for you"),
        ("A vitrine do prêmio: É MINHA! toma a haste do rival mais perto da bola, e ela joga por você.",
         "The prize showcase: MINE! takes the rival's rod closest to the ball, and it plays for you.")),
    9: (("campeonato_quartas", "tournament_quarterfinals"),
        ("Quartas de final decididas, todas por 1 a 0", "Quarterfinals settled, 1–0 each"),
        ("Fase concluída no chaveamento: as quartas de final decididas por 1 a 0, com o caminho do Cícero em laranja.",
         "Round cleared in the tournament: the quarterfinals settled 1–0, with Cícero's path in orange.")),
    10: (("plateia_no_bar", "audience_at_the_bar"),
        ("Partida com plateia: a Dona Maria e o Sebastião assistem", "A match with an audience: Mrs. Maria and Sebastião watch"),
        ("O Homem de Preto joga no bar, com a Dona Maria e o Sebastião de plateia.",
         "The Man in Black plays at the bar, with Mrs. Maria and Sebastião watching.")),
    11: (("bola_em_chamas", "ball_on_fire"),
        ("FOGO NA BOLA!: as hastes do rival não seguram a bola", "FIREBALL!: the rival's rods can't hold the ball"),
        ("1 contra 1 no bar, com poderes: a bola pega fogo, e as hastes do rival não conseguem segurá-la.",
         "1v1 at the bar, with powers: the ball catches fire, and the rival's rods can't hold it.")),
    12: (("o_gol_vira_boca", "goal_turns_into_a_mouth"),
        ("BOCA!, da caixa diabólica: o gol do rival vira uma boca", "MOUTH!, from the Devil's Box: the rival's goal becomes a mouth"),
        ("BOCA!, o poder mais raro da caixa diabólica, na Encruzilhada Infinita: por uns segundos, o gol do rival vira uma "
          "boca com dentes, bem mais larga.",
         "MOUTH!, the rarest power in the Devil's Box, in the Endless Crossroads: for a few seconds, the rival's goal "
         "turns into a toothed mouth, much wider than before.")),
    13: (("arena_do_pesadelo", "nightmare_arena"),
        ("O pesadelo, arena da semifinal", "The nightmare, the semifinal arena"),
        ("A arena do pesadelo, onde se joga a semifinal do chaveamento: um abatedouro escuro, com uma lâmpada nua sobre a "
          "mesa.",
         "The nightmare arena, where the tournament's semifinal is played: a dark slaughterhouse with a bare bulb over the "
         "table.")),
    14: (("bola_gigante", "giant_ball"),
        ("No pesadelo, uma bola gigante no corredor", "In the nightmare, a giant ball in the corridor"),
        ("No pesadelo, o jogador atravessa um corredor enquanto uma bola de pebolim gigante vai e volta.",
         "In the nightmare, you cross a corridor while a giant foosball rolls back and forth.")),
    15: (("dupla_de_rivais", "pair_of_rivals"),
        ("Rivais em dupla: um na defesa, outro no ataque", "Rivals in pairs: one on defense, one on attack"),
        ("Uma dupla da Encruzilhada Infinita: o Damião e o Cícero dividem as hastes, um na defesa e o outro no ataque.",
         "A pair from the Endless Crossroads: Damião and Cícero split the rods, one on defense and the other on attack.")),
    16: (("chefes_em_dupla", "boss_pair"),
        ("Um chefe em dupla: o Homem de Preto e a Dona Maria", "A boss pair: the Man in Black and Mrs. Maria"),
        ("Um dos chefes da Encruzilhada Infinita vem em dupla: o Homem de Preto e a Dona Maria, sob o eclipse.",
         "One of the Endless Crossroads' bosses comes as a pair: the Man in Black and Mrs. Maria, under the eclipse.")),
    17: (("rival_encapuzado", "hooded_rival"),
        ("O rival encapuzado joga com as quatro hastes", "The hooded rival plays all four rods"),
        ("Um dos chefes da Encruzilhada Infinita: o rival encapuzado joga com as quatro hastes ao mesmo tempo, na chuva, "
          "sob o eclipse.",
         "One of the Endless Crossroads' bosses: the hooded rival plays all four rods at the same time, in the rain, under "
         "the eclipse.")),
    18: (("cigarro_no_meio_da_partida", "mid_match_cigarette"),
        ("Um cigarro no meio da partida tira um ponto do rival", "A cigarette mid-match takes a point off the rival"),
        ("Na Encruzilhada Infinita, um cigarro aceso no meio da partida tira um ponto do rival, uma vez por partida.",
         "In the Endless Crossroads, a cigarette lit in the middle of the match takes a point off the rival, once per "
         "match.")),
    19: (("cooler_do_premio", "prize_cooler"),
        ("O cooler do prêmio, aberto", "The prize cooler, open"),
        ("O cooler do prêmio se abre, os itens saltam para fora, e o jogador leva um deles.",
         "The prize cooler opens, the items leap out, and you take one of them.")),
    20: (("escolha_do_premio", "choosing_a_prize"),
        ("AO CONTRÁRIO!: as hastes do rival andam trocadas", "BACKWARDS!: the rival's rods move the wrong way"),
        ("Três opções na vitrine do prêmio: AO CONTRÁRIO! faz as hastes do rival andarem para o lado errado por um tempo.",
         "Three options in the prize showcase: BACKWARDS! makes the rival's rods move the wrong way for a while.")),
    21: (("altar_das_trocas", "trading_altar"),
        ("O altar das trocas: cinco cigarros por uma garrafa de amargo", "The trading altar: five cigarettes for a bottle of bitters"),
        ("O altar das trocas: deixe cinco cigarros e leve uma garrafa de amargo, que anula o primeiro ataque do rival em "
          "cada partida.",
         "The trading altar: leave five cigarettes and take a bottle of bitters, which cancels the rival's first attack in "
         "every match.")),
    22: (("caixa_de_aco", "steel_box"),
        ("A caixa de aço: o boneco que encosta nela leva o poder", "The steel box: the player that touches it takes the power"),
        ("A caixa de aço com o ponto de interrogação, de perto, na chuva: o boneco que encosta nela leva o poder.",
         "The steel box with the question mark, up close, in the rain: the foosball player that touches it takes the "
         "power.")),
    23: (("matagal_na_chuva", "scrubland_in_the_rain"),
        ("O Cícero e a Dona Maria, no matagal, debaixo de chuva", "Cícero and Mrs. Maria, out in the scrub, in the rain"),
        ("O Cícero e a Dona Maria em dupla, numa encruzilhada cercada de mato, debaixo de chuva.",
         "Cícero and Mrs. Maria as a pair, at a crossroads surrounded by scrub, in the rain.")),
    24: (("inferno_na_chuva", "hell_in_the_rain"),
        ("O Sebastião no inferno, debaixo de chuva", "Sebastião in hell, in the rain"),
        ("O Sebastião na encruzilhada do inferno: eclipse, céu vermelho e chuva.",
         "Sebastião at the crossroads in hell: an eclipse, a red sky and rain.")),
    25: (("poder_congela", "freeze_power"),
        ("CONGELA!: na primeira vez, cada poder chega com a sua placa", "FREEZE!: the first time, each power arrives with its sign"),
        ("A placa do CONGELA! voa até a tela: na primeira vez em que cada poder é usado, o desenho e o grito dele aparecem "
          "assim.",
         "The FREEZE! sign flies onto the screen: the first time each power is used, its drawing and its cry show up like "
         "this.")),
    26: (("haste_congelada", "frozen_rod"),
        ("A haste do rival, congelada", "The rival's rod, frozen"),
        ("A haste do rival congelada: por quatro segundos, ela não desliza nem chuta.",
         "The rival's rod, frozen: for four seconds, it neither slides nor kicks.")),
    27: (("poder_homem_do_saco", "bogeyman_power"),
        ("HOMEM DO SACO!: um boneco do rival some por um tempo", "BOGEYMAN!: one of the rival's players is gone for a while"),
        ("HOMEM DO SACO! contra o rival encapuzado: o saco leva um dos bonecos e só o devolve depois de um tempo.",
         "BOGEYMAN! against the hooded rival: the sack takes one of his foosball players and only gives it back after a "
         "while.")),
    28: (("ataque_ao_contrario", "backwards_attack"),
        ("AO CONTRÁRIO!: o comando do rival fica trocado", "BACKWARDS!: the rival's controls are flipped"),
        ("AO CONTRÁRIO! contra o rival encapuzado: por quatro segundos, as hastes dele andam para o lado errado.",
         "BACKWARDS! against the hooded rival: for four seconds, his rods move the wrong way.")),
    29: (("pagina_de_itens", "items_page"),
        ("A página de itens: bebidas, poderes, buffs e rival", "The items page: drinks, powers, buffs and rival"),
        ("A página ITENS, na pausa da Encruzilhada Infinita: os poderes do baralho, os cigarros do maço e a encruzilhada "
          "de agora.",
         "The ITEMS page, on the Endless Crossroads' pause screen: the powers in your deck, the cigarettes in the pack and "
         "the current crossroads.")),
    33: (("seu_bira_no_balcao", "mr_bira_at_the_counter"),
        ("O Seu Bira no balcão do Ponto Final", "Mr. Bira behind the Ponto Final counter"),
        ("O Seu Bira atrás do balcão do Bar Ponto Final: garrafas na prateleira, salgados na estufa e bandeirinhas no "
          "teto.",
         "Mr. Bira behind the counter of Bar Ponto Final: bottles on the shelves, snacks in the glass case and bunting "
         "overhead.")),
    34: (("mesa_dos_amigos", "friends_table"),
        ("O Cícero e o Damião, na mesa dos amigos", "Cícero and Damião, at the friends' table"),
        ("O Cícero e o Damião numa mesa do bar, entre garrafas de cerveja e cinzeiros, com a bandeira do Brasil na parede.",
         "Cícero and Damião at a table in the bar, among beer bottles and ashtrays, with the Brazilian flag on the wall.")),
    35: (("lanterna_no_bar", "flashlight_in_the_bar"),
        ("O bar no escuro, à luz da lanterna", "The bar in the dark, by flashlight"),
        ("De madrugada, o bar no escuro: a lanterna na mão, a mesa de pebolim e o Seu Bira parado lá no fundo.",
         "Late at night, the bar in the dark: the flashlight in hand, the foosball table and Mr. Bira standing still in "
         "the back.")),
    36: (("lanterna_no_beco", "flashlight_in_the_alley"),
        ("A lanterna na porta de enrolar", "The flashlight on the roll-up door"),
        ("A luz da lanterna numa porta de enrolar fechada, no beco.",
         "The flashlight's beam on a closed roll-up door, in the alley.")),
    37: (("alma_na_travessa", "soul_in_the_alley"),
        ("Uma alma de branco na travessa", "A soul in white in the alley"),
        ("Uma alma de branco na travessa escura, com um vulto na janela acesa.",
         "A soul in white in the dark alley, with a figure in the lit window.")),
    38: (("os_quatro_modos", "four_modes"),
        ("JOGAR: uma peça do balcão para cada modo", "PLAY: one piece on the counter for each mode"),
        ("A tela JOGAR é um balcão de bar com uma peça para cada modo: a comanda da história, o pebolinho do multijogador, "
          "a taça do chaveamento e a maquete da Encruzilhada Infinita.",
         "The PLAY screen is a bar counter with one piece for each mode: the story's tab, multiplayer's little foosball "
         "table, the tournament's trophy and the Endless Crossroads model.")),
    39: (("dois_jogadores", "two_players"),
        ("1 contra 1: personagem, arena, gols e poderes", "1v1: character, arena, goals and powers"),
        ("1 contra 1 na mesma tela: cada jogador escolhe o seu personagem, e a arena, os gols e os poderes ficam no meio.",
         "1v1 on the same screen: each player picks a character, and the arena, the goals and the powers sit in the "
         "middle.")),
    40: (("campeonato_vs", "tournament_vs"),
        ("A tela de VS, com os retratos em tampinhas de garrafa", "The VS screen, with the portraits on bottle caps"),
        ("A tela de VS do chaveamento, com os retratos em tampinhas de garrafa: Seu Bira contra Homem de Preto, nas "
          "quartas de final.",
         "The tournament's VS screen, with the portraits on bottle caps: Mr. Bira against the Man in Black, in the "
         "quarterfinals.")),
    41: (("chaveamento", "tournament_bracket"),
        ("A chave depois das quartas, com o caminho do jogador em laranja", "The bracket after the quarterfinals, with the player's path in orange"),
        ("A chave do campeonato depois das quartas de final, com os placares, o caminho do jogador em laranja e a taça no "
          "meio.",
         "The tournament bracket after the quarterfinals, with the scores, the player's path in orange and the trophy in "
         "the middle.")),
    42: (("campeao", "champion"),
        ("Campeão: a chave completa, com o Cícero no meio", "Champion: the full bracket, with Cícero in the middle"),
        ("A tela de campeão do chaveamento: a chave completa, com o Cícero no meio e o caminho dele em laranja.",
         "The tournament's champion screen: the full bracket, with Cícero in the middle and his path in orange.")),
    43: (("dificuldade", "difficulty"),
        ("Quatro níveis, de “Jogo quase nunca” a “Mão de Haste”", "Four levels, from “I almost never play” to “Rod Hand”"),
        ("A escolha da dificuldade: quatro manoplas, de “Jogo quase nunca” a “Mão de Haste”, a última enrolada em "
          "correntes.",
         "Picking the difficulty: four handles, from “I almost never play” to “Rod Hand”, the last one wrapped in chains.")),
    44: (("fim_da_caminhada", "end_of_the_walk"),
        ("Fim da caminhada, com doze encruzilhadas vencidas", "End of the walk, with twelve crossroads won"),
        ("FIM DA CAMINHADA: a encruzilhada a que o jogador chegou, as vencidas, o recorde e o código da caminhada.",
         "END OF THE WALK: the crossroads you reached, the ones you won, your record and the walk's code.")),
}


def nome_captura(n, L):
    return f"rod_hand_{n:02}_{CAPTURAS[n][0][L]}.png"


# As que abrem a seção, nesta ordem. A página monta fileiras de duas e de três.
PRINCIPAIS = [2, 17, 33, 35, 37, 22, 1, 11, 5, 40, 6, 4]
# As outras, por assunto.
GRUPOS = [
    (("O bar e a madrugada", "The bar and the small hours"), [10, 34, 36, 14]),
    (("Partidas com poderes", "Power matches"), [25, 26, 27, 28, 12]),
    (("Chaveamento, 1 contra 1 e menus", "Tournament, 1v1 and menus"), [41, 42, 9, 13, 39, 38, 43]),
    (("Encruzilhada Infinita", "Endless Crossroads"), [3, 15, 16, 18, 23, 24, 19, 8, 20, 21, 29, 44]),
]
SOBRE_CAPTURAS = (
    "São 40, tiradas do jogo em 23 de dezembro de 2026, com o filtro de tela dele: 1920x1080, PNG sem perda, sem retoque "
    "e sem marca d'água. Em boa parte das partidas, a bola e as hastes foram postas em posição para a foto, e algumas "
    "imagens usam câmera livre e luz de apoio. O jogo ainda está em desenvolvimento.",
    "There are 40, taken from the game on December 23, 2026, with its own screen filter: 1920x1080, lossless PNG, no "
    "retouching and no watermark. In many of the matches the ball and the rods were set in position for the shot, and some "
    "images use a free camera and extra light. The game is still in development.",
)
OUTRO_IDIOMA = (
    "Precisa das mesmas capturas com o jogo em inglês? Estão na [página em inglês]({link}).",
    "Need the same screenshots with the game in Portuguese? They are on the [Portuguese page]({link}).",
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
NOTA_MUDO = (", sem som", ", no sound")
NOTA_ARTE = ("Arte animada, não é cena do jogo", "Animated artwork, not gameplay")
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
FOTOS_PODERES = [26, 28, 12]

# ------------------------------------------------------------------ modos
ABRE_MODOS = (
    "A opção JOGAR do menu é um balcão de bar com uma peça para cada modo: a comanda é a história; o pebolinho, o 1 contra 1; "
    "a taça de 2001, o chaveamento; e a maquete, a Encruzilhada Infinita. As duas últimas ficam presas por correntes e "
    "cadeado até você terminar a história.",
    "PLAY, in the menu, is a bar counter with one piece for each mode: the tab is the story; the little foosball table, "
    "local 1v1; the 2001 trophy, the tournament; and the scale model, the Endless Crossroads. The last two stay chained and "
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
             "dificuldade vai de “Jogo quase nunca” a “Mão de Haste”, cada nível numa manopla. A última vem enrolada em "
             "correntes."],
            ["One whole night, from 9:30 p.m. to 3:33 a.m., with the clock on the wall keeping the hour. Between matches, "
             "you can walk around the bar, strike up a conversation, have a beer and smoke on the sidewalk.",
             "Progress is kept on three bar tabs, and the paper gets more worn and stained as the night goes on. The "
             "difficulty runs from “I almost never play” to “Rod Hand”, each level on a rod handle. The last one comes "
             "wrapped in chains."]),
        "fotos": [34, 10, 36, 14, 43],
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
        "fotos": [3, 19, 21, 16, 44],
    },
    {
        "id": "modo-local",
        "nome": ("1 contra 1 local", "Local 1v1"),
        "fatos": [("2 jogadores, mesma tela", "2 players, same screen"), ("4 arenas", "4 arenas"), ("5, 7 ou 10 gols", "5, 7 or 10 goals"),
                  ("Poderes ligados ou não", "Powers on or off")],
        "texto": (
            ["Cada um com o seu aparelho: um controle, ou o teclado com o mouse. Os dois escolhem personagem, arena, gols e "
             "poderes: o jogador 1 é o verde, e o 2, o azul. Três personagens vêm abertos, e terminar a história libera os "
             "outros cinco. O multijogador online, pela Steam, está nos planos, sem data."],
            ["Each player on their own device: a controller, or the keyboard with the mouse. Both pick character, arena, goals "
             "and powers: player 1 is green, and player 2 is blue. Three characters come unlocked, and finishing the story "
             "opens the other five. Online multiplayer through Steam is planned, with no date."]),
        "fotos": [39],
    },
]

# ------------------------------------------------------------------ marca
# número no acervo: (nome do arquivo, (título, em inglês), (descrição para quem não vê a imagem, em inglês))
ARTES = {
    1: ("", ("Key art principal", "Main key art"),
        ("Debaixo de um facho de luz, do outro lado da mesa de pebolim, um homem de chapéu, com o rosto na sombra e os olhos "
         "acesos, abre os braços entre correntes vermelhas. À frente, três bonecos numa haste. O amarelo acaba de chutar a bola.",
         "Under a shaft of light, across the foosball table, a man in a hat, his face in shadow and his eyes lit, spreads his arms "
         "among red chains. Up front, three players on a rod. The yellow one has just kicked the ball.")),
    2: ("before_the_kick", ("Antes do chute", "Before the kick"),
        ("A mesma cena, um instante antes: os três bonecos de pé, e a mesa tombada para o outro lado.",
         "The same scene, a moment earlier: the three players upright, and the table tilted the other way.")),
    3: ("head_of_the_table", ("Na ponta da mesa", "At the head of the table"),
        ("O Homem de Preto na ponta da mesa, contra a luz, com as mãos na borda e correntes vermelhas em volta.",
         "The Man in Black at the head of the table, backlit, hands on the edge, with red chains around him.")),
    4: ("man_in_black_and_the_moon", ("O Homem de Preto e a lua", "The Man in Black and the moon"),
        ("Vista rente ao feltro, entre bonecos enormes. Lá no fundo, o Homem de Preto contra a lua cheia.",
         "Seen from the felt, between towering players. At the far end, the Man in Black against the full moon.")),
    5: ("under_the_streetlight", ("Debaixo do poste", "Under the streetlight"),
        ("O Homem de Preto parado debaixo de um poste, numa rua de casario colorido, de noite, com o chão molhado.",
         "The Man in Black standing under a streetlight, on a street of colorful row houses, at night, with the ground wet.")),
    6: ("claw_and_the_moon", ("A garra e a lua", "The claw and the moon"),
        ("Um homem ergue o braço diante de uma garra gigante. Atrás dela, a lua cheia.",
         "A man throws up his arm before a giant claw. Behind it, the full moon.")),
    8: ("hooded_rival_at_the_crossroads", ("O rival encapuzado na encruzilhada", "The hooded rival at the crossroads"),
        ("A criatura encapuzada, com correntes nos braços, debruçada sobre a mesa de pebolim, debaixo da lua e de um céu roxo.",
         "The hooded creature, chains around its arms, leaning over the foosball table under the moon and a purple sky.")),
    9: ("three_roads", ("As três ruas", "The three roads"),
        ("Três placas de rua, cada uma com o nome de um rival e um prêmio pendurado, e a lua cheia ao fundo.",
         "Three road signs, each with a rival's name and a prize hanging from it, and the full moon behind them.")),
    10: ("ball_on_fire", ("Bola em chamas", "Ball on fire"),
         ("Uma bola em chamas rola pelo feltro entre os bonecos. Do outro lado, um homem de barba e a lua cheia.",
          "A ball in flames rolls across the felt between the players. On the far side, a bearded man and the full moon.")),
    11: ("damiao_takes_the_shot", ("O chute do Damião", "Damião takes the shot"),
         ("Damião chuta, e a bola voa na direção de quem olha, num bar enfumaçado com a bandeira do Brasil na parede.",
          "Damião shoots, and the ball flies toward the viewer, in a smoky bar with the Brazilian flag on the wall.")),
    12: ("spiked_ball", ("A bola de espinhos", "The spiked ball"),
         ("Uma bola de pebolim enorme, cravejada de espinhos, num túnel de madeira com lâmpadas ao fundo.",
          "A huge foosball studded with spikes, in a wooden tunnel with lamps in the distance.")),
    13: ("giant_ball", ("A bola gigante", "The giant ball"),
         ("Uma bola de pebolim gigante ocupa um corredor de madeira inteiro.",
          "A giant foosball fills an entire wooden corridor.")),
    14: ("ponto_final_front", ("A fachada do Ponto Final", "The front of Ponto Final"),
         ("A fachada do bar de noite, vista de baixo: por dentro, aceso; na frente, a rua molhada.",
          "The bar front at night, seen from below: lit up inside, with the street wet out front.")),
    15: ("payphone_and_the_man_in_black", ("O orelhão e o Homem de Preto", "The payphone and the Man in Black"),
         ("Um orelhão verde numa rua escura. Mais adiante, debaixo de um poste, o Homem de Preto.",
          "A green payphone on a dark street. Farther down, under a streetlight, the Man in Black.")),
    17: ("soul_in_the_alley", ("A alma na travessa", "The soul in the alley"),
         ("Uma alma translúcida, de vestido branco, no meio de uma travessa com névoa. Há um vulto na janela.",
          "A translucent soul in a white dress, in the middle of a misty alley. There is a figure in the window.")),
    18: ("flashlight_in_the_bar", ("A lanterna no bar", "The flashlight in the bar"),
         ("O bar no escuro, visto por quem segura a lanterna: a mesa de pebolim e, lá no fundo, um homem parado.",
          "The bar in the dark, seen by whoever holds the flashlight: the foosball table and, at the back, a man standing still.")),
    19: ("night_at_ponto_final", ("Noite no Ponto Final", "Night at Ponto Final"),
         ("O bar visto da calçada, de noite: três homens em volta da mesa de pebolim, as bandeirinhas e o reflexo na rua molhada.",
          "The bar seen from the sidewalk at night: three men around the foosball table, the bunting and the reflection on the wet street.")),
}


def nome_arte(n, tamanho="1920x1080"):
    return f"rod_hand_key_art_{f'{n:02}_{ARTES[n][0]}_' if ARTES[n][0] else ''}{tamanho}.png"


SOBRE_KEYART = (
    "A capa do jogo: o Homem de Preto do outro lado da mesa, as correntes em brasa e o boneco amarelo na hora do chute. "
    "Quando só couber uma imagem, use esta.",
    "The game's cover: the Man in Black across the table, red-hot chains and the yellow player at the moment of the kick. "
    "When there is room for only one image, use this one.",
)
ANGULOS = [4, 3, 15, 6, 9, 5, 8, 10, 11, 12, 14, 19, 13, 17, 18]
SOBRE_ANGULOS = (
    "Quinze cenas com a câmera solta, todas com a logo. As artes são renderizadas no Blender com os cenários e os personagens "
    "do jogo; só as três últimas saíram direto dele, com o filtro de tela. Para mostrar o jogo rodando, use as capturas.",
    "Fifteen scenes with a loose camera, all with the logo. The art is rendered in Blender with the game's own sets and "
    "characters; only the last three came straight from the game, with its screen filter on. To show the game running, use "
    "the screenshots.",
)
SOBRE_LOGO = (
    "Desenhada à mão: letras claras e manchadas, com a bola do pebolim suja de sangue no lugar do O.",
    "Drawn by hand: pale, stained letters, with the bloodied foosball in place of the O.",
)
REGRAS_LOGO = [
    ("Em fundo escuro, use a pintada. Em fundo claro, a escura.",
     "On dark backgrounds, use the painted version. On light ones, use the dark version."),
    ("Em impressão de uma cor ou em tamanho muito pequeno, use a branca ou a preta.",
     "In one-color printing or at very small sizes, use the white or the black version."),
    ("Deixe em volta dela um respiro do tamanho da bola.",
     "Keep clear space around it the size of the ball."),
    ("Não estique, não gire, não troque as cores e não ponha efeito por cima.",
     "Don't stretch it, rotate it, recolor it or put effects on top."),
    ("No texto, o nome se escreve em maiúsculas e com espaço: ROD HAND.",
     "In text, the name is written in capitals, with a space: ROD HAND."),
]
CORES = [
    ("040403", "Breu", "Pitch black"), ("DCD9E1", "Osso da logo", "Logo bone"), ("70343A", "Sangue da logo", "Logo blood"),
    ("8B1A01", "Parede do bar", "Bar wall"), ("960602", "Céu do inferno", "Hell sky"), ("622103", "Madeira da mesa", "Table wood"),
    ("FED101", "Amarelo do bar", "Bar yellow"), ("FDF8D5", "Luz do poste", "Streetlight"), ("3D712A", "Feltro aceso", "Lit felt"),
    ("2C4920", "Feltro", "Felt"), ("410654", "Céu roxo", "Purple sky"), ("02041F", "Noite", "Night"),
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
    f"O trailer tem 4min22, narrado em inglês, e ainda não tem link público. Para receber o trailer, clipes de jogo ou uma "
    f"build, escreva para {EMAIL}.",
    f"The trailer runs 4:22, narrated in English, and has no public link yet. To get the trailer, gameplay clips or a build, "
    f"write to {EMAIL}.",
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
     ("Logo nova, dezessete key arts, quase todas renderizadas no Blender, 40 capturas novas em português e em inglês, clipes e GIFs, "
      "cápsulas nos tamanhos atuais da Steam, peças para redes, pacotes em ZIP e página em inglês com endereço próprio.",
      "New logo, seventeen key arts, most of them rendered in Blender, 40 new screenshots in English and Portuguese, clips and GIFs, "
      "capsules in Steam's current sizes, social media art, ZIP packages and an English page with its own address.")),
    (("16 de dezembro de 2026", "December 16, 2026"),
     ("Chaveamento, Encruzilhada Infinita e a semifinal do Brasil Direct 2027 entram no kit.",
      "The tournament, the Endless Crossroads and the Brasil Direct 2027 semifinal join the kit.")),
]
