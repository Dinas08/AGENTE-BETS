"""Hull 0-5 Leeds (Premier League, MKM Stadium, 29 dez 2026). Formato v2.

Fontes (verificadas a 30 dez 2026):
- ESPN (summary 401879190): 5' Calvert-Lewin (grande penalidade, pé direito, alto ao centro); 37' Justin (muito
  perto, canto inferior esquerdo); 40' Elvedi (cabeça, após canto do Longstaff); 61' entram Wilson (Okafor) e
  Stach (Tanaka); 80' Stach (fora da área, canto superior direito, assist. Longstaff); 87' Stach (assist. Wilson).
  Posse 71,1%-28,9%, cantos 7-2, faltas 4-13, 3 amarelos ao Hull. Onzes e números das camisolas do ESPN.
- Sky Sports (crónica): grande penalidade por mão do Crooks; Justin na recarga; Elvedi 165 s depois; Stach com dois
  golos do banco; o Hull perdeu a série de 9 jogos sem perder em casa; Leeds sobe a 4.º; treinador do Hull
  (Jakirovic): "We were very far from Premier League level"; Longstaff homem do jogo.
- Yahoo Sports (Farke, 30/12): "a perfect ending to 2026"; Stach "não estava pronto para começar"; Farke quer
  descansar; antes do jogo o Leeds era 6.º com 27 pontos.
- Divergências: onde o Stach rematou o 5-0 (ESPN "centro da área", outra fonte "poste de trás") e quem deu o 5-0
  (cruzamento do Wilson, consenso): a voz diz só "voleio após cruzamento do Wilson". Onze baixas do Hull: lista
  do The Leeds Press (28/12), já nos ajustes do Agente.
- Agente Claudio: o modelo dava 45% ao Leeds (Hull 25%, empate 30%) e acertou o resultado: só uma barra, sem cartão.
Cores: Leeds a amarelo (equipamento não confirmado); Hull a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AMAR = (225, 185, 40)

TIPO = "jogo"
TEMA = "Hull 0-5 Leeds: o herói saiu do banco e dúvida por lesão"
MATCH_ID = "20261229-E0-hull-leeds"
HORA = "12:30"
POSTS = {
    "tiktok": "9 jogos sem perder em casa… e o Hull levou 5 😳 O herói? Era dúvida por lesão e saiu do banco. "
              "#leeds #hull #premierleague #futebol #analisetatica",
    "instagram": "Hull 0-5 Leeds: o Hull, sem perder em casa há 9 jogos e com 11 baixas, caiu em 40 minutos (0-3 ao "
                 "intervalo). Depois o Stach, dúvida por lesão, entrou aos 61' e fez dois. O modelo do Agente Claudio "
                 "dava 45% ao Leeds (Hull 25%, empate 30%). Previsões no link da bio. 🤖⚽ #leeds #hull "
                 "#premierleague #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Hull 0-5 Leeds: o herói saiu do banco #shorts",
                "descricao": "9 jogos sem perder em casa e 5 golos sofridos. O jogo explicado no quadro tático.\n"
                             "Análise estatística, não é aconselhamento financeiro. +18\n#shorts #leeds #premierleague"},
    "x": "Hull 0-5 Leeds: 0-3 aos 40', 11 baixas no Hull e o Stach, dúvida por lesão, com dois golos do banco. "
         "O Agente dava 45% ao Leeds. +18 #Leeds #PremierLeague",
}


def desenho_banco(d, caixa):
    """Banco de suplentes com a lâmpada de ideia: o herói saiu de lá."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 270, cy + 20, cx + 270, cy + 80), radius=18, fill=(30, 29, 27), outline=CORAL, width=5)
    for i, x in enumerate((-170, 0, 170)):
        d.ellipse((cx + x - 40, cy - 110, cx + x + 40, cy - 30), fill=CREME if i != 1 else CORAL)
        d.rounded_rectangle((cx + x - 55, cy - 30, cx + x + 55, cy + 20), radius=20, fill=CREME if i != 1 else CORAL)
    d.text((cx, cy + 140), "61'", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Hull, 9 jogos sem perder em casa:", "desenho": "placar:0–5",
     "baixo": "O Leeds, a fechar 2026", "fala": "Era um ano tão tranquilo. Depois chegou o banco.",
     "legenda": "Nove jogos sem perder em casa e uma noite para esquecer em Hull. Diz-nos nos comentários 👇 "
                "#leeds #hull #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Stach antes do jogo: dúvida", "dir": "Stach aos 87'", "desenho_esq": desenho_banco,
     "desenho_dir": "bola", "baixo": "Dúvida? Um golaço de fora e um voleio.",
     "legenda": "Expectativa vs realidade em Hull: do banco para dois golos. #leeds #hull #premierleague #futebol +18"},
]

