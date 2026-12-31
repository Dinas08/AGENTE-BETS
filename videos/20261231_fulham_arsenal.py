"""Fulham 1-2 Arsenal (Premier League, Craven Cottage, 30 dez 2026). Formato v2.

Fontes (verificadas a 31 dez 2026):
- ESPN (summary 401879191): 12' Bassey (pé esquerdo, de muito perto, após canto); 20' Hincapié (pé esquerdo, de
  muito perto, assist. Madueke); 41' Tzolis (pé esquerdo, lado esquerdo da área pequena, assist. Havertz, passe em
  profundidade após um lance rápido); 77' entram Gyökeres e Dowman (Arsenal). Remates 15-8 (Arsenal-Fulham), à
  baliza 8-1, cantos 5-1, posse 55-45; Leno fez 5 defesas. Onzes e camisolas do ESPN.
- Arseblog (31/12): o 1-0 sai de um canto e de uma falha do Gabriel num cruzamento rasteiro; Madueke cruza rasteiro
  para o 1-1; no 1-2 o Raya faz um lançamento longo após um canto do Fulham, Havertz domina, passa pelo Robinson
  e serve o Tzolis; Castagne acerta no travessão logo a seguir ao empate; o Fulham teve 3 remates na 2.ª parte e
  nenhum depois dos 75'; Arteta só mexeu perto dos 80'; vitória após quatro empates seguidos fora; 6 pontos de
  avanço sobre o City.
- Sky Sports (31/12): Arsenal a 6 pontos do topo da concorrência; 19.ª vitória fora em 2026, recorde do clube num
  ano civil; Fulham sem ganhar há 10 jogos de liga, nos três últimos lugares; Arteta: "needed a win like this";
  Arsenal "nervoso" e com pouco na 2.ª parte.
- Divergências: minuto do 3.º golo (41' no ESPN/Sky, 44' num live blog): a voz diz "aos quarenta e um". Detalhe
  da falha no 1-0: a voz diz só "depois de um canto".
- Agente Claudio: sem cartão (previsão não confirmada como publicada).
Cores: Arsenal a vermelho (equipamento não confirmado); Fulham a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (205, 55, 55)

TIPO = "jogo"
TEMA = "Fulham 1-2 Arsenal: o golo da vitória nasceu nas mãos do guarda-redes"
MATCH_ID = "20261230-E0-fulham-arsenal"
HORA = "12:30"
POSTS = {
    "tiktok": "Perdia 1-0 aos 12' e o golo da vitória começou nas MÃOS do guarda-redes 🧤 Arsenal fecha 2026 com "
              "recorde fora. #arsenal #fulham #premierleague #futebol #analisetatica",
    "instagram": "Fulham 1-2 Arsenal: 0-1 aos 12', 1-1 aos 20' e o golo da vitória aos 41' nasceu de um "
                 "lançamento longo do Raya, com o Havertz a passar pelo Robinson e a servir o Tzolis. 15 remates "
                 "contra 8, 19.ª vitória fora em 2026 (recorde do clube) e 6 pontos de avanço. Previsões do "
                 "Agente Claudio no link da bio. 🤖⚽ #arsenal #premierleague #futebol #agenteclaudio +18 · joga "
                 "com responsabilidade",
    "youtube": {"titulo": "Fulham 1-2 Arsenal: o golo que começou nas mãos do Raya #shorts",
                "descricao": "0-1 aos 12', virada antes do intervalo e 19 vitórias fora em 2026. O jogo "
                             "explicado no quadro tático.\nAnálise estatística, não é aconselhamento "
                             "financeiro. +18\n#shorts #arsenal #premierleague"},
    "x": "Fulham 1-2 Arsenal: perdia aos 12', virou antes do intervalo e o golo da vitória saiu de um lançamento "
         "do Raya. 19 vitórias fora em 2026, recorde do clube. +18 #Arsenal #PremierLeague",
}


def desenho_luva(d, caixa):
    """Uma luva de guarda-redes a lançar uma bola em arco."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 120, cy - 20, cx + 40, cy + 150), radius=50, fill=CORAL, outline=CREME, width=6)
    for i in range(4):
        d.rounded_rectangle((cx - 120 + i * 40, cy - 110 + abs(i - 1.5) * 20, cx - 90 + i * 40, cy),
                            radius=15, fill=CORAL, outline=CREME, width=5)
    d.arc((cx - 40, cy - 250, cx + 260, cy + 40), 200, 340, fill=CREME_70, width=6)
    d.ellipse((cx + 200, cy - 150, cx + 270, cy - 80), fill=CREME, outline=FUNDO, width=5)


