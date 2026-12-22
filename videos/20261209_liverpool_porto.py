"""Liverpool 1-2 Porto (Liga dos Campeões, 6.ª jornada da fase de liga, Anfield, quarta 9 dez 2026, 20h00).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Já existe a antevisão (20261208_liverpool_porto_antevisao);
este vídeo é do jogo.

Fontes (verificadas a 9 dez 2026, à noite):
- ESPN (summary 401915369): 0-0 ao intervalo; 60' Wirtz (pé direito, ângulo difícil à esquerda, canto inferior
  direito, assist. Barcola, contra-ataque); 80' Pepê (pé esquerdo, centro da área, canto inferior direito);
  89' Borja Sainz (pé direito, lado direito da pequena área; antes remata em Alisson, assist. Alberto Costa, contra-ataque).
  Substituições Porto: 63' Pietuszewski (por Gomes), 76' André Silva (Samu) e Fofana (Veiga), 77' Martim Fernandes
  (Zaidu), 85' Borja Sainz (Pepê). Liverpool: 65' Isak e Víctor Muñoz, 73' Gakpo (por Barcola), 84' Szoboszlai,
  85' Kerkez. Amarelos: Porto 4, Liverpool 3. Posse 59-41 (Liverpool), remates 21-14, cantos 8-3, defesas Costa 6 / Alisson 1.
  Onzes e números das camisolas do ESPN.
- Sky Sports (reportagem): Pepê "desvia em Trey Nyoni"; Sainz marca "à segunda tentativa"; 1.º golo após corrida do
  Barcola. Liverpool 7.º e Porto 14.º depois do jogo (só esta fonte: não uso na voz).
- Pesquisa extended (This Is Anfield, TNT Sports, VAVEL, Yahoo): confirma 1-2 e os marcadores; minutos de Pepê e Sainz
  variam 79'/80' e 88'/89' (sigo o ESPN: 80' e 89'). "Primeira vitória em Inglaterra" não é confirmada: não uso.
  Nomes do treinador do Liverpool divergem entre fontes: não o nomeio.
- Agente Claudio: o modelo dava ao Porto cerca de 1 em 4 (26%). Previsão falhada: sem cartão do Agente.
Cores: Porto azul; Liverpool a creme (equipamento não usado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (0, 80, 150)

FALAS = [
    ("O Porto perdia em Anfield aos setenta e nove minutos. Aos oitenta e nove, ganhava. Como?",
     "O Porto perdia em Anfield aos 79 minutos. Aos 89, ganhava. Como?"),
    ("O Porto chegou como vigésimo segundo da Champions, contra um Liverpool com os remates todos a favor. "
     "O Agente Claudio dava ao Porto um em cada quatro.",
     "O Porto chegou como 22.º da Champions, contra um Liverpool com os remates todos a favor. O Agente Claudio "
     "dava ao Porto 1 em cada 4."),
    ("Aos sessenta, contra-ataque do Liverpool: o Barcola serve o Vérts, que remata do lado esquerdo. Um a zero.",
     "Aos 60', contra-ataque do Liverpool: o Barcola serve o Wirtz, que remata do lado esquerdo. 1-0."),
    ("Aos oitenta, o Pepê remata de pé esquerdo, de dentro da área, e a bola ainda desvia no Nióni. Um a um.",
     "Aos 80', o Pepê remata de pé esquerdo, de dentro da área, e a bola ainda desvia no Nyoni. 1-1."),
    ("O Fariôli tinha mexido cinco vezes. A última troca foi o Borja Sainz, aos oitenta e cinco.",
     "O Farioli tinha mexido 5 vezes. A última troca foi o Borja Sainz, aos 85'."),
    ("Aos oitenta e nove, novo contra-ataque. O Sainz remata, o Alisson defende, e na recarga a bola entra. "
     "Um a dois.",
     "Aos 89', novo contra-ataque. O Sainz remata, o Alisson defende, e na recarga a bola entra. 1-2."),
    ("O Liverpool teve mais bola, mais remates e mais cantos. O Porto teve a vitória.",
     "O Liverpool teve mais bola, mais remates e mais cantos. O Porto teve a vitória."),
    ("Partilha com o teu amigo portista que ainda está a gritar golo com sotaque de Anfield. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo portista que ainda está a gritar golo com sotaque de Anfield. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.14, 8.55, 6.13, 5.91, 5.25, 6.46, 4.64, 8.72]

# Porto "a" (azul) ataca para cima; Liverpool "b" (creme) em baixo/cima conforme a vista.
POR = {"costa": ("Diogo Costa", 99, (0.50, 0.95)), "zaidu": ("Zaidu", 12, (0.15, 0.80)),
       "kiwior": ("Kiwior", 4, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "acosta": ("Alberto Costa", 20, (0.85, 0.80)), "rosario": ("Rosario", 13, (0.50, 0.70)),
       "veiga": ("Gabri Veiga", 10, (0.34, 0.62)), "froholdt": ("Froholdt", 8, (0.66, 0.62)),
       "pepe": ("Pepê", 11, (0.20, 0.47)), "samu": ("Samu", 9, (0.50, 0.44)), "gomes": ("William Gomes", 7, (0.80, 0.47))}
LIV = {"alisson": ("Alisson", 1, (0.50, 0.05)), "gomez": ("Gomez", 2, (0.85, 0.18)),
       "araujo": ("Araujo", 33, (0.62, 0.15)), "jacquet": ("Jacquet", 5, (0.38, 0.15)),
       "tsimikas": ("Tsimikas", 21, (0.15, 0.18)), "nyoni": ("Nyoni", 42, (0.40, 0.29)),
       "macallister": ("Mac Allister", 10, (0.60, 0.29)), "barcola": ("Barcola", 29, (0.20, 0.37)),
       "wirtz": ("Wirtz", 7, (0.50, 0.38)), "ngumoha": ("Ngumoha", 73, (0.80, 0.37)),
       "koumas": ("Koumas", 67, (0.50, 0.48))}
SUBS_A = {"gomes": ("Pietuszewski", 77), "samu": ("André Silva", 19), "veiga": ("Seko Fofana", 42),
          "zaidu": ("Martim Fernandes", 52), "koumas": ("Isak", 9), "ngumoha": ("Víctor Muñoz", 23),
          "barcola": ("Gakpo", 18)}
SUBS_B = dict(SUBS_A, pepe=("Borja Sainz", 17), macallister=("Szoboszlai", 8), tsimikas=("Kerkez", 6))


def jogadores(pos=None, mov=None, mostrar=(), subs=None, fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", LIV)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if subs and jid in subs:
                nome, num = subs[jid]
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
    pilula(d, W / 2, 760, "ANFIELD · 79'", f1, "escuro")  # já no frame 0
    pilula(d, W / 2, 900, "1–0", f2, "creme", pad=50)
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "89' · 1–2", f2, "coral", int(255 * k), pad=50)
    k = suave((t - T(4.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_sainz(v, q, t):
    cartao(q, 210, 1080, "Borja Sainz", "Entrou aos 85'", "17", AZUL_FCP,
           suave((t - T(0.1)) / 0.25) * suave((T(3.8) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Porto", "Liverpool", 14, 21, AZUL_FCP, suave((t - T(0.5)) / 0.3), rotulo="Remates")
    barra(q, 820, "Porto", "Liverpool", 3, 8, AZUL_FCP, suave((t - T(1.6)) / 0.3), rotulo="Cantos")
    barra(q, 1020, "Porto", "Liverpool", 41, 59, AZUL_FCP, suave((t - T(2.7)) / 0.3), rotulo="Posse (%)")
    k = suave((t - T(3.7)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1230, "MAS O PORTO GANHOU 1–2", fonte(PRETO, 44), "coral", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "79' · 1–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "89' · 1–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Liverpool", "Porto", abrev=("LIV", "FCP"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(5.9, "Como o Porto virou|Anfield?", 0, jogadores(), vista="cheio", placar="1–0", minuto="79'",
             sobreposicao=gancho)
    c.t_capa = 5.6

    # 1. contexto
    cena(9.3, "O Porto|em Anfield", 1, jogadores(mostrar={"wirtz", "samu"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Liverpool · 5.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": 9.3},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Porto · 22.º · 4-3-3", "estilo": "escuro",
                  "t0": T(1.2), "t1": 9.3},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Agente Claudio: Porto 1 em 4", "estilo": "coral",
                  "t0": T(3.6), "t1": 9.3}])

    # 2. 60': Barcola -> Wirtz (Liverpool ataca para baixo; vista da defesa do Porto)
    pos = {"costa": (0.5, 0.97), "zaidu": (0.22, 0.88), "kiwior": (0.40, 0.90), "bednarek": (0.60, 0.90),
           "acosta": (0.78, 0.88), "rosario": (0.50, 0.80), "veiga": (0.34, 0.74), "froholdt": (0.66, 0.74),
           "pepe": (0.22, 0.62), "samu": (0.50, 0.55), "gomes": (0.78, 0.62),
           "alisson": (0.5, 0.12), "gomez": (0.80, 0.40), "araujo": (0.60, 0.42), "jacquet": (0.40, 0.42),
           "tsimikas": (0.18, 0.40), "nyoni": (0.42, 0.55), "macallister": (0.60, 0.55), "ngumoha": (0.84, 0.66),
           "koumas": (0.52, 0.68)}
    mov = {"barcola": [(0, 0.20, 0.55), (T(0.4), 0.20, 0.55), (T(1.6), 0.20, 0.80), (99, 0.20, 0.80)],
           "wirtz": vai((0.42, 0.66), (0.28, 0.85), T(1.0), T(2.2), 99),
           "costa": [(0, 0.5, 0.97), (T(3.9), 0.5, 0.97), (T(4.2), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.20, 0.55), (T(0.4), 0.20, 0.55), (T(1.6), 0.20, 0.80), (T(2.2), 0.28, 0.85), (T(3.5), 0.28, 0.85),
            (T(4.0), 0.53, 1.0)]
    cena(6.9, "60' · Contra-ataque|e 1-0", 2, jogadores(pos, mov, mostrar={"barcola", "wirtz"}), vista="cheio_defesa",
         placar="0–0", minuto="60'", golo=(T(4.05), "1–0", "Wirtz"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.58, "texto": "contra-ataque", "estilo": "coral",
                  "t0": T(0.3), "t1": T(2.2)},
                 {"tipo": "cone", "de": (0.28, 0.85), "t0": T(3.4), "t1": T(4.1)}],
         setas=[{"pts": [(0.20, 0.55), (0.20, 0.80)], "t0": T(0.4), "t1": T(1.6), "tipo": "passe", "n": 1},
                {"pts": [(0.20, 0.80), (0.28, 0.85)], "t0": T(1.6), "t1": T(2.2), "tipo": "passe", "n": 2},
                {"pts": [(0.28, 0.85), (0.53, 1.0)], "t0": T(3.5), "t1": T(4.0), "tipo": "remate"}],
         destaques=[("barcola", T(0.4), T(2.0)), ("wirtz", T(2.0), 6.9)])

    # 3. 80': Pepê, pé esquerdo, desvio em Nyoni (vista do ataque do Porto)
    pos = {"alisson": (0.5, 0.03), "gomez": (0.80, 0.14), "araujo": (0.60, 0.11), "jacquet": (0.40, 0.11),
           "tsimikas": (0.20, 0.14), "nyoni": (0.52, 0.17), "macallister": (0.66, 0.24), "barcola": (0.24, 0.26),
           "wirtz": (0.40, 0.28), "ngumoha": (0.80, 0.28), "koumas": (0.50, 0.40),
           "kiwior": (0.40, 0.46), "bednarek": (0.60, 0.46), "rosario": (0.50, 0.38), "veiga": (0.38, 0.26),
           "froholdt": (0.62, 0.30), "samu": (0.62, 0.17), "acosta": (0.86, 0.34), "zaidu": (0.14, 0.32),
           "gomes": (0.80, 0.22), "costa": (0.5, 0.80)}
    mov = {"pepe": vai((0.30, 0.36), (0.55, 0.15), T(0.5), T(2.0), 99)}
    bola = [(0, 0.30, 0.36), (T(0.5), 0.30, 0.36), (T(2.0), 0.55, 0.15), (T(2.8), 0.55, 0.15), (T(3.3), 0.535, 0.0)]
    cena(6.9, "80' · Pepê|empata", 3, jogadores(pos, mov, mostrar={"pepe", "nyoni"}, subs={"gomes": SUBS_A["gomes"], "ngumoha": SUBS_A["ngumoha"], "koumas": SUBS_A["koumas"], "barcola": SUBS_A["barcola"]}),
         vista="cheio_ataque", placar="1–0", minuto="80'", golo=(T(3.4), "1–1", "Pepê"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.10, "texto": "desvia no Nyoni", "estilo": "coral",
                  "t0": T(3.5), "t1": 6.9},
                 {"tipo": "cone", "de": (0.55, 0.15), "t0": T(2.7), "t1": T(3.4)}],
         setas=[{"pts": [(0.30, 0.36), (0.55, 0.15)], "t0": T(0.5), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.55, 0.15), (0.535, 0.0)], "t0": T(2.8), "t1": T(3.3), "tipo": "remate"}],
         destaques=[("pepe", T(0.6), 6.9)])

    # 4. as cinco trocas do Farioli
    mov = {"pepe": [(0, 0.20, 0.47), (T(3.0), 0.20, 0.47), (T(4.0), 0.20, 0.47), (99, 0.20, 0.47)]}
    cena(5.9, "As cinco trocas|do Farioli", 4, jogadores(mostrar={"pepe"}, subs=SUBS_B), vista="cheio",
         placar="1–1", minuto="85'", sobreposicao=cartao_sainz,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "5/5 substituições", "estilo": "coral",
                  "t0": T(0.2), "t1": 5.9}],
         destaques=[("pepe", T(0.8), 5.9)])

    # 5. 89': recarga do Sainz (vista do ataque do Porto)
    pos = {"alisson": (0.5, 0.03), "gomez": (0.76, 0.12), "araujo": (0.58, 0.10), "jacquet": (0.42, 0.10),
           "tsimikas": (0.22, 0.13), "nyoni": (0.50, 0.17), "macallister": (0.62, 0.22), "barcola": (0.30, 0.40),
           "wirtz": (0.44, 0.34), "ngumoha": (0.72, 0.34), "koumas": (0.50, 0.44),
           "kiwior": (0.40, 0.50), "bednarek": (0.60, 0.50), "rosario": (0.50, 0.40), "veiga": (0.40, 0.30),
           "froholdt": (0.60, 0.30), "samu": (0.48, 0.20), "acosta": (0.84, 0.30), "zaidu": (0.14, 0.30),
           "gomes": (0.20, 0.22), "costa": (0.5, 0.82)}
    mov = {"pepe": vai((0.40, 0.40), (0.60, 0.12), T(0.5), T(1.8), 99),
           "alisson": [(0, 0.5, 0.03), (T(2.5), 0.5, 0.03), (T(2.8), 0.54, 0.03), (T(3.5), 0.45, 0.03), (99, 0.45, 0.03)]}
    bola = [(0, 0.40, 0.40), (T(0.5), 0.40, 0.40), (T(1.8), 0.60, 0.12), (T(2.5), 0.60, 0.12), (T(2.8), 0.52, 0.02),
            (T(3.4), 0.50, 0.04), (T(3.8), 0.50, 0.0)]
    cena(7.1, "89' · A recarga|do Sainz", 5, jogadores(pos, mov, mostrar={"pepe"}, subs=SUBS_B, fora={"gomes"}),
         vista="cheio_ataque", placar="1–1", minuto="89'", golo=(T(3.9), "1–2", "Borja Sainz"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.28, "y": 0.06, "texto": "Alisson defende...", "estilo": "escuro",
                  "t0": T(2.9), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.28, "y": 0.06, "texto": "...e a recarga entra", "estilo": "coral",
                  "t0": T(3.6), "t1": 7.1}],
         setas=[{"pts": [(0.40, 0.40), (0.60, 0.12)], "t0": T(0.5), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.60, 0.12), (0.52, 0.02)], "t0": T(2.5), "t1": T(2.8), "tipo": "remate"},
                {"pts": [(0.50, 0.04), (0.50, 0.0)], "t0": T(3.4), "t1": T(3.8), "tipo": "remate"}],
         destaques=[("pepe", T(1.8), 7.1)])

    # 6. os números
    cena(5.5, "Os números que|ninguém te mostrou", 6, jogadores(subs=SUBS_B), vista="cheio", placar="1–2",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(9.4, "Partilha com o teu|amigo portista", 7, jogadores(subs=SUBS_B), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 9.0
    return v, cenas


TIPO = "jogo"
TEMA = "Liverpool 1-2 Porto: perdia aos 79 minutos e ganhou em Anfield com dois golos em 9 minutos"
MATCH_ID = "20261209-UCL-liverpool-porto"
HORA = "12:30"
POSTS = {
    "tiktok": "O Porto perdia em Anfield aos 79'… e aos 89' ganhava 👀 Como? #futebol #agenteclaudio "
              "#championsleague #fcporto #futeboltiktok",
    "instagram": "Liverpool 1-2 Porto: Wirtz abriu aos 60', o Pepê empatou aos 80' (com desvio no Nyoni) e o Borja "
                 "Sainz, que entrou aos 85', marcou na recarga aos 89'. O Liverpool teve 21 remates e 59% de posse; "
                 "o Porto teve a vitória. O Agente Claudio dava ao Porto 1 em 4 🤖 #championsleague #fcporto "
                 "#agenteclaudio #futebol +18",
    "youtube": {"titulo": "Liverpool 1-2 Porto: dois golos em 9 minutos em Anfield #shorts",
                "descricao": "O Porto perdia aos 79' e ganhou aos 89' em Anfield. Os lances no quadro tático e os "
                             "números do jogo.\n#championsleague #fcporto #futebol #shorts"},
    "x": "O Porto perdia em Anfield aos 79'. Aos 89' ganhava. Pepê e Borja Sainz, 2 golos em 9 minutos. "
         "#UCL #FCPorto",
}


def _bancada(d, caixa):
    """Desenho: Anfield a rugir (fundo de bancada com um relógio a 79' e 89')."""
    x0, y0, x1, y1 = caixa
    d.rectangle((x0, y0, x1, y1), fill=(35, 35, 33))
    for i in range(9):
        cx = x0 + (i + 0.5) * (x1 - x0) / 9
        d.ellipse((cx - 28, y0 + 40, cx + 28, y0 + 96), fill=CREME)
        d.rounded_rectangle((cx - 34, y0 + 100, cx + 34, y0 + 200), radius=20, fill=CORAL if i % 2 else CREME_70)


MEMES = [
    {"modelo": "expectativa", "esq": "O Liverpool aos 79 minutos", "dir": "O Liverpool aos 89 minutos",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:1–2",
     "baixo": "Dez minutos dão muito que fazer",
     "fala": "Foi só um pestanejar. Mas bem caro.",
     "legenda": "Dez minutos a mais que os adeptos queriam 😅🤖 Liverpool 1-2 Porto explicado no vídeo. "
                "#championsleague #fcporto #liverpool #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "21 remates, 59% de posse e 8 cantos:", "desenho": "bola",
     "baixo": "O Porto: «Obrigado pela bola, voltamos já com a vitória»",
     "fala": "A estatística pediu mais. A bola não.",
     "legenda": "Ter a bola não é ter o jogo 🤖⚽ #championsleague #fcporto #agenteclaudio +18"},
]