FALAS = [
    ("Nove jogos sem perder em casa. Cinco golos do Leeds. E o herói era dúvida e saiu do banco. Como?",
     "9 jogos sem perder em casa. 5 golos do Leeds. E o herói era dúvida e saiu do banco. Como?"),
    ("O Hull, sem derrotas em casa há nove jogos, tinha onze baixas. O Leeds, sexto classificado, vinha num "
     "três, quatro, dois, um.",
     "O Hull, sem derrotas em casa há 9 jogos, tinha 11 baixas. O Leeds, 6.º, vinha num 3-4-2-1."),
    ("Logo aos cinco minutos, o Crooks corta a bola com o braço. Grande penalidade, e o Calvert Lúin marca. "
     "Zero a um.",
     "Logo aos 5 minutos, o Crooks corta a bola com o braço. Grande penalidade, e o Calvert-Lewin marca. 0-1."),
    ("Aos trinta e sete, o Jástin empurra a recarga. Três minutos depois, canto do Lóngstaf e o Élvedi "
     "cabeceia. Zero a três.",
     "Aos 37', o Justin empurra a recarga. 3 minutos depois, canto do Longstaff e o Elvedi cabeceia. 0-3."),
    ("Aos sessenta e um, entra o Stak, que era dúvida por causa das costelas e, segundo o Fárque, ainda não "
     "estava pronto para começar.",
     "Aos 61', entra o Stach, que era dúvida por causa das costelas e, segundo o Farke, ainda não estava pronto "
     "para começar."),
    ("Aos oitenta, remate de fora da área, no ângulo, a passe do Lóngstaf. Aos oitenta e sete, cruzamento do "
     "Uílson e voleio. Dois golos do banco.",
     "Aos 80', remate de fora da área, no ângulo, a passe do Longstaff. Aos 87', cruzamento do Wilson e voleio. "
     "2 golos do banco."),
    ("O Leeds teve setenta e um por cento de posse e sete cantos, contra dois. O treinador do Hull admitiu: "
     "muito longe do nível da Premier League. O Agente dava quarenta e cinco por cento ao Leeds.",
     "O Leeds teve 71% de posse e 7 cantos, contra 2. O treinador do Hull admitiu: muito longe do nível da "
     "Premier League. O Agente dava 45% ao Leeds."),
    ("Partilha com o teu amigo do Leeds que já está a ver voos para a Europa, enquanto o Fárque só quer ir "
     "descansar. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo do Leeds que já está a ver voos para a Europa, enquanto o Farke só quer ir "
     "descansar. As previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.58, 7.17, 6.46, 6.84, 7.39, 8.00, 10.86, 9.10]

# ------------------------------------------------------------------ onzes (Leeds ataca para cima)
LEE = {"trafford": ("Trafford", 1, (0.50, 0.95)), "elvedi": ("Elvedi", 30, (0.30, 0.84)),
       "muhar": ("Muharemovic", 5, (0.50, 0.86)), "rodon": ("Rodon", 6, (0.70, 0.84)),
       "justin": ("Justin", 24, (0.12, 0.64)), "bogle": ("Bogle", 2, (0.88, 0.64)),
       "ampadu": ("Ampadu", 4, (0.40, 0.68)), "tanaka": ("Tanaka", 22, (0.60, 0.68)),
       "okafor": ("Okafor", 19, (0.30, 0.50)), "longstaff": ("Longstaff", 8, (0.70, 0.50)),
       "calvert": ("Calvert-Lewin", 9, (0.50, 0.42))}
HUL = {"tzolakis": ("Tzolakis", 19, (0.50, 0.05)), "ajayi": ("Ajayi", 6, (0.40, 0.16)),
       "egan": ("Egan", 15, (0.60, 0.16)), "giles": ("Giles", 3, (0.15, 0.20)),
       "mcnair": ("McNair", 17, (0.85, 0.20)), "crooks": ("Crooks", 25, (0.38, 0.30)),
       "slater": ("Slater", 27, (0.62, 0.30)), "thomas": ("Sorba Thomas", 7, (0.20, 0.38)),
       "belloumi": ("Belloumi", 10, (0.50, 0.37)), "ansah": ("Ansah", 28, (0.80, 0.38)),
       "gelhardt": ("Gelhardt", 11, (0.50, 0.47))}
# depois das substituições (61'-79')
SUBS = {"tanaka": ("Stach", 18), "okafor": ("Wilson", 10), "justin": ("Gudmundsson", 3), "calvert": ("Nmecha", 14),
        "elvedi": ("Bijol", 15), "thomas": ("Hughes", 4), "ansah": ("Cho", 50), "belloumi": ("Hjertø-Dahl", 14),
        "egan": ("Herrington", 22), "gelhardt": ("Mouzakitis", 36)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", LEE), ("b", HUL)):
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
    pilula(d, W / 2, 760, "9 JOGOS SEM PERDER", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "HULL 0–5 LEEDS", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1120, "O HERÓI ERA DÚVIDA", f1, "coral", int(255 * k))
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1270, "COMO?", f1, "coral", int(255 * k))


def cartao_stach(v, q, t):
    cartao(q, 210, 1080, "Anton Stach", "Dúvida · entrou aos 61'", "18", AMAR,
           suave((t - T(0.3)) / 0.25) * suave((T(4.6) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Hull", "Leeds", 29, 71, AMAR, suave((t - T(0.9)) / 0.3), rotulo="Posse (%)")
    barra(q, 860, "Hull", "Leeds", 2, 7, AMAR, suave((t - T(1.9)) / 0.3), rotulo="Cantos")
    k = suave((t - T(5.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "«MUITO LONGE DA PREMIER LEAGUE»", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(8.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "O AGENTE DAVA 45% AO LEEDS", fonte(SANS_B, 38), "escuro", int(255 * k))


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
        pilula(d, W / 2, 985, "VOOS PARA A EUROPA", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2, 1075, "FARKE: SÓ QUER DESCANSAR", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Hull", "Leeds", abrev=("HUL", "LEE"), cor_a=AMAR, cor_b=CREME,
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
    c = cena(0, "O herói era dúvida|e saiu do banco", jogadores(subs=True), vista="cheio", placar="0–5", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    # 1. contexto
    cena(1, "O contexto|do jogo", jogadores(mostrar={"calvert", "gelhardt"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Leeds · 6.º · 3-4-2-1", "estilo": "escuro",
                  "t0": T(4.2), "t1": D(1)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Hull · 9 jogos sem perder em casa",
                  "estilo": "escuro", "t0": T(0.3), "t1": T(3.2)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.30, "texto": "11 baixas", "estilo": "coral",
                  "t0": T(3.2), "t1": D(1)}])

    # 2. 5': mão do Crooks, grande penalidade do Calvert-Lewin (vista do ataque)
    pos = {"tzolakis": (0.5, 0.03), "ajayi": (0.40, 0.08), "egan": (0.60, 0.08), "giles": (0.20, 0.12),
           "mcnair": (0.80, 0.12), "crooks": (0.58, 0.16), "slater": (0.46, 0.22), "thomas": (0.28, 0.24),
           "belloumi": (0.66, 0.26), "ansah": (0.82, 0.30), "gelhardt": (0.5, 0.40),
           "calvert": (0.50, 0.24), "longstaff": (0.70, 0.30), "okafor": (0.34, 0.30), "justin": (0.14, 0.40),
           "bogle": (0.88, 0.42), "ampadu": (0.42, 0.50), "tanaka": (0.60, 0.50), "elvedi": (0.30, 0.62),
           "muhar": (0.50, 0.64), "rodon": (0.70, 0.62), "trafford": (0.5, 0.80)}
    mov = {"calvert": vai((0.50, 0.24), (0.50, 0.19), T(3.0), T(3.8), 99),
           "tzolakis": [(0, 0.5, 0.03), (T(5.1), 0.5, 0.03), (T(5.4), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.70, 0.30), (T(1.4), 0.70, 0.30), (T(2.2), 0.60, 0.15), (T(3.4), 0.50, 0.12), (T(4.6), 0.50, 0.12),
            (T(5.1), 0.50, 0.0)]
    cena(2, "5' · A mão|e a penalidade", jogadores(pos, mov, mostrar={"crooks", "calvert"}),
         vista="cheio_ataque", placar="0–0", minuto="5'", golo=(T(5.2), "0–1", "Calvert-Lewin"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.28, "y": 0.18, "texto": "mão do Crooks", "estilo": "coral",
                  "t0": T(2.0), "t1": T(3.5)}],
         setas=[{"pts": [(0.70, 0.30), (0.60, 0.15)], "t0": T(1.4), "t1": T(2.2), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.12), (0.50, 0.0)], "t0": T(4.6), "t1": T(5.1), "tipo": "remate"}],
         destaques=[("crooks", T(1.8), T(3.4)), ("calvert", T(3.8), D(2))])

    # 3. 37' e 40': recarga do Justin e cabeçada do Elvedi
    pos = {"tzolakis": (0.5, 0.03), "ajayi": (0.40, 0.09), "egan": (0.60, 0.09), "giles": (0.22, 0.12),
           "mcnair": (0.78, 0.12), "crooks": (0.36, 0.18), "slater": (0.62, 0.18), "thomas": (0.26, 0.24),
           "belloumi": (0.50, 0.26), "ansah": (0.76, 0.26), "gelhardt": (0.5, 0.42),
           "calvert": (0.54, 0.12), "longstaff": (0.97, 0.01), "okafor": (0.44, 0.15), "justin": (0.30, 0.14),
           "bogle": (0.82, 0.30), "ampadu": (0.42, 0.40), "tanaka": (0.60, 0.40), "elvedi": (0.46, 0.22),
           "muhar": (0.50, 0.52), "rodon": (0.70, 0.46), "trafford": (0.5, 0.74)}
    mov = {"justin": vai((0.20, 0.22), (0.40, 0.06), T(0.4), T(1.4), 99),
           "elvedi": vai((0.52, 0.30), (0.46, 0.09), T(3.0), T(4.4), 99),
           "tzolakis": [(0, 0.5, 0.03), (T(1.9), 0.5, 0.03), (T(2.1), 0.54, 0.03), (T(4.7), 0.54, 0.03),
                        (T(4.9), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.48, 0.12), (T(0.8), 0.48, 0.12), (T(1.4), 0.40, 0.06), (T(1.8), 0.40, 0.06), (T(2.0), 0.46, 0.0),
            (T(2.6), 0.97, 0.01), (T(4.4), 0.97, 0.01), (T(5.2), 0.46, 0.09), (T(5.6), 0.46, 0.09), (T(5.9), 0.47, 0.0)]
    cena(3, "37' e 40' · Dois golos|em três minutos", jogadores(pos, mov, mostrar={"justin", "longstaff", "elvedi"}),
         vista="cheio_ataque", placar="0–1", minuto="37'",
         golos=[(T(2.05), "0–2", "Justin"), (T(5.95), "0–3", "Elvedi")], bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.06, "texto": "recarga", "estilo": "coral", "t0": T(1.0),
                  "t1": T(2.4)}],
         setas=[{"pts": [(0.97, 0.01), (0.46, 0.09)], "t0": T(4.4), "t1": T(5.2), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.09), (0.47, 0.0)], "t0": T(5.6), "t1": T(5.9), "tipo": "remate"}],
         destaques=[("justin", T(1.0), T(2.4)), ("elvedi", T(5.0), D(3))])

    # 4. 61': Stach entra
    mov = {"tanaka": [(0, 0.60, 0.68), (T(2.0), 0.60, 0.68), (T(3.4), 1.08, 0.68), (99, 1.08, 0.68)]}
    c = cena(4, "61' · Entra o|Stach", jogadores(None, mov, mostrar={"tanaka"}, subs=True), vista="cheio",
             placar="0–3", minuto="61'", sobreposicao=cartao_stach,
             formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "dúvida · costelas", "estilo": "coral",
                      "t0": T(2.0), "t1": D(4)},
                     {"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "Farke: não estava pronto para começar",
                      "estilo": "escuro", "t0": T(4.2), "t1": D(4)}])

    # 5. 80' e 87': dois golos do Stach (vista do ataque, jogadores depois das trocas)
    pos = {"tzolakis": (0.5, 0.03), "ajayi": (0.40, 0.10), "egan": (0.60, 0.10), "giles": (0.22, 0.14),
           "mcnair": (0.78, 0.14), "crooks": (0.38, 0.22), "slater": (0.62, 0.22), "thomas": (0.28, 0.28),
           "belloumi": (0.50, 0.30), "ansah": (0.74, 0.28), "gelhardt": (0.5, 0.46),
           "calvert": (0.52, 0.34), "longstaff": (0.62, 0.40), "okafor": (0.28, 0.30), "justin": (0.14, 0.34),
           "bogle": (0.88, 0.36), "ampadu": (0.42, 0.50), "tanaka": (0.50, 0.44), "elvedi": (0.30, 0.64),
           "muhar": (0.50, 0.66), "rodon": (0.70, 0.64), "trafford": (0.5, 0.82)}
    mov = {"tanaka": [(0, 0.50, 0.44), (T(0.8), 0.50, 0.44), (T(1.8), 0.50, 0.24), (T(2.2), 0.50, 0.24),
                      (T(3.8), 0.46, 0.32), (T(5.2), 0.56, 0.12), (99, 0.56, 0.12)],
           "okafor": vai((0.78, 0.34), (0.84, 0.16), T(3.0), T(4.0), 99),
           "tzolakis": [(0, 0.5, 0.03), (T(2.6), 0.5, 0.03), (T(2.8), 0.54, 0.03), (T(5.8), 0.54, 0.03),
                        (T(6.0), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.62, 0.40), (T(0.8), 0.62, 0.40), (T(1.2), 0.50, 0.24), (T(2.2), 0.50, 0.24), (T(2.7), 0.53, 0.0),
            (T(3.4), 0.84, 0.16), (T(4.6), 0.84, 0.16), (T(5.3), 0.56, 0.12), (T(5.7), 0.56, 0.12), (T(6.0), 0.46, 0.0)]
    cena(5, "80' e 87' · Dois golos|do banco", jogadores(pos, mov, mostrar={"tanaka", "okafor"}, subs=True,
         ), vista="cheio_ataque", placar="0–3", minuto="80'",
         golos=[(T(2.75), "0–4", "Stach"), (T(6.05), "0–5", "Stach")], bola=bola,
         setas=[{"pts": [(0.62, 0.40), (0.50, 0.24)], "t0": T(0.8), "t1": T(1.2), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.24), (0.53, 0.0)], "t0": T(2.2), "t1": T(2.7), "tipo": "remate"},
                {"pts": [(0.84, 0.16), (0.56, 0.12)], "t0": T(4.6), "t1": T(5.3), "tipo": "passe", "n": 2},
                {"pts": [(0.56, 0.12), (0.46, 0.0)], "t0": T(5.7), "t1": T(6.0), "tipo": "remate"}],
         destaques=[("tanaka", T(1.4), D(5)), ("okafor", T(3.4), T(5.2))])

    # 6. números
    cena(6, "Os números que|ninguém te mostrou", jogadores(subs=True), vista="cheio", placar="0–5", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(7, "Partilha com o teu|amigo do Leeds", jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = REF_VOZ[7]
    return v, cenas