MEMES = [
    {"modelo": "reacao", "topo": "Raya antes do jogo:", "desenho": desenho_luva,
     "baixo": "Raya aos 41'", "fala": "Defender é bom. Assistir com as mãos é melhor.",
     "legenda": "O golo da vitória do Arsenal começou num lançamento de mão do guarda-redes 🧤 Já viste "
                "assistências assim? Diz-nos nos comentários 👇 #arsenal #fulham #premierleague #futebol "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Fulham aos 12'", "dir": "Fulham ao intervalo",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:1–2",
     "baixo": "A vantagem durou oito minutos. O Fulham continua sem ganhar há 10 jogos.",
     "legenda": "Expectativa vs realidade em Craven Cottage: 1-0 aos 12' e 1-2 ao intervalo. "
                "#fulham #arsenal #premierleague #futebol +18"},
]

FALAS = [
    ("O Arsenal perdia um a zero aos doze minutos. E o golo da vitória começou nas mãos do guarda-redes. Como?",
     "O Arsenal perdia 1-0 aos 12 minutos. E o golo da vitória começou nas mãos do guarda-redes. Como?"),
    ("O líder vinha de quatro empates seguidos fora. O Fulham, nos três últimos lugares, não ganhava há dez jogos.",
     "O líder vinha de 4 empates seguidos fora. O Fulham, nos 3 últimos lugares, não ganhava há 10 jogos."),
    ("Aos doze minutos, depois de um canto, o Béssi marca de muito perto. Um a zero para o Fulham.",
     "Aos 12', depois de um canto, o Bassey marca de muito perto. 1-0 para o Fulham."),
    ("Mas o Madueke cruza rasteiro, e aos vinte o Insapiê empata. O Castanhe ainda acerta no travessão.",
     "Mas o Madueke cruza rasteiro e, aos 20', o Hincapié empata. O Castagne ainda acerta no travessão."),
    ("Aos quarenta e um, canto do Fulham. O Raia agarra e lança longo. O Havertz domina, passa pelo Robinson e "
     "serve o Tzólis. Um a dois.",
     "Aos 41', canto do Fulham. O Raya agarra e lança longo. O Havertz domina, passa pelo Robinson e serve o "
     "Tzolis. 1-2."),
    ("Na segunda parte o Arsenal ficou nervoso, mas o Fulham teve três remates e nenhum depois dos setenta e "
     "cinco. O Arteta só mexeu perto dos oitenta.",
     "Na 2.ª parte o Arsenal ficou nervoso, mas o Fulham teve 3 remates e nenhum depois dos 75'. O Arteta só "
     "mexeu perto dos 80."),
    ("O Arsenal rematou quinze vezes, oito à baliza. O Fulham, oito, só uma à baliza. Foi a décima nona vitória "
     "fora do ano, recorde do clube, e o avanço é de seis pontos.",
     "O Arsenal rematou 15 vezes, 8 à baliza. O Fulham, 8, só 1 à baliza. Foi a 19.ª vitória fora do ano, "
     "recorde do clube, e o avanço é de 6 pontos."),
    ("Partilha com o teu amigo gunner que acabou o ano a gritar golo por causa de um lançamento de mão. As "
     "previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo gunner que acabou o ano a gritar golo por causa de um lançamento de mão. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.02, 6.24, 5.36, 5.63, 7.50, 8.33, 9.38, 8.33]

ARS = {"raya": ("Raya", 1, (0.50, 0.95)), "hincapie": ("Hincapié", 5, (0.14, 0.78)),
       "gabriel": ("Gabriel", 6, (0.38, 0.84)), "saliba": ("Saliba", 2, (0.62, 0.84)),
       "timber": ("Timber", 12, (0.86, 0.78)), "bruno": ("B. Guimarães", 39, (0.38, 0.66)),
       "rice": ("Rice", 41, (0.62, 0.66)), "madueke": ("Madueke", 20, (0.80, 0.48)),
       "odegaard": ("Ødegaard", 8, (0.50, 0.52)), "tzolis": ("Tzolis", 17, (0.20, 0.48)),
       "havertz": ("Havertz", 29, (0.50, 0.40))}
FUL = {"leno": ("Leno", 1, (0.50, 0.05)), "bassey": ("Bassey", 3, (0.62, 0.15)),
       "affen": ("Affengruber", 22, (0.38, 0.15)), "robinson": ("Robinson", 33, (0.86, 0.18)),
       "tete": ("Tete", 2, (0.14, 0.18)), "charles": ("Charles", 19, (0.62, 0.28)),
       "berge": ("Berge", 16, (0.38, 0.28)), "iwobi": ("Iwobi", 17, (0.80, 0.37)),
       "cairney": ("Cairney", 10, (0.50, 0.36)), "castagne": ("Castagne", 21, (0.20, 0.37)),
       "muniz": ("Muniz", 9, (0.50, 0.46))}
SUBS = {"havertz": ("Gyökeres", 14), "madueke": ("Dowman", 56), "tzolis": ("Eze", 10), "rice": ("Zubimendi", 36),
        "odegaard": ("Konsa", 15), "tete": ("Kevin", 11), "cairney": ("G. García", 7), "charles": ("Larsson", 15),
        "iwobi": ("Smith Rowe", 32)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", ARS), ("b", FUL)):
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


def D(i):
    return REF_VOZ[i] + 0.4


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "1–0 AOS 12'", f1, "escuro")
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "1–2 AOS 41'", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1120, "COMEÇOU NAS MÃOS", f1, "coral", int(255 * k))
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1270, "COMO?", f1, "coral", int(255 * k))


