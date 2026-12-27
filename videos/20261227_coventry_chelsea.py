"""Coventry 1-3 Chelsea (Premier League, 27 dez 2026, Coventry Building Society Arena). Formato v2.

Fontes (verificadas a 27 dez 2026):
- ESPN (summary 401878736): 7' João Pedro (pé esquerdo, centro da área, assist. Gusto, cruzamento); 56' João Pedro
  (pé direito, muito perto, assist. Palmer, passe em profundidade); 62' João Pedro (pé direito, canto inferior
  esquerdo, assist. Rogers, passe em profundidade); 66' Welbeck substitui João Pedro (lesão); 76' Mason-Clark
  (golo validado depois de revisão do VAR, assist. Thomas-Asante, contra-ataque). Posse 71,9%-28,1%, remates
  13-11, à baliza 4-4, cantos 1-5. Onzes e números das camisolas do ESPN (Chelsea 4-2-3-1, Coventry 3-4-2-1).
- Sky Sports (crónica): Chelsea perdera 4 dos 7 jogos anteriores, subiu ao 8.º lugar (17 jogos); primeira titularidade
  de João Pedro na Liga desde outubro (Everton); Coventry de Lampard em 16.º; saiu na 2.ª parte com um problema no
  joelho ("ainda cedo para dizer", Alonso); Colwill castigado.
- Chelsea FC (crónica): João Pedro regressou de uma lesão na coxa que o tirou 2 meses; 1.º golo "por entre as pernas"
  de Rushworth; saiu com ovação de pé dos adeptos que viajaram.
- Divergência: a assistência do 2.º golo (Palmer no ESPN e na Sky; Pedro Neto no site do Chelsea): segui a maioria
  (Palmer). Não digo o lado de nenhum cruzamento nem a causa exata da saída.
- Agente Claudio: o modelo dava 59% ao Chelsea (Coventry 20%, empate 21%) e mais de 2,5 golos: acertou. Não houve
  dica publicada no canal, por isso só mostro a previsão (percentagem).
Cores: Chelsea a azul (equipamento não confirmado); Coventry a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_CHE = (35, 80, 180)

TIPO = "jogo"
TEMA = "Coventry 1-3 Chelsea: o regresso do João Pedro com três golos"
MATCH_ID = "20261227-E0-coventry-chelsea"
HORA = "12:30"
POSTS = {
    "tiktok": "Dois meses parado, regressou ao onze e marcou os três golos do Chelsea 🎩 "
              "João Pedro, hat-trick em Coventry. #joaopedro #chelsea #premierleague #futebol #analisetatica",
    "instagram": "Coventry 1-3 Chelsea: o João Pedro voltou de dois meses de lesão e fez os três golos (7', 56' e 62'). "
                 "O Chelsea teve 72% de posse mas só 1 canto e 13 remates contra 11: o jogo decidiu-se num homem. "
                 "O modelo do Agente Claudio dava 59% ao Chelsea. Previsões na rede vizinha, link na bio. 🤖⚽ "
                 "#joaopedro #chelsea #premierleague #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "João Pedro: hat-trick no regresso, Coventry 1-3 Chelsea #shorts",
                "descricao": "O João Pedro voltou de lesão e fez os três golos do Chelsea em Coventry. O jogo "
                             "explicado no quadro tático.\nAnálise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #chelsea #premierleague"},
    "x": "João Pedro: dois meses fora, regresso ao onze e hat-trick (7', 56', 62') em Coventry 1-3 Chelsea. "
         "72% de posse, mas só 1 canto: o jogo foi dele. +18 #Chelsea #PremierLeague",
}


def chapeu(d, caixa):
    """Cartola com três bolas: o hat-trick."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for i, dx in enumerate((-150, 0, 150)):
        y = cy - 140 - (40 if i == 1 else 0)
        d.ellipse((cx + dx - 52, y - 52, cx + dx + 52, y + 52), fill=CREME, outline=FUNDO, width=5)
        d.regular_polygon((cx + dx, y, 20), 5, fill=FUNDO)
    d.rounded_rectangle((cx - 150, cy - 90, cx + 150, cy + 90), radius=14, fill=(30, 29, 27), outline=CORAL, width=5)
    d.rectangle((cx - 150, cy + 20, cx + 150, cy + 55), fill=CORAL)
    d.rounded_rectangle((cx - 230, cy + 85, cx + 230, cy + 125), radius=20, fill=(30, 29, 27), outline=CORAL, width=5)


