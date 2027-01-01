"""Leeds 3-1 Everton (Premier League, Elland Road, 1 jan 2027). Formato v2.

Fontes (verificadas a 1 jan 2027):
- ESPN (summary 401879182): 9' Okafor (pé esquerdo, centro da área, canto inferior esquerdo, assist. Calvert-Lewin,
  contra-ataque); 24' Longstaff (pé esquerdo, fora da área, canto inferior esquerdo, assist. Tanaka); 45'
  Calvert-Lewin (pé direito, centro da área, ângulo superior esquerdo); 43' paragem por lesão do Branthwaite
  (substituído por Keane aos 57'); ao intervalo Everton troca Johnson->Barry e Rohl->Grealish; 70' Wilson (Okafor)
  e Stach (Longstaff); 80' Alcaraz (Everton, pé direito, fora da área, canto inferior esquerdo). Remates 14-9, à
  baliza 6-2, cantos 9-1, posse 54,9%-45,1%, amarelos 1-3. Onzes e camisolas do ESPN. Classificação ESPN: Leeds
  4.º com 33 pontos, Everton 14.º com 19.
- Sky Sports (crónica): Calvert-Lewin marca ao antigo clube (12.º golo da época); o passe longo do Pickford levou
  ao 1-0 e a sua precisão de passe (38,4%) foi a pior da época; Leeds sobe a 4.º; Everton há nove jogos sem ganhar
  na Premier League (só esta fonte); Farke: "bons, mas importa manter os pés no chão".
- Yahoo/AFP: Farke renovou até 2029; Leeds na zona da Champions. Moyes (pesquisa): "três golos muito maus",
  "desiludido pelos adeptos", primeira parte inaceitável.
- Divergências: minuto do 2-0 (23'/24') e do 3-1 (77'/80'/81'): a voz diz "perto dos vinte e cinco" e "aos oitenta".
  O xG (2,41-0,75, Sofascore) não vai para o vídeo. Nada de falhas pessoais: só o facto do passe longo.
- Agente Claudio: o modelo dava 61% ao Leeds e a dica do canal (vitória do Leeds) saiu Green: só uma pílula.
Cores: Leeds a amarelo (equipamento não confirmado); Everton a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AMAR = (225, 185, 40)

TIPO = "jogo"
TEMA = "Leeds 3-1 Everton: 3-0 em 45 minutos e o Leeds entra no top 4"
MATCH_ID = "20270101-E0-leeds-everton"
HORA = "12:30"
POSTS = {
    "tiktok": "3-0 ao intervalo e o Leeds no top 4 🔥 Tudo começou com um passe longo… e acabou com o Calvert-Lewin "
              "a marcar ao antigo clube. #leeds #everton #premierleague #futebol #analisetatica",
    "instagram": "Leeds 3-1 Everton: 3-0 ao intervalo (Okafor, Longstaff e Calvert-Lewin, a marcar ao antigo "
                 "clube) e subida ao 4.º lugar. O Farke renovou até 2029 e o Everton ficou há 9 jogos sem ganhar. "
                 "O modelo do Agente Claudio dava 61% ao Leeds e a dica do canal (vitória do Leeds) saiu Green ✅ "
                 "Previsões no link da bio. 🤖⚽ #leeds #everton #premierleague #futebol #agenteclaudio +18 · "
                 "joga com responsabilidade",
    "youtube": {"titulo": "Leeds 3-1 Everton: 3-0 em 45 minutos #shorts",
                "descricao": "O Leeds arrasou na primeira parte e subiu ao top 4. O jogo explicado no quadro tático.\n"
                             "Análise estatística, não é aconselhamento financeiro. +18\n#shorts #leeds #premierleague"},
    "x": "Leeds 3-1 Everton: 3-0 ao intervalo, Calvert-Lewin a marcar ao antigo clube e o Leeds no 4.º lugar. "
         "O Agente dava 61% ao Leeds e a dica saiu Green ✅ +18 #Leeds #PremierLeague",
}


def desenho_intervalo(d, caixa):
    """Relógio no intervalo com o 3-0 (expectativa vs realidade)."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=CREME, outline=CORAL, width=8)
    d.text((cx, cy - 20), "45'", font=fonte(PRETO, 110), fill=FUNDO, anchor="mm")
    d.text((cx, cy + 75), "3–0", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Everton, ao intervalo:", "desenho": "placar:3–0",
     "baixo": "Balneário a fazer contas", "fala": "Alguém me diz quantos golos foram? Perdi a conta ao terceiro.",
     "legenda": "Três golos em 45 minutos em Elland Road e o Leeds no top 4. Comenta 👇 "
                "#leeds #everton #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Calvert-Lewin vs o antigo clube: cumprimentos", "dir": "Calvert-Lewin aos 45'",
     "desenho_esq": "bola", "desenho_dir": desenho_intervalo,
     "baixo": "Assistência aos 9', golo ao intervalo: reencontro feito.",
     "legenda": "Expectativa vs realidade: o reencontro com o antigo clube. #leeds #everton #premierleague #futebol +18"},
]