def cartao_raya(v, q, t):
    cartao(q, 210, 1080, "David Raya", "Lançamento longo aos 41'", "1", VERM,
           suave((t - T(1.2)) / 0.25) * suave((T(3.4) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Arsenal", "Fulham", 15, 8, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Arsenal", "Fulham", 8, 1, VERM, suave((t - T(2.6)) / 0.3), rotulo="À baliza")
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "19 VITÓRIAS FORA EM 2026", fonte(PRETO, 42), "coral", int(255 * k))
        pilula(q.d, W / 2, 1180, "RECORDE DO CLUBE · 6 PONTOS DE AVANÇO", fonte(SANS_B, 34), "escuro", int(255 * k))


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
        pilula(d, W / 2, 985, "41' · ASSISTÊNCIA DE MÃO", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2, 1075, "1–2 · FIM DE ANO", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Fulham", "Arsenal", abrev=("FUL", "ARS"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Arseblog, Sky Sports e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, jog, **kw):
        voz, leg = FALAS[i]
        golos = kw.pop("golos", None)
        c = CenaV2(D(i), titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        if golos:
            c.golos = golos
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(0, "Perdia 1-0 e o golo|veio das mãos", jogadores(subs=True), vista="cheio", placar="1–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    # 1. contexto
    cena(1, "O contexto|do jogo", jogadores(mostrar={"havertz", "muniz"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Arsenal · líder · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(3.2)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "4 empates seguidos fora", "estilo": "coral",
                  "t0": T(1.8), "t1": D(1)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Fulham · zona de descida · 10 sem ganhar",
                  "estilo": "escuro", "t0": T(3.4), "t1": D(1)}])

    # 2. 12': canto do Fulham, Bassey (vista da defesa do Arsenal)
    pos = {"raya": (0.5, 0.97), "gabriel": (0.40, 0.92), "saliba": (0.60, 0.92), "hincapie": (0.22, 0.90),
           "timber": (0.78, 0.90), "bruno": (0.36, 0.84), "rice": (0.66, 0.85), "madueke": (0.80, 0.70),
           "odegaard": (0.50, 0.78), "tzolis": (0.20, 0.72), "havertz": (0.50, 0.66),
           "leno": (0.5, 0.20), "bassey": (0.42, 0.80), "affen": (0.52, 0.76), "robinson": (0.30, 0.64),
           "tete": (0.70, 0.62), "charles": (0.46, 0.60), "berge": (0.56, 0.62), "iwobi": (0.76, 0.58),
           "cairney": (0.12, 0.96), "castagne": (0.34, 0.86), "muniz": (0.50, 0.88)}
    mov = {"bassey": vai((0.42, 0.80), (0.46, 0.925), T(2.0), T(2.8), 99),
           "raya": [(0, 0.5, 0.97), (T(3.0), 0.5, 0.97), (T(3.3), 0.44, 0.97), (99, 0.44, 0.97)]}
    bola = [(0, 0.02, 0.99), (T(0.4), 0.02, 0.99), (T(1.4), 0.42, 0.86), (T(2.0), 0.42, 0.86),
            (T(2.8), 0.46, 0.925), (T(3.0), 0.46, 0.925), (T(3.3), 0.455, 1.0)]
    cena(2, "12' · Canto e golo|do Fulham", jogadores(pos, mov, mostrar={"bassey"}),
         vista="cheio_defesa", placar="0–0", minuto="12'", golo=(T(3.3), "1–0", "Bassey"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.58, "texto": "canto do Fulham", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.4)},
                 {"tipo": "cone", "de": (0.46, 0.925), "t0": T(2.8), "t1": T(3.4)}],
         setas=[{"pts": [(0.02, 0.99), (0.42, 0.86)], "t0": T(0.4), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.925), (0.455, 1.0)], "t0": T(3.0), "t1": T(3.3), "tipo": "remate"}],
         destaques=[("bassey", T(2.2), D(2))])

    # 3. 20': Madueke cruza, Hincapié empata (vista do ataque do Arsenal)
    pos = {"leno": (0.5, 0.03), "bassey": (0.62, 0.10), "affen": (0.38, 0.10), "robinson": (0.20, 0.14),
           "tete": (0.82, 0.16), "charles": (0.58, 0.22), "berge": (0.42, 0.22), "iwobi": (0.28, 0.28),
           "cairney": (0.50, 0.30), "castagne": (0.74, 0.28), "muniz": (0.50, 0.46),
           "havertz": (0.56, 0.14), "odegaard": (0.46, 0.26), "tzolis": (0.28, 0.20), "bruno": (0.40, 0.38),
           "rice": (0.60, 0.40), "gabriel": (0.40, 0.58), "saliba": (0.60, 0.58), "timber": (0.80, 0.46),
           "raya": (0.5, 0.78)}
    mov = {"madueke": vai((0.84, 0.30), (0.84, 0.14), T(0.3), T(1.2), 99),
           "hincapie": vai((0.14, 0.40), (0.42, 0.07), T(0.5), T(2.0), 99),
           "leno": [(0, 0.5, 0.03), (T(2.7), 0.5, 0.03), (T(3.0), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.84, 0.30), (T(0.3), 0.84, 0.30), (T(1.2), 0.84, 0.14), (T(1.6), 0.84, 0.14), (T(2.1), 0.42, 0.07),
            (T(2.4), 0.42, 0.07), (T(2.8), 0.44, 0.0)]
    cena(3, "20' · O Hincapié|empata", jogadores(pos, mov, mostrar={"madueke", "hincapie"}, subs=False),
         vista="cheio_ataque", placar="1–0", minuto="20'", golo=(T(2.85), "1–1", "Hincapié"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.50, "texto": "cruzamento rasteiro", "estilo": "coral",
                  "t0": T(1.4), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.24, "y": 0.44, "texto": "Castagne · travessão", "estilo": "escuro",
                  "t0": T(4.0), "t1": D(3)},
                 {"tipo": "cone", "de": (0.42, 0.07), "t0": T(2.3), "t1": T(2.9)}],
         setas=[{"pts": [(0.84, 0.14), (0.42, 0.07)], "t0": T(1.6), "t1": T(2.1), "tipo": "passe", "n": 1},
                {"pts": [(0.42, 0.07), (0.44, 0.0)], "t0": T(2.4), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("madueke", T(0.6), T(2.0)), ("hincapie", T(1.6), D(3))])

    # 4. 41': lançamento do Raya, Havertz, Tzolis (campo inteiro)
    pos = {"raya": (0.5, 0.95), "gabriel": (0.40, 0.84), "saliba": (0.62, 0.84), "hincapie": (0.16, 0.74),
           "timber": (0.84, 0.74), "bruno": (0.38, 0.64), "rice": (0.62, 0.64), "madueke": (0.82, 0.44),
           "odegaard": (0.50, 0.50),
           "leno": (0.5, 0.05), "bassey": (0.66, 0.74), "affen": (0.50, 0.72), "robinson": (0.50, 0.40),
           "tete": (0.30, 0.68), "charles": (0.58, 0.64), "berge": (0.42, 0.66), "iwobi": (0.74, 0.56),
           "cairney": (0.56, 0.52), "castagne": (0.22, 0.60), "muniz": (0.46, 0.76)}
    mov = {"havertz": [(0, 0.50, 0.40), (T(3.5), 0.50, 0.40), (T(4.2), 0.52, 0.34), (T(5.2), 0.58, 0.14),
                       (99, 0.58, 0.14)],
           "tzolis": vai((0.20, 0.40), (0.36, 0.07), T(3.6), T(5.4), 99),
           "robinson": [(0, 0.50, 0.40), (T(4.2), 0.52, 0.36), (T(5.2), 0.50, 0.34), (99, 0.50, 0.34)],
           "leno": [(0, 0.5, 0.05), (T(6.4), 0.5, 0.05), (T(6.6), 0.44, 0.05), (99, 0.44, 0.05)]}
    bola = [(0, 0.5, 0.95), (T(2.6), 0.5, 0.95), (T(3.5), 0.50, 0.40), (T(4.2), 0.52, 0.34), (T(5.2), 0.58, 0.14),
            (T(5.8), 0.58, 0.14), (T(6.2), 0.36, 0.07), (T(6.4), 0.36, 0.07), (T(6.7), 0.50, 0.0)]
    cena(4, "41' · O lançamento|que virou o jogo", jogadores(pos, mov, mostrar={"raya", "havertz", "tzolis"}),
         vista="cheio", placar="1–1", minuto="41'", golo=(T(6.7), "1–2", "Tzolis"), bola=bola,
         sobreposicao=cartao_raya,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.80, "texto": "lançamento longo", "estilo": "coral",
                  "t0": T(2.6), "t1": T(3.6)},
                 {"tipo": "cone", "de": (0.36, 0.07), "t0": T(6.2), "t1": T(6.8)}],
         setas=[{"pts": [(0.5, 0.95), (0.50, 0.40)], "t0": T(2.6), "t1": T(3.5), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.14), (0.36, 0.07)], "t0": T(5.8), "t1": T(6.2), "tipo": "passe", "n": 2},
                {"pts": [(0.36, 0.07), (0.50, 0.0)], "t0": T(6.4), "t1": T(6.7), "tipo": "remate"}],
         destaques=[("havertz", T(3.6), T(5.8)), ("tzolis", T(5.8), D(4))])

    # 5. segunda parte
    cena(5, "A 2.ª parte|nervosa", jogadores(subs=True), vista="cheio", placar="1–2",
         minuto="77'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Fulham · 3 remates na 2.ª parte",
                  "estilo": "escuro", "t0": T(2.8), "t1": T(4.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.30, "texto": "nenhum depois dos 75'", "estilo": "coral",
                  "t0": T(4.3), "t1": T(6.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Arteta mexe só aos 77'", "estilo": "escuro",
                  "t0": T(5.9), "t1": D(5)}])

    # 6. números
    cena(6, "Os números que|ninguém te mostrou", jogadores(subs=True), vista="cheio", placar="1–2", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha
    c = cena(7, "Partilha com o teu|amigo gunner", jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = REF_VOZ[7]
    return v, cenas
