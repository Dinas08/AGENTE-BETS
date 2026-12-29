"""Benfica 3-1 Sporting (Liga Portugal, 16.ª jornada, Luz, 29 dez 2026). Formato v2.

Fontes (verificadas a 29 dez 2026, à noite):
- ESPN (summary 401885350): 5' Zalazar (pé direito, lado direito da área, canto inferior direito); 25' Pavlidis (pé
  direito, de muito perto, canto inferior direito, assist. Bah após canto); 34' Prestianni (pé direito, lado esquerdo
  da área, canto inferior direito, assist. Echeverri); 90+1' autogolo de Gonçalo Inácio. Posse 39,2-60,8, remates
  18-13, à baliza 7-4, cantos 5-4, faltas 14-24, amarelos 3-5, sem vermelhos. Onzes e camisolas do ESPN
  (Benfica 4-2-3-1: Trubin; Bah, T. Araújo, Lenglet, Dahl; Palhinha, Aursnes; Echeverri, Prestianni, Schjelderup;
  Pavlidis. Sporting 4-2-3-1: Kaique; Fresneda, Felicíssimo, Inácio, Maxi Araújo; Altimira, Andersen; L. Guilherme,
  Zalazar, Doumbia; Suárez). Substituições: Rafa por Echeverri (65'), Lukébakio e Banjaqui (73'), Durán e Sudakov
  (80'); no Sporting P. Lima e Irankunda (68'), Catamo (80'), Ioannidis (86').
- Notícias ao Minuto: o 3-1 foi um remate de Lukébakio desviado por Gonçalo Inácio, atribuído como autogolo; o
  Benfica fica a 3 pontos do Porto e o Sporting a 10 do 2.º e a 13 do topo. 24 Notícias: Pavlidis 19.º golo na
  Liga, Kaique fez duas defesas no canto do 1-1, lotação esgotada (~65 mil), Benfica 43 pts vs Porto 46.
  Observador (liveblog): barra de Luís Guilherme aos 14', Lukébakio decisivo, último dérbi do ano.
- Divergências: minuto do 3-1 (90+1' ESPN e Observador; 90+2' Notícias ao Minuto; segui o ESPN); quem marcou o 3-1
  (Lukébakio nas crónicas, autogolo de Inácio no ESPN: a voz diz que o remate do Lukébakio desviou no Inácio);
  número de tentativas no canto do 1-1 (4 ou 5): a voz não diz o número. Treinadores: Marco Silva e Paulo Fonseca.
- Agente Claudio: modelo dava Benfica 51% / empate 23% / Sporting 26% e acertou (cartão de acerto).
Cores: Benfica vermelho; Sporting a creme (equipamento verde não usado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
ENC = (200, 40, 50)

TIPO = "jogo"
TEMA = "Benfica 3-1 Sporting: 39% de posse, 18 remates e o dérbi virado em 29 minutos"
MATCH_ID = "20261229-P1-benfica-splisbon"
HORA = "12:30"
POSTS = {
    "tiktok": "39% de posse de bola e o Benfica ganhou o dérbi 3-1 depois de perder aos 5'. Como? 👀 "
              "#benfica #sporting #ligaportugal #futebol #futeboltiktok",
    "instagram": "Benfica 3-1 Sporting: perdia 0-1 aos 5', virou aos 34' (Pavlidis e Prestianni) e fechou no "
                 "90+1' com o remate do Lukébakio desviado pelo Inácio. Posse 39% contra 61%, mas 18 remates contra "
                 "13 e 7 à baliza contra 4. O Agente Claudio dava 51% ao Benfica e acertou; o Mais de 2,5 golos "
                 "também saiu. Quem mereceu mais? 🤖⚽ #benfica #sporting #ligaportugal #futebol #agenteclaudio "
                 "+18 · joga com responsabilidade",
    "youtube": {"titulo": "Benfica 3-1 Sporting: 39% de posse e dérbi virado #shorts",
                "descricao": "O Benfica perdia aos 5 minutos, virou o dérbi na primeira parte e fechou aos 90+1'. "
                             "O jogo explicado no quadro tático.\nAnálise estatística, não é aconselhamento "
                             "financeiro. +18\n#shorts #benfica #sporting #ligaportugal"},
    "x": "Benfica 3-1 Sporting: 39% de posse, 18 remates (7 à baliza) contra 13 (4). Perdeu aos 5', virou aos 34' e "
         "fechou aos 90+1'. Modelo do Agente Claudio: Benfica 51%, acertou. +18 #Benfica #Sporting #LigaPortugal",
}


def desenho_bola_cheia(d, caixa):
    """Bola de futebol simples: a posse que ficou do outro lado."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = 130
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(30, 29, 27), width=6)
    d.regular_polygon((cx, cy, 44), 5, fill=(30, 29, 27))
    d.text((cx, cy + r + 40), "61%", font=fonte(PRETO, 64), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Sporting, com 61% de posse de bola:", "desenho": desenho_bola_cheia,
     "baixo": "Benfica: 39% de posse, 18 remates e 3 golos",
     "fala": "A bola ficou lá. Os golos ficaram cá.",
     "legenda": "A bola ficou toda de um lado… e o dérbi do outro 😅 Benfica 3-1 Sporting com 39% de posse, 18 "
                "remates e 7 à baliza. #benfica #sporting #ligaportugal #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O dérbi aos 5 minutos", "dir": "O dérbi aos 90+1'",
     "desenho_esq": "placar:0–1", "desenho_dir": "placar:3–1",
     "baixo": "Do 0–1 ao 2–1 em 29 minutos",
     "legenda": "Expectativa vs realidade na Luz: perdia aos 5', virou aos 34' e fechou aos 90+1'. "
                "#benfica #sporting #ligaportugal #futebol #agenteclaudio +18"},
]