FALAS = [
    ("Três golos em quarenta e cinco minutos, e o Leeds sobe ao top quatro. Mas como é que tudo começou? Com um "
     "passe longo.",
     "3 golos em 45 minutos e o Leeds sobe ao top 4. Mas como é que tudo começou? Com um passe longo."),
    ("O Leeds, num três, quatro, dois, um, recebia um Everton de Móis que não ganhava há nove jogos na Premier "
     "League.",
     "O Leeds, num 3-4-2-1, recebia um Everton do Moyes que não ganhava há 9 jogos na Premier League."),
    ("Aos nove minutos, passe longo do Píkford, a bola sobra, contra-ataque, e o Calvert Lúin serve o Okáfor. "
     "Um a zero.",
     "Aos 9 minutos, passe longo do Pickford, a bola sobra, contra-ataque, e o Calvert-Lewin serve o Okafor. 1-0."),
    ("Perto dos vinte e cinco, a bola chega ao Lóngstaf, fora da área, e ele rasga o canto inferior. Dois a "
     "zero.",
     "Perto dos 25', a bola chega ao Longstaff, fora da área, e ele rasga o canto inferior. 2-0."),
    ("E ao intervalo, o Calvert Lúin, contra o antigo clube, dispara de dentro da área e mete no ângulo. Três a zero.",
     "E ao intervalo, o Calvert-Lewin, contra o antigo clube, dispara de dentro da área e mete no ângulo. 3-0."),
    ("Na segunda parte, o Alcaráz reduziu de longe, aos oitenta. O Móis disse que deram três golos muito maus.",
     "Na 2.ª parte, o Alcaraz reduziu de longe, aos 80'. O Moyes disse que deram 3 golos muito maus."),
    ("O Leeds teve nove cantos contra um, e seis remates à baliza contra dois. O Agente dava sessenta e um por "
     "cento ao Leeds.",
     "O Leeds teve 9 cantos contra 1, e 6 remates à baliza contra 2. O Agente dava 61% ao Leeds."),
    ("Partilha com o teu amigo do Leeds que, com o Fárque renovado até vinte e vinte e nove, já brinda ao Ano "
     "Novo a olhar para a Champions. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo do Leeds que, com o Farke renovado até 2029, já brinda ao Ano Novo a olhar para a "
     "Champions. As previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.79, 6.46, 6.57, 6.18, 5.85, 6.02, 6.90, 10.37]

# ------------------------------------------------------------------ onzes (Leeds ataca para cima)
LEE = {"trafford": ("Trafford", 1, (0.50, 0.95)), "elvedi": ("Elvedi", 30, (0.28, 0.84)),
       "muhar": ("Muharemovic", 5, (0.50, 0.86)), "justin": ("Justin", 24, (0.72, 0.84)),
       "gudmund": ("Gudmundsson", 3, (0.12, 0.64)), "bogle": ("Bogle", 2, (0.88, 0.64)),
       "ampadu": ("Ampadu", 4, (0.40, 0.68)), "tanaka": ("Tanaka", 22, (0.60, 0.68)),
       "okafor": ("Okafor", 19, (0.30, 0.50)), "longstaff": ("Longstaff", 8, (0.70, 0.50)),
       "calvert": ("Calvert-Lewin", 9, (0.50, 0.42))}
EVE = {"pickford": ("Pickford", 1, (0.50, 0.05)), "branth": ("Branthwaite", 4, (0.40, 0.16)),
       "tarkow": ("Tarkowski", 6, (0.60, 0.16)), "mykol": ("Mykolenko", 16, (0.15, 0.20)),
       "obrien": ("O'Brien", 15, (0.85, 0.20)), "alcaraz": ("Alcaraz", 24, (0.38, 0.30)),
       "dewsbury": ("Dewsbury-Hall", 8, (0.62, 0.30)), "garner": ("Garner", 37, (0.22, 0.38)),
       "rohl": ("Röhl", 34, (0.50, 0.37)), "armstrong": ("Armstrong", 45, (0.78, 0.38)),
       "johnson": ("Johnson", 22, (0.50, 0.47))}
# depois das substituições (45'-83')
SUBS = {"okafor": ("Wilson", 10), "longstaff": ("Stach", 18), "tanaka": ("James", 7), "gudmund": ("Rodon", 6),
        "bogle": ("Nmecha", 14), "johnson": ("Barry", 11), "rohl": ("Grealish", 10), "branth": ("Keane", 5),
        "dewsbury": ("George", 19)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", LEE), ("b", EVE)):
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
    pilula(d, W / 2, 760, "LEEDS · TOP 4", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "3–0 EM 45'", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1120, "TUDO COMEÇOU NUM PASSE LONGO", fonte(PRETO, 48), "coral", int(255 * k))


def cartao_cl(v, q, t):
    cartao(q, 210, 1080, "Calvert-Lewin", "Contra o antigo clube", "9", AMAR,
           suave((t - T(0.3)) / 0.25) * suave((T(4.6) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Leeds", "Everton", 9, 1, AMAR, suave((t - T(0.6)) / 0.3), rotulo="Cantos")
    barra(q, 860, "Leeds", "Everton", 6, 2, AMAR, suave((t - T(1.8)) / 0.3), rotulo="Remates à baliza")
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1080, "O AGENTE DAVA 61% AO LEEDS", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "EVERTON HÁ 9 JOGOS SEM GANHAR", fonte(SANS_B, 36), "escuro", int(255 * k))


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
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 985, "BRINDE AO ANO NOVO", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2, 1075, "OLHOS NA CHAMPIONS", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(7.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Leeds", "Everton", abrev=("LEE", "EVE"), cor_a=AMAR, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, Yahoo Sports e Agente Claudio")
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
    c = cena(0, "3-0 ao intervalo|e o Leeds no top 4", jogadores(), vista="cheio", placar="3–0", minuto="45'",
             sobreposicao=gancho)
    c.t_capa = 5.0

    # 1. contexto
    cena(1, "O contexto|do jogo", jogadores(mostrar={"calvert", "johnson"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Leeds · 3-4-2-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.8)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Everton · 4-2-3-1 · Moyes",
                  "estilo": "escuro", "t0": T(2.8), "t1": D(1)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.30, "texto": "9 jogos sem ganhar", "estilo": "coral",
                  "t0": T(3.6), "t1": D(1)}])

    # 2. 9': passe longo, contra-ataque, Calvert-Lewin serve Okafor (vista do ataque)
    pos = {"pickford": (0.5, 0.03), "branth": (0.40, 0.09), "tarkow": (0.60, 0.09), "mykol": (0.20, 0.14),
           "obrien": (0.80, 0.14), "alcaraz": (0.44, 0.26), "dewsbury": (0.58, 0.24), "garner": (0.28, 0.34),
           "rohl": (0.50, 0.32), "armstrong": (0.74, 0.34), "johnson": (0.50, 0.50),
           "calvert": (0.54, 0.30), "longstaff": (0.70, 0.36), "okafor": (0.36, 0.34), "gudmund": (0.14, 0.44),
           "bogle": (0.88, 0.46), "ampadu": (0.42, 0.56), "tanaka": (0.60, 0.56), "elvedi": (0.30, 0.68),
           "muhar": (0.50, 0.70), "justin": (0.70, 0.68), "trafford": (0.5, 0.86)}
    mov = {"calvert": vai((0.54, 0.30), (0.50, 0.17), T(2.6), T(3.9), 99),
           "okafor": vai((0.36, 0.34), (0.40, 0.12), T(3.0), T(5.0), 99),
           "pickford": [(0, 0.5, 0.03), (T(5.8), 0.5, 0.03), (T(6.1), 0.54, 0.03), (99, 0.54, 0.03)]}
    bola = [(0, 0.5, 0.03), (T(0.9), 0.5, 0.03), (T(1.8), 0.54, 0.30), (T(2.6), 0.54, 0.30), (T(3.9), 0.50, 0.17),
            (T(5.0), 0.40, 0.12), (T(5.3), 0.40, 0.12), (T(5.8), 0.38, 0.0)]
    cena(2, "9' · O passe longo|e o contra-ataque", jogadores(pos, mov, mostrar={"calvert", "okafor"}),
         vista="cheio_ataque", placar="0–0", minuto="9'", golo=(T(5.9), "1–0", "Okafor"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.22, "texto": "contra-ataque", "estilo": "coral",
                  "t0": T(3.1), "t1": T(4.5)}],
         setas=[{"pts": [(0.5, 0.03), (0.54, 0.30)], "t0": T(0.9), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.17), (0.40, 0.12)], "t0": T(4.2), "t1": T(5.0), "tipo": "passe", "n": 2},
                {"pts": [(0.40, 0.12), (0.38, 0.0)], "t0": T(5.3), "t1": T(5.8), "tipo": "remate"}],
         destaques=[("calvert", T(4.0), T(5.0)), ("okafor", T(5.0), D(2))])

    # 3. 24': Tanaka -> Longstaff, remate de fora da área
    pos = {"pickford": (0.5, 0.03), "branth": (0.40, 0.08), "tarkow": (0.60, 0.08), "mykol": (0.20, 0.13),
           "obrien": (0.80, 0.13), "alcaraz": (0.42, 0.20), "dewsbury": (0.60, 0.20), "garner": (0.26, 0.26),
           "rohl": (0.50, 0.26), "armstrong": (0.76, 0.26), "johnson": (0.50, 0.42),
           "calvert": (0.52, 0.22), "longstaff": (0.66, 0.36), "okafor": (0.32, 0.30), "gudmund": (0.14, 0.38),
           "bogle": (0.88, 0.40), "ampadu": (0.42, 0.50), "tanaka": (0.54, 0.44), "elvedi": (0.30, 0.64),
           "muhar": (0.50, 0.66), "justin": (0.70, 0.64), "trafford": (0.5, 0.82)}
    mov = {"tanaka": vai((0.54, 0.44), (0.60, 0.38), T(0.3), T(1.2), 99),
           "longstaff": vai((0.66, 0.36), (0.58, 0.24), T(2.0), T(3.3), 99),
           "pickford": [(0, 0.5, 0.03), (T(5.0), 0.5, 0.03), (T(5.3), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.54, 0.44), (T(0.4), 0.54, 0.44), (T(1.2), 0.60, 0.38), (T(2.0), 0.66, 0.36), (T(3.3), 0.58, 0.24),
            (T(4.2), 0.58, 0.24), (T(5.0), 0.44, 0.0)]
    cena(3, "24' · De fora|da área", jogadores(pos, mov, mostrar={"tanaka", "longstaff"}), vista="cheio_ataque",
         placar="1–0", minuto="24'", golo=(T(5.1), "2–0", "Longstaff"), bola=bola,
         setas=[{"pts": [(0.54, 0.44), (0.66, 0.36)], "t0": T(0.4), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.24), (0.44, 0.0)], "t0": T(4.2), "t1": T(5.0), "tipo": "remate"}],
         formas=[{"tipo": "cone", "de": (0.58, 0.24), "t0": T(4.2), "t1": T(5.1)}],
         destaques=[("tanaka", T(0.4), T(1.8)), ("longstaff", T(1.9), D(3))])

    # 4. 45': Calvert-Lewin, ângulo superior
    pos = {"pickford": (0.5, 0.03), "branth": (0.40, 0.08), "tarkow": (0.60, 0.08), "mykol": (0.20, 0.13),
           "obrien": (0.80, 0.13), "alcaraz": (0.42, 0.20), "dewsbury": (0.60, 0.20), "garner": (0.26, 0.26),
           "rohl": (0.50, 0.26), "armstrong": (0.76, 0.26), "johnson": (0.50, 0.42),
           "calvert": (0.52, 0.24), "longstaff": (0.66, 0.34), "okafor": (0.32, 0.28), "gudmund": (0.14, 0.38),
           "bogle": (0.88, 0.40), "ampadu": (0.42, 0.50), "tanaka": (0.58, 0.46), "elvedi": (0.30, 0.64),
           "muhar": (0.50, 0.66), "justin": (0.70, 0.64), "trafford": (0.5, 0.82)}
    mov = {"calvert": vai((0.52, 0.24), (0.52, 0.14), T(1.0), T(2.6), 99),
           "pickford": [(0, 0.5, 0.03), (T(4.6), 0.5, 0.03), (T(4.9), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.60, 0.40), (T(1.0), 0.60, 0.40), (T(2.6), 0.52, 0.14), (T(3.7), 0.52, 0.14), (T(4.6), 0.46, 0.0)]
    cena(4, "45' · Ao intervalo,|o antigo clube", jogadores(pos, mov, mostrar={"calvert"}), vista="cheio_ataque",
         placar="2–0", minuto="45'", golo=(T(4.7), "3–0", "Calvert-Lewin"), bola=bola, sobreposicao=cartao_cl,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "ângulo superior", "estilo": "coral",
                  "t0": T(4.7), "t1": D(4)},
                 {"tipo": "cone", "de": (0.52, 0.14), "t0": T(3.7), "t1": T(4.7)}],
         setas=[{"pts": [(0.52, 0.14), (0.46, 0.0)], "t0": T(3.7), "t1": T(4.6), "tipo": "remate"}],
         destaques=[("calvert", T(1.0), D(4))])

    # 5. 80': Alcaraz reduz de longe; Moyes (vista da defesa do Leeds)
    pos = {"trafford": (0.5, 0.97), "elvedi": (0.30, 0.90), "muhar": (0.50, 0.92), "justin": (0.70, 0.90),
           "gudmund": (0.14, 0.84), "bogle": (0.86, 0.84), "ampadu": (0.42, 0.80), "tanaka": (0.60, 0.80),
           "okafor": (0.30, 0.70), "longstaff": (0.70, 0.70), "calvert": (0.50, 0.60),
           "pickford": (0.5, 0.20), "branth": (0.40, 0.50), "tarkow": (0.60, 0.50), "mykol": (0.18, 0.54),
           "obrien": (0.84, 0.54), "alcaraz": (0.40, 0.70), "dewsbury": (0.62, 0.68), "garner": (0.24, 0.62),
           "rohl": (0.50, 0.66), "armstrong": (0.78, 0.62), "johnson": (0.50, 0.56)}
    mov = {"alcaraz": vai((0.40, 0.70), (0.42, 0.78), T(1.1), T(2.0), 99),
           "trafford": [(0, 0.5, 0.97), (T(3.2), 0.5, 0.97), (T(3.5), 0.56, 0.975), (99, 0.56, 0.975)]}
    bola = [(0, 0.40, 0.70), (T(1.1), 0.40, 0.70), (T(2.0), 0.42, 0.78), (T(2.4), 0.42, 0.78), (T(3.2), 0.46, 1.0)]
    cena(5, "80' · O golo|de honra", jogadores(pos, mov, mostrar={"alcaraz"}, subs=True), vista="cheio_defesa",
         placar="3–0", minuto="80'", golo=(T(3.25), "3–1", "Alcaraz"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.44, "texto": "Moyes: «3 golos muito maus»", "estilo": "escuro",
                  "t0": T(3.9), "t1": D(5)},
                 {"tipo": "cone", "de": (0.42, 0.78), "t0": T(2.4), "t1": T(3.3)}],
         setas=[{"pts": [(0.42, 0.78), (0.46, 1.0)], "t0": T(2.4), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("alcaraz", T(0.6), D(5))])

    # 6. números
    cena(6, "Os números que|ninguém te mostrou", jogadores(subs=True), vista="cheio", placar="3–1", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(7, "Partilha com o teu|amigo do Leeds", jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = REF_VOZ[7]
    return v, cenas
