"""Frosinone 2-6 Lazio (Serie A, 16.ª jornada, Stadio Benito Stirpe, 18 dez 2026). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo.

Fontes (verificadas a 18 dez 2026):
- ESPN (summary 401875016, keyEvents, onzes e estatísticas): 29' Dele-Bashiru (pé direito, centro da área, assist.
  Isaksen, contra-ataque); 44' Isaksen (pé esquerdo, lado direito da área, assist. Dele-Bashiru); 46' Rovella
  (centro da área, contra-ataque); 55' Rovella (de fora da área, assist. Nuno Tavares, após canto); 63' Zaccagni
  (assist. Frattesi); 64' Frattesi (de muito perto); 82' Raimondo (grande penalidade); 86' Schmid (contra-ataque,
  assist. Zerbin). Remates 21-17 (Frosinone-Lazio), à baliza 8-10, posse 49-51, cantos 5-4. Onzes e camisolas ESPN.
- Football Italia e beIN Sports (18 dez): mesmos golos; Lazio líder com 42 pontos (13 vitórias e 3 empates em 16
  jogos), 8 pontos à frente (beIN); Frosinone 6.º antes do jogo; grande penalidade de Diogo Leite sobre Raimondo;
  Supercoppa com a Inter a 22 dez. Zaccagni e Frattesi com 1 minuto de intervalo (63' e 64').
- DIVERGÊNCIAS: o 2.º golo de Rovella é 54' ou 55' (segui 55', ESPN); o n.º de jogos sem marcar de Rovella varia
  entre as fontes (não uso); os minutos da grande penalidade vão de 81' a 82' (segui 82', ESPN). Sem declarações
  de treinadores confirmadas.
- Agente Claudio: o modelo não deu a Lazio como favorita com folga suficiente para cartão: não há cartão.
Cores: Lazio azul-céu; Frosinone a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
CEU = (110, 180, 230)

FALAS = [
    ("Vinte e um remates contra dezassete. E o Frosinone perdeu em casa por seis a dois. Como?",
     "21 remates contra 17. E o Frosinone perdeu em casa por 6-2. Como?"),
    ("A Lazio chegava líder, sem perder em dezasseis jogos. O Frosinone, sexto classificado, jogava em casa.",
     "A Lazio chegava líder, sem perder em 16 jogos. O Frosinone, 6.º classificado, jogava em casa."),
    ("Aos vinte e nove, contra-ataque: o Íssaksen serve, e o Dele Bachíru remata. Zero a um.",
     "Aos 29', contra-ataque: o Isaksen serve e o Dele-Bashiru remata. 0-1."),
    ("Mesmo antes do intervalo, a troca é ao contrário: o Dele Bachíru serve, e o Íssaksen, de pé esquerdo, faz "
     "zero a dois.",
     "Mesmo antes do intervalo, a troca é ao contrário: o Dele-Bashiru serve e o Isaksen, de pé esquerdo, faz 0-2."),
    ("Na segunda parte, o Rovéla aproveita a defesa do guarda-redes e faz o terceiro. Aos cinquenta e cinco, de "
     "fora da área, o quarto.",
     "Na 2.ª parte, o Rovella aproveita a defesa do guarda-redes e faz o 3.º. Aos 55', de fora da área, o 4.º."),
    ("Aos sessenta e três, o Zacánhi faz o quinto. Um minuto depois, o Fratézi faz o sexto. Quatro golos em "
     "dezoito minutos.",
     "Aos 63', o Zaccagni faz o 5.º. Um minuto depois, o Frattesi faz o 6.º. 4 golos em 18 minutos."),
    ("Só depois, aos oitenta e dois, uma grande penalidade do Raimôndo, e aos oitenta e seis o Chmit. Dois a "
     "seis.",
     "Só depois, aos 82', uma grande penalidade do Raimondo, e aos 86' o Schmid. 2-6."),
    ("O Frosinone rematou mais, vinte e um contra dezassete. Mas a Lazio acertou dez na baliza, contra oito.",
     "O Frosinone rematou mais, 21 contra 17. Mas a Lazio acertou 10 na baliza, contra 8."),
    ("Partilha com o teu amigo laziale que já está a escolher o lugar na vitrine para a taça. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo laziale que já está a escolher o lugar na vitrine para a taça. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.14, 5.91, 5.03, 6.79, 7.39, 6.79, 6.24, 5.91, 8.77]

# a = Lazio (ataca para cima, em baixo, azul-céu); b = Frosinone (em cima, a creme)
LAZ = {"mandas": ("Mandas", 35, (0.50, 0.95)), "prov": ("Provstgaard", 25, (0.38, 0.84)),
       "leite": ("Diogo Leite", 2, (0.62, 0.84)), "tavares": ("Nuno Tavares", 17, (0.15, 0.80)),
       "floriani": ("Floriani", 15, (0.85, 0.80)), "bela": ("Belahyane", 21, (0.50, 0.70)),
       "rovella": ("Rovella", 6, (0.34, 0.62)), "dele": ("Dele-Bashiru", 7, (0.66, 0.62)),
       "zacc": ("Zaccagni", 10, (0.22, 0.46)), "noslin": ("Noslin", 14, (0.50, 0.44)),
       "isaksen": ("Isaksen", 11, (0.78, 0.47))}
FRO = {"palm": ("Palmisani", 22, (0.50, 0.05)), "oyono": ("Oyono", 20, (0.15, 0.18)),
       "cittadini": ("Cittadini", 2, (0.38, 0.15)), "calvani": ("Calvani", 3, (0.62, 0.15)),
       "bracaglia": ("Bracaglia", 79, (0.85, 0.18)), "calo": ("Calò", 14, (0.40, 0.29)),
       "masini": ("Masini", 73, (0.60, 0.29)), "kvern": ("Kvernadze", 17, (0.20, 0.37)),
       "schmid": ("Schmid", 10, (0.50, 0.38)), "ghed": ("Ghedjemis", 7, (0.80, 0.37)),
       "bobcek": ("Bobcek", 89, (0.50, 0.48))}
SUBS = {"floriani": ("Lazzari", 29), "dele": ("Frattesi", 16), "zacc": ("Pinamonti", 9),
        "isaksen": ("Cancellieri", 22), "noslin": ("Gudmundsson", 80),
        "kvern": ("Raimondo", 9), "bracaglia": ("Zerbin", 24), "ghed": ("Tchato", 90),
        "calo": ("El Azzouzi", 34), "bobcek": ("Terzic", 71)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", LAZ), ("b", FRO)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if jid in subs:
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "21 REMATES · 17", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "EM CASA", f1, "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–6", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.8)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Frosinone", "Lazio", 21, 17, CEU, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Frosinone", "Lazio", 8, 10, CEU, suave((t - T(2.4)) / 0.3), rotulo="À baliza")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1090, "4 GOLOS EM 18 MINUTOS", fonte(PRETO, 46), "coral", int(255 * k))
        pilula(q.d, W / 2, 1220, "46' A 64' · DE 0–2 PARA 0–6", fonte(SANS_B, 34), "escuro", int(255 * k))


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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "42 PONTOS", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "+8 · LÍDER", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Frosinone", "Lazio", abrev=("FRO", "LAZ"), cor_a=CEU, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Football Italia e beIN Sports")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(6.0, "Como a Lazio|fez seis fora?", 0, jogadores(), vista="cheio", placar="2–6", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.7

    cena(6.8, "O contexto|do jogo", 1, jogadores(mostrar={"rovella", "schmid"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Frosinone · 6.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(3.6), "t1": 6.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "16 jogos sem perder", "estilo": "coral",
                  "t0": T(0.4), "t1": T(3.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Lazio · líder · 4-3-3", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.8}])

    # 2. 29': contra-ataque, Isaksen serve e Dele-Bashiru remata (vista do ataque)
    pos = {"palm": (0.5, 0.03), "oyono": (0.18, 0.09), "cittadini": (0.40, 0.08), "calvani": (0.60, 0.08),
           "bracaglia": (0.82, 0.10), "calo": (0.40, 0.30), "masini": (0.60, 0.30), "kvern": (0.24, 0.30),
           "schmid": (0.50, 0.36), "ghed": (0.78, 0.32), "bobcek": (0.50, 0.44), "mandas": (0.5, 0.97),
           "prov": (0.40, 0.55), "leite": (0.60, 0.55), "tavares": (0.15, 0.50), "floriani": (0.85, 0.60),
           "bela": (0.50, 0.44), "rovella": (0.36, 0.40), "zacc": (0.24, 0.30), "noslin": (0.50, 0.20)}
    pos.update({"dele": (0.62, 0.30), "isaksen": (0.78, 0.38)})
    mov = {"isaksen": vai((0.78, 0.40), (0.76, 0.24), T(0.5), T(1.8), 99),
           "dele": vai((0.62, 0.34), (0.58, 0.14), T(1.2), T(2.8), 99)}
    bola = [(0, 0.78, 0.40), (T(0.5), 0.78, 0.40), (T(1.8), 0.76, 0.24), (T(2.2), 0.76, 0.24), (T(2.9), 0.58, 0.14),
            (T(3.6), 0.58, 0.14), (T(4.0), 0.54, 0.0)]
    cena(5.9, "29' · Contra-ataque|e golo", 2, jogadores(pos, mov, mostrar={"isaksen", "dele"}),
         vista="cheio_ataque", placar="0–0", minuto="29'", golo=(T(4.05), "0–1", "Dele-Bashiru"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.58, 0.14), "t0": T(3.5), "t1": T(4.1)}],
         setas=[{"pts": [(0.76, 0.24), (0.58, 0.14)], "t0": T(2.2), "t1": T(2.9), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.14), (0.54, 0.0)], "t0": T(3.6), "t1": T(4.0), "tipo": "remate"}],
         destaques=[("isaksen", T(1.6), T(2.8)), ("dele", T(2.8), 5.9)])

    # 3. 44': Dele-Bashiru serve, Isaksen remata de pé esquerdo, lado direito da área
    pos2 = dict(pos)
    pos2.update({"dele": (0.60, 0.22), "isaksen": (0.80, 0.22), "noslin": (0.50, 0.16)})
    mov = {"dele": vai((0.60, 0.26), (0.62, 0.18), T(2.4), T(3.4), 99),
           "isaksen": vai((0.84, 0.28), (0.76, 0.12), T(3.6), T(4.8), 99)}
    bola = [(0, 0.60, 0.26), (T(2.4), 0.60, 0.26), (T(3.4), 0.62, 0.18), (T(3.9), 0.62, 0.18), (T(4.8), 0.76, 0.12),
            (T(5.5), 0.76, 0.12), (T(5.95), 0.46, 0.0)]
    cena(7.2, "44' · A troca|ao contrário", 3, jogadores(pos2, mov, mostrar={"isaksen", "dele"}),
         vista="cheio_ataque", placar="0–1", minuto="44'", golo=(T(6.0), "0–2", "Isaksen"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.76, 0.12), "t0": T(5.4), "t1": T(6.0)}],
         setas=[{"pts": [(0.62, 0.18), (0.76, 0.12)], "t0": T(3.9), "t1": T(4.8), "tipo": "passe", "n": 1},
                {"pts": [(0.76, 0.12), (0.46, 0.0)], "t0": T(5.5), "t1": T(5.95), "tipo": "remate"}],
         destaques=[("dele", T(2.4), T(3.6)), ("isaksen", T(3.6), 7.2)])

    # 4. Rovella: 46' (recarga) e 55' (de fora da área)
    pos3 = dict(pos)
    pos3.update({"rovella": (0.40, 0.20), "dele": (0.62, 0.20), "isaksen": (0.78, 0.22), "noslin": (0.50, 0.16)})
    mov = {"rovella": [(0, 0.40, 0.26), (T(1.2), 0.40, 0.26), (T(2.8), 0.46, 0.10), (T(4.2), 0.46, 0.10),
                       (T(5.2), 0.44, 0.34), (99, 0.44, 0.34)]}
    bola = [(0, 0.62, 0.20), (T(1.2), 0.62, 0.20), (T(2.0), 0.50, 0.04), (T(2.8), 0.50, 0.04), (T(3.2), 0.46, 0.10),
            (T(4.0), 0.5, 0.0), (T(5.2), 0.44, 0.34), (T(6.0), 0.44, 0.34), (T(6.5), 0.46, 0.0)]
    c = cena(7.8, "46' e 55' · O duplo|do Rovella", 4, jogadores(pos3, mov, mostrar={"rovella"}),
             vista="cheio_ataque", placar="0–2", minuto="46'", bola=bola,
             formas=[{"tipo": "rotulo", "x": 0.74, "y": 0.30, "texto": "recarga", "estilo": "escuro",
                      "t0": T(2.8), "t1": T(4.6)},
                     {"tipo": "rotulo", "x": 0.74, "y": 0.45, "texto": "de fora da área", "estilo": "coral",
                      "t0": T(5.3), "t1": 7.8}],
             setas=[{"pts": [(0.44, 0.34), (0.46, 0.0)], "t0": T(6.0), "t1": T(6.5), "tipo": "remate"}],
             destaques=[("rovella", T(1.0), 7.8)])
    c.golos = [(T(4.05), "0–3", "Rovella"), (T(6.55), "0–4", "Rovella")]

    # 5. 63' Zaccagni e 64' Frattesi: dois golos em 1 minuto
    mov = {"zacc": vai((0.22, 0.40), (0.40, 0.14), T(0.1), T(1.2), 99)}
    bola = [(0, 0.22, 0.40), (T(0.1), 0.22, 0.40), (T(1.2), 0.40, 0.14), (T(1.4), 0.40, 0.14), (T(1.8), 0.62, 0.0),
            (T(3.4), 0.5, 0.08), (T(4.0), 0.5, 0.06), (T(4.4), 0.5, 0.0)]
    c = cena(7.2, "63' e 64' · Dois golos|em um minuto", 5,
             jogadores(pos3, mov, mostrar={"zacc"}, subs=("dele",)), vista="cheio_ataque", placar="0–4",
             minuto="63'", bola=bola,
             formas=[{"tipo": "cone", "de": (0.40, 0.14), "t0": T(1.3), "t1": T(1.9)},
                     {"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "4 golos em 18 minutos", "estilo": "coral",
                      "t0": T(4.9), "t1": 7.2}],
             destaques=[("zacc", T(0.6), 7.2)])
    c.golos = [(T(1.9), "0–5", "Zaccagni"), (T(4.45), "0–6", "Frattesi")]

    # 6. 82' grande penalidade (Raimondo) e 86' Schmid (vista da defesa da Lazio)
    posd = {"mandas": (0.5, 0.97), "prov": (0.38, 0.90), "leite": (0.62, 0.90), "tavares": (0.15, 0.84),
            "floriani": (0.85, 0.84), "bela": (0.50, 0.78), "rovella": (0.34, 0.74), "dele": (0.66, 0.74),
            "zacc": (0.30, 0.60), "noslin": (0.60, 0.58), "isaksen": (0.78, 0.60), "palm": (0.5, 0.20),
            "oyono": (0.15, 0.56), "cittadini": (0.38, 0.50), "calvani": (0.62, 0.50), "bracaglia": (0.85, 0.56),
            "calo": (0.40, 0.64), "masini": (0.60, 0.64), "kvern": (0.24, 0.66), "schmid": (0.60, 0.80),
            "ghed": (0.78, 0.66), "bobcek": (0.50, 0.70)}
    mov = {"kvern": vai((0.50, 0.76), (0.50, 0.855), T(0.5), T(1.2), 99),
           "schmid": vai((0.66, 0.80), (0.54, 0.915), T(4.0), T(5.0), 99)}
    bola = [(0, 0.50, 0.855), (T(2.9), 0.50, 0.855), (T(3.3), 0.46, 1.0), (T(3.6), 0.78, 0.72),
            (T(4.3), 0.66, 0.80), (T(5.0), 0.54, 0.915), (T(5.45), 0.45, 1.0)]
    c = cena(6.8, "82' e 86' · O Frosinone|responde", 6,
             jogadores(posd, mov, mostrar={"kvern", "schmid"}, subs=("kvern", "bracaglia", "ghed", "calo", "bobcek",
                                                                   "dele", "zacc", "isaksen", "noslin")),
             vista="cheio_defesa", placar="0–6", minuto="82'", bola=bola,
             formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "grande penalidade", "estilo": "coral",
                      "t0": T(1.6), "t1": T(3.5)}],
             setas=[{"pts": [(0.66, 0.80), (0.54, 0.915)], "t0": T(4.3), "t1": T(5.0), "tipo": "passe", "n": 1},
                    {"pts": [(0.54, 0.915), (0.45, 1.0)], "t0": T(5.0), "t1": T(5.45), "tipo": "remate"}],
             destaques=[("kvern", T(0.5), T(3.5)), ("schmid", T(4.0), 6.8)])
    c.golos = [(T(3.4), "1–6", "Raimondo"), (T(5.5), "2–6", "Schmid")]

    # 7. números
    cena(6.4, "Os números que|ninguém te mostrou", 7, jogadores(), vista="cheio", placar="2–6", minuto="FIM",
         sobreposicao=numeros)

    # 8. partilha
    c = cena(9.0, "Partilha com o teu|amigo laziale", 8, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.6
    return v, cenas


TIPO = "jogo"
TEMA = "Frosinone 2-6 Lazio: 21 remates em casa, 0-2 ao intervalo e quatro golos em 18 minutos"
MATCH_ID = "20261218-I1-frosinone-lazio"
HORA = "21:30"
POSTS = {
    "tiktok": "21 remates contra 17 e o Frosinone perdeu 6-2 em casa 😮 Como? #futebol #serieA #lazio "
              "#agenteclaudio #futeboltiktok",
    "instagram": "Frosinone 2-6 Lazio: o Frosinone rematou mais (21-17), mas a Lazio fez 0-2 ao intervalo e "
                 "quatro golos em 18 minutos na 2.ª parte (46', 55', 63' e 64'). A Lazio é líder com 42 "
                 "pontos, 8 à frente do 2.º. #serieA #lazio #frosinone #agenteclaudio +18 · joga com "
                 "responsabilidade",
    "youtube": {"titulo": "Frosinone 2-6 Lazio: 21 remates e 4 golos em 18 min #shorts",
                "descricao": "A Lazio líder goleou fora na Serie A. Os golos explicados no quadro tático e os "
                             "números do jogo.\n#serieA #lazio #agenteclaudio"},
    "x": "Frosinone 2-6 Lazio: 21 remates contra 17, 0-2 ao intervalo e 4 golos em 18 minutos na 2.ª parte. "
         "A Lazio é líder com 42 pontos. #serieA #lazio",
}


def _desenho_eficiencia(d, caixa):
    """Muitos remates (21) vs poucos golos (2) contra 17 remates e 6 golos: dois alvos."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for dx, n, cor in ((-190, "21", CREME), (190, "17", CORAL)):
        for r, c_ in ((130, cor), (95, FUNDO), (60, cor), (25, FUNDO)):
            d.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), fill=c_)
        d.text((cx + dx, cy + 190), n, font=fonte(PRETO, 70), fill=CREME, anchor="mm")
    d.text((cx, cy - 190), "remates", font=fonte(PRETO, 48), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Frosinone: 21 remates em casa", "desenho": _desenho_eficiencia,
     "baixo": "Lazio: 17 remates e seis golos. Pontaria é tudo",
     "fala": "Não é quantos tentas. É quantos entram.",
     "legenda": "21 remates vs 6 golos da Lazio 🎯🤖 #serieA #lazio #frosinone #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "0-2 ao intervalo", "dir": "Segunda parte: quatro golos em 18 minutos",
     "desenho_esq": "placar:0–2", "desenho_dir": "placar:0–6",
     "baixo": "Frosinone 2-6 Lazio: o intervalo foi só o aquecimento",
     "legenda": "Expectativa vs realidade em Frosinone ⏱️🤖 #serieA #lazio #frosinone #agenteclaudio +18"},
]