MEMES = [
    {"modelo": "reacao", "topo": "João Pedro regressa de dois meses de lesão:", "desenho": chapeu,
     "baixo": "Hat-trick: trouxe o chapéu e levou a bola", "fala": "Voltou de fora e já voltou com chapéu. Isto é regressar à moda.",
     "legenda": "Dois meses fora e o regresso foi de cartola 🎩⚽ #joaopedro #chelsea #premierleague #futebol "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que os 72% de posse prometiam", "dir": "O que o jogo deu",
     "desenho_esq": "placar:5–0", "desenho_dir": "placar:3–1",
     "baixo": "72% de posse, 1 canto… e um homem só a resolver",
     "legenda": "Expectativa vs realidade em Coventry. Muita bola, poucos cantos e três golos do João Pedro. "
                "#chelsea #premierleague #futebol #agenteclaudio +18"},
]

FALAS = [
    ("O Chelsea tinha perdido quatro dos últimos sete jogos. O João Pedro voltou de lesão, e marcou os três golos "
     "em Coventry. Como?",
     "O Chelsea perdera 4 dos últimos 7 jogos. O João Pedro voltou de lesão e marcou os 3 golos em Coventry. Como?"),
    ("O Chelsea era oitavo, o Coventry do Lémpard, décimo sexto. O Kólwil estava castigado, e o João Pedro voltava "
     "ao onze, depois de dois meses parado.",
     "O Chelsea era 8.º, o Coventry do Lampard 16.º. O Colwill estava castigado e o João Pedro voltava ao onze, "
     "depois de 2 meses parado."),
    ("Aos sete minutos, o Gústo cruza, e o João Pedro remata por entre as pernas do guarda-redes. Zero a um.",
     "Aos 7', o Gusto cruza e o João Pedro remata por entre as pernas do guarda-redes. 0-1."),
    ("Aos cinquenta e seis, o Pálmer isola-o com um passe em profundidade. Zero a dois.",
     "Aos 56', o Palmer isola-o com um passe em profundidade. 0-2."),
    ("Seis minutos depois, o Ródgers lança-o outra vez, e ele fecha ao canto. Hat-trick, e sai aplaudido de pé.",
     "6 minutos depois, o Rogers lança-o outra vez e ele fecha ao canto. Hat-trick, e sai aplaudido de pé."),
    ("O Coventry ainda reduziu aos setenta e seis, num contra-ataque, com o VAR a validar o golo do Mêison-Clark.",
     "O Coventry ainda reduziu aos 76', num contra-ataque, com o VAR a validar o golo do Mason-Clark."),
    ("O Chelsea teve setenta e dois por cento de bola, mas só um canto, e treze remates contra onze. O Agente "
     "Claudio dava cinquenta e nove por cento ao Chelsea.",
     "O Chelsea teve 72% de bola, mas só 1 canto, e 13 remates contra 11. O Agente Claudio dava 59% ao Chelsea."),
    ("Partilha com o teu amigo adepto do Chelsea, que esperou dois meses por um golo e recebeu três de uma vez. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo adepto do Chelsea, que esperou 2 meses por um golo e recebeu 3 de uma vez. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [7.23, 8.33, 5.91, 4.75, 6.08, 6.18, 8.83, 9.76]

# ------------------------------------------------------------------ onzes (Chelsea ataca para cima)
CHE = {"emi": ("Emiliano Martínez", 1, (0.50, 0.95)), "chav": ("Chavarría", 29, (0.15, 0.80)),
       "lacroix": ("Lacroix", 5, (0.38, 0.84)), "acheam": ("Acheampong", 34, (0.62, 0.84)),
       "gusto": ("Gusto", 27, (0.85, 0.80)), "caicedo": ("Caicedo", 25, (0.38, 0.66)),
       "hender": ("Henderson", 14, (0.62, 0.66)), "neto": ("Pedro Neto", 7, (0.20, 0.50)),
       "rogers": ("Rogers", 17, (0.50, 0.52)), "palmer": ("Palmer", 10, (0.80, 0.50)),
       "jp": ("João Pedro", 9, (0.50, 0.42))}
COV = {"rush": ("Rushworth", 19, (0.50, 0.05)), "thomas": ("Bobby Thomas", 4, (0.28, 0.16)),
       "pinnock": ("Pinnock", 2, (0.50, 0.14)), "amenda": ("Amenda", 24, (0.72, 0.16)),
       "mfuni": ("Mfuni", 12, (0.12, 0.28)), "hamer": ("Hamer", 38, (0.40, 0.28)),
       "torp": ("Torp", 29, (0.60, 0.28)), "ewijk": ("van Ewijk", 27, (0.88, 0.28)),
       "gboho": ("Gboho", 34, (0.35, 0.38)), "sakamoto": ("Sakamoto", 7, (0.65, 0.38)),
       "cherif": ("Cherif", 49, (0.50, 0.46))}
SUBS = {"jp": ("Welbeck", 18), "gusto": ("Fofana", 3), "caicedo": ("Lavia", 45),
        "cherif": ("Thomas-Asante", 23), "gboho": ("Mason-Clark", 10)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", CHE), ("b", COV)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if jid in subs and jid in SUBS:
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
    pilula(d, W / 2, 760, "2 MESES FORA", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "1 REGRESSO", f1, "coral", int(255 * k))
    k = suave((t - T(3.9)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3 GOLOS", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_jp(v, q, t):
    cartao(q, 210, 1080, "João Pedro", "Avançado", "9", AZUL_CHE, suave((t - T(2.2)) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Chelsea", "Coventry", 72, 28, AZUL_CHE, suave((t - T(0.5)) / 0.3), suf="%", rotulo="Posse")
    barra(q, 820, "Chelsea", "Coventry", 13, 11, AZUL_CHE, suave((t - T(1.8)) / 0.3), rotulo="Remates")
    barra(q, 1020, "Chelsea", "Coventry", 1, 5, AZUL_CHE, suave((t - T(2.6)) / 0.3), rotulo="Cantos")
    k = suave((t - T(3.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1230, "AGENTE CLAUDIO · CHELSEA 59% ✓", fonte(PRETO, 44), "coral", int(255 * k))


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
        pilula(d, W / 2, 960, "2 MESES · 0 GOLOS", fonte(PRETO, 44), "creme", int(255 * k))
        pilula(d, W / 2, 1060, "1 JOGO · 3 GOLOS", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(3.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Coventry", "Chelsea", abrev=("COV", "CHE"), cor_a=AZUL_CHE, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, Chelsea FC e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(7.5, "Dois meses fora.|Três golos?", 0, jogadores(mostrar={"jp"}), vista="cheio", placar="1–3",
             minuto="FIM", sobreposicao=gancho,
             destaques=[("jp", T(3.9), 7.5)])
    c.t_capa = 7.2

    # 1. contexto
    cena(8.6, "O regresso|do João Pedro", 1, jogadores(mostrar={"jp"}), vista="cheio", placar="0–0", minuto="0'",
         sobreposicao=cartao_jp,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Chelsea · 8.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(2.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Coventry · 16.º · 3-4-2-1", "estilo": "escuro",
                  "t0": T(0.9), "t1": 8.6},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Colwill castigado", "estilo": "coral",
                  "t0": T(3.2), "t1": 6.8}],
         destaques=[("jp", T(3.3), 8.6)])

    # 2. 7': Gusto cruza, João Pedro remata (vista do ataque)
    pos = {"rush": (0.5, 0.03), "thomas": (0.30, 0.10), "pinnock": (0.50, 0.09), "amenda": (0.70, 0.10),
           "mfuni": (0.12, 0.18), "hamer": (0.40, 0.20), "torp": (0.60, 0.20), "ewijk": (0.88, 0.18),
           "gboho": (0.36, 0.30), "sakamoto": (0.64, 0.30), "cherif": (0.50, 0.36),
           "jp": (0.50, 0.22), "gusto": (0.86, 0.30), "palmer": (0.76, 0.30), "rogers": (0.52, 0.38),
           "neto": (0.20, 0.30), "caicedo": (0.40, 0.50), "hender": (0.60, 0.50), "chav": (0.14, 0.52),
           "lacroix": (0.40, 0.66), "acheam": (0.60, 0.66), "emi": (0.5, 0.85)}
    mov = {"jp": vai((0.50, 0.22), (0.50, 0.11), T(0.7), T(1.8), 99),
           "rush": [(0, 0.5, 0.03), (T(3.0), 0.5, 0.03), (T(3.4), 0.54, 0.03), (99, 0.54, 0.03)]}
    bola = [(0, 0.86, 0.30), (T(0.7), 0.86, 0.30), (T(1.8), 0.50, 0.11), (T(2.4), 0.50, 0.11), (T(3.0), 0.5, 0.0)]
    cena(6.2, "7' · Cruzamento|e golo", 2, jogadores(pos, mov, mostrar={"jp", "gusto"}), vista="cheio_ataque",
         placar="0–0", minuto="7'", golo=(T(3.05), "0–1", "João Pedro"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.24, "y": 0.07, "texto": "por entre as pernas", "estilo": "coral",
                  "t0": T(3.1), "t1": 6.2},
                 {"tipo": "cone", "de": (0.50, 0.11), "t0": T(2.4), "t1": T(3.1)}],
         setas=[{"pts": [(0.86, 0.30), (0.50, 0.11)], "t0": T(0.7), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.11), (0.5, 0.0)], "t0": T(2.4), "t1": T(3.0), "tipo": "remate"}],
         destaques=[("gusto", T(0.6), T(1.8)), ("jp", T(1.8), 6.2)])

    # 3. 56': passe em profundidade de Palmer
    pos2 = dict(pos)
    pos2.update({"jp": (0.46, 0.30), "palmer": (0.74, 0.34), "gusto": (0.86, 0.38), "rogers": (0.54, 0.42)})
    mov = {"jp": vai((0.46, 0.30), (0.52, 0.09), T(0.9), T(2.0), 99),
           "rush": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.6), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.74, 0.34), (T(0.9), 0.74, 0.34), (T(2.0), 0.52, 0.09), (T(2.6), 0.52, 0.09), (T(3.2), 0.5, 0.0)]
    cena(5.0, "56' · Passe|em profundidade", 3, jogadores(pos2, mov, mostrar={"jp", "palmer"}),
         vista="cheio_ataque", placar="0–1", minuto="56'", golo=(T(3.25), "0–2", "João Pedro"), bola=bola,
         setas=[{"pts": [(0.74, 0.34), (0.52, 0.09)], "t0": T(0.9), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.09), (0.5, 0.0)], "t0": T(2.6), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("palmer", T(0.8), T(2.0)), ("jp", T(2.0), 5.0)])

    # 4. 62': Rogers lança, João Pedro fecha ao canto inferior esquerdo
    pos3 = dict(pos)
    pos3.update({"jp": (0.60, 0.26), "rogers": (0.46, 0.36), "palmer": (0.76, 0.32), "neto": (0.22, 0.30),
                 "cherif": (0.50, 0.40)})
    mov = {"jp": vai((0.60, 0.26), (0.56, 0.10), T(0.8), T(1.8), 99),
           "rush": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.6), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.46, 0.36), (T(0.7), 0.46, 0.36), (T(1.8), 0.56, 0.10), (T(2.4), 0.56, 0.10), (T(3.2), 0.455, 0.0)]
    cena(6.3, "62' · Hat-trick|em 6 minutos", 4, jogadores(pos3, mov, mostrar={"jp", "rogers"}, subs={"cherif"}),
         vista="cheio_ataque", placar="0–2", minuto="62'", golo=(T(3.25), "0–3", "João Pedro"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "canto inferior esquerdo", "estilo": "coral",
                  "t0": T(3.3), "t1": T(4.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Saiu aplaudido de pé", "estilo": "escuro",
                  "t0": T(4.3), "t1": 6.3},
                 {"tipo": "cone", "de": (0.56, 0.10), "t0": T(2.6), "t1": T(3.3)}],
         setas=[{"pts": [(0.46, 0.36), (0.56, 0.10)], "t0": T(0.7), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.56, 0.10), (0.455, 0.0)], "t0": T(2.4), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("rogers", T(0.6), T(1.8)), ("jp", T(1.8), 6.3)])

    # 5. 76': Coventry reduz (vista da defesa do Chelsea)
    pos4 = {"emi": (0.5, 0.97), "chav": (0.20, 0.88), "lacroix": (0.40, 0.90), "acheam": (0.60, 0.90),
            "gusto": (0.80, 0.86), "caicedo": (0.40, 0.76), "hender": (0.60, 0.76), "neto": (0.22, 0.66),
            "rogers": (0.52, 0.64), "palmer": (0.78, 0.66), "jp": (0.5, 0.45),
            "rush": (0.5, 0.15), "thomas": (0.30, 0.55), "pinnock": (0.5, 0.52), "amenda": (0.70, 0.55),
            "mfuni": (0.14, 0.68), "hamer": (0.38, 0.62), "torp": (0.60, 0.62), "ewijk": (0.86, 0.68),
            "gboho": (0.60, 0.78), "sakamoto": (0.40, 0.80), "cherif": (0.74, 0.60)}
    mov = {"cherif": vai((0.70, 0.62), (0.66, 0.72), T(0.5), T(1.3), 99),
           "gboho": vai((0.56, 0.66), (0.54, 0.80), T(1.5), T(2.4), 99),
           "emi": [(0, 0.5, 0.97), (T(3.6), 0.5, 0.97), (T(3.9), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.66, 0.72), (T(1.3), 0.66, 0.72), (T(2.4), 0.54, 0.80), (T(3.0), 0.54, 0.80), (T(3.7), 0.53, 1.0)]
    cena(6.4, "76' · O VAR|valida o golo", 5,
         jogadores(pos4, mov, mostrar={"cherif", "gboho"}, subs={"jp", "gusto", "caicedo", "cherif", "gboho"},
                   fora={"jp"}),
         vista="cheio_defesa", placar="0–3", minuto="76'", golo=(T(3.75), "1–3", "Mason-Clark"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "contra-ataque · VAR confirma", "estilo": "coral",
                  "t0": T(0.3), "t1": T(2.8)},
                 {"tipo": "cone", "de": (0.54, 0.80), "t0": T(3.0), "t1": T(3.7)}],
         setas=[{"pts": [(0.66, 0.72), (0.54, 0.80)], "t0": T(1.3), "t1": T(2.4), "tipo": "passe", "n": 1},
                {"pts": [(0.54, 0.80), (0.53, 1.0)], "t0": T(3.0), "t1": T(3.7), "tipo": "remate"}],
         destaques=[("cherif", T(0.5), T(1.8)), ("gboho", T(2.0), 6.4)])

    # 6. os números
    cena(9.0, "Os números que|ninguém te mostrou", 6, jogadores(subs={"jp", "gusto", "caicedo", "cherif", "gboho"}),
         vista="cheio", placar="1–3", minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(9.9, "Partilha com o teu|amigo do Chelsea", 7, jogadores(), vista="cheio", placar="1–3", minuto="FIM",
             sobreposicao=partilha)
    c.t_capa = 9.5
    return v, cenas
