"""Aston Villa 2-5 Liverpool (Premier League, Villa Park, 30 dez 2026). Formato v2.

Fontes (verificadas a 30 dez 2026):
- ESPN (summary 401879194): 21' Pau Torres (muito perto, canto inferior esquerdo, após canto); 26' McGinn (grande
  penalidade, pé esquerdo, canto superior esquerdo); 40' vermelho ao Mings; 45+8' Nyoni (pé esquerdo, lado esquerdo
  da área, assist. Wirtz); 62' Mac Allister (muito perto, ao centro, assist. Szoboszlai com cruzamento); 68' lesão do
  Barcola e 69' entra o Chiesa; 71' Chiesa (centro da área, canto inferior direito, após canto); 87' Koumas (muito
  perto, assist. Wirtz); 89' Wirtz (centro da área, canto inferior esquerdo, assist. Szoboszlai). Remates 18-22
  (Villa-Liverpool), posse 39,7-60,3, cantos 9-5. Onzes e números das camisolas do ESPN.
- Sky Sports (crónica): vermelho aos 40' após revisão do VAR (o árbitro tinha mostrado só amarelo); Liverpool acabou
  com os 13 jogos sem perder do Villa e subiu ao top 4; Villa caiu para 8.º; Emery: "With the red card, it was a
  completely different match"; McGinn: "needed to be a lot smarter".
- Al Jazeera (AFP): penalidade por falta descuidada do Mac Allister sobre o Manzambi; vermelho por entrada com as
  chuteiras em cima do Mac Allister, árbitro Andy Madley foi ao monitor; Mac Allister: "a turning point"; primeira
  derrota do Villa em 14 jogos de liga.
- Divergências: o nome do treinador do Liverpool varia entre fontes: a voz não o diz. Quem desviou o 1-0 (Harwood-Bellis
  segundo uma fonte): a voz diz só "empurra a bola". Não usei "primeiro toque" do Chiesa (só uma fonte).
- Agente Claudio: sem cartão de previsão (não há acerto publicado confirmado para este jogo).
Cores: Liverpool a vermelho (equipamento não confirmado); Villa a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 40, 45)

TIPO = "jogo"
TEMA = "Aston Villa 2-5 Liverpool: 2-0, vermelho aos 40' e cinco golos"
MATCH_ID = "20261230-E0-astonvilla-liverpool"
HORA = "12:30"
POSTS = {
    "tiktok": "O Villa ganhava 2-0. Ficou com 10. E levou 5 😳 Como é que o Liverpool virou isto? "
              "#liverpool #astonvilla #premierleague #futebol #futeboltiktok",
    "instagram": "Aston Villa 2-5 Liverpool: 2-0 aos 26', vermelho ao Mings aos 40' (VAR) e cinco golos do Liverpool "
                 "(Nyoni, Mac Allister, Chiesa, Koumas e Wirtz). O Villa, que não perdia há 13 jogos, ainda fez 18 "
                 "remates. Previsões no link da bio. 🤖⚽ #liverpool #astonvilla #premierleague #futebol "
                 "#agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Villa 2-5 Liverpool: 2-0, vermelho e 5 golos #shorts",
                "descricao": "O Villa ganhava 2-0, ficou com dez aos 40' e sofreu cinco golos. O jogo explicado no "
                             "quadro tático.\nAnálise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #liverpool #premierleague"},
    "x": "Aston Villa 2-5 Liverpool: 2-0 aos 26', vermelho aos 40' e cinco golos do Liverpool, quatro nos últimos "
         "30 minutos. O Villa não perdia há 13 jogos. +18 #Liverpool #PremierLeague",
}


def cartao_vermelho(d, caixa):
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 90, cy - 140, cx + 90, cy + 110), radius=16, fill=(215, 45, 45), outline=CREME, width=6)
    d.text((cx, cy + 190), "40'", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Villa, a ganhar 2-0 aos 26 minutos:", "desenho": cartao_vermelho,
     "baixo": "O Villa, aos 40 minutos",
     "fala": "Dois a zero, dez em campo e cinco golos sofridos. A conta não fecha.",
     "legenda": "Do 2-0 ao 2-5 em 63 minutos. Diz-nos nos comentários: o vermelho decidiu o jogo? 👇 "
                "#liverpool #astonvilla #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Villa aos 26'", "dir": "Villa aos 89'", "desenho_esq": "placar:2–0",
     "desenho_dir": "placar:2–5", "baixo": "No meio: um vermelho e cinco golos.",
     "legenda": "Expectativa vs realidade em Villa Park. #liverpool #astonvilla #premierleague #futebol +18"},
]

FALAS = [
    ("O Vila ganhava dois a zero. Ficou com dez. E levou cinco. Como?",
     "O Villa ganhava 2-0. Ficou com 10. E levou 5. Como?"),
    ("O Vila vinha de treze jogos sem perder na Liga, e as duas equipas alinharam num quatro, dois, três, um.",
     "O Villa vinha de 13 jogos sem perder na Liga, e as duas equipas alinharam num 4-2-3-1."),
    ("Aos vinte e um, de canto, o Pau Tórres empurra a bola. Aos vinte e seis, grande penalidade do Maquguin. "
     "Dois a zero.",
     "Aos 21', de canto, o Pau Torres empurra a bola. Aos 26', grande penalidade do McGinn. 2-0."),
    ("Aos quarenta, o Mings entra de sola no Mac Alístar. O árbitro mostra amarelo, mas o VAR chama-o ao monitor "
     "e o amarelo passa a vermelho.",
     "Aos 40', o Mings entra de sola no Mac Allister. O árbitro mostra amarelo, mas o VAR chama-o ao monitor e o "
     "amarelo passa a vermelho."),
    ("Nos descontos, o Vírts serve o Nióni: dois a um. Aos sessenta e dois, o Sobosslai cruza e o Mac Alístar "
     "empata.",
     "Nos descontos, o Wirtz serve o Nyoni: 2-1. Aos 62', o Szoboszlai cruza e o Mac Allister empata."),
    ("Aos sessenta e nove, lesiona-se o Barcola e entra o Kiêza. Dois minutos depois, de canto: dois a três.",
     "Aos 69', lesiona-se o Barcola e entra o Chiesa. 2 minutos depois, de canto: 2-3."),
    ("E ainda havia mais. Aos oitenta e sete, o Vírts serve o Kúmas: quatro a dois. Aos oitenta e nove, o "
     "Sobosslai assiste e o Vírts fecha: dois a cinco.",
     "E ainda havia mais. Aos 87', o Wirtz serve o Koumas: 4-2. Aos 89', o Szoboszlai assiste e o Wirtz fecha: "
     "2-5."),
    ("Cinco golos depois da expulsão. Com dez, o Vila fez dezoito remates; o Liverpool, vinte e dois. O Emeri: "
     "um jogo completamente diferente.",
     "5 golos depois da expulsão. Com 10, o Villa fez 18 remates; o Liverpool, 22. O Emery: um jogo "
     "completamente diferente."),
    ("Partilha com o teu amigo do Liverpool que desligou a televisão ao dois a zero. As previsões estão na rede "
     "vizinha, link na bio.",
     "Partilha com o teu amigo do Liverpool que desligou a televisão ao 2-0. As previsões estão na rede vizinha, "
     "link na bio."),
]
REF_VOZ = [3.76, 5.96, 6.68, 7.78, 6.41, 5.91, 8.44, 7.83, 7.29]

# ------------------------------------------------------------------ onzes (Liverpool ataca para cima)
LIV = {"alisson": ("Alisson", 1, (0.50, 0.95)), "jacquet": ("Jacquet", 5, (0.38, 0.86)),
       "araujo": ("Araujo", 33, (0.62, 0.86)), "tsimikas": ("Tsimikas", 21, (0.15, 0.80)),
       "szob": ("Szoboszlai", 8, (0.85, 0.80)), "macallister": ("Mac Allister", 10, (0.38, 0.68)),
       "nyoni": ("Nyoni", 42, (0.62, 0.68)), "barcola": ("Barcola", 29, (0.20, 0.52)),
       "wirtz": ("Wirtz", 7, (0.50, 0.54)), "frimpong": ("Frimpong", 30, (0.80, 0.52)),
       "isak": ("Isak", 9, (0.50, 0.42))}
AVL = {"suzuki": ("Suzuki", 1, (0.50, 0.05)), "maatsen": ("Maatsen", 22, (0.15, 0.18)),
       "torres": ("Pau Torres", 14, (0.38, 0.15)), "mings": ("Mings", 5, (0.62, 0.15)),
       "harwood": ("Harwood-Bellis", 4, (0.85, 0.18)), "kamara": ("Kamara", 8, (0.40, 0.29)),
       "mcginn": ("McGinn", 7, (0.60, 0.29)), "mbaye": ("Mbaye", 19, (0.20, 0.37)),
       "manzambi": ("Manzambi", 44, (0.50, 0.37)), "cash": ("Cash", 2, (0.80, 0.37)),
       "jackson": ("Jackson", 11, (0.50, 0.47))}
# depois das substituições
SUBS = {"frimpong": ("Ngumoha", 73), "barcola": ("Chiesa", 14), "tsimikas": ("Gomez", 2), "isak": ("Koumas", 67),
        "araujo": ("Leoni", 15), "mbaye": ("Alysson", 47), "jackson": ("Madjo", 39), "kamara": ("Barkley", 6),
        "maatsen": ("Ruggeri", 13), "manzambi": ("Buendía", 10)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", LIV), ("b", AVL)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if subs and jid in SUBS:
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "VILLA 2–0 AOS 26'", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "VERMELHO AOS 40'", f1, "coral", int(255 * k))
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–5", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(2.9)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_chiesa(v, q, t):
    cartao(q, 210, 1080, "Chiesa", "Entrou aos 69'", "14", VERM,
           suave((t - T(2.4)) / 0.25) * suave((T(4.2) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Villa", "Liverpool", 18, 22, VERM, suave((t - T(2.7)) / 0.3), rotulo="Remates")
    k = suave((t - T(0.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "5 GOLOS DEPOIS DO VERMELHO", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(3.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "1.ª DERROTA DO VILLA EM 14 JOGOS", fonte(PRETO, 40), "escuro", int(255 * k))
    k = suave((t - T(5.1)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1150, "EMERY: «UM JOGO COMPLETAMENTE DIFERENTE»", fonte(SANS_B, 34), "creme", int(255 * k))


def partilha(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 300, W, 1500), fill=FUNDO + (150,))
    q.im.paste(ov, (0, 0), ov)
    d = q.d
    if PFP.exists():
        k = suave((t - 0.05) / 0.3)
        r = int(150 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        im.putalpha(m)
        q.im.paste(im, (int(W / 2 - r), int(760 - r)), im)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "TV OFF · 2–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "89' · 2–5", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Aston Villa", "Liverpool", abrev=("AVL", "LIV"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, Al Jazeera e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, jog, **kw):
        voz, leg = FALAS[i]
        golos = kw.pop("golos", None)
        c = CenaV2(REF_VOZ[i] + 0.4, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        if golos:
            c.golos = golos
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    D = lambda i: REF_VOZ[i] + 0.4

    # 0. gancho
    c = cena(0, "Como o Liverpool virou|um 0-2?", jogadores(subs=True, fora={"mings"}), vista="cheio",
             placar="2–5", minuto="FIM", sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    # 1. contexto
    cena(1, "O contexto|do jogo", jogadores(mostrar={"isak", "jackson"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.225, "texto": "Villa · 13 jogos sem perder", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(3.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.61, "texto": "Liverpool · 4-2-3-1", "estilo": "escuro",
                  "t0": T(3.4), "t1": D(1)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.225, "texto": "Villa · 4-2-3-1", "estilo": "coral",
                  "t0": T(3.4), "t1": D(1)}])

    # 2. 21' e 26': os dois golos do Villa (vista da defesa do Liverpool)
    pos = {"alisson": (0.5, 0.97), "jacquet": (0.40, 0.90), "araujo": (0.60, 0.90), "tsimikas": (0.22, 0.86),
           "szob": (0.80, 0.86), "macallister": (0.34, 0.78), "nyoni": (0.66, 0.78), "barcola": (0.24, 0.66),
           "wirtz": (0.50, 0.66), "frimpong": (0.78, 0.66), "isak": (0.5, 0.56),
           "suzuki": (0.5, 0.45), "maatsen": (0.20, 0.52), "torres": (0.42, 0.70), "mings": (0.58, 0.66),
           "harwood": (0.84, 0.52), "kamara": (0.40, 0.58), "mcginn": (0.60, 0.58), "mbaye": (0.24, 0.72),
           "manzambi": (0.50, 0.78), "cash": (0.78, 0.74), "jackson": (0.5, 0.64)}
    mov = {"torres": vai((0.42, 0.74), (0.47, 0.90), T(0.9), T(2.0), 99),
           "mcginn": [(0, 0.60, 0.58), (T(3.6), 0.60, 0.58), (T(4.5), 0.50, 0.84), (99, 0.50, 0.84)]}
    bola = [(0, 0.98, 0.99), (T(0.6), 0.98, 0.99), (T(2.0), 0.47, 0.90), (T(2.4), 0.46, 1.0), (T(3.0), 0.50, 0.50),
            (T(3.8), 0.50, 0.84), (T(4.8), 0.50, 0.84), (T(5.2), 0.44, 1.0)]
    cena(2, "21' e 26' · Dois golos|para o Villa", jogadores(pos, mov, mostrar={"torres", "mcginn"}),
         vista="cheio_defesa", placar="0–0", minuto="21'",
         golos=[(T(2.5), "1–0", "Pau Torres"), (T(5.3), "2–0", "McGinn")], bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.53, "texto": "grande penalidade", "estilo": "coral",
                  "t0": T(3.9), "t1": T(5.6)}],
         setas=[{"pts": [(0.98, 0.99), (0.47, 0.90)], "t0": T(0.6), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.47, 0.90), (0.46, 1.0)], "t0": T(2.0), "t1": T(2.4), "tipo": "remate"},
                {"pts": [(0.50, 0.84), (0.44, 1.0)], "t0": T(4.8), "t1": T(5.2), "tipo": "remate"}],
         destaques=[("torres", T(1.0), T(3.0)), ("mcginn", T(4.5), D(2))])

    # 3. 40': o vermelho do Mings
    mov = {"mings": [(0, 0.62, 0.15), (T(6.6), 0.62, 0.15), (T(7.6), 1.08, 0.15), (99, 1.08, 0.15)],
           "macallister": [(0, 0.38, 0.68), (T(1.0), 0.50, 0.30), (99, 0.50, 0.30)]}
    cena(3, "40' · Amarelo|passa a vermelho", jogadores(None, mov, mostrar={"mings", "macallister"}), vista="cheio",
         placar="2–0", minuto="40'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "entrada de sola", "estilo": "coral",
                  "t0": T(0.8), "t1": T(2.8)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.61, "texto": "árbitro: amarelo", "estilo": "escuro",
                  "t0": T(3.0), "t1": T(5.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.61, "texto": "VAR: vermelho", "estilo": "coral",
                  "t0": T(5.4), "t1": D(3)}],
         destaques=[("mings", T(0.8), D(3))])

    # 4. 45+8' e 62': Nyoni e Mac Allister (vista do ataque; Villa com dez)
    pos = {"suzuki": (0.5, 0.03), "maatsen": (0.18, 0.12), "torres": (0.42, 0.10), "harwood": (0.80, 0.12),
           "kamara": (0.38, 0.22), "mcginn": (0.62, 0.22), "mbaye": (0.22, 0.28), "manzambi": (0.50, 0.28),
           "cash": (0.78, 0.28), "jackson": (0.5, 0.42),
           "alisson": (0.5, 0.80), "jacquet": (0.40, 0.58), "araujo": (0.60, 0.58), "tsimikas": (0.16, 0.54),
           "szob": (0.84, 0.30), "macallister": (0.50, 0.20), "nyoni": (0.30, 0.20), "barcola": (0.22, 0.34),
           "wirtz": (0.46, 0.34), "frimpong": (0.80, 0.50), "isak": (0.52, 0.28)}
    mov = {"wirtz": vai((0.46, 0.36), (0.44, 0.26), T(0.4), T(1.2), 99),
           "nyoni": vai((0.30, 0.24), (0.30, 0.16), T(1.0), T(1.5), 99),
           "szob": vai((0.84, 0.40), (0.86, 0.20), T(3.2), T(3.9), 99),
           "macallister": [(0, 0.50, 0.30), (T(4.0), 0.50, 0.30), (T(4.9), 0.50, 0.07), (99, 0.50, 0.07)],
           "suzuki": [(0, 0.5, 0.03), (T(2.0), 0.5, 0.03), (T(2.3), 0.46, 0.03), (T(4.9), 0.46, 0.03),
                      (T(5.2), 0.52, 0.03), (99, 0.52, 0.03)]}
    bola = [(0, 0.46, 0.36), (T(0.6), 0.46, 0.36), (T(1.5), 0.30, 0.16), (T(1.7), 0.30, 0.16), (T(2.2), 0.44, 0.0),
            (T(3.2), 0.84, 0.40), (T(3.9), 0.86, 0.20), (T(4.2), 0.86, 0.20), (T(4.9), 0.50, 0.07),
            (T(5.2), 0.50, 0.0)]
    cena(4, "45+8' e 62' · A reação|do Liverpool",
         jogadores(pos, mov, mostrar={"nyoni", "wirtz", "szob", "macallister"}, subs=True, fora={"mings"}),
         vista="cheio_ataque", placar="2–0", minuto="45+8'",
         golos=[(T(2.3), "2–1", "Nyoni"), (T(5.3), "2–2", "Mac Allister")], bola=bola,
         setas=[{"pts": [(0.46, 0.36), (0.30, 0.16)], "t0": T(0.6), "t1": T(1.5), "tipo": "passe", "n": 1},
                {"pts": [(0.30, 0.16), (0.44, 0.0)], "t0": T(1.7), "t1": T(2.2), "tipo": "remate"},
                {"pts": [(0.86, 0.20), (0.50, 0.07)], "t0": T(4.2), "t1": T(4.9), "tipo": "passe", "n": 2},
                {"pts": [(0.50, 0.07), (0.50, 0.0)], "t0": T(4.9), "t1": T(5.2), "tipo": "remate"}],
         destaques=[("nyoni", T(1.0), T(3.0)), ("macallister", T(4.4), D(4))])

    # 5. 69' e 71': entra o Chiesa e marca de canto
    pos = {"suzuki": (0.5, 0.03), "maatsen": (0.18, 0.12), "torres": (0.42, 0.10), "harwood": (0.80, 0.12),
           "kamara": (0.38, 0.22), "mcginn": (0.62, 0.22), "mbaye": (0.22, 0.28), "manzambi": (0.50, 0.28),
           "cash": (0.78, 0.28), "jackson": (0.5, 0.42),
           "alisson": (0.5, 0.82), "jacquet": (0.40, 0.60), "araujo": (0.60, 0.60), "tsimikas": (0.16, 0.56),
           "szob": (0.84, 0.40), "macallister": (0.34, 0.30), "nyoni": (0.64, 0.30), "barcola": (0.22, 0.36),
           "wirtz": (0.46, 0.36), "frimpong": (0.80, 0.52), "isak": (0.46, 0.14)}
    mov = {"barcola": [(0, 0.22, 0.36), (T(1.6), 0.22, 0.36), (T(2.5), 1.08, 0.36), (99, 1.08, 0.36)],
           "suzuki": [(0, 0.5, 0.03), (T(5.0), 0.5, 0.03), (T(5.3), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.97, 0.01), (T(3.8), 0.97, 0.01), (T(4.8), 0.52, 0.10), (T(4.9), 0.52, 0.10), (T(5.2), 0.54, 0.0)]
    j = jogadores(pos, mov, mostrar={"barcola"}, fora={"mings"})
    j["chiesa"] = jogador("Chiesa", "a", 14, (1.08, 0.36),
                          [(0, 1.08, 0.36), (T(2.5), 1.08, 0.36), (T(3.6), 0.52, 0.14), (99, 0.52, 0.14)])
    cena(5, "69' · Entra o|Chiesa", j,
         vista="cheio_ataque", placar="2–2", minuto="69'",
         golos=[(T(5.25), "2–3", "Chiesa")], bola=bola, sobreposicao=cartao_chiesa,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Barcola lesionado", "estilo": "escuro",
                  "t0": T(1.4), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.70, "y": 0.08, "texto": "de canto", "estilo": "coral",
                  "t0": T(4.3), "t1": D(5)}],
         setas=[{"pts": [(0.97, 0.01), (0.52, 0.10)], "t0": T(3.8), "t1": T(4.8), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.10), (0.54, 0.0)], "t0": T(4.9), "t1": T(5.2), "tipo": "remate"}],
         destaques=[("chiesa", T(3.6), D(5))])

    # 6. 87' e 89': Koumas e Wirtz
    pos = {"suzuki": (0.5, 0.03), "maatsen": (0.18, 0.12), "torres": (0.42, 0.10), "harwood": (0.80, 0.12),
           "kamara": (0.38, 0.24), "mcginn": (0.62, 0.24), "mbaye": (0.22, 0.30), "manzambi": (0.50, 0.30),
           "cash": (0.78, 0.30), "jackson": (0.5, 0.44),
           "alisson": (0.5, 0.84), "jacquet": (0.40, 0.64), "araujo": (0.60, 0.64), "tsimikas": (0.16, 0.58),
           "szob": (0.84, 0.30), "macallister": (0.34, 0.40), "nyoni": (0.64, 0.40), "barcola": (0.22, 0.34),
           "wirtz": (0.30, 0.30), "frimpong": (0.80, 0.52), "isak": (0.50, 0.18)}
    mov = {"wirtz": vai((0.30, 0.30), (0.40, 0.20), T(1.9), T(2.6), 99),
           "isak": vai((0.50, 0.20), (0.50, 0.07), T(2.2), T(3.0), 99),
           "szob": vai((0.84, 0.30), (0.78, 0.18), T(4.6), T(5.4), 99),
           "suzuki": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.5), 0.54, 0.03), (T(6.8), 0.54, 0.03),
                      (T(7.0), 0.47, 0.03), (99, 0.47, 0.03)]}
    bola = [(0, 0.30, 0.30), (T(1.9), 0.30, 0.30), (T(3.1), 0.50, 0.07), (T(3.2), 0.50, 0.07), (T(3.6), 0.50, 0.0),
            (T(4.6), 0.84, 0.30), (T(5.4), 0.78, 0.18), (T(6.4), 0.44, 0.14), (T(6.8), 0.44, 0.14),
            (T(7.1), 0.43, 0.0)]
    cena(6, "87' e 89' · Mais|dois golos", jogadores(pos, mov, mostrar={"isak", "wirtz", "szob"}, subs=True,
                                                    fora={"mings"}),
         vista="cheio_ataque", placar="2–3", minuto="87'",
         golos=[(T(3.65), "2–4", "Koumas"), (T(7.2), "2–5", "Wirtz")], bola=bola,
         setas=[{"pts": [(0.30, 0.30), (0.50, 0.07)], "t0": T(1.9), "t1": T(3.1), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.07), (0.50, 0.0)], "t0": T(3.2), "t1": T(3.6), "tipo": "remate"},
                {"pts": [(0.78, 0.18), (0.44, 0.14)], "t0": T(5.4), "t1": T(6.4), "tipo": "passe", "n": 2},
                {"pts": [(0.44, 0.14), (0.43, 0.0)], "t0": T(6.8), "t1": T(7.1), "tipo": "remate"}],
         destaques=[("isak", T(2.4), T(4.4)), ("wirtz", T(6.0), D(6))])

    # 7. números
    cena(7, "Os números que|ninguém te mostrou", jogadores(subs=True, fora={"mings"}), vista="cheio", placar="2–5",
         minuto="FIM", sobreposicao=numeros)

    # 8. partilha (fecho)
    c = cena(8, "Partilha com o teu|amigo do Liverpool", jogadores(subs=True, fora={"mings"}), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = REF_VOZ[8]
    return v, cenas
