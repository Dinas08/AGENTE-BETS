"""Braga 3-2 Académico de Viseu (Liga Portugal, 15.ª jornada, Estádio Municipal de Braga, terça 22 dez 2026, 18h45).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo deste jogo.

Fontes (verificadas a 23 dez 2026):
- ESPN (summary 401885363): 44' Gabriel Silva (pé esquerdo, fora da área, ângulo superior, assist. Moutinho); 69'
  Mortimer (pé esquerdo, centro da área, canto inferior esquerdo, assist. Kahraman em contra-ataque rápido); 76' Pau
  Víctor (grande penalidade, canto inferior direito); 90' André Clóvis (pé esquerdo, à queima-roupa; assist. de
  cabeça de Valery Fernández); 90+4' Ricardo Horta (grande penalidade, canto inferior direito). Remates 23-7 (à
  baliza 8-3), posse 55-45, cantos 10-5, amarelos 1-1. Onzes e camisolas do ESPN (4-2-3-1 nas duas equipas; posições
  deduzidas). Sai Gabriel Silva aos 71' (entra Gabri Martínez).
- Bragatv.pt e Pressnet (23 dez): Braga 5.º com 24 pontos, Académico de Viseu 8.º com 21; vitória que acaba com a
  série de derrotas do Braga na Liga; Clóvis marcou "num canto com desvio" perto dos 90'; Gabri Martínez ganhou a
  grande penalidade no minuto a seguir; mais de 10 000 adeptos e homenagem a Ricardo Horta pelos 500 jogos pelo
  Braga; treinador Franclim Carvalho: "foram 10 minutos loucos". Próximo jogo: Marítimo, 28 dez.
- DIVERGÊNCIAS: o minuto do 3-2 vem como 90+2 numa fonte e 90+4 no ESPN; sigo o ESPN. Quem fez a falta da 1.ª grande
  penalidade e o número de derrotas seguidas não constam das fontes abertas: a voz não os diz.
  (Maisfutebol e O Jogo: 403 no WebFetch; só li os resumos da pesquisa.)
- Agente Claudio: o modelo dava vitória do Braga (70%) e acertou.
Cores: Braga vermelho; Académico de Viseu a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (190, 40, 50)

FALAS = [
    ("Dois a um para o Braga aos setenta e seis. Dois a dois aos noventa. E ainda houve tempo para um terceiro "
     "golo. Quem o fez?",
     "2-1 aos 76'. 2-2 aos 90'. E ainda houve tempo para o 3.º golo do Braga. Quem o fez?"),
    ("Braga contra Viseu, o último jogo do ano na Pedreira, com homenagem ao Ricardo Horta pelos quinhentos jogos.",
     "Braga contra Viseu, o último jogo do ano na Pedreira, com homenagem ao Ricardo Horta pelos 500 jogos."),
    ("Aos quarenta e quatro, o Moutinho serve o Gabriel Silva, que remata de fora da área, de pé esquerdo, "
     "ao ângulo. Um a zero.",
     "Aos 44', o Moutinho serve o Gabriel Silva, que remata de fora da área, de pé esquerdo, ao ângulo. 1-0."),
    ("Mas aos sessenta e nove, o Viseu apanha o Braga em contra-ataque: o Kahraman assiste e o Mortimer, "
     "saído do banco, empata.",
     "Mas aos 69', o Viseu apanha o Braga em contra-ataque: o Kahraman assiste e o Mortimer, saído do banco, "
     "empata."),
    ("Aos setenta e seis, grande penalidade para o Braga, e o Pau Víctor põe a bola no canto. Dois a um.",
     "Aos 76', grande penalidade para o Braga e o Pau Víctor põe a bola no canto. 2-1."),
    ("Só que aos noventa, num canto, o Clóvis aparece à boca da baliza. Dois a dois. Eram dez minutos loucos, "
     "disse o treinador.",
     "Só que aos 90', num canto, o Clóvis aparece à boca da baliza. 2-2. «Foram 10 minutos loucos», disse o "
     "treinador."),
    ("E ainda não tinha acabado. O Gabri Martínez ganha outra grande penalidade e, "
     "aos noventa mais quatro, o Horta, no dia dos quinhentos jogos, marca no canto.",
     "E ainda não tinha acabado. O Gabri Martínez ganha outra grande penalidade e, aos 90+4', o Horta, no dia "
     "dos 500 jogos, marca no canto."),
    ("Vinte e três remates contra sete. O Braga subiu ao quinto lugar. O Agente Claudio dava setenta por cento "
     "ao Braga.",
     "23 remates contra 7. O Braga subiu ao 5.º lugar. O Agente Claudio dava 70% ao Braga."),
    ("Partilha com o teu amigo bracarense que já estava a pôr o casaco aos noventa minutos. As previsões estão "
     "na rede vizinha, link na bio.",
     "Partilha com o teu amigo bracarense que já estava a pôr o casaco aos 90 minutos. As previsões estão na "
     "rede vizinha, link na bio."),
]
REF_VOZ = [7.01, 6.24, 7.01, 7.01, 5.69, 7.01, 8.83, 6.57, 7.67]  # ajustado com medir_voz --estimar

BRA = {"bernardo": ("Bernardo", 31, (0.50, 0.95)), "travassos": ("Travassos", 7, (0.15, 0.80)),
       "bajrami": ("Bajrami", 44, (0.38, 0.84)), "barcia": ("Barcia", 22, (0.62, 0.84)),
       "gomez": ("Víctor Gómez", 2, (0.85, 0.80)),
       "gorby": ("Gorby", 29, (0.40, 0.68)), "moutinho": ("Moutinho", 8, (0.62, 0.68)),
       "horta": ("Ricardo Horta", 21, (0.50, 0.55)),
       "pau": ("Pau Víctor", 10, (0.20, 0.50)), "gabriel": ("Gabriel Silva", 11, (0.80, 0.50)),
       "navarro": ("Fran Navarro", 9, (0.50, 0.44))}
VIS = {"ewerton": ("Ewerton", 98, (0.50, 0.05)), "costa": ("Gu Costa", 57, (0.15, 0.15)),
       "michelis": ("Michelis", 2, (0.38, 0.12)), "correia": ("Correia", 41, (0.62, 0.12)),
       "domingos": ("Tomás Domingos", 21, (0.85, 0.15)),
       "ceitil": ("Ceitil", 6, (0.40, 0.29)), "kahraman": ("Kahraman", 8, (0.60, 0.29)),
       "messeguem": ("Messeguem", 14, (0.50, 0.38)),
       "zamora": ("Zamora", 10, (0.20, 0.37)), "guilherme": ("João Guilherme", 31, (0.80, 0.37)),
       "clovis": ("André Clóvis", 33, (0.50, 0.48))}
SUBS = {"zamora": ("Mortimer", 22), "gabriel": ("Gabri Martínez", 77), "kahraman": ("Mestanza", 45),
        "guilherme": ("Valery Fernández", 17), "navarro": ("Milosevic", 17), "pau": ("Dorgeles", 20),
        "gorby": ("Diego Rodrigues", 50), "moutinho": ("Tiknaz", 34)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", BRA), ("b", VIS)):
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


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "2–1 AOS 76'", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2–2 AOS 90'", f1, "coral", int(255 * k))
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.8)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUEM?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Braga", "Viseu", 23, 7, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Braga", "Viseu", 10, 5, VERM, suave((t - T(1.9)) / 0.3), rotulo="Cantos")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        d = q.d
        pilula(d, W / 2, 1090, "BRAGA 70% · 3–2 ✓", fonte(PRETO, 52), "coral", int(255 * k))
        pilula(d, W / 2, 1230, "5.º LUGAR · 24 PONTOS", fonte(SANS_B, 38), "escuro", int(255 * k))


def partilha(v, q, t):
    fundo(q, 300, 1500, 150)
    d = q.d
    if PFP.exists():
        k = suave((t - 0.05) / 0.3)
        r = int(150 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        im.putalpha(m)
        q.im.paste(im, (int(W / 2 - r), int(760 - r)), im)
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "90' · CASACO", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "90+4' · 3–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Braga", "Académico de Viseu", abrev=("SCB", "VIS"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Bragatv, Pressnet e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.4, "Quem fez o 3-2|do Braga?", 0, jogadores(), vista="cheio", placar="3–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 6.2

    cena(6.6, "A noite do|Ricardo Horta", 1, jogadores(mostrar={"horta"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "500 jogos · Horta", "estilo": "coral",
                  "t0": T(3.6), "t1": 7.2},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Braga · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": 7.2},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Académico de Viseu · 4-2-3-1", "estilo": "escuro",
                  "t0": T(1.0), "t1": 7.2}])

    # 44': Moutinho -> Gabriel Silva, remate de fora
    pos = {"ewerton": (0.5, 0.03), "costa": (0.20, 0.12), "michelis": (0.42, 0.09), "correia": (0.58, 0.09),
           "domingos": (0.78, 0.12), "ceitil": (0.42, 0.22), "kahraman": (0.60, 0.22), "messeguem": (0.50, 0.30),
           "zamora": (0.26, 0.28), "guilherme": (0.74, 0.28), "clovis": (0.50, 0.40),
           "moutinho": (0.58, 0.42), "gabriel": (0.76, 0.36), "navarro": (0.46, 0.26), "horta": (0.52, 0.34),
           "pau": (0.26, 0.34), "gorby": (0.42, 0.48), "travassos": (0.14, 0.40), "gomez": (0.88, 0.42),
           "bajrami": (0.40, 0.55), "barcia": (0.60, 0.55)}
    bola = [(0, 0.58, 0.42), (T(0.6), 0.58, 0.42), (T(1.4), 0.76, 0.36), (T(2.2), 0.76, 0.36), (T(2.7), 0.52, 0.0)]
    cena(7.4, "44' · Do Moutinho|ao ângulo", 2, jogadores(pos, mostrar={"moutinho", "gabriel"}),
         vista="cheio_ataque", placar="0–0", minuto="44'", golo=(T(2.75), "1–0", "Gabriel Silva"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.10, "texto": "de fora da área", "estilo": "coral",
                  "t0": T(3.0), "t1": 6.0},
                 {"tipo": "cone", "de": (0.76, 0.36), "t0": T(2.1), "t1": T(2.8)}],
         setas=[{"pts": [(0.58, 0.42), (0.76, 0.36)], "t0": T(0.6), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.76, 0.36), (0.52, 0.0)], "t0": T(2.2), "t1": T(2.7), "tipo": "remate"}],
         destaques=[("gabriel", T(1.4), 6.0)])

    # 69': contra-ataque do Viseu, Kahraman -> Mortimer (vista da defesa do Braga)
    pos = {"bernardo": (0.5, 0.97), "travassos": (0.18, 0.88), "bajrami": (0.40, 0.90), "barcia": (0.60, 0.90),
           "gomez": (0.80, 0.82), "gorby": (0.40, 0.70), "moutinho": (0.60, 0.70), "horta": (0.50, 0.60),
           "pau": (0.22, 0.58), "gabriel": (0.80, 0.56), "navarro": (0.50, 0.52),
           "ewerton": (0.5, 0.10), "costa": (0.20, 0.48), "michelis": (0.42, 0.44), "correia": (0.58, 0.44),
           "domingos": (0.80, 0.48), "ceitil": (0.40, 0.58), "messeguem": (0.50, 0.66), "guilherme": (0.78, 0.66),
           "clovis": (0.46, 0.76), "kahraman": (0.70, 0.62), "zamora": (0.26, 0.68)}
    mov = {"kahraman": vai((0.70, 0.56), (0.68, 0.74), T(0.5), T(1.6), 99),
           "zamora": vai((0.24, 0.66), (0.38, 0.84), T(1.0), T(2.4), 99),
           "bernardo": [(0, 0.5, 0.97), (T(3.3), 0.5, 0.97), (T(3.6), 0.56, 0.97), (99, 0.56, 0.97)]}
    bola = [(0, 0.70, 0.56), (T(0.5), 0.70, 0.56), (T(1.6), 0.68, 0.74), (T(2.4), 0.38, 0.84), (T(3.3), 0.38, 0.84),
            (T(3.7), 0.455, 1.0)]
    cena(7.4, "69' · O contra-ataque|do Viseu", 3,
         jogadores(pos, mov, mostrar={"kahraman", "zamora"}, subs=True), vista="cheio_defesa",
         placar="1–0", minuto="69'", golo=(T(3.7), "1–1", "Mortimer"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "contra-ataque rápido", "estilo": "coral",
                  "t0": T(0.4), "t1": T(2.8)}],
         setas=[{"pts": [(0.68, 0.74), (0.38, 0.84)], "t0": T(1.6), "t1": T(2.4), "tipo": "passe", "n": 1},
                {"pts": [(0.38, 0.84), (0.455, 1.0)], "t0": T(3.3), "t1": T(3.7), "tipo": "remate"}],
         destaques=[("zamora", T(2.4), 6.4)])

    # 76': grande penalidade de Pau Víctor
    pos = {"ewerton": (0.5, 0.03), "costa": (0.20, 0.16), "michelis": (0.40, 0.16), "correia": (0.60, 0.16),
           "domingos": (0.80, 0.16), "ceitil": (0.40, 0.24), "kahraman": (0.60, 0.24), "messeguem": (0.50, 0.26),
           "zamora": (0.30, 0.22), "guilherme": (0.70, 0.22), "clovis": (0.50, 0.30),
           "pau": (0.50, 0.30), "horta": (0.38, 0.28), "gabriel": (0.62, 0.28), "navarro": (0.30, 0.30),
           "moutinho": (0.70, 0.30), "gorby": (0.46, 0.40), "travassos": (0.14, 0.46), "gomez": (0.86, 0.46),
           "bajrami": (0.40, 0.52), "barcia": (0.60, 0.52)}
    bola = [(0, 0.50, 0.20), (T(2.4), 0.50, 0.20), (T(2.8), 0.545, 0.0)]
    cena(6.0, "76' · Grande penalidade|e 2-1", 4, jogadores(pos, mostrar={"pau"}, subs=True), vista="cheio_ataque",
         placar="1–1", minuto="76'", golo=(T(2.85), "2–1", "Pau Víctor"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.10, "texto": "grande penalidade", "estilo": "coral",
                  "t0": T(0.3), "t1": 5.2}],
         setas=[{"pts": [(0.50, 0.20), (0.545, 0.0)], "t0": T(2.4), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("pau", T(1.0), 5.2)])

    # 90': canto, Clóvis
    pos = {"bernardo": (0.5, 0.97), "travassos": (0.30, 0.93), "bajrami": (0.42, 0.92), "barcia": (0.58, 0.92),
           "gomez": (0.68, 0.93), "gorby": (0.40, 0.84), "moutinho": (0.60, 0.84), "horta": (0.50, 0.80),
           "pau": (0.30, 0.76), "gabriel": (0.70, 0.76), "navarro": (0.50, 0.70),
           "ewerton": (0.5, 0.10), "costa": (0.20, 0.50), "michelis": (0.44, 0.88), "correia": (0.56, 0.88),
           "domingos": (0.80, 0.50), "ceitil": (0.40, 0.78), "kahraman": (0.60, 0.78), "messeguem": (0.50, 0.74),
           "zamora": (0.26, 0.70), "guilherme": (0.74, 0.70), "clovis": (0.46, 0.84)}
    mov = {"clovis": vai((0.40, 0.84), (0.50, 0.93), T(1.6), T(2.4), 99),
           "bernardo": [(0, 0.5, 0.97), (T(2.5), 0.5, 0.97), (T(2.8), 0.45, 0.975), (99, 0.45, 0.975)]}
    bola = [(0, 0.98, 0.99), (T(1.5), 0.98, 0.99), (T(2.35), 0.50, 0.93), (T(2.5), 0.50, 0.93), (T(2.8), 0.50, 1.0)]
    cena(7.4, "90' · O canto|do 2-2", 5, jogadores(pos, mov, mostrar={"clovis"}, subs=True), vista="cheio_defesa",
         placar="2–1", minuto="90'", golo=(T(2.85), "2–2", "André Clóvis"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "«10 minutos loucos»", "estilo": "coral",
                  "t0": T(3.6), "t1": 6.6}],
         setas=[{"pts": [(0.98, 0.99), (0.50, 0.93)], "t0": T(1.5), "t1": T(2.35), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.93), (0.50, 1.0)], "t0": T(2.5), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("clovis", T(2.2), 6.6)])

    # 90+4': Horta
    bola = [(0, 0.50, 0.20), (T(5.2), 0.50, 0.20), (T(5.6), 0.545, 0.0)]
    pos = {k: v_ for k, v_ in pos.items()}
    pos.update({"ewerton": (0.5, 0.03), "horta": (0.50, 0.30), "gabriel": (0.62, 0.28), "navarro": (0.30, 0.30),
                "moutinho": (0.70, 0.30), "pau": (0.38, 0.28), "gorby": (0.46, 0.42), "travassos": (0.14, 0.46),
                "gomez": (0.86, 0.46), "bajrami": (0.40, 0.52), "barcia": (0.60, 0.52), "michelis": (0.40, 0.16),
                "correia": (0.60, 0.16), "costa": (0.20, 0.16), "domingos": (0.80, 0.16), "ceitil": (0.40, 0.24),
                "kahraman": (0.60, 0.24), "messeguem": (0.50, 0.26), "zamora": (0.30, 0.22),
                "guilherme": (0.70, 0.22), "clovis": (0.44, 0.30), "bernardo": (0.5, 0.60)})
    cena(9.2, "90+4' · Horta|decide", 6, jogadores(pos, mostrar=(), subs=True),
         vista="cheio_ataque", placar="2–2", minuto="90+4'", golo=(T(5.65), "3–2", "Ricardo Horta"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.22, "y": 0.09, "texto": "500 jogos · 3–2", "estilo": "coral",
                  "t0": T(6.0), "t1": 8.4},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "Gabri Martínez ganha a grande penalidade",
                  "estilo": "escuro", "t0": T(1.0), "t1": T(4.0)}],
         setas=[{"pts": [(0.50, 0.20), (0.545, 0.0)], "t0": T(5.2), "t1": T(5.6), "tipo": "remate"}],
         destaques=[("horta", T(3.0), 8.4)])

    cena(6.9, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="3–2",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8.0, "Partilha com o teu|amigo bracarense", 8, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 7.6
    return v, cenas


TIPO = "jogo"
TEMA = "Braga 3-2 Viseu: 2-2 aos 90' e a grande penalidade do Horta aos 90+4'"
MATCH_ID = "20261222-P1-spbraga-academicoviseu"
HORA = "12:30"
POSTS = {
    "tiktok": "2-1, 2-2 aos 90'… e o 3-2 só aos 90+4' 😮 Quem o fez? No dia dos 500 jogos dele. "
              "#futebol #braga #ligaportugal #agenteclaudio #horta",
    "instagram": "Braga 3-2 Académico de Viseu (15.ª jornada): Gabriel Silva (44') abriu, Mortimer (69') empatou, "
                 "Pau Víctor (76', g.p.) voltou a pôr o Braga na frente e o Clóvis (90') empatou. Aos 90+4', "
                 "Ricardo Horta, no dia dos 500 jogos, converteu a segunda grande penalidade. 23 remates contra 7. "
                 "O Agente Claudio dava 70% ao Braga ✅ #braga #ligaportugal #horta #agenteclaudio "
                 "+18 · joga com responsabilidade",
    "youtube": {"titulo": "Braga 3-2 Viseu: o 3.º golo aos 90+4' #shorts",
                "descricao": "O Braga ganhava 2-1, o Viseu empatou aos 90' e o Horta, nos seus 500 jogos, decidiu "
                             "de grande penalidade. Os golos no quadro tático e os números do jogo.\n"
                             "#braga #ligaportugal #agenteclaudio"},
    "x": "Braga 3-2 Viseu: 2-1 (76'), 2-2 (90') e o Horta decide aos 90+4', no dia dos 500 jogos. "
         "23 remates contra 7. Agente Claudio: 70% Braga ✅ #braga #ligaportugal",
}


def _desenho_casaco(d, caixa):
    """Relógio nos 90' com um casaco pendurado: o adepto que ia sair."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse((cx - 150, cy - 170, cx + 150, cy + 130), fill=CREME, outline=CORAL, width=10)
    d.text((cx, cy - 20), "90'", font=fonte(PRETO, 110), fill=FUNDO, anchor="mm")
    d.text((cx, cy + 210), "…e depois 90+4'", font=fonte(PRETO, 52), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O bracarense aos 90', 2-2, a vestir o casaco:", "desenho": _desenho_casaco,
     "baixo": "Aos 90+4' voltou a tirá-lo",
     "fala": "Eu dava 70% ao Braga. Os nervos não entraram na conta.",
     "legenda": "Casaco vestido, casaco despido 🤖🧥 #braga #ligaportugal #horta #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Aos 76'", "dir": "Aos 90+4'",
     "desenho_esq": "placar:2–1", "desenho_dir": "placar:3–2",
     "baixo": "Braga 3-2 Viseu: pelo meio, um 2-2 para ninguém dormir",
     "legenda": "Do 2-1 ao 3-2 com susto pelo meio ⚽🤖 #braga #ligaportugal #agenteclaudio +18"},
]