FALAS = [
    ("Trinta e nove por cento de posse de bola, e o Benfica ganhou o dérbi três a um. Como?",
     "39% de posse de bola, e o Benfica ganhou o dérbi 3-1. Como?"),
    ("Último jogo do ano, casa cheia: o Benfica a três pontos do Porto, o Sporting a treze do topo.",
     "Último jogo do ano, casa cheia: o Benfica a 3 pontos do Porto, o Sporting a 13 do topo."),
    ("Logo aos cinco minutos, o Zalazar remata do lado da área e o Sporting vai à frente. Zero a um.",
     "Logo aos 5', o Zalazar remata do lado da área e o Sporting vai à frente. 0-1."),
    ("Aos vinte e cinco, canto. O Kaique defende duas vezes, mas o Pávlidis, de muito perto, empata. Um a um.",
     "Aos 25', canto. O Kaique defende duas vezes, mas o Pavlidis, de muito perto, empata. 1-1."),
    ("Aos trinta e quatro, o Echeverri serve o Prestianni, que remata do lado esquerdo da área. Dois a um.",
     "Aos 34', o Echeverri serve o Prestianni, que remata do lado esquerdo da área. 2-1."),
    ("Na segunda parte, o Sporting ficou com a bola, mas fez vinte e quatro faltas e viu cinco amarelos. "
     "O Benfica foi ao banco.",
     "Na 2.ª parte, o Sporting ficou com a bola, mas fez 24 faltas e viu 5 amarelos. O Benfica foi ao banco."),
    ("Aos noventa e um, o Lukébakio remata, a bola desvia no Inácio e entra. Três a um, autogolo.",
     "Aos 90+1', o Lukébakio remata, a bola desvia no Inácio e entra. 3-1, autogolo."),
    ("Posse: Sporting sessenta e um, Benfica trinta e nove. Mas remates, dezoito contra treze, e sete à baliza "
     "contra quatro.",
     "Posse: Sporting 61, Benfica 39. Mas remates, 18 contra 13, e 7 à baliza contra 4."),
    ("O Agente deu cinquenta e um por cento ao Benfica e acertou. Agora diz: a bola ou os remates, o que pesa "
     "mais?",
     "O Agente deu 51% ao Benfica e acertou. Agora diz: a bola ou os remates, o que pesa mais?"),
    ("Partilha com o teu amigo benfiquista que jura que o Benfica controlou o jogo com trinta e nove por cento "
     "de posse. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que jura que o Benfica controlou o jogo com 39% de posse. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [4.97, 5.5, 5.47, 5.96, 5.8, 6.3, 5.3, 6.84, 6.29, 9.27]

# ------------------------------------------------------------------ onzes (Benfica ataca para cima)
BEN = {"trubin": ("Trubin", 1, (0.50, 0.95)), "dahl": ("Dahl", 26, (0.16, 0.82)),
       "araujo": ("Tomás Araújo", 44, (0.60, 0.86)), "lenglet": ("Lenglet", 2, (0.40, 0.86)),
       "bah": ("Bah", 6, (0.84, 0.82)), "palhinha": ("Palhinha", 36, (0.38, 0.70)),
       "aursnes": ("Aursnes", 8, (0.62, 0.70)), "echeverri": ("Echeverri", 30, (0.50, 0.57)),
       "prestianni": ("Prestianni", 25, (0.20, 0.52)), "schjelderup": ("Schjelderup", 21, (0.80, 0.52)),
       "pavlidis": ("Pavlidis", 14, (0.50, 0.44))}
SPO = {"kaique": ("Kaique", 30, (0.50, 0.05)), "maxi": ("Maxi Araújo", 20, (0.16, 0.18)),
       "felicissimo": ("Felicíssimo", 73, (0.40, 0.15)), "inacio": ("Inácio", 25, (0.60, 0.15)),
       "fresneda": ("Fresneda", 22, (0.84, 0.18)), "altimira": ("Altimira", 5, (0.38, 0.30)),
       "andersen": ("Andersen", 4, (0.62, 0.30)), "doumbia": ("Doumbia", 77, (0.20, 0.37)),
       "zalazar": ("Zalazar", 17, (0.50, 0.38)), "guilherme": ("Luís Guilherme", 31, (0.80, 0.37)),
       "suarez": ("Suárez", 97, (0.50, 0.48))}
# depois das substituições
SUBS = {"echeverri": ("Rafa", 27), "schjelderup": ("Lukébakio", 11), "bah": ("Banjaqui", 58),
        "pavlidis": ("Durán", 22), "aursnes": ("Sudakov", 10), "zalazar": ("Pedro Lima", 21),
        "doumbia": ("Irankunda", 19), "guilherme": ("Catamo", 10), "andersen": ("Ioannidis", 7)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", BEN), ("b", SPO)):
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


def fundo(q, y0=470, y1=1450, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "POSSE: BENFICA 39%", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "REMATES: 18–13", f1, "coral", int(255 * k))
    k = suave((t - T(2.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_pavlidis(v, q, t):
    cartao(q, 210, 1080, "Pavlidis", "19.º golo na Liga", "14", ENC, suave((t - T(3.0)) / 0.25))


def segunda_parte(v, q, t):
    fundo(q, 470, 1450, 150)
    d = q.d
    k = suave((t - T(1.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 640, "SPORTING: 24 FALTAS", fonte(PRETO, 56), "creme", int(255 * k))
    k = suave((t - T(2.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 790, "5 AMARELOS", fonte(PRETO, 56), "coral", int(255 * k))
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1300, "BANCO: RAFA · LUKÉBAKIO · DURÁN", fonte(PRETO, 40), "escuro", int(255 * k))


def numeros(v, q, t):
    fundo(q)
    barra(q, 640, "Benfica", "Sporting", 39, 61, ENC, suave((t - T(0.6)) / 0.3), suf="%", rotulo="Posse")
    barra(q, 860, "Benfica", "Sporting", 18, 13, ENC, suave((t - T(2.4)) / 0.3), rotulo="Remates")
    barra(q, 1080, "Benfica", "Sporting", 7, 4, ENC, suave((t - T(4.0)) / 0.3), rotulo="À baliza")


def agente(v, q, t):
    fundo(q)
    d = q.d
    k = suave((t - T(0.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 620, "PREVISÃO: BENFICA 51% · ACERTOU", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(0.9)) / 0.3)
    if k > 0:
        barra(q, 800, "Benfica", "Sporting", 51, 26, ENC, k, suf="%", rotulo="Previsão do Agente")
        pilula(d, W / 2, 930, "EMPATE: 23%", fonte(SANS_B, 34), "escuro", int(255 * k))
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1090, "A BOLA…", fonte(PRETO, 64), "creme", int(255 * k))
        pilula(d, W / 2, 1230, "…OU OS REMATES?", fonte(PRETO, 64), "coral", int(255 * k))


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
    k = suave((t - T(2.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 985, "POSSE 39% · CONTROLO TOTAL", fonte(PRETO, 44), "creme", int(255 * k))
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas
# vista do ataque (golo do Sporting em cima)
AT_SPO = {"kaique": (0.5, 0.03), "maxi": (0.20, 0.11), "felicissimo": (0.40, 0.09), "inacio": (0.60, 0.09),
          "fresneda": (0.80, 0.12), "altimira": (0.40, 0.21), "andersen": (0.60, 0.21), "doumbia": (0.22, 0.28),
          "zalazar": (0.50, 0.28), "guilherme": (0.78, 0.28), "suarez": (0.50, 0.44)}
AT_BEN = {"trubin": (0.5, 0.64), "dahl": (0.16, 0.42), "araujo": (0.58, 0.54), "lenglet": (0.42, 0.54),
          "bah": (0.86, 0.40), "palhinha": (0.40, 0.38), "aursnes": (0.60, 0.38), "echeverri": (0.50, 0.28),
          "prestianni": (0.24, 0.20), "schjelderup": (0.78, 0.20), "pavlidis": (0.50, 0.15)}
# vista da defesa do Benfica (golo do Benfica em baixo)
DF_BEN = {"trubin": (0.5, 0.97), "dahl": (0.20, 0.88), "araujo": (0.60, 0.90), "lenglet": (0.42, 0.90),
          "bah": (0.82, 0.88), "palhinha": (0.40, 0.80), "aursnes": (0.62, 0.80), "echeverri": (0.50, 0.68),
          "prestianni": (0.26, 0.66), "schjelderup": (0.76, 0.66), "pavlidis": (0.50, 0.58)}
DF_SPO = {"kaique": (0.5, 0.40), "maxi": (0.20, 0.64), "felicissimo": (0.42, 0.66), "inacio": (0.60, 0.66),
          "fresneda": (0.82, 0.64), "altimira": (0.40, 0.76), "andersen": (0.64, 0.76), "doumbia": (0.24, 0.80),
          "zalazar": (0.30, 0.78), "guilherme": (0.72, 0.80), "suarez": (0.52, 0.86)}


def construir():
    v = VideoV2("Benfica", "Sporting", abrev=("SLB", "SCP"), cor_a=ENC, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Notícias ao Minuto, 24 Notícias e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(5.6, "Como o Benfica ganhou|com 39% de posse?", 0, jogadores(), vista="cheio", placar="3–1",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 5.2

    # 1. contexto
    cena(6.0, "O último dérbi|do ano", 1, jogadores(), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Benfica · 2.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Sporting · 3.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(1.0), "t1": 6.0},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.63, "texto": "Casa cheia na Luz", "estilo": "coral",
                  "t0": T(3.2), "t1": 6.0}])

    # 2. 5': Zalazar remata do lado do Dahl (vista da defesa do Benfica)
    pos = {**DF_BEN, **DF_SPO}
    mov = {"zalazar": [(0, 0.30, 0.78), (T(0.4), 0.30, 0.78), (T(1.4), 0.32, 0.87), (99, 0.32, 0.87)],
           "trubin": [(0, 0.5, 0.97), (T(3.0), 0.5, 0.97), (T(3.3), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.30, 0.78), (T(0.4), 0.30, 0.78), (T(1.4), 0.32, 0.87), (T(2.2), 0.32, 0.87), (T(3.0), 0.44, 1.0)]
    cena(6.0, "5' · Zalazar|abre o marcador", 2, jogadores(pos, mov, mostrar={"zalazar", "dahl"}),
         vista="cheio_defesa", placar="0–0", minuto="5'", golo=(T(3.05), "0–1", "Zalazar"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.32, 0.87), "t0": T(2.2), "t1": T(3.1)}],
         setas=[{"pts": [(0.32, 0.87), (0.44, 1.0)], "t0": T(2.4), "t1": T(3.0), "tipo": "remate"}],
         destaques=[("zalazar", T(0.3), 5.6)])

    # 3. 25': canto do Bah, Pavlidis de muito perto (vista do ataque)
    pos = {**AT_BEN, **AT_SPO, "pavlidis": (0.60, 0.12), "echeverri": (0.50, 0.30)}
    mov = {"pavlidis": vai((0.50, 0.17), (0.58, 0.04), T(1.4), T(2.4), 99),
           "kaique": [(0, 0.5, 0.03), (T(3.4), 0.5, 0.03), (T(3.7), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.98, 0.01), (T(0.4), 0.98, 0.01), (T(2.4), 0.58, 0.04), (T(2.8), 0.58, 0.04), (T(3.5), 0.56, 0.0)]
    cena(6.4, "25' · O canto|do empate", 3, jogadores(pos, mov, mostrar={"pavlidis", "bah"}),
         vista="cheio_ataque", placar="0–1", minuto="25'", golo=(T(3.55), "1–1", "Pavlidis"), bola=bola,
         sobreposicao=cartao_pavlidis,
         formas=[{"tipo": "rotulo", "x": 0.40, "y": 0.34, "texto": "Kaique: 2 defesas", "estilo": "coral",
                  "t0": T(1.0), "t1": T(2.6)},
                 {"tipo": "cone", "de": (0.58, 0.04), "t0": T(2.9), "t1": T(3.6)}],
         setas=[{"pts": [(0.98, 0.01), (0.58, 0.04)], "t0": T(0.4), "t1": T(2.4), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.04), (0.56, 0.0)], "t0": T(2.8), "t1": T(3.5), "tipo": "remate"}],
         destaques=[("pavlidis", T(1.6), 6.0)])

    # 4. 34': Echeverri -> Prestianni (vista do ataque)
    pos = {**AT_BEN, **AT_SPO, "prestianni": (0.24, 0.22), "echeverri": (0.50, 0.30)}
    mov = {"prestianni": vai((0.24, 0.22), (0.30, 0.10), T(1.3), T(2.2), 99),
           "kaique": [(0, 0.5, 0.03), (T(3.2), 0.5, 0.03), (T(3.5), 0.45, 0.03), (99, 0.45, 0.03)]}
    bola = [(0, 0.50, 0.30), (T(0.4), 0.50, 0.30), (T(1.3), 0.26, 0.17), (T(2.4), 0.30, 0.10), (T(3.2), 0.56, 0.0)]
    cena(6.3, "34' · Echeverri serve,|Prestianni vira", 4, jogadores(pos, mov, mostrar={"echeverri", "prestianni"}),
         vista="cheio_ataque", placar="1–1", minuto="34'", golo=(T(3.3), "2–1", "Prestianni"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.30, 0.10), "t0": T(2.5), "t1": T(3.3)}],
         setas=[{"pts": [(0.50, 0.30), (0.26, 0.17)], "t0": T(0.4), "t1": T(1.3), "tipo": "passe", "n": 1},
                {"pts": [(0.30, 0.10), (0.56, 0.0)], "t0": T(2.6), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("echeverri", T(0.2), T(1.4)), ("prestianni", T(1.4), 5.8)])

    # 5. 2.ª parte
    cena(6.8, "A 2.ª parte|do Sporting", 5, jogadores(subs=True, mostrar={"suarez"}), vista="cheio",
         placar="2–1", minuto="60'", sobreposicao=segunda_parte)

    # 6. 90+1': remate do Lukébakio desviado por Inácio (vista do ataque, com substituições)
    pos = {**AT_BEN, **AT_SPO, "schjelderup": (0.76, 0.20), "inacio": (0.56, 0.07), "pavlidis": (0.46, 0.16),
           "suarez": (0.50, 0.58), "altimira": (0.40, 0.30), "andersen": (0.60, 0.30)}
    mov = {"schjelderup": vai((0.76, 0.22), (0.70, 0.17), T(0.4), T(1.3), 99),
           "kaique": [(0, 0.5, 0.03), (T(3.0), 0.5, 0.03), (T(3.3), 0.58, 0.03), (99, 0.58, 0.03)]}
    bola = [(0, 0.76, 0.22), (T(0.4), 0.76, 0.22), (T(1.3), 0.70, 0.17), (T(2.0), 0.70, 0.17), (T(2.4), 0.56, 0.07),
            (T(3.1), 0.46, 0.0)]
    cena(6.0, "90+1' · O desvio|que fechou o dérbi", 6,
         jogadores(pos, mov, mostrar={"schjelderup", "inacio"}, subs=True), vista="cheio_ataque", placar="2–1",
         minuto="90+1'", golo=(T(3.15), "3–1", "Autogolo de Inácio"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.30, "texto": "desvio no Inácio", "estilo": "coral",
                  "t0": T(2.3), "t1": 6.0}],
         setas=[{"pts": [(0.70, 0.17), (0.56, 0.07)], "t0": T(2.0), "t1": T(2.4), "tipo": "remate"},
                {"pts": [(0.56, 0.07), (0.46, 0.0)], "t0": T(2.4), "t1": T(3.1), "tipo": "remate"}],
         destaques=[("schjelderup", T(0.2), T(2.4)), ("inacio", T(2.4), 6.0)])

    # 7. números
    cena(7.3, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="3–1",
         minuto="FIM", sobreposicao=numeros)

    # 8. previsão do Agente e pergunta A/B
    cena(6.8, "Bola ou|remates?", 8, jogadores(subs=True), vista="cheio", placar="3–1", minuto="FIM",
         sobreposicao=agente)

    # 9. partilha (fecho)
    c = cena(9.6, "Partilha com o teu|amigo benfiquista", 9, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 9.3
    return v, cenas
