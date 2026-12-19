"""Lecce 1-5 Inter (Serie A, 16.ª jornada, Via del Mare, 18 dez 2026). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo.

Fontes (verificadas a 19 dez 2026):
- ESPN (summary 401874996, keyEvents, onzes e estatísticas): 15' Pio Esposito (pé esquerdo, lado esquerdo da área
  pequena, assist. Lautaro Martínez); 17' Barella (pé direito, de fora da área, assist. Dimarco); 43' Barella
  (centro da área, assist. Lautaro, de cabeça); 55' Geubbels (assist. N'Dri, contra-ataque); 64' Thuram (assist.
  Pio Esposito); 83' Bonny (assist. Dimarco, contra-ataque). Remates 18-8 (Lecce-Inter), à baliza 8-7, posse
  31,9%-68,1%, cantos 8-1, defesas 2 (Falcone) e 7 (Provedel). Substituições: Thuram e Jones aos 61'-62', Bonny
  e Bastoni aos 76'. Onzes e camisolas do ESPN.
- Football Italia, Sportintvoggi, Gazzetta del Sud, inter.it (18-19 dez): mesmos golos; Ngom acerta na barra aos
  5'; o golo de Bonny foi validado depois do VAR; Thuram marca com assistência de calcanhar de Esposito; 1.ª
  dobradinha de Barella na Serie A; Inter sem ganhar em 3 jogos (Frosinone, Dortmund, Torino); Inter com 37
  pontos, a 5 da Lazio (42); Lecce em 15.º, 2 pontos acima da descida.
- DIVERGÊNCIAS: o golo de Geubbels é 55' (ESPN) ou 56' (Sportintvoggi): segui 55'. Uma fonte diz "42 pontos"
  para a Inter, mas é o total da Lazio: segui 37. "6.ª derrota seguida em casa" só aparece no Flashscore: não uso.
  Sem declarações de treinadores confirmadas.
- Agente Claudio: o modelo deu vitória à Inter (75%) e acertou, mas o jogo não foi publicado no canal: sem cartão.
Cores: Inter azul; Lecce a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_INT = (60, 120, 215)

FALAS = [
    ("O Lécé rematou dezoito vezes, a Inter só oito. E a Inter ganhou por cinco a um. Como?",
     "O Lecce rematou 18 vezes, a Inter só 8. E a Inter ganhou por 5-1. Como?"),
    ("A Inter chegava sem ganhar há três jogos. O Lécé, em casa, acertou na barra logo aos cinco minutos.",
     "A Inter chegava sem ganhar há 3 jogos. O Lecce, em casa, acertou na barra logo aos 5 minutos."),
    ("Aos quinze, o Laoutáro serve e o Espôzito faz o primeiro. Dois minutos depois, o Dimárco solta o Barêla, "
     "que remata de fora da área. Zero a dois.",
     "Aos 15', o Lautaro serve e o Esposito faz o 1.º. 2 minutos depois, o Dimarco solta o Barella, que remata "
     "de fora da área. 0-2."),
    ("Antes do intervalo, o Laoutáro, de cabeça, devolve ao Barêla. Primeira dobradinha dele na Série A. Zero a "
     "três.",
     "Antes do intervalo, o Lautaro, de cabeça, devolve ao Barella. 1.ª dobradinha dele na Serie A. 0-3."),
    ("O Lécé não desistiu. Aos cinquenta e cinco, contra-ataque: o Êndri serve o Gôbels e é um a três.",
     "O Lecce não desistiu. Aos 55', contra-ataque: o N'Dri serve o Geubbels e é 1-3."),
    ("Mas a Inter tinha o banco. O Turám entra aos sessenta e dois e, aos sessenta e quatro, marca com um "
     "calcanhar do Espôzito. E aos oitenta e três, o Boní fecha o cinco a um, depois do VAR.",
     "Mas a Inter tinha o banco. O Thuram entra aos 62' e, aos 64', marca com um calcanhar do Esposito. E aos "
     "83', o Bonny fecha o 5-1, depois do VAR."),
    ("O Lécé teve oito remates à baliza e fez um golo. A Inter teve sete e fez cinco. Mais bola, mais cantos e "
     "mais remates não chegam.",
     "O Lecce teve 8 remates à baliza e fez 1 golo. A Inter teve 7 e fez 5. Mais bola, mais cantos e mais "
     "remates não chegam."),
    ("Partilha com o teu amigo interista que ficou sem dedos de uma mão para contar os golos. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo interista que ficou sem dedos de uma mão para contar os golos. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [4.97, 5.75, 8.28, 6.41, 5.58, 10.53, 7.39, 8.77]

# a = Inter (ataca para cima, em baixo, azul); b = Lecce (em cima, a creme)
INT = {"prov": ("Provedel", 49, (0.50, 0.95)), "akanji": ("Akanji", 25, (0.50, 0.84)),
       "bisseck": ("Bisseck", 31, (0.30, 0.82)), "pavard": ("Pavard", 28, (0.70, 0.82)),
       "dimarco": ("Dimarco", 32, (0.12, 0.62)), "spence": ("Spence", 99, (0.88, 0.62)),
       "mkhi": ("Mkhitaryan", 22, (0.34, 0.68)), "barella": ("Barella", 23, (0.66, 0.68)),
       "stank": ("Stankovic", 5, (0.50, 0.58)), "lautaro": ("Lautaro", 10, (0.40, 0.44)),
       "pio": ("Pio Esposito", 94, (0.60, 0.44))}
LEC = {"falcone": ("Falcone", 30, (0.50, 0.05)), "gaspar": ("Gaspar", 4, (0.34, 0.15)),
       "siebert": ("Siebert", 5, (0.50, 0.13)), "veiga": ("Danilo Veiga", 17, (0.66, 0.15)),
       "gallo": ("Gallo", 25, (0.12, 0.20)), "dembele": ("Dembélé", 2, (0.88, 0.20)),
       "ngom": ("Ngom", 79, (0.50, 0.30)), "maleh": ("Maleh", 14, (0.30, 0.34)),
       "coulibaly": ("Coulibaly", 29, (0.70, 0.34)), "ahmed": ("Ahmed", 7, (0.40, 0.46)),
       "geubbels": ("Geubbels", 69, (0.60, 0.46))}
SUBS = {"lautaro": ("Thuram", 9), "pio": ("Bonny", 14), "mkhi": ("Curtis Jones", 21), "bisseck": ("Bastoni", 95),
        "spence": ("Bovio", 46), "ahmed": ("N'Dri", 11), "dembele": ("Tiago Gabriel", 44),
        "coulibaly": ("Gorter", 28), "maleh": ("Monteiro", 99)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", INT), ("b", LEC)):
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
    pilula(d, W / 2, 760, "LECCE 18 REMATES · INTER 8", fonte(PRETO, 54), "escuro")  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "EM CASA DO LECCE", f1, "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "1–5", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_barella(v, q, t):
    cartao(q, 210, 1080, "Barella", "2 golos · 17' e 43'", "23", AZUL_INT,
           suave((t - T(0.4)) / 0.25) * suave((T(5.0) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Lecce", "Inter", 8, 7, AZUL_INT, suave((t - T(0.6)) / 0.3), rotulo="Remates à baliza")
    barra(q, 860, "Lecce", "Inter", 1, 5, AZUL_INT, suave((t - T(2.4)) / 0.3), rotulo="Golos")
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1090, "POSSE 32–68 · CANTOS 8–1", fonte(PRETO, 44), "coral", int(255 * k))
        pilula(q.d, W / 2, 1220, "E A INTER GANHOU 5–1", fonte(SANS_B, 34), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "37 PONTOS", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "A 5 DA LAZIO", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Lecce", "Inter", abrev=("LEC", "INT"), cor_a=AZUL_INT, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Football Italia, Sportintvoggi e Gazzetta del Sud")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(6.0, "Como a Inter fez cinco|com 8 remates?", 0, jogadores(), vista="cheio", placar="1–5", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.7

    # 1. contexto
    cena(6.8, "O contexto|do jogo", 1, jogadores(mostrar={"ngom", "barella"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Lecce · 5-3-2 · em casa", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Inter sem ganhar há 3 jogos", "estilo": "coral",
                  "t0": T(0.8), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "5' · barra do Ngom", "estilo": "escuro",
                  "t0": T(3.8), "t1": 6.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Inter · 3-5-2", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.8}])

    # 2. 15' Lautaro->Pio ; 17' Dimarco->Barella (vista do ataque)
    pos = {"falcone": (0.5, 0.03), "gaspar": (0.34, 0.10), "siebert": (0.50, 0.09), "veiga": (0.66, 0.10),
           "gallo": (0.14, 0.17), "dembele": (0.86, 0.17), "ngom": (0.50, 0.26), "maleh": (0.32, 0.28),
           "coulibaly": (0.68, 0.28), "ahmed": (0.42, 0.38), "geubbels": (0.58, 0.38),
           "prov": (0.5, 0.97), "akanji": (0.50, 0.62), "bisseck": (0.30, 0.60), "pavard": (0.70, 0.60),
           "mkhi": (0.36, 0.40), "stank": (0.52, 0.36), "spence": (0.88, 0.40)}
    pos.update({"lautaro": (0.52, 0.30), "pio": (0.60, 0.20), "dimarco": (0.14, 0.42), "barella": (0.62, 0.34)})
    mov = {"pio": vai((0.60, 0.20), (0.40, 0.07), T(0.9), T(2.0), 99),
           "dimarco": vai((0.14, 0.44), (0.16, 0.40), T(4.5), T(5.0), 99),
           "barella": vai((0.62, 0.36), (0.55, 0.22), T(4.7), T(6.2), 99)}
    bola = [(0, 0.52, 0.30), (T(0.9), 0.52, 0.30), (T(2.0), 0.40, 0.07), (T(2.5), 0.40, 0.07), (T(2.9), 0.45, 0.0),
            (T(4.4), 0.14, 0.44), (T(4.7), 0.14, 0.44), (T(6.2), 0.55, 0.22), (T(6.7), 0.55, 0.22), (T(7.1), 0.46, 0.0)]
    c = cena(8.9, "15' e 17' · Dois golos|em dois minutos", 2, jogadores(pos, mov, mostrar={"pio", "barella"}),
             vista="cheio_ataque", placar="0–0", minuto="15'", bola=bola,
             formas=[{"tipo": "cone", "de": (0.40, 0.07), "t0": T(2.4), "t1": T(3.0)},
                     {"tipo": "rotulo", "x": 0.74, "y": 0.30, "texto": "de fora da área", "estilo": "coral",
                      "t0": T(6.4), "t1": 8.9}],
             setas=[{"pts": [(0.52, 0.30), (0.40, 0.07)], "t0": T(0.9), "t1": T(2.0), "tipo": "passe", "n": 1},
                    {"pts": [(0.40, 0.07), (0.45, 0.0)], "t0": T(2.5), "t1": T(2.9), "tipo": "remate"},
                    {"pts": [(0.14, 0.44), (0.55, 0.22)], "t0": T(4.7), "t1": T(6.2), "tipo": "passe", "n": 1},
                    {"pts": [(0.55, 0.22), (0.46, 0.0)], "t0": T(6.7), "t1": T(7.1), "tipo": "remate"}],
             destaques=[("pio", T(0.4), T(3.0)), ("barella", T(5.6), 8.9)])
    c.golos = [(T(2.95), "0–1", "Pio Esposito"), (T(7.15), "0–2", "Barella")]

    # 3. 43' Lautaro de cabeça -> Barella, centro da área
    pos3 = dict(pos)
    pos3.update({"lautaro": (0.60, 0.24), "pio": (0.40, 0.16), "barella": (0.50, 0.26), "dimarco": (0.16, 0.34)})
    mov = {"barella": vai((0.56, 0.32), (0.50, 0.14), T(1.8), T(3.2), 99)}
    bola = [(0, 0.60, 0.24), (T(1.4), 0.60, 0.24), (T(2.8), 0.54, 0.18), (T(3.3), 0.50, 0.14), (T(3.6), 0.50, 0.14),
            (T(4.0), 0.45, 0.0)]
    cena(6.8, "43' · Dobradinha|do Barella", 3, jogadores(pos3, mov, mostrar={"lautaro", "barella"}),
         vista="cheio_ataque", placar="0–2", minuto="43'", golo=(T(4.05), "0–3", "Barella"), bola=bola,
         sobreposicao=cartao_barella,
         formas=[{"tipo": "rotulo", "x": 0.80, "y": 0.20, "texto": "passe de cabeça", "estilo": "coral",
                  "t0": T(2.4), "t1": T(4.0)},
                 {"tipo": "cone", "de": (0.50, 0.14), "t0": T(3.5), "t1": T(4.1)}],
         setas=[{"pts": [(0.60, 0.24), (0.50, 0.14)], "t0": T(2.4), "t1": T(3.3), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.14), (0.45, 0.0)], "t0": T(3.6), "t1": T(4.0), "tipo": "remate"}],
         destaques=[("lautaro", T(1.2), T(3.0)), ("barella", T(3.0), 6.8)])

    # 4. 55' contra-ataque do Lecce: N'Dri serve Geubbels (vista da defesa da Inter)
    posd = {"prov": (0.5, 0.97), "akanji": (0.50, 0.88), "bisseck": (0.30, 0.86), "pavard": (0.70, 0.86),
            "dimarco": (0.14, 0.70), "spence": (0.86, 0.70), "mkhi": (0.40, 0.66), "barella": (0.62, 0.64),
            "stank": (0.50, 0.58), "lautaro": (0.40, 0.50), "pio": (0.60, 0.50), "falcone": (0.5, 0.20),
            "gaspar": (0.34, 0.40), "siebert": (0.50, 0.38), "veiga": (0.66, 0.40), "gallo": (0.14, 0.50),
            "dembele": (0.86, 0.50), "ngom": (0.50, 0.56), "maleh": (0.30, 0.60), "coulibaly": (0.70, 0.60),
            "ahmed": (0.40, 0.72), "geubbels": (0.52, 0.68)}
    mov = {"ahmed": vai((0.34, 0.76), (0.30, 0.82), T(1.0), T(2.0), 99),
           "geubbels": vai((0.52, 0.66), (0.54, 0.90), T(1.6), T(3.0), 99)}
    bola = [(0, 0.34, 0.76), (T(1.0), 0.34, 0.76), (T(1.9), 0.30, 0.82), (T(2.1), 0.30, 0.82), (T(3.0), 0.54, 0.90),
            (T(3.4), 0.54, 0.90), (T(3.8), 0.46, 1.0)]
    cena(6.0, "55' · O Lecce|responde", 4, jogadores(posd, mov, mostrar={"ahmed", "geubbels"}, subs=("ahmed",)),
         vista="cheio_defesa", placar="0–3", minuto="55'", golo=(T(3.85), "1–3", "Geubbels"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "contra-ataque", "estilo": "coral",
                  "t0": T(0.3), "t1": T(3.3)},
                 {"tipo": "cone", "de": (0.54, 0.90), "t0": T(3.3), "t1": T(3.9)}],
         setas=[{"pts": [(0.30, 0.82), (0.54, 0.90)], "t0": T(2.1), "t1": T(3.0), "tipo": "passe", "n": 1},
                {"pts": [(0.54, 0.90), (0.46, 1.0)], "t0": T(3.4), "t1": T(3.8), "tipo": "remate"}],
         destaques=[("ahmed", T(1.0), T(2.4)), ("geubbels", T(2.4), 5.9)])

    # 5. 64' Thuram (calcanhar de Esposito) e 83' Bonny (Dimarco, VAR)
    pos5 = dict(pos)
    pos5.update({"lautaro": (0.46, 0.34), "pio": (0.60, 0.22), "dimarco": (0.16, 0.30), "barella": (0.62, 0.36),
                 "ahmed": (0.44, 0.40)})
    mov = {"lautaro": vai((0.46, 0.34), (0.50, 0.10), T(3.6), T(5.4), 99),
           "pio": vai((0.60, 0.26), (0.54, 0.12), T(3.4), T(5.0), 99)}
    bola = [(0, 0.60, 0.26), (T(3.4), 0.60, 0.26), (T(5.0), 0.54, 0.12), (T(5.5), 0.50, 0.10), (T(5.9), 0.45, 0.0),
            (T(6.2), 0.16, 0.30), (T(6.9), 0.16, 0.30), (T(8.2), 0.48, 0.12), (T(8.6), 0.48, 0.12), (T(9.0), 0.55, 0.0)]
    c = cena(11.0, "64' e 83' · O banco|resolve", 5,
             jogadores(pos5, mov, mostrar={"lautaro", "pio"}, subs=("lautaro", "mkhi", "bisseck", "ahmed")),
             vista="cheio_ataque", placar="1–3", minuto="64'", bola=bola,
             formas=[{"tipo": "rotulo", "x": 0.80, "y": 0.22, "texto": "calcanhar", "estilo": "coral",
                      "t0": T(4.9), "t1": T(6.2)},
                     {"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "golo validado pelo VAR", "estilo": "escuro",
                      "t0": T(8.6), "t1": 11.0},
                     {"tipo": "cone", "de": (0.50, 0.10), "t0": T(5.4), "t1": T(6.0)}],
             setas=[{"pts": [(0.54, 0.12), (0.50, 0.10)], "t0": T(5.0), "t1": T(5.5), "tipo": "passe", "n": 1},
                    {"pts": [(0.50, 0.10), (0.45, 0.0)], "t0": T(5.6), "t1": T(5.9), "tipo": "remate"},
                    {"pts": [(0.16, 0.30), (0.48, 0.12)], "t0": T(6.9), "t1": T(8.2), "tipo": "passe", "n": 1},
                    {"pts": [(0.48, 0.12), (0.55, 0.0)], "t0": T(8.6), "t1": T(9.0), "tipo": "remate"}],
             destaques=[("lautaro", T(2.0), T(5.0)), ("pio", T(5.6), T(7.0))])
    c.golos = [(T(5.95), "1–4", "Thuram"), (T(9.05), "1–5", "Bonny")]

    # 6. números
    cena(8.0, "Os números que|ninguém te mostrou", 6, jogadores(), vista="cheio", placar="1–5", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha
    c = cena(9.0, "Partilha com o teu|amigo interista", 7, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.6
    return v, cenas


TIPO = "jogo"
TEMA = "Lecce 1-5 Inter: 18 remates contra 8, 0-3 ao intervalo e cinco golos em sete remates à baliza"
MATCH_ID = "20261218-I1-lecce-inter"
HORA = "12:30"
POSTS = {
    "tiktok": "O Lecce rematou 18 vezes, a Inter só 8… e ganhou 5-1 fora 😮 Como? #futebol #serieA #inter "
              "#agenteclaudio #futeboltiktok",
    "instagram": "Lecce 1-5 Inter: 18 remates para o Lecce, 8 para a Inter, mas a Inter fez 5 golos em 7 remates à "
                 "baliza. Dobradinha de Barella, 0-3 ao intervalo e Thuram e Bonny a decidir do banco. A Inter é "
                 "2.ª com 37 pontos, a 5 da Lazio. #serieA #inter #lecce #agenteclaudio +18 · joga com "
                 "responsabilidade",
    "youtube": {"titulo": "Lecce 1-5 Inter: 18 remates contra 8 e 5 golos #shorts",
                "descricao": "A Inter goleou o Lecce fora com menos de metade dos remates. Os golos explicados "
                             "no quadro tático e os números do jogo.\n#serieA #inter #agenteclaudio"},
    "x": "Lecce 1-5 Inter: o Lecce rematou 18 vezes, a Inter 8. Cinco golos em sete remates à baliza e dobradinha "
         "do Barella. A Inter está a 5 pontos da Lazio. #serieA #inter",
}


def _desenho_pontaria(d, caixa):
    """Dois alvos: Lecce (18 remates, 1 golo) vs Inter (8 remates, 5 golos)."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for dx, n, cor in ((-190, "18", CREME), (190, "8", CORAL)):
        for r, c_ in ((130, cor), (95, FUNDO), (60, cor), (25, FUNDO)):
            d.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), fill=c_)
        d.text((cx + dx, cy + 190), n, font=fonte(PRETO, 70), fill=CREME, anchor="mm")
    d.text((cx, cy - 190), "remates", font=fonte(PRETO, 48), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Lecce: 18 remates em casa", "desenho": _desenho_pontaria,
     "baixo": "Inter: 8 remates e cinco golos. Eficiência é um estilo",
     "fala": "Quantidade? Eu prefiro qualidade.",
     "legenda": "18 remates vs 5 golos da Inter 🎯🤖 #serieA #inter #lecce #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Lecce a dominar os remates", "dir": "Inter a dominar o resultado",
     "desenho_esq": "placar:18–8", "desenho_dir": "placar:1–5",
     "baixo": "Lecce 1-5 Inter: os remates contam, os golos decidem",
     "legenda": "Expectativa vs realidade em Lecce ⚽🤖 #serieA #inter #lecce #agenteclaudio +18"},
]
