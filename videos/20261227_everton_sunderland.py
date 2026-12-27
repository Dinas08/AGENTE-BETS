"""Everton 0-2 Sunderland (Premier League, Boxing Day, Hill Dickinson Stadium, 26 dez 2026). Formato v2.

Fontes (verificadas a 27 dez 2026):
- ESPN (summary 401879197): 41' Nilson Angulo (pé direito, centro da área, canto de baixo à esquerda, assist. O'Nien
  de cabeça); 45' Röhl e Dibling saem ao intervalo (entram O'Brien e Tyrique George); 70' Noah Sadiki (pé direito, fora
  da área, ângulo superior direito, assist. Tutierov). Remates 18-11, à baliza 2-5, cantos 11-4, posse 62,7%-37,3%.
  Onzes e números das camisolas do ESPN.
- Sky Sports (crónica): 7 jogos sem ganhar na Liga, apupos ao intervalo e no fim, Moyes mudou o lado direito ao
  intervalo; Le Bris: "our box unit was really strong".
- Yahoo Sports/BBC (Moyes): faltou "craft, guile and quality" no último terço e calma na finalização; aceita os
  apupos mas acha que os adeptos não deviam apupar a própria equipa.
- Divergências: a classificação (um ponto de diferença vs. 4 pontos da descida) varia entre fontes: não é dita no
  vídeo. Um artigo fala nos 600 jogos de Moyes no Everton: não confirmado, não usado.
- Agente Claudio: o modelo dava 54% ao Everton e 19% ao Sunderland: falhou, não há cartão de previsão.
Cores: Sunderland a vermelho (equipamento não confirmado); Everton a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 40, 50)

TIPO = "jogo"
TEMA = "Everton 0-2 Sunderland: 18 remates, só 2 à baliza e apupos em casa"
MATCH_ID = "20261226-E0-everton-sunderland"
HORA = "12:30"
POSTS = {
    "tiktok": "18 remates, 11 cantos, 63% de posse… e o Everton perdeu 0-2 em casa 😳 Como? "
              "#everton #sunderland #premierleague #futebol #analisetatica",
    "instagram": "Everton 0-2 Sunderland: 18 remates contra 11, 11 cantos contra 4 e só 2 remates à baliza contra 5. "
                 "Apupos ao intervalo e no fim, 7 jogos sem ganhar. O modelo do Agente Claudio dava 54% ao Everton "
                 "e só 19% ao Sunderland: aqui o jogo enganou os números. Link na bio. 🤖⚽ #everton #sunderland "
                 "#premierleague #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Everton 0-2 Sunderland: 18 remates, só 2 à baliza #shorts",
                "descricao": "O Everton rematou 18 vezes e perdeu em casa. O jogo explicado no quadro tático.\n"
                             "Análise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #everton #premierleague"},
    "x": "Everton 0-2 Sunderland: 18 remates, 11 cantos e 63% de posse… mas só 2 remates à baliza (contra 5). "
         "Apupos em casa e 7 jogos sem ganhar. +18 #Everton #PremierLeague",
}


def zero_desenho(d, caixa):
    """Marcador de remates: 18 contra 2 à baliza."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 260, cy - 100, cx + 260, cy + 100), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx - 120, cy), "18", font=fonte(PRETO, 120), fill=CREME, anchor="mm")
    d.text((cx, cy), "→", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")
    d.text((cx + 120, cy), "2", font=fonte(PRETO, 120), fill=CORAL, anchor="mm")


def apupos_desenho(d, caixa):
    """Cartão com 7 jogos sem ganhar."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 270, cy - 100, cx + 270, cy + 100), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx - 150, cy), "7", font=fonte(PRETO, 130), fill=CORAL, anchor="mm")
    d.text((cx + 90, cy - 22), "JOGOS", font=fonte(PRETO, 52), fill=CREME, anchor="mm")
    d.text((cx + 90, cy + 36), "SEM GANHAR", font=fonte(PRETO, 52), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Everton: 18 remates, 11 cantos, 63% de posse", "desenho": zero_desenho,
     "baixo": "A baliza, 18 remates depois", "fala": "Tentaste dezoito vezes. Eu só reparei em duas.",
     "legenda": "Dezoito remates e só dois à baliza. Há dias em que a bola não quer entrar 😅 "
                "#everton #sunderland #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Everton antes do jogo", "dir": "O adepto no fim",
     "desenho_esq": "placar:2–0", "desenho_dir": "placar:0–2",
     "baixo": "Em casa, com mais posse e mais cantos…",
     "legenda": "Expectativa vs realidade no Hill Dickinson Stadium. #everton #sunderland #premierleague "
                "#futebol +18"},
]

FALAS = [
    ("Dezoito remates, onze cantos e sessenta e três por cento de posse. E o Everton perdeu zero a dois, em casa. "
     "Como?",
     "18 remates, 11 cantos e 63% de posse. E o Everton perdeu 0-2, em casa. Como?"),
    ("O Everton, do Moyes, levava seis jogos sem ganhar. O Sunderland, do Le Bri, chegava com a enfermaria cheia.",
     "O Everton, do Moyes, levava 6 jogos sem ganhar. O Sunderland, do Le Bris, chegava com a enfermaria cheia."),
    ("Aos quarenta e um, o Ó-Nien cabeceia para o Angúlo, que remata de dentro da área ao canto. Zero a um.",
     "Aos 41', o O'Nien cabeceia para o Angulo, que remata de dentro da área ao canto. 0-1."),
    ("Ao intervalo, apupos no estádio. O Moyes mexeu no lado direito e tirou o Rôl e o Dibling.",
     "Ao intervalo, apupos no estádio. O Moyes mexeu no lado direito e tirou o Röhl e o Dibling."),
    ("O Everton continuou a carregar: dezoito remates no total, mas só dois à baliza.",
     "O Everton continuou a carregar: 18 remates no total, mas só 2 à baliza."),
    ("Aos setenta, o Tutiérov solta o Sadíqui, que remata de fora da área ao ângulo. Zero a dois.",
     "Aos 70', o Tutierov solta o Sadiki, que remata de fora da área ao ângulo. 0-2."),
    ("No fim, apupos outra vez. O Moyes disse que faltou qualidade e calma na finalização. O Le Bri elogiou a "
     "defesa do Sunderland.",
     "No fim, apupos outra vez. O Moyes disse que faltou qualidade e calma na finalização. O Le Bris elogiou a "
     "defesa do Sunderland."),
    ("Remates à baliza: cinco contra dois. Cantos: onze para o Everton, quatro para o Sunderland. O Agente dava "
     "cinquenta e quatro por cento ao Everton: aqui os números enganaram.",
     "Remates à baliza: 5 contra 2. Cantos: 11 para o Everton, 4 para o Sunderland. O Agente dava 54% ao Everton: "
     "aqui os números enganaram."),
    ("Partilha com o teu amigo evertoniano que já pedia o reforço de janeiro. As previsões do Agente Claudio estão "
     "na rede vizinha, link na bio.",
     "Partilha com o teu amigo evertoniano que já pedia o reforço de janeiro. As previsões do Agente Claudio estão "
     "na rede vizinha, link na bio."),
]
REF_VOZ = [6.51, 6.18, 5.85, 5.20, 4.64, 5.30, 7.17, 9.82, 7.89]

# ------------------------------------------------------------------ onzes (Sunderland "a" ataca para cima)
SUN = {"roefs": ("Roefs", 22, (0.50, 0.95)), "reinildo": ("Reinildo", 17, (0.12, 0.80)),
       "onien": ("O'Nien", 13, (0.30, 0.84)), "danso": ("Danso", 4, (0.50, 0.86)),
       "mukiele": ("Mukiele", 20, (0.70, 0.84)), "hume": ("Hume", 32, (0.88, 0.80)),
       "sadiki": ("Sadiki", 27, (0.36, 0.68)), "ahoka": ("Ahoka", 29, (0.50, 0.72)),
       "diarra": ("Diarra", 19, (0.64, 0.68)), "angulo": ("Angulo", 10, (0.40, 0.54)),
       "tutierov": ("Tutierov", 57, (0.60, 0.54))}
EVE = {"pickford": ("Pickford", 1, (0.50, 0.05)), "myko": ("Mykolenko", 16, (0.15, 0.20)),
       "branth": ("Branthwaite", 4, (0.38, 0.16)), "tark": ("Tarkowski", 6, (0.62, 0.16)),
       "rohl": ("Röhl", 34, (0.85, 0.20)), "hackney": ("Hackney", 30, (0.40, 0.30)),
       "armstrong": ("Armstrong", 45, (0.60, 0.30)), "grealish": ("Grealish", 10, (0.22, 0.38)),
       "dewsbury": ("Dewsbury-Hall", 8, (0.50, 0.38)), "dibling": ("Dibling", 20, (0.78, 0.38)),
       "barry": ("Barry", 11, (0.50, 0.46))}
SUBS = {"rohl": ("O'Brien", 15), "dibling": ("Tyrique George", 19), "tutierov": ("Isidor", 18)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SUN), ("b", EVE)):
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
    pilula(d, W / 2, 760, "18 REMATES", f2, "creme", pad=50)  # já no frame 0
    k = suave((t - T(1.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "11 CANTOS · 63% POSSE", f1, "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1110, "EVERTON 0–2 SUNDERLAND", f1, "escuro", int(255 * k))
    k = suave((t - T(4.8)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1270, "COMO?", f1, "coral", int(255 * k))


def apupos(v, q, t):
    k = suave((t - T(0.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1350, "APUPOS AO INTERVALO", fonte(PRETO, 44), "coral", int(255 * k))


def so_dois(v, q, t):
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1350, "18 REMATES · SÓ 2 À BALIZA", fonte(PRETO, 44), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 440, W, 1480), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Sunderland", "Everton", 5, 2, VERM, suave((t - T(0.4)) / 0.3), rotulo="Remates à baliza")
    barra(q, 840, "Sunderland", "Everton", 4, 11, VERM, suave((t - T(3.0)) / 0.3), rotulo="Cantos")
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1100, "O AGENTE DAVA 54% AO EVERTON", fonte(SANS_B, 38), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 190, 1010, "REFORÇO JAN.", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "AVANTE · 0–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Everton", "Sunderland", abrev=("EVE", "SUN"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, BBC/Yahoo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, jog, extra=0.4, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(REF_VOZ[i] + extra, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    D = lambda i: REF_VOZ[i] + 0.4  # noqa: E731

    c = cena(0, "18 remates e 0–2|em casa?", jogadores(), vista="cheio", placar="0–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    cena(1, "O contexto|do jogo", jogadores(mostrar={"angulo", "grealish"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Everton · 6 jogos sem ganhar",
                  "estilo": "escuro", "t0": T(0.3), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Sunderland · 5-3-2 · enfermaria cheia",
                  "estilo": "coral", "t0": T(3.1), "t1": D(1)}])

    # 41': O'Nien cabeceia, Angulo remata (vista do ataque do Sunderland)
    pos = {"pickford": (0.5, 0.03), "myko": (0.24, 0.07), "branth": (0.42, 0.06), "tark": (0.58, 0.06),
           "rohl": (0.76, 0.07), "hackney": (0.42, 0.14), "armstrong": (0.58, 0.14), "grealish": (0.28, 0.20),
           "dewsbury": (0.50, 0.22), "dibling": (0.72, 0.20), "barry": (0.50, 0.34),
           "roefs": (0.5, 0.80), "reinildo": (0.14, 0.40), "onien": (0.66, 0.28), "danso": (0.50, 0.46),
           "mukiele": (0.72, 0.44), "hume": (0.88, 0.30), "sadiki": (0.34, 0.30), "ahoka": (0.50, 0.38),
           "diarra": (0.66, 0.36), "angulo": (0.40, 0.14), "tutierov": (0.58, 0.10)}
    mov = {"onien": vai((0.80, 0.26), (0.66, 0.20), T(0.6), T(1.4), 99),
           "angulo": vai((0.38, 0.17), (0.42, 0.12), T(1.5), T(2.3), 99),
           "pickford": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.6), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.80, 0.26), (T(0.6), 0.80, 0.26), (T(1.4), 0.66, 0.20), (T(1.6), 0.66, 0.20), (T(2.3), 0.42, 0.12),
            (T(2.9), 0.42, 0.12), (T(3.3), 0.455, 0.0)]
    cena(2, "41' · Cabeça|e remate", jogadores(pos, mov, mostrar={"onien", "angulo"}), vista="cheio_ataque",
         placar="0–0", minuto="41'", golo=(T(3.35), "0–1", "Nilson Angulo"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.42, 0.12), "t0": T(2.9), "t1": T(3.5)}],
         setas=[{"pts": [(0.80, 0.26), (0.66, 0.20)], "t0": T(0.6), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.66, 0.20), (0.42, 0.12)], "t0": T(1.6), "t1": T(2.3), "tipo": "passe", "n": 2},
                {"pts": [(0.42, 0.12), (0.455, 0.0)], "t0": T(2.9), "t1": T(3.3), "tipo": "remate"}],
         destaques=[("onien", T(0.8), T(2.0)), ("angulo", T(2.0), D(2))])

    # intervalo: apupos e duas substituições
    mov = {"rohl": [(0, 0.85, 0.20), (T(2.6), 0.85, 0.20), (T(3.6), 1.08, 0.20), (99, 1.08, 0.20)],
           "dibling": [(0, 0.78, 0.38), (T(3.0), 0.78, 0.38), (T(4.0), 1.08, 0.38), (99, 1.08, 0.38)]}
    cena(3, "Intervalo|e apupos", jogadores(None, mov, mostrar={"rohl", "dibling"}), vista="cheio", placar="0–1",
         minuto="45'", sobreposicao=apupos,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Moyes mexe no lado direito",
                  "estilo": "escuro", "t0": T(2.4), "t1": D(3)}],
         destaques=[("rohl", T(2.8), D(3)), ("dibling", T(3.2), D(3))])

    # o domínio estéril do Everton (vista da defesa do Sunderland)
    pos = {"roefs": (0.5, 0.97), "reinildo": (0.16, 0.88), "onien": (0.34, 0.90), "danso": (0.50, 0.91),
           "mukiele": (0.66, 0.90), "hume": (0.84, 0.88), "sadiki": (0.36, 0.80), "ahoka": (0.50, 0.82),
           "diarra": (0.64, 0.80), "angulo": (0.42, 0.66), "tutierov": (0.58, 0.66),
           "pickford": (0.5, 0.40), "myko": (0.14, 0.60), "branth": (0.40, 0.56), "tark": (0.60, 0.56),
           "rohl": (0.86, 0.60), "hackney": (0.40, 0.68), "armstrong": (0.60, 0.68), "grealish": (0.26, 0.74),
           "dewsbury": (0.50, 0.72), "dibling": (0.74, 0.74), "barry": (0.50, 0.80)}
    bola = [(0, 0.26, 0.74), (T(0.8), 0.26, 0.74), (T(1.4), 0.50, 0.99), (T(1.8), 0.62, 0.84), (T(2.4), 0.62, 0.84),
            (T(2.9), 0.36, 1.0), (T(3.3), 0.30, 0.90), (T(3.8), 0.30, 0.90), (T(4.2), 0.55, 1.0)]
    cena(4, "18 remates,|2 à baliza", jogadores(pos, None, mostrar={"grealish", "barry"}, subs=True),
         vista="cheio_defesa", placar="0–1", minuto="2.ª parte", bola=bola, sobreposicao=so_dois,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.52, "texto": "11 cantos · 63% de posse", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.4)}],
         setas=[{"pts": [(0.26, 0.74), (0.50, 0.99)], "t0": T(0.8), "t1": T(1.4), "tipo": "remate"},
                {"pts": [(0.62, 0.84), (0.36, 1.0)], "t0": T(2.4), "t1": T(2.9), "tipo": "remate"},
                {"pts": [(0.30, 0.90), (0.55, 1.0)], "t0": T(3.8), "t1": T(4.2), "tipo": "remate"}],
         destaques=[("grealish", T(0.6), T(2.0))])

    # 70': Tutierov solta Sadiki, remate de fora da área (vista do ataque do Sunderland)
    pos = {"pickford": (0.5, 0.03), "myko": (0.24, 0.08), "branth": (0.42, 0.07), "tark": (0.58, 0.07),
           "rohl": (0.76, 0.08), "hackney": (0.40, 0.14), "armstrong": (0.60, 0.14), "grealish": (0.26, 0.24),
           "dewsbury": (0.50, 0.20), "dibling": (0.74, 0.24), "barry": (0.50, 0.40),
           "roefs": (0.5, 0.80), "reinildo": (0.14, 0.46), "onien": (0.34, 0.50), "danso": (0.50, 0.52),
           "mukiele": (0.68, 0.50), "hume": (0.88, 0.44), "sadiki": (0.34, 0.34), "ahoka": (0.50, 0.40),
           "diarra": (0.66, 0.38), "angulo": (0.30, 0.26), "tutierov": (0.64, 0.30)}
    mov = {"tutierov": vai((0.64, 0.30), (0.56, 0.30), T(0.8), T(1.4), 99),
           "sadiki": vai((0.34, 0.36), (0.44, 0.27), T(1.6), T(2.4), 99),
           "pickford": [(0, 0.5, 0.03), (T(3.5), 0.5, 0.03), (T(3.8), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.64, 0.30), (T(0.8), 0.64, 0.30), (T(1.4), 0.56, 0.30), (T(1.7), 0.56, 0.30), (T(2.4), 0.44, 0.27),
            (T(3.0), 0.44, 0.27), (T(3.5), 0.54, 0.0)]
    cena(5, "70' · Remate|de fora da área", jogadores(pos, mov, mostrar={"tutierov", "sadiki"}),
         vista="cheio_ataque", placar="0–1", minuto="70'", golo=(T(3.55), "0–2", "Noah Sadiki"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.76, "y": 0.13, "texto": "ângulo superior direito", "estilo": "coral",
                  "t0": T(3.6), "t1": D(5)},
                 {"tipo": "cone", "de": (0.44, 0.27), "t0": T(3.0), "t1": T(3.6)}],
         setas=[{"pts": [(0.64, 0.30), (0.56, 0.30)], "t0": T(0.8), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.56, 0.30), (0.44, 0.27)], "t0": T(1.7), "t1": T(2.4), "tipo": "passe", "n": 2},
                {"pts": [(0.44, 0.27), (0.54, 0.0)], "t0": T(3.0), "t1": T(3.5), "tipo": "remate"}],
         destaques=[("tutierov", T(0.6), T(2.0)), ("sadiki", T(2.0), D(5))])

    # reações
    cena(6, "As reações|a quente", jogadores(subs=True), vista="cheio", placar="0–2", minuto="FIM",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Apupos outra vez", "estilo": "coral",
                  "t0": T(0.3), "t1": T(1.8)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Moyes: faltou qualidade e calma",
                  "estilo": "escuro", "t0": T(1.9), "t1": T(4.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Le Bris: defesa «muito forte»",
                  "estilo": "coral", "t0": T(4.7), "t1": D(6)}])

    cena(7, "Os números que|ninguém te mostrou", jogadores(subs=True), vista="cheio", placar="0–2",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8, "Partilha com o teu|amigo evertoniano", jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = REF_VOZ[8]
    return v, cenas
