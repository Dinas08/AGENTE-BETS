"""Hull 2-0 Tottenham (Premier League, 15.ª jornada, MKM Stadium, segunda 14 dez 2026). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo.

Fontes (verificadas a 15 dez 2026):
- ESPN (summary 401879205, keyEvents, comentário, estatísticas e onzes): 10' autogolo de Kinsky (1-0); 19' grande
  penalidade por mão de Kudus na área; 21' McBurnie converte (pé direito, ao meio da baliza, 2-0); 45' Senesi por
  Adarabioyo (lesão); 56' Ansah por McBurnie (lesão); Tottenham fez 5 substituições (Senesi, Udogie, Tel,
  Kulusevski, Marmoush). Remates 21-11 (à baliza 6-5), posse 79,6%-20,4%, cantos 12-5, cruzamentos certos 6/36
  (Tottenham), 42 cortes do Hull, 62 bolas longas do Hull. Esquemas: Hull 5-3-2, Tottenham 4-2-3-1. Camisolas do ESPN.
- dave.sport (crónica): o Gourna-Douath intercepta o passe do guarda-redes e solta o Crooks, cujo remate de ângulo
  fechado desvia no Kinsky e entra (autogolo); a mão de Kudus foi num canto cobrado por Giles; foi o Hull "para o
  top 6". Goal.com: autogolo do Kinsky; críticas a De Zerbi pela posse sem perigo.
- DIVERGÊNCIAS: pontos/classificação (dave.sport dá 24 pts e 6.º; a tabela da própria página dá 17 pts, 9.º): a
  voz não fala de classificação. Lesão de McBurnie: sem gravidade confirmada (não mencionada). A frase "big Christmas
  gift" atribuída a De Zerbi só vem num resumo de pesquisa: não usada.
- Agente Claudio: o modelo dava só 30% ao Hull e falhou: não há cartão de previsão.
Cores: Hull âmbar; Tottenham a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AMBAR = (240, 160, 25)

FALAS = [
    ("Oitenta por cento da bola e vinte e um remates. O Tottenham perdeu em Hull sem marcar. Como?",
     "80% da bola e 21 remates. O Tottenham perdeu em Hull sem marcar. Como?"),
    ("O Hull, recém-promovido, recebia o Tottenham do De Zérbi. Cinco defesas e dois avançados, contra um "
     "quatro-dois-três-um.",
     "O Hull, recém-promovido, recebia o Tottenham do De Zerbi. 5 defesas e 2 avançados, contra um 4-2-3-1."),
    ("Aos dez minutos, o Gurna-Duat intercepta um passe do guarda-redes e solta o Crooks. O remate, de ângulo "
     "fechado, desvia no Kínski e entra. Um a zero.",
     "Aos 10', o Gourna-Douath intercepta um passe do guarda-redes e solta o Crooks. O remate, de ângulo "
     "fechado, desvia no Kinsky e entra. 1-0."),
    ("Aos dezanove, canto do Giles e mão do Kúdus dentro da área. Aos vinte e um, o Macbérni bate a grande "
     "penalidade ao meio da baliza. Dois a zero.",
     "Aos 19', canto do Giles e mão do Kudus dentro da área. Aos 21', o McBurnie bate a grande penalidade ao "
     "meio da baliza. 2-0."),
    ("Dali para a frente, o Hull fechou-se com cinco defesas. O De Zérbi mexeu cinco vezes, com o Sení-si logo ao "
     "intervalo, e o Tottenham não marcou.",
     "Dali para a frente, o Hull fechou-se com 5 defesas. O De Zerbi mexeu 5 vezes, com o Senesi logo ao "
     "intervalo, e o Tottenham não marcou."),
    ("O Tottenham teve vinte e um remates contra onze e doze cantos contra cinco. Mas só seis cruzamentos "
     "certos em trinta e seis. Dois golos, vinte e um minutos, três pontos.",
     "O Tottenham teve 21 remates contra 11 e 12 cantos contra 5. Mas só 6 cruzamentos certos em 36. 2 golos, "
     "21 minutos, 3 pontos."),
    ("Partilha com o teu amigo dos Spurs que ainda está à espera do presente de Natal. O Hull ficou com os três "
     "pontos. As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo dos Spurs que ainda está à espera do presente de Natal. O Hull ficou com os 3 "
     "pontos. As previsões do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.36, 6.90, 8.50, 8.17, 8.22, 9.60, 10.20]

# a = Hull (ataca para cima, em baixo); b = Tottenham (em cima, a creme)
HUL = {"tzolakis": ("Tzolakis", 19, (0.50, 0.95)), "giles": ("Giles", 3, (0.12, 0.80)),
       "mendy": ("Mendy", 32, (0.32, 0.84)), "egan": ("Egan", 15, (0.50, 0.85)),
       "ajayi": ("Ajayi", 6, (0.68, 0.84)), "coyle": ("Coyle", 2, (0.88, 0.80)),
       "slater": ("Slater", 27, (0.30, 0.70)), "gd": ("Gourna-Douath", 29, (0.50, 0.68)),
       "crooks": ("Crooks", 25, (0.70, 0.70)), "thomas": ("Sorba Thomas", 7, (0.36, 0.55)),
       "mcburnie": ("McBurnie", 9, (0.64, 0.55))}
TOT = {"kinsky": ("Kinsky", 31, (0.50, 0.05)), "vdv": ("Van de Ven", 37, (0.36, 0.15)),
       "adara": ("Adarabioyo", 4, (0.64, 0.15)), "robertson": ("Robertson", 3, (0.14, 0.20)),
       "porro": ("Porro", 23, (0.86, 0.20)), "bent": ("Bentancur", 30, (0.40, 0.30)),
       "gray": ("Gray", 14, (0.60, 0.30)), "wb": ("Williams-Barnett", 68, (0.25, 0.38)),
       "maddison": ("Maddison", 10, (0.50, 0.38)), "kudus": ("Kudus", 20, (0.75, 0.38)),
       "solanke": ("Solanke", 19, (0.50, 0.46))}
SUBS = {"adara": ("Senesi", 5), "mcburnie": ("Ansah", 28), "robertson": ("Udogie", 13), "wb": ("Tel", 11),
        "gray": ("Kulusevski", 21), "maddison": ("Marmoush", 22), "giles": ("Belloumi", 10),
        "thomas": ("Norton-Cuffy", 18), "coyle": ("Herrington", 22), "crooks": ("Hjertø-Dahl", 14)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", HUL), ("b", TOT)):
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
    pilula(d, W / 2, 760, "80% BOLA · 21 REMATES", f1, "escuro")  # já no frame 0
    k = suave((t - T(3.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "0 GOLOS", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–0", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.5)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Hull", "Tottenham", 11, 21, AMBAR, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 830, "Hull", "Tottenham", 5, 12, AMBAR, suave((t - T(2.4)) / 0.3), rotulo="Cantos")
    barra(q, 1040, "Hull", "Tottenham", 20, 80, AMBAR, suave((t - T(3.8)) / 0.3), rotulo="Posse %")
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1250, "2 GOLOS EM 21 MINUTOS", fonte(PRETO, 44), "coral", int(255 * k))
        pilula(q.d, W / 2, 1350, "CRUZAMENTOS CERTOS: 6 EM 36", fonte(SANS_B, 34), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "10' · 1–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "21' · 2–0", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Hull", "Tottenham", abrev=("HUL", "TOT"), cor_a=AMBAR, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, dave.sport e Goal")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(5.8, "Como o Tottenham|perdeu em Hull?", 0, jogadores(), vista="cheio", placar="2–0", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.5

    cena(7.2, "O contexto|do jogo", 1, jogadores(mostrar={"mcburnie", "solanke"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Tottenham · 4-2-3-1 · De Zerbi",
                  "estilo": "escuro", "t0": T(2.9), "t1": 7.2},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Hull · 5-3-2 · recém-promovido",
                  "estilo": "coral", "t0": T(0.3), "t1": 7.2}])

    # 2. 10': Gourna-Douath intercepta o passe de Kinsky e solta Crooks; remate desvia no guarda-redes
    pos = {"kinsky": (0.50, 0.04), "vdv": (0.36, 0.10), "adara": (0.64, 0.10), "robertson": (0.14, 0.16),
           "porro": (0.86, 0.16), "bent": (0.42, 0.22), "gray": (0.58, 0.22), "wb": (0.28, 0.28),
           "maddison": (0.50, 0.30), "kudus": (0.72, 0.28), "solanke": (0.50, 0.36),
           "tzolakis": (0.5, 0.97), "giles": (0.14, 0.58), "mendy": (0.34, 0.60), "egan": (0.50, 0.62),
           "ajayi": (0.66, 0.60), "coyle": (0.86, 0.58), "slater": (0.32, 0.46), "gd": (0.46, 0.32),
           "crooks": (0.72, 0.36), "thomas": (0.32, 0.40), "mcburnie": (0.56, 0.40)}
    mov = {"gd": vai((0.46, 0.32), (0.45, 0.26), T(1.9), T(2.5), 99),
           "crooks": vai((0.72, 0.36), (0.80, 0.10), T(3.6), T(4.8), 99)}
    bola = [(0, 0.50, 0.06), (T(1.1), 0.50, 0.06), (T(1.9), 0.45, 0.26), (T(3.3), 0.45, 0.26), (T(4.8), 0.80, 0.10),
            (T(6.0), 0.80, 0.10), (T(6.9), 0.52, 0.0)]
    cena(8.8, "10' · Bola roubada|e autogolo", 2, jogadores(pos, mov, mostrar={"gd", "crooks", "kinsky"}),
         vista="cheio_ataque", placar="0–0", minuto="10'", golo=(T(7.0), "1–0", "Autogolo"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.50, "texto": "passe interceptado", "estilo": "escuro",
                  "t0": T(2.0), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.08, "texto": "desvia no guarda-redes", "estilo": "coral",
                  "t0": T(6.4), "t1": 8.8},
                 {"tipo": "cone", "de": (0.80, 0.10), "t0": T(5.9), "t1": T(6.9)}],
         setas=[{"pts": [(0.50, 0.06), (0.45, 0.26)], "t0": T(1.1), "t1": T(1.9), "tipo": "passe", "n": 1},
                {"pts": [(0.45, 0.26), (0.80, 0.10)], "t0": T(3.3), "t1": T(4.8), "tipo": "passe", "n": 2},
                {"pts": [(0.80, 0.10), (0.52, 0.0)], "t0": T(6.0), "t1": T(6.9), "tipo": "remate"}],
         destaques=[("gd", T(1.9), T(3.4)), ("crooks", T(3.6), 8.8)])

    # 3. 19'-21': canto de Giles, mão de Kudus, grande penalidade de McBurnie
    pos = {"kinsky": (0.50, 0.03), "vdv": (0.40, 0.07), "adara": (0.58, 0.07), "robertson": (0.30, 0.09),
           "porro": (0.70, 0.09), "bent": (0.46, 0.14), "gray": (0.56, 0.15), "wb": (0.36, 0.17),
           "maddison": (0.50, 0.20), "kudus": (0.62, 0.11), "solanke": (0.42, 0.22),
           "tzolakis": (0.5, 0.97), "giles": (0.03, 0.02), "mendy": (0.44, 0.12), "egan": (0.52, 0.14),
           "ajayi": (0.60, 0.17), "coyle": (0.80, 0.26), "slater": (0.38, 0.30), "gd": (0.50, 0.30),
           "crooks": (0.66, 0.26), "thomas": (0.32, 0.20), "mcburnie": (0.50, 0.17)}
    mov = {"mcburnie": vai((0.50, 0.17), (0.50, 0.105), T(4.0), T(4.8), 99)}
    bola = [(0, 0.02, 0.01), (T(0.8), 0.02, 0.01), (T(1.9), 0.62, 0.10), (T(3.2), 0.62, 0.10), (T(4.8), 0.50, 0.095),
            (T(6.0), 0.50, 0.095), (T(6.6), 0.50, 0.0)]
    cena(8.6, "19' · Mão na área|21' · Penalidade", 3,
         jogadores(pos, mov, mostrar={"giles", "kudus", "mcburnie"}),
         vista="cheio_ataque", placar="1–0", minuto="21'", golo=(T(6.7), "2–0", "McBurnie"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.74, "y": 0.04, "texto": "mão de Kudus", "estilo": "coral",
                  "t0": T(2.0), "t1": T(3.3)},
                 {"tipo": "rotulo", "x": 0.28, "y": 0.04, "texto": "penalidade ao meio", "estilo": "escuro",
                  "t0": T(6.7), "t1": 8.6},
                 {"tipo": "cone", "de": (0.50, 0.095), "t0": T(5.9), "t1": T(6.7)}],
         setas=[{"pts": [(0.02, 0.01), (0.62, 0.10)], "t0": T(0.8), "t1": T(1.9), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.095), (0.50, 0.0)], "t0": T(6.0), "t1": T(6.6), "tipo": "remate"}],
         destaques=[("giles", T(1.0), T(2.0)), ("kudus", T(2.0), T(3.3)), ("mcburnie", T(4.2), 8.6)])

    # 4. o Hull fecha-se; De Zerbi mexe 5 vezes
    pos = {"tzolakis": (0.5, 0.96), "giles": (0.10, 0.86), "mendy": (0.30, 0.90), "egan": (0.50, 0.91),
           "ajayi": (0.70, 0.90), "coyle": (0.90, 0.86), "slater": (0.30, 0.80), "gd": (0.50, 0.80),
           "crooks": (0.70, 0.80), "thomas": (0.38, 0.72), "mcburnie": (0.62, 0.72),
           "kinsky": (0.5, 0.40), "vdv": (0.36, 0.55), "adara": (0.64, 0.55), "robertson": (0.12, 0.62),
           "porro": (0.88, 0.62), "bent": (0.42, 0.66), "gray": (0.58, 0.66), "wb": (0.24, 0.72),
           "maddison": (0.50, 0.70), "kudus": (0.76, 0.72), "solanke": (0.50, 0.76)}
    bola = [(0, 0.40, 0.66), (T(1.2), 0.40, 0.66), (T(2.0), 0.76, 0.72), (T(3.0), 0.76, 0.72), (T(3.8), 0.30, 0.74),
            (T(5.0), 0.30, 0.74), (T(5.8), 0.62, 0.70)]
    cena(8.5, "Hull fechado|Spurs a rodar", 4, jogadores(pos, None, mostrar={"egan", "solanke"}, subs=("adara",)),
         vista="cheio_defesa", placar="2–0", minuto="45'", bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.64, "texto": "Hull · bloco baixo · 5-3-2", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(3.2)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "De Zerbi: 5 mudanças", "estilo": "coral",
                  "t0": T(3.0), "t1": 8.5}],
         setas=[{"pts": [(0.40, 0.66), (0.76, 0.72)], "t0": T(1.2), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.76, 0.72), (0.30, 0.74)], "t0": T(3.0), "t1": T(3.8), "tipo": "passe", "n": 2}],
         destaques=[("egan", T(0.5), T(3.4))])

    # 5. os números
    cena(9.9, "Os números que|ninguém te mostrou", 5, jogadores(subs=("adara", "mcburnie")), vista="cheio",
         placar="2–0", minuto="FIM", sobreposicao=numeros)

    # 6. partilha
    c = cena(10.5, "Partilha com o teu|amigo dos Spurs", 6, jogadores(subs=("adara", "mcburnie")), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 10.1
    return v, cenas


TIPO = "jogo"
TEMA = "Hull 2-0 Tottenham: 80% da bola, 21 remates e zero golos"
MATCH_ID = "20261214-E0-hull-tottenham"
HORA = "20:00"
POSTS = {
    "tiktok": "80% da bola, 21 remates e zero golos: o Tottenham perdeu em Hull 😮 Como? #futebol #premierleague "
              "#tottenham #agenteclaudio #futeboltiktok",
    "instagram": "Hull 2-0 Tottenham: autogolo aos 10' (passe interceptado pelo Gourna-Douath, remate do Crooks "
                 "desvia no guarda-redes) e grande penalidade do McBurnie aos 21' (mão de Kudus). O Tottenham "
                 "teve 80% da bola e 21 remates contra 11, mas só 6 cruzamentos certos em 36. "
                 "#premierleague #hullcity #tottenham #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Hull 2-0 Tottenham: 80% da bola e zero golos #shorts",
                "descricao": "Dois golos em 21 minutos e o Hull ganhou ao Tottenham, que teve 21 remates e 80% de "
                             "posse. Os golos explicados no quadro tático e os números do jogo.\n"
                             "#premierleague #hullcity #agenteclaudio"},
    "x": "Hull 2-0 Tottenham: 80% da bola, 21 remates contra 11 e zero golos. O Hull marcou aos 10' (autogolo) e "
         "aos 21' (grande penalidade). #premierleague #tottenham",
}


def _desenho_ampulheta(d, caixa):
    """Posse enorme, golos zero: uma barra de 80% a encher e o '0' no fim."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 300, cy - 50, cx + 300, cy + 50), 30, outline=CREME, width=10)
    d.rounded_rectangle((cx - 292, cy - 42, cx + 180, cy + 42), 24, fill=CORAL)
    d.text((cx - 60, cy), "80%", font=fonte(PRETO, 60), fill=FUNDO, anchor="mm")
    d.text((cx, cy + 140), "golos: 0", font=fonte(PRETO, 64), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Tottenham com 80% da bola:", "desenho": _desenho_ampulheta,
     "baixo": "A posse de bola não vem com pontos incluídos",
     "fala": "Oitenta por cento da bola. E o placar diz zero.",
     "legenda": "80% de posse e o marcador não saiu do zero 🤖📊 #premierleague #tottenham #hullcity "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "80% da bola, 21 remates", "dir": "Perder 2-0 em Hull",
     "desenho_esq": "bola", "desenho_dir": "placar:2–0",
     "baixo": "Hull 2-0 Tottenham: dois golos em 21 minutos chegaram",
     "legenda": "Expectativa vs realidade no MKM Stadium ⏱️🤖 #premierleague #hullcity #tottenham "
                "#agenteclaudio +18"},
]
