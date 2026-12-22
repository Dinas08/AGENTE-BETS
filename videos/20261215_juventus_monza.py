"""Juventus 1-2 Monza (Serie A, 15.ª jornada, Allianz Stadium, 14 dez 2026). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo.

Fontes (verificadas a 15 dez 2026):
- ESPN (summary 401874783, keyEvents e onzes): 35' Woltemade (centro da área, ao meio da baliza, passe de
  McKennie); 63' Cutrone por Robinson e 64' Zeballos por Mota (Monza); 65' Gatti por Kalulu (Juventus);
  77' Touré (pé direito, lado direito da área, ângulo superior direito, cabeceamento de Carboni após canto);
  87' autogolo de Gatti. Remates 13-5, à baliza 3-2, posse 55-45, cantos 3-2. Onzes e camisolas do ESPN.
- Juventus.com e Il Giorno/Juorno (mesmos minutos): McKennie recupera a bola e solta Woltemade; Touré "sozinho no
  segundo poste"; autogolo num cruzamento de Cutrone; Spalletti: "perdemos o equilíbrio" e "ocasião perdida para
  a Champions" (Juorno). Il Messaggero: Juventus 7.ª com 24 pontos, Monza 13.º com 16; adeptos assobiaram.
- DIVERGÊNCIAS: o minuto do autogolo é 87' (ESPN, Juventus.com, Juorno) ou 88' (Il Messaggero); segui 87'.
  Quem faz a assistência do 2-1: só há "cruzamento de Cutrone" (autogolo). Sem opinião sobre jogadores.
- Agente Claudio: o modelo dava só 11% ao Monza e falhou: não há cartão de previsão.
Cores: Monza vermelho; Juventus a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 35, 45)

FALAS = [
    ("Treze remates contra cinco. Um a zero ao intervalo. E a Juventus perdeu em casa com o Monza. Como?",
     "13 remates contra 5. 1-0 ao intervalo. E a Juventus perdeu em casa com o Monza. Como?"),
    ("A Juventus, sétima com vinte e quatro pontos, recebia o Monza, décimo terceiro com dezasseis, no último "
     "jogo do ano. O Spaleti queria a Champions.",
     "A Juventus, 7.ª com 24 pontos, recebia o Monza, 13.º com 16, no último jogo do ano. O Spalletti queria a "
     "Champions."),
    ("Aos trinta e cinco, o Mackéni recupera a bola e solta o Voltemáde, que remata ao meio da baliza. Um a zero.",
     "Aos 35', o McKennie recupera a bola e solta o Woltemade, que remata ao meio da baliza. 1-0."),
    ("Na segunda parte, o Júric mexeu: aos sessenta e três e sessenta e quatro, entraram o Cutrone e o Zebálios.",
     "Na 2.ª parte, o Juric mexeu: aos 63' e 64', entraram o Cutrone e o Zeballos."),
    ("Aos setenta e sete, canto. O Carbóni cabeceia, e o Touré, sozinho no segundo poste, remata para o ângulo. "
     "Um a um.",
     "Aos 77', canto. O Carboni cabeceia e o Touré, sozinho no 2.º poste, remata para o ângulo. 1-1."),
    ("Dez minutos depois, o Cutrone cruza e, na tentativa de cortar, o Gáti desvia para a própria baliza. Um a "
     "dois.",
     "10 minutos depois, o Cutrone cruza e, na tentativa de cortar, o Gatti desvia para a própria baliza. 1-2."),
    ("A Juventus teve mais bola, treze remates contra cinco, mas dois golos em dez minutos viraram tudo. O "
     "Spaleti admitiu que perderam o equilíbrio.",
     "A Juventus teve mais bola, 13 remates contra 5, mas 2 golos em 10 minutos viraram tudo. O Spalletti "
     "admitiu que perderam o equilíbrio."),
    ("Partilha com o teu amigo juventino que já estava a reservar o bilhete para a Champions. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo juventino que já estava a reservar o bilhete para a Champions. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.69, 8.33, 6.18, 6.13, 6.57, 6.35, 8.17, 8.77]

# a = Monza (ataca para cima, em baixo); b = Juventus (em cima, a creme)
MON = {"thiam": ("Thiam", 20, (0.50, 0.95)), "carboni": ("Carboni", 44, (0.30, 0.84)),
       "ziol": ("Ziólkowski", 4, (0.50, 0.86)), "kouadio": ("Kouadio", 60, (0.70, 0.84)),
       "mangas": ("Mangas", 7, (0.12, 0.68)), "pessina": ("Pessina", 32, (0.38, 0.70)),
       "colombo": ("Colombo", 21, (0.62, 0.70)), "toure": ("Touré", 27, (0.88, 0.68)),
       "robinson": ("Robinson", 46, (0.32, 0.55)), "mota": ("Mota", 47, (0.68, 0.55)),
       "varela": ("Varela", 9, (0.50, 0.47))}
JUV = {"vicario": ("Vicario", 25, (0.50, 0.05)), "lucumi": ("Lucumí", 26, (0.30, 0.16)),
       "bremer": ("Bremer", 3, (0.50, 0.14)), "kalulu": ("Kalulu", 15, (0.70, 0.16)),
       "cambiaso": ("Cambiaso", 20, (0.12, 0.30)), "koop": ("Koopmeiners", 8, (0.38, 0.28)),
       "mckennie": ("McKennie", 22, (0.62, 0.28)), "celik": ("Çelik", 2, (0.88, 0.30)),
       "alaj": ("Alajbegovic", 17, (0.32, 0.38)), "conc": ("Conceição", 7, (0.68, 0.38)),
       "wolte": ("Woltemade", 27, (0.50, 0.40))}
SUBS = {"robinson": ("Cutrone", 10), "mota": ("Zeballos", 22), "kouadio": ("Goglichidze", 2),
        "colombo": ("Akinsanmiro", 14), "varela": ("Ondoa", 8), "kalulu": ("Gatti", 4),
        "conc": ("Nico González", 31), "alaj": ("Boga", 13), "celik": ("Ekhator", 18),
        "cambiaso": ("Yildiz", 10)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", MON), ("b", JUV)):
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
    pilula(d, W / 2, 760, "13 REMATES · 5", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "1–0 AO INTERVALO", f1, "coral", int(255 * k))
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "1–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_spalletti(v, q, t):
    cartao(q, 210, 1080, "Spalletti", "Treinador · Juventus", "", CREME, suave((t - T(0.1)) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Monza", "Juventus", 5, 13, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Monza", "Juventus", 45, 55, VERM, suave((t - T(1.9)) / 0.3), rotulo="Posse %")
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        d = q.d
        pilula(d, W / 2, 1060, "2 GOLOS EM 10 MINUTOS", fonte(PRETO, 46), "coral", int(255 * k))
        pilula(d, W / 2, 1200, "77' E 87' · 1–2", fonte(SANS_B, 36), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "35' · 1–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "87' · 1–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Juventus", "Monza", abrev=("JUV", "MON"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Juventus.com, Il Giorno e Il Messaggero")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(6.3, "Como a Juventus|perdeu em casa?", 0, jogadores(), vista="cheio", placar="1–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 6.0

    cena(8.8, "O contexto|do jogo", 1, jogadores(mostrar={"wolte"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Juventus · 7.ª · 24 pts", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(3.5)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Monza · 13.º · 16 pts", "estilo": "escuro",
                  "t0": T(2.8), "t1": 8.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.51, "texto": "3-4-2-1 vs 3-4-2-1", "estilo": "coral",
                  "t0": T(5.0), "t1": 8.8}])

    # 2. 35': McKennie recupera e solta Woltemade (vista do ataque)
    pos = {"vicario": (0.5, 0.03), "lucumi": (0.30, 0.10), "bremer": (0.50, 0.09), "kalulu": (0.70, 0.10),
           "cambiaso": (0.14, 0.20), "koop": (0.40, 0.20), "celik": (0.86, 0.22), "alaj": (0.30, 0.26),
           "conc": (0.70, 0.26), "mckennie": (0.60, 0.34), "wolte": (0.50, 0.18),
           "varela": (0.48, 0.44), "ziol": (0.46, 0.52), "carboni": (0.30, 0.54), "kouadio": (0.64, 0.54),
           "pessina": (0.40, 0.44), "colombo": (0.60, 0.44), "mota": (0.70, 0.38), "robinson": (0.28, 0.40),
           "mangas": (0.12, 0.40), "toure": (0.88, 0.40), "thiam": (0.5, 0.20)}
    mov = {"mckennie": vai((0.60, 0.36), (0.58, 0.30), T(0.8), T(1.6), 99),
           "wolte": vai((0.50, 0.21), (0.48, 0.14), T(2.8), T(3.5), 99),
           "thiam": [(0, 0.5, 0.03 + 0.0), (99, 0.5, 0.03)]}
    pos["thiam"] = (0.5, 0.97)
    pos["vicario"] = (0.5, 0.03)
    mov.pop("thiam")
    bola = [(0, 0.60, 0.36), (T(0.8), 0.60, 0.36), (T(1.6), 0.58, 0.30), (T(2.8), 0.58, 0.30), (T(3.5), 0.48, 0.14),
            (T(3.9), 0.48, 0.14), (T(4.3), 0.5, 0.0)]
    cena(6.6, "35' · Bola ganha|e golo", 2, jogadores(pos, mov, mostrar={"mckennie", "wolte"}),
         vista="cheio_ataque", placar="0–0", minuto="35'", golo=(T(4.35), "1–0", "Woltemade"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.48, 0.14), "t0": T(3.8), "t1": T(4.4)}],
         setas=[{"pts": [(0.58, 0.30), (0.48, 0.21)], "t0": T(2.8), "t1": T(3.5), "tipo": "passe", "n": 1},
                {"pts": [(0.48, 0.14), (0.5, 0.0)], "t0": T(3.9), "t1": T(4.3), "tipo": "remate"}],
         destaques=[("mckennie", T(0.8), T(2.8)), ("wolte", T(2.8), 6.6)])

    # 3. 63'-64': entram Cutrone e Zeballos
    mov = {"robinson": [(0, 1.08, 0.55), (T(2.6), 1.08, 0.55), (T(3.7), 0.32, 0.55), (99, 0.32, 0.55)],
           "mota": [(0, 1.08, 0.55), (T(3.4), 1.08, 0.55), (T(4.5), 0.68, 0.55), (99, 0.68, 0.55)]}
    cena(6.4, "A resposta|do Juric", 3, jogadores(None, mov, mostrar={"robinson", "mota"}, subs=("robinson", "mota")),
         vista="cheio", placar="1–0", minuto="64'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "Cutrone · Zeballos", "estilo": "coral",
                  "t0": T(4.6), "t1": 6.4}],
         destaques=[("robinson", T(3.7), 6.4), ("mota", T(4.5), 6.4)])

    # 4. 77': canto, Carboni cabeceia, Touré remata (vista do ataque)
    pos = {"vicario": (0.5, 0.03), "lucumi": (0.32, 0.07), "bremer": (0.50, 0.08), "kalulu": (0.68, 0.07),
           "cambiaso": (0.16, 0.14), "koop": (0.40, 0.12), "mckennie": (0.58, 0.14), "celik": (0.80, 0.14),
           "alaj": (0.30, 0.20), "conc": (0.70, 0.22), "wolte": (0.50, 0.24),
           "carboni": (0.54, 0.10), "ziol": (0.44, 0.12), "kouadio": (0.62, 0.10), "toure": (0.86, 0.12),
           "pessina": (0.40, 0.22), "colombo": (0.60, 0.20), "varela": (0.50, 0.16), "mota": (0.30, 0.26),
           "robinson": (0.70, 0.26), "mangas": (0.14, 0.26), "thiam": (0.5, 0.97)}
    mov = {"toure": vai((0.92, 0.18), (0.82, 0.10), T(1.9), T(2.7), 99)}
    bola = [(0, 0.02, 0.01), (T(0.8), 0.02, 0.01), (T(1.5), 0.54, 0.10), (T(1.9), 0.54, 0.10), (T(2.7), 0.82, 0.10),
            (T(4.3), 0.82, 0.10), (T(4.8), 0.455, 0.0)]
    cena(7.0, "77' · O canto|e o ângulo", 4,
         jogadores(pos, mov, mostrar={"carboni", "toure"}, subs=("robinson", "mota", "kalulu", "conc", "alaj")),
         vista="cheio_ataque", placar="1–0", minuto="77'", golo=(T(4.85), "1–1", "Touré"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.60, "y": 0.34, "texto": "sozinho no 2.º poste", "estilo": "coral",
                  "t0": T(3.0), "t1": 7.0},
                 {"tipo": "cone", "de": (0.82, 0.10), "t0": T(4.3), "t1": T(4.9)}],
         setas=[{"pts": [(0.02, 0.01), (0.54, 0.10)], "t0": T(0.8), "t1": T(1.5), "tipo": "passe", "n": 1},
                {"pts": [(0.54, 0.10), (0.82, 0.10)], "t0": T(1.9), "t1": T(2.7), "tipo": "passe", "n": 2},
                {"pts": [(0.82, 0.10), (0.455, 0.0)], "t0": T(4.3), "t1": T(4.8), "tipo": "remate"}],
         destaques=[("carboni", T(1.5), T(2.6)), ("toure", T(2.6), 7.0)])

    # 5. 87': cruzamento de Cutrone, autogolo de Gatti
    pos = dict(pos)
    pos.update({"robinson": (0.74, 0.20), "mota": (0.30, 0.24), "toure": (0.84, 0.16), "kalulu": (0.46, 0.07),
                "bremer": (0.58, 0.08), "lucumi": (0.34, 0.08)})
    mov = {"robinson": vai((0.86, 0.22), (0.88, 0.12), T(0.8), T(1.7), 99)}
    bola = [(0, 0.86, 0.22), (T(0.8), 0.86, 0.22), (T(1.7), 0.88, 0.12), (T(2.3), 0.88, 0.12), (T(3.4), 0.46, 0.05),
            (T(4.4), 0.52, 0.0)]
    cena(6.6, "87' · O desvio|que decidiu", 5,
         jogadores(pos, mov, mostrar={"kalulu"}, subs=("robinson", "mota", "kalulu", "conc", "alaj")),
         vista="cheio_ataque", placar="1–1", minuto="87'", golo=(T(4.45), "1–2", "Autogolo"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.72, "y": 0.30, "texto": "cruzamento do Cutrone", "estilo": "escuro",
                  "t0": T(1.8), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.04, "texto": "autogolo", "estilo": "coral",
                  "t0": T(4.5), "t1": 6.6}],
         setas=[{"pts": [(0.88, 0.12), (0.46, 0.05)], "t0": T(2.3), "t1": T(3.4), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.05), (0.52, 0.0)], "t0": T(3.6), "t1": T(4.4), "tipo": "remate"}],
         destaques=[("robinson", T(0.8), T(2.4))])

    # 6. números
    cena(8.5, "Os números que|ninguém te mostrou", 6,
         jogadores(subs=("robinson", "mota", "kalulu", "conc", "alaj")), vista="cheio", placar="1–2", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha
    c = cena(9.0, "Partilha com o teu|amigo juventino", 7, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.6
    return v, cenas


TIPO = "jogo"
TEMA = "Juventus 1-2 Monza: 13 remates, 1-0 ao intervalo e dois golos em 10 minutos"
MATCH_ID = "20261214-I1-juventus-monza"
HORA = "19:30"
POSTS = {
    "tiktok": "13 remates contra 5, 1-0 ao intervalo… e a Juventus perdeu em casa 😮 Como? #futebol #serieA "
              "#juventus #agenteclaudio #futeboltiktok",
    "instagram": "Juventus 1-2 Monza: 13 remates contra 5, 1-0 ao intervalo (Woltemade, 35') e dois golos em 10 "
                 "minutos: Touré aos 77' e autogolo aos 87'. A Juve fica em 7.º com 24 pontos e o Spalletti falou "
                 "em perda de equilíbrio. #serieA #juventus #monza #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Juventus 1-2 Monza: 13 remates e 2 golos em 10 min #shorts",
                "descricao": "1-0 ao intervalo e uma reviravolta em 10 minutos na Serie A. Os golos explicados "
                             "no quadro tático e os números do jogo.\n#serieA #juventus #agenteclaudio"},
    "x": "Juventus 1-2 Monza: 13 remates contra 5, 1-0 ao intervalo e dois golos em 10 minutos (77' e 87'). "
         "#serieA #juventus",
}


def _desenho_balanca(d, caixa):
    """Remates a pesar mais que os golos: balança torta com 13 e 2."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.line((cx, cy - 120, cx, cy + 140), fill=CREME, width=14)
    d.line((cx - 200, cy - 90, cx + 200, cy - 30), fill=CREME, width=14)
    d.rounded_rectangle((cx - 260, cy - 90, cx - 140, cy + 10), 18, fill=CORAL)
    d.text((cx - 200, cy - 40), "13", font=fonte(PRETO, 60), fill=FUNDO, anchor="mm")
    d.rounded_rectangle((cx + 140, cy - 30, cx + 260, cy + 70), 18, fill=CREME)
    d.text((cx + 200, cy + 20), "1", font=fonte(PRETO, 60), fill=FUNDO, anchor="mm")
    d.text((cx, cy + 210), "remates vs golos", font=fonte(PRETO, 48), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "13 remates e 1-0 ao intervalo:", "desenho": _desenho_balanca,
     "baixo": "No futebol, a matemática também sofre", "fala": "Treze remates, um golo. As contas não fecham.",
     "legenda": "13 remates e a balança não pesou 🤖⚖️ #serieA #juventus #monza #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "13 remates e 1-0", "dir": "Dois golos em 10 minutos",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:1–2",
     "baixo": "Juventus 1-2 Monza: entre o 77' e o 87' tudo mudou",
     "legenda": "Expectativa vs realidade em Turim ⏱️🤖 #serieA #juventus #monza #agenteclaudio +18"},
]
