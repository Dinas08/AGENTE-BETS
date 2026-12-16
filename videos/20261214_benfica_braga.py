"""Benfica 3-2 Sp. Braga (Liga Portugal, 14.ª jornada, Luz, 14 dez 2026, 20h15). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo (só a antevisão).

Fontes (verificadas a 14 dez 2026):
- ESPN (summary 401885368, keyEvents e comentário): 23' Schjelderup (pé direito, lado direito da área, ângulo
  superior esquerdo, assist. Bah); 51' Pau Víctor (assist. Horta, golo confirmado pelo VAR); 58' Echeverri (assist.
  Lenglet); 62' Horta (de fora da área, assist. Gorby); 89' e 90' cabeçadas de Palhinha defendidas por Bernardo
  Fontes (cruzamentos de Sudakov e Lukébakio); 90+5' remate de Prestianni defendido por Fontes (assist. Lenglet) e
  Palhinha, "de muito perto", faz o 3-2. Remates 27-12, à baliza 10-5, cantos 8-4, posse 61-39%, amarelos 2-4.
  Substituições do Benfica: 73' Rafa e Lukébakio, 76' Sudakov. Onzes e camisolas do ESPN.
- Mais Futebol/Sapo/DN (ordem e minutos dos golos iguais ao ESPN): Benfica 7.ª vitória seguida na Liga, 2.º com 37
  pontos, a 3 do Porto e 7 do Sporting; Braga 6.º com 21. O Jogo/Mais Futebol deram 403 no WebFetch: li os
  resumos da pesquisa (golo de Palhinha no último lance).
- DIVERGÊNCIAS: o minuto do golo varia (90+4' num resumo inglês, 95' num tweet); segui 90+5' (ESPN, DN, Sapo, O Jogo).
  Um resumo de pesquisa trocou o marcador do 2-1; segui o ESPN e o DN. Sem declarações de Marco Silva nas fontes
  abertas: não as uso.
- Agente Claudio: o modelo dava vitória do Benfica (58%) e acertou; a dica do canal também (msg 546).
Cores: Benfica vermelho; Braga a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 35, 45)

FALAS = [
    ("Vinte e sete remates. Dois a dois aos sessenta e dois minutos. E o Benfica só ganhou aos noventa mais cinco. "
     "Como?",
     "27 remates. 2-2 aos 62 minutos. E o Benfica só ganhou aos 90+5. Como?"),
    ("O Benfica, segundo, tinha seis vitórias seguidas na Liga e recebia o Braga na Luz. Mas a Luz ia sofrer.",
     "O Benfica, 2.º, tinha 6 vitórias seguidas na Liga e recebia o Braga na Luz. Mas a Luz ia sofrer."),
    ("Aos vinte e três, o Bá cruza, e o Schélderup remata de pé direito para o ângulo. Um a zero.",
     "Aos 23', o Bah cruza e o Schjelderup remata de pé direito para o ângulo. 1-0."),
    ("Depois, três golos em onze minutos. O Pau Víctor empata, depois do VAR. O Echeverri volta a pôr o Benfica à "
     "frente. E o Horta, de fora da área, faz dois a dois.",
     "Depois, 3 golos em 11 minutos. O Pau Víctor empata, depois do VAR. O Echeverri volta a pôr o Benfica à frente. "
     "E o Horta, de fora da área, faz 2-2."),
    ("O Benfica mexeu: entraram o Rafa, o Lukébakio e o Sudákov. E os cruzamentos começaram a chover. Duas "
     "cabeçadas do Palinha, duas defesas do Bernardo Fontes.",
     "O Benfica mexeu: entraram o Rafa, o Lukébakio e o Sudakov. E os cruzamentos começaram a chover. 2 cabeçadas "
     "do Palhinha, 2 defesas do Bernardo Fontes."),
    ("Aos noventa mais cinco, o Prestiani remata, o Fontes defende… e o Palinha, ali mesmo, empurra para a baliza. "
     "Três a dois, no último lance.",
     "Aos 90+5', o Prestianni remata, o Fontes defende… e o Palhinha, ali mesmo, empurra para a baliza. 3-2, no "
     "último lance."),
    ("Foram vinte e sete remates contra doze, dez à baliza contra cinco, e oito cantos contra quatro. O Agente "
     "Claudio dava cinquenta e oito por cento ao Benfica.",
     "Foram 27 remates contra 12, 10 à baliza contra 5, e 8 cantos contra 4. O Agente Claudio dava 58% ao "
     "Benfica."),
    ("Partilha com o teu amigo benfiquista que foi apagar as luzes aos noventa minutos… e acendeu-as aos noventa e "
     "cinco. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que foi apagar as luzes aos 90 minutos… e acendeu-as aos 95. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.57, 5.96, 5.30, 9.10, 8.83, 7.89, 8.88, 9.32]

# ------------------------------------------------------------------ onzes (Benfica ataca para cima)
SLB = {"trubin": ("Trubin", 1, (0.50, 0.95)), "dahl": ("Dahl", 26, (0.15, 0.80)), "lenglet": ("Lenglet", 2, (0.38, 0.84)),
       "circati": ("Circati", 3, (0.62, 0.84)), "bah": ("Bah", 6, (0.85, 0.80)),
       "palhinha": ("Palhinha", 36, (0.40, 0.68)), "aursnes": ("Aursnes", 8, (0.62, 0.68)),
       "presta": ("Prestianni", 25, (0.20, 0.50)), "echev": ("Echeverri", 30, (0.50, 0.52)),
       "schj": ("Schjelderup", 21, (0.80, 0.50)), "pavlidis": ("Pavlidis", 14, (0.50, 0.44))}
BRA = {"fontes": ("Bernardo Fontes", 31, (0.50, 0.05)), "travassos": ("Travassos", 7, (0.15, 0.18)),
       "barcia": ("Barcia", 22, (0.38, 0.15)), "barisic": ("Barisic", 37, (0.62, 0.15)),
       "gomez": ("Víctor Gómez", 2, (0.85, 0.18)), "moutinho": ("Moutinho", 8, (0.40, 0.29)),
       "gorby": ("Gorby", 29, (0.60, 0.29)), "gsilva": ("Gabriel Silva", 11, (0.20, 0.37)),
       "pau": ("Pau Víctor", 10, (0.50, 0.37)), "horta": ("Horta", 21, (0.80, 0.37)),
       "milos": ("Milosevic", 17, (0.50, 0.47))}
# depois das substituições (73'-76')
SUBS = {"echev": ("Rafa", 27), "schj": ("Lukébakio", 11), "aursnes": ("Sudakov", 10)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SLB), ("b", BRA)):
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


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "27 REMATES", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2–2 AOS 62'", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–2 AOS 90+5'", fonte(PRETO, 80), "creme", int(255 * k), pad=50)
    k = suave((t - T(5.1)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "BENFICA · 2.º", fonte(PRETO, 64), "creme", int(255 * k), pad=46)
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "6 VITÓRIAS SEGUIDAS", fonte(PRETO, 60), "coral", int(255 * k), pad=40)
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "NA LUZ · 20H15", fonte(SANS_B, 40), "escuro", int(255 * k))


def golos_lista(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("51'", "PAU VÍCTOR", "1–1", "creme", 1.9), ("58'", "ECHEVERRI", "2–1", "coral", 4.0),
             ("62'", "HORTA", "2–2", "creme", 6.3)]
    for i, (m, n, p, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 680 + i * 190
        pilula(d, W / 2, y, f"{m} · {p}", fonte(PRETO, 76), est, int(255 * k), pad=46)
        d.text((W / 2, y + 80), n, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - 3.2) / 0.25) * suave((4.2 - t) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1290, "GOLO CONFIRMADO PELO VAR", fonte(SANS_B, 34), "escuro", int(255 * k))


def cruzamentos(v, q, t):
    fundo(q, 1060, 1330, 150)
    d = q.d
    k = suave((t - 5.4) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1150, "89' · 90'  CABEÇADAS DEFENDIDAS", fonte(PRETO, 44), "coral", int(255 * k), pad=40)
    k = suave((t - 7.0) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1260, "8 CANTOS · 4 PARA O BRAGA", fonte(SANS_B, 34), "escuro", int(255 * k))


def cartao_palhinha(v, q, t):
    cartao(q, 210, 1080, "Palhinha", "Marcou aos 90+5'", "36", VERM,
           suave((t - T(5.0)) / 0.25) * suave((8.2 - t) / 0.25))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 620, "Benfica", "Braga", 27, 12, VERM, suave((t - T(0.5)) / 0.3), rotulo="Remates")
    barra(q, 820, "Benfica", "Braga", 10, 5, VERM, suave((t - T(1.9)) / 0.3), rotulo="À baliza")
    barra(q, 1020, "Benfica", "Braga", 8, 4, VERM, suave((t - T(3.8)) / 0.3), rotulo="Cantos")
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1230, "AGENTE CLAUDIO: BENFICA 58% ✓", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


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
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "90' · LUZ OFF", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "95' · LUZ ON", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Benfica", "Sp Braga", abrev=("SLB", "SCB"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Mais Futebol, DN, Sapo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(6.5, "Como o Benfica só|ganhou aos 90+5?", 0, jogadores(), vista="cheio", placar="3–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 6.2

    # 1. contexto
    cena(6.4, "O Benfica|na Luz", 1, jogadores(), vista="cheio", placar="0–0", minuto="0'",
         sobreposicao=contexto)

    # 2. 23': Bah cruza, Schjelderup remata (vista do ataque)
    pos = {"fontes": (0.5, 0.03), "travassos": (0.26, 0.11), "barcia": (0.42, 0.09), "barisic": (0.58, 0.09),
           "gomez": (0.74, 0.11), "moutinho": (0.42, 0.22), "gorby": (0.58, 0.22), "gsilva": (0.24, 0.30),
           "pau": (0.50, 0.30), "horta": (0.76, 0.30), "milos": (0.52, 0.42), "pavlidis": (0.48, 0.16),
           "echev": (0.40, 0.28), "presta": (0.24, 0.22), "palhinha": (0.44, 0.40), "aursnes": (0.58, 0.40),
           "dahl": (0.12, 0.40), "lenglet": (0.40, 0.52), "circati": (0.60, 0.52)}
    mov = {"bah": vai((0.88, 0.40), (0.90, 0.20), T(0.3), T(1.3), 99),
           "schj": vai((0.74, 0.30), (0.70, 0.17), T(1.2), T(2.2), 99),
           "fontes": [(0, 0.5, 0.03), (T(3.4), 0.5, 0.03), (T(3.8), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.88, 0.40), (T(0.3), 0.88, 0.40), (T(1.3), 0.90, 0.20), (T(1.7), 0.90, 0.20), (T(2.3), 0.70, 0.17),
            (T(3.0), 0.70, 0.17), (T(3.4), 0.455, 0.0)]
    cena(5.8, "23' · O ângulo|do Schjelderup", 2, jogadores(pos, mov, mostrar={"bah", "schj"}), vista="cheio_ataque",
         placar="0–0", minuto="23'", golo=(T(3.45), "1–0", "Schjelderup"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.70, 0.17), "t0": T(2.9), "t1": T(3.6)}],
         setas=[{"pts": [(0.90, 0.20), (0.70, 0.17)], "t0": T(1.3), "t1": T(2.3), "tipo": "passe", "n": 1},
                {"pts": [(0.70, 0.17), (0.455, 0.0)], "t0": T(3.0), "t1": T(3.4), "tipo": "remate"}],
         destaques=[("bah", T(0.3), T(1.8)), ("schj", T(1.8), 5.6)])

    # 3. três golos em onze minutos
    cena(9.4, "51'–62' · Três golos|em 11 minutos", 3, jogadores(), vista="cheio",
         placar="1–0", minuto="51'", sobreposicao=golos_lista)

    # 4/5. 89'-90+5': cruzamentos e golo (vista do ataque)
    pos = {"fontes": (0.5, 0.03), "travassos": (0.28, 0.10), "barcia": (0.42, 0.08), "barisic": (0.58, 0.08),
           "gomez": (0.72, 0.10), "moutinho": (0.40, 0.14), "gorby": (0.60, 0.14), "gsilva": (0.22, 0.16),
           "pau": (0.50, 0.18), "horta": (0.78, 0.16), "milos": (0.50, 0.24), "pavlidis": (0.54, 0.12),
           "echev": (0.30, 0.20), "presta": (0.34, 0.15), "palhinha": (0.46, 0.14), "aursnes": (0.62, 0.30),
           "schj": (0.80, 0.30), "dahl": (0.22, 0.40), "lenglet": (0.40, 0.34), "circati": (0.60, 0.40),
           "bah": (0.86, 0.34)}
    mov = {"palhinha": [(0, 0.42, 0.22), (T(1.4), 0.46, 0.15), (T(2.0), 0.46, 0.15), (99, 0.46, 0.15)],
           "aursnes": vai((0.62, 0.30), (0.88, 0.22), T(0.2), T(1.0), 99)}
    bola = [(0, 0.88, 0.22), (T(0.9), 0.88, 0.22), (T(1.6), 0.47, 0.14), (T(2.0), 0.47, 0.14), (T(2.4), 0.48, 0.0),
            (T(2.7), 0.50, 0.04), (T(3.2), 0.50, 0.04), (T(4.6), 0.47, 0.14)]
    cena(9.2, "89' · Duas cabeçadas|e duas defesas", 4,
         jogadores(pos, mov, mostrar={"palhinha", "fontes"}, subs=True), vista="cheio_ataque",
         placar="2–2", minuto="89'", bola=bola, sobreposicao=cruzamentos,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "Fontes defende", "estilo": "escuro",
                  "t0": T(2.5), "t1": T(4.5)}],
         setas=[{"pts": [(0.88, 0.22), (0.47, 0.14)], "t0": T(0.9), "t1": T(1.6), "tipo": "passe", "n": 1},
                {"pts": [(0.47, 0.14), (0.48, 0.0)], "t0": T(1.9), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("palhinha", T(1.4), 8.0)])

    pos2 = dict(pos)
    pos2.update({"presta": (0.30, 0.14), "palhinha": (0.48, 0.10)})
    mov = {"presta": vai((0.30, 0.14), (0.34, 0.13), T(0.4), T(1.0), 99),
           "palhinha": vai((0.48, 0.14), (0.50, 0.05), T(3.2), T(4.0), 99),
           "fontes": [(0, 0.5, 0.03), (T(1.7), 0.5, 0.03), (T(2.6), 0.54, 0.03), (99, 0.54, 0.03)]}
    bola = [(0, 0.34, 0.13), (T(1.1), 0.34, 0.13), (T(1.7), 0.52, 0.02), (T(3.0), 0.52, 0.02), (T(4.0), 0.50, 0.05),
            (T(4.6), 0.545, 0.0)]
    cena(8.2, "90+5' · O último|lance", 5, jogadores(pos2, mov, mostrar={"presta", "palhinha"}, subs=True),
         vista="cheio_ataque", placar="2–2", minuto="90+5'", golo=(T(4.65), "3–2", "Palhinha"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.22, "texto": "recarga de muito perto", "estilo": "coral",
                  "t0": T(5.0), "t1": 8.2},
                 {"tipo": "cone", "de": (0.34, 0.13), "t0": T(1.1), "t1": T(1.7)}],
         setas=[{"pts": [(0.34, 0.13), (0.52, 0.02)], "t0": T(1.1), "t1": T(1.7), "tipo": "remate"},
                {"pts": [(0.50, 0.05), (0.545, 0.0)], "t0": T(4.0), "t1": T(4.6), "tipo": "remate"}],
         destaques=[("palhinha", T(3.9), 8.2)])

    # 6. os números
    cena(9.2, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="3–2",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(9.6, "Partilha com o teu|amigo benfiquista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 9.2
    return v, cenas


TIPO = "jogo"
TEMA = "Benfica 3-2 Braga: 27 remates, 2-2 aos 62 minutos e o golo da vitória aos 90+5"
MATCH_ID = "20261214-P1-benfica-spbraga"
HORA = "21:30"
POSTS = {
    "tiktok": "27 remates, 2-2 aos 62' e o Benfica só ganhou aos 90+5 😮 Como? #futebol #benfica #ligaportugal "
              "#agenteclaudio #palhinha",
    "instagram": "Benfica 3-2 Braga: 27 remates contra 12, três golos em 11 minutos (1-1, 2-1, 2-2) e o Palhinha a "
                 "marcar a recarga aos 90+5' depois de duas cabeçadas defendidas. 7.ª vitória seguida na Liga, "
                 "2.º com 37 pontos. O Agente Claudio dava 58% ao Benfica e a dica do canal (vitória do Benfica) "
                 "saiu Green ✅ #benfica #ligaportugal #palhinha #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Benfica 3-2 Braga: 27 remates e golo aos 90+5 #shorts",
                "descricao": "2-2 aos 62 minutos e o Palhinha decidiu no último lance na Luz. Os golos explicados "
                             "no quadro tático e os números do jogo.\n#benfica #ligaportugal #agenteclaudio"},
    "x": "Benfica 3-2 Braga: 27 remates, 2-2 aos 62' e o Palhinha decide aos 90+5. 7.ª vitória seguida na Liga. "
         "Agente Claudio: 58% Benfica ✅ #benfica #ligaportugal",
}


def _desenho_luz(d, caixa):
    """Interruptor da luz: 'OFF 90' e 'ON 95'."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 90, cy - 150, cx + 90, cy + 110), 24, fill=CREME, outline=(34, 33, 31), width=10)
    d.rounded_rectangle((cx - 50, cy - 110, cx + 50, cy + 10), 16, fill=CORAL, outline=(34, 33, 31), width=8)
    d.text((cx, cy + 190), "90' OFF · 95' ON", font=fonte(PRETO, 54), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Benfica aos 90 minutos:", "desenho": _desenho_luz,
     "baixo": "2-2 com 27 remates", "fala": "Eu disse 58%. Só não disse em que minuto.",
     "legenda": "Quem apaga as luzes cedo, acende-as tarde 💡🤖 #benfica #ligaportugal #palhinha "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "27 remates, 2-2", "dir": "O último lance",
     "desenho_esq": "placar:2–2", "desenho_dir": "relogio:95",
     "baixo": "Benfica 3-2 Braga: a 7.ª vitória seguida chegou aos 90+5",
     "legenda": "Paciência, paciência… e o Palhinha! ⏱️🤖 #benfica #ligaportugal #braga #agenteclaudio +18"},
]
