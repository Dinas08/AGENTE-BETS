"""Bayern 3-5 Slavia Praga (Liga dos Campeões, 6.ª jornada da fase de liga, Allianz Arena, 8 dez 2026). Formato v2.

Fontes (verificadas a 9 dez 2026):
- ESPN (summary 401915284): 5' Ito (pé esquerdo, assist. Pavlovic, passe em profundidade); 19' Jurásek (assist.
  Nowak); 40' Kubiak de cabeça (cruzamento de Jurásek); 45+1' Jurásek (assist. Sadílek); intervalo 1-3; ao
  intervalo saem Ito e Bischof (entram Brown e Codjo-Evora); 49' Karl (assist. Pavlovic); 64' Kubiak (assist.
  Jurásek, cruzamento após contra-ataque rápido); 69' Davies por Stanisic; 76' Olise de fora da área (assist.
  Kimmich, canto); 78' Suleiman (assist. Ayaosi). Posse 71-29, remates 23-7, à baliza 9-5, cantos 13-1.
  Onzes e números das camisolas do ESPN (Bayern 4-2-3-1, Slavia 3-4-2-1).
- Bundesliga.com (relato): Kompany fez 4 alterações ao onze que venceu o Paderborn (Kimmich, Luis Díaz, Upamecano
  e Ito entraram); o Bayern continua fora dos lugares de qualificação direta e pode ainda chegar a um play-off
  com cabeça de série; faltam Man United e Betis.
- Total Football Analysis: Jurásek envolvido em 4 dos 5 golos (2 golos e 2 assistências); o Slavia marcou em todos
  os 5 remates à baliza; xG com vantagem para o Bayern (1,73 contra 0,98); 2.ª derrota do Bayern em 6 jogos.
- ESPN: primeira equipa visitante a marcar 5 golos ao Bayern numa prova da UEFA.
- Divergências: a posição exata do Bayern na tabela (16.º no ESPN) não é dita na voz; as crónicas não trazem
  declarações dos treinadores, por isso não há citações. O GoalPost troca a ordem dos golos finais: segui a lista
  golo a golo (ESPN, Bundesliga.com, TFA).
- Agente Claudio: o modelo dava só 8% ao Slavia e falhou: não há cartão de previsão.
Cores: Bayern vermelho; Slavia a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 40, 50)

TIPO = "jogo"
TEMA = "Bayern 3-5 Slavia Praga: 71% da bola, 23 remates e cinco golos sofridos em casa"
MATCH_ID = "20261208-UCL-bayernmunich-slaviaprague"
HORA = "12:30"
POSTS = {
    "tiktok": "71% da bola, 23 remates… e 5 golos sofridos em casa. Como? 🤯⚽ #futebol #championsleague #bayern "
              "#agenteclaudio #futeboltiktok",
    "instagram": "O Bayern teve 71% da bola e 23 remates e perdeu 3-5 em casa com o Slavia Praga. O Slavia marcou "
                 "nos 5 remates que fez à baliza e o Jurásek entrou em 4 dos 5 golos. O Agente Claudio explica no "
                 "quadro tático 🤖 #futebol #championsleague #bayern #slavia #agenteclaudio +18",
    "youtube": {"titulo": "71% da bola, 23 remates e 3-5 em casa! #shorts",
                "descricao": "Bayern 3-5 Slavia Praga explicado no quadro tático: os remates à baliza, o Jurásek "
                             "em 4 dos 5 golos e uma reviravolta em dois minutos.\n"
                             "#futebol #championsleague #bayern #agenteclaudio"},
    "x": "Bayern 3-5 Slavia: 71% da bola, 23 remates, 13 cantos. O Slavia marcou nos 5 remates à baliza. "
         "O modelo dava só 8% ao Slavia 🤖 #ChampionsLeague #agenteclaudio +18",
}

FALAS = [
    ("Setenta e um por cento da bola. Vinte e três remates. E cinco golos sofridos em casa. Como?",
     "71% da bola. 23 remates. E 5 golos sofridos em casa. Como?"),
    ("O Báiern, com quatro mudanças no onze, recebia o Slávia Praga, que vinha de três vitórias seguidas.",
     "O Bayern, com 4 mudanças no onze, recebia o Slavia Praga, que vinha de 3 vitórias seguidas."),
    ("Aos cinco minutos, o Pávlovitch isola o Íto com um passe em profundidade, e o Íto abre o marcador. Um a zero.",
     "Aos 5', o Pavlovic isola o Ito com um passe em profundidade e o Ito abre o marcador. 1-0."),
    ("Mas o Iurásek empata aos dezanove, cruza para o Kúbiak cabecear aos quarenta, e volta a marcar mesmo antes "
     "do intervalo. Um a três.",
     "Mas o Jurásek empata aos 19', cruza para o Kubiak cabecear aos 40' e volta a marcar mesmo antes do "
     "intervalo. 1-3."),
    ("O Kárl responde logo aos quarenta e nove. Mas aos sessenta e quatro, num contra-ataque rápido, o Iurásek "
     "cruza outra vez e o Kúbiak faz o dois a quatro.",
     "O Karl responde logo aos 49'. Mas aos 64', num contra-ataque rápido, o Jurásek cruza outra vez e o Kubiak "
     "faz o 2-4."),
    ("Aos setenta e seis, o Olís marca de fora da área. Três a quatro. Dois minutos depois, o Suleimán fecha "
     "a conta: três a cinco.",
     "Aos 76', o Olise marca de fora da área. 3-4. 2 minutos depois, o Suleiman fecha a conta: 3-5."),
    ("O Iurásek entrou em quatro dos cinco golos do Slávia: dois golos e duas assistências.",
     "O Jurásek entrou em 4 dos 5 golos do Slavia: 2 golos e 2 assistências."),
    ("O Báiern rematou vinte e três vezes, contra sete, e teve treze cantos, contra um. Mas o Slávia marcou "
     "nos cinco remates que fez à baliza.",
     "O Bayern rematou 23 vezes, contra 7, e teve 13 cantos, contra 1. Mas o Slavia marcou nos 5 remates que "
     "fez à baliza."),
    ("Partilha com o teu amigo adepto do Báiern que viu o um a zero aos cinco minutos e foi buscar o jantar. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo adepto do Bayern que viu o 1-0 aos 5 minutos e foi buscar o jantar. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.30, 5.75, 6.29, 7.50, 8.66, 7.17, 4.97, 7.83, 9.60]

# ------------------------------------------------------------------ onzes (Bayern ataca para cima)
BAY = {"ulreich": ("Ulreich", 26, (0.50, 0.95)), "ito": ("Ito", 21, (0.15, 0.80)),
       "kim": ("Kim", 3, (0.38, 0.84)), "upa": ("Upamecano", 2, (0.62, 0.84)),
       "stanisic": ("Stanišić", 44, (0.85, 0.80)), "bischof": ("Bischof", 8, (0.38, 0.66)),
       "kimmich": ("Kimmich", 6, (0.62, 0.66)), "pavlovic": ("Pavlović", 45, (0.50, 0.55)),
       "diaz": ("Luis Díaz", 14, (0.20, 0.47)), "olise": ("Olise", 17, (0.80, 0.47)),
       "karl": ("Karl", 42, (0.50, 0.44))}
SLA = {"markovic": ("Markovic", 35, (0.50, 0.05)), "nguessan": ("N'Guessan", 6, (0.68, 0.15)),
       "zima": ("Zima", 4, (0.50, 0.13)), "holes": ("Holeš", 3, (0.32, 0.15)),
       "jurasek": ("Jurásek", 39, (0.88, 0.25)), "vlcek": ("Vlček", 27, (0.12, 0.25)),
       "sadilek": ("Sadílek", 23, (0.60, 0.26)), "nowak": ("Nowak", 30, (0.40, 0.26)),
       "kubiak": ("Kubiak", 8, (0.64, 0.34)), "suleiman": ("Suleiman", 15, (0.36, 0.34)),
       "ayaosi": ("Ayaosi", 20, (0.50, 0.38))}
# depois das substituições
SUBS = {"ito": ("Brown", 11), "bischof": ("Codjo-Evora", 36), "stanisic": ("Davies", 19),
        "kubiak": ("Kacor", 32), "vlcek": ("Konečný", 42)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", BAY), ("b", SLA)):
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
    pilula(d, W / 2, 760, "71% DA BOLA · 23 REMATES", f1, "escuro")  # já no frame 0
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "EM CASA", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–5", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.5)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def golos_final(v, q, t):
    d = q.d
    f = fonte(PRETO, 54)
    for i, (t0, txt, est) in enumerate([(T(0.5), "76' · 3–4 · OLISE", "creme"),
                                        (T(4.4), "78' · 3–5 · SULEIMAN", "coral")]):
        k = suave((t - t0) / 0.2)
        if k > 0:
            pilula(d, W / 2, 820 + i * 140, txt, f, est, int(255 * k))
    k = suave((t - T(4.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1180, "DOIS MINUTOS", fonte(SANS_B, 40), "escuro", int(255 * k))


def cartao_jurasek(v, q, t):
    cartao(q, 210, 1080, "Jurásek", "Slavia Praga · 39", "39", CREME, suave((t - T(0.2)) / 0.25))
    d = q.d
    k = suave((t - T(2.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 800, "2 GOLOS + 2 ASSISTÊNCIAS", fonte(PRETO, 46), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 600, "Bayern", "Slavia", 23, 7, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 800, "Bayern", "Slavia", 13, 1, VERM, suave((t - T(2.6)) / 0.3), rotulo="Cantos")
    barra(q, 1000, "Bayern", "Slavia", 3, 5, VERM, suave((t - T(5.0)) / 0.3), rotulo="Golos")
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "SLAVIA: 5 À BALIZA · 5 GOLOS", fonte(PRETO, 44), "coral", int(255 * k))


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
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "5' · 1–0 · JANTAR", fonte(PRETO, 44), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "78' · 3–5", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Bayern", "Slavia Praga", abrev=("FCB", "SLA"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Bundesliga.com, Total Football Analysis e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(REF_VOZ[0] + 0.5, "71% da bola e|5 golos sofridos?", 0, jogadores(), vista="cheio", placar="3–5",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = REF_VOZ[0] + 0.2

    # 1. contexto
    d_ = REF_VOZ[1] + 0.3
    cena(d_, "O contexto|do jogo", 1, jogadores(mostrar={"kimmich", "ayaosi"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Slavia · 3 vitórias seguidas · 3-4-2-1",
                  "estilo": "escuro", "t0": T(3.0), "t1": d_},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Bayern · 4-2-3-1 · 4 mudanças", "estilo": "escuro",
                  "t0": T(0.3), "t1": d_}])

    # 2. 5': Pavlovic -> Ito (vista do ataque)
    pos = {"markovic": (0.5, 0.03), "nguessan": (0.64, 0.11), "zima": (0.50, 0.10), "holes": (0.36, 0.11),
           "jurasek": (0.84, 0.20), "vlcek": (0.16, 0.20), "sadilek": (0.58, 0.24), "nowak": (0.42, 0.24),
           "kubiak": (0.62, 0.30), "suleiman": (0.38, 0.30), "ayaosi": (0.50, 0.34),
           "kimmich": (0.60, 0.52), "bischof": (0.40, 0.54), "stanisic": (0.84, 0.50), "kim": (0.40, 0.66),
           "upa": (0.60, 0.66), "ulreich": (0.5, 0.82), "karl": (0.46, 0.40), "diaz": (0.22, 0.40),
           "olise": (0.78, 0.40)}
    mov = {"ito": vai((0.14, 0.52), (0.34, 0.16), T(1.4), T(2.6), 99),
           "pavlovic": [(0, 0.60, 0.42), (99, 0.60, 0.42)],
           "markovic": [(0, 0.5, 0.03), (T(5.0), 0.5, 0.03), (T(5.3), 0.47, 0.03), (99, 0.47, 0.03)]}
    bola = [(0, 0.60, 0.42), (T(1.0), 0.60, 0.42), (T(2.6), 0.34, 0.16), (T(4.0), 0.34, 0.16), (T(4.9), 0.50, 0.0)]
    d_ = REF_VOZ[2] + 0.3
    cena(d_, "5' · O passe|em profundidade", 2, jogadores(pos, mov, mostrar={"pavlovic", "ito"}),
         vista="cheio_ataque", placar="0–0", minuto="5'", golo=(T(5.0), "1–0", "Ito"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.13, "texto": "pé esquerdo", "estilo": "coral", "t0": T(4.0),
                  "t1": d_},
                 {"tipo": "cone", "de": (0.34, 0.16), "t0": T(4.5), "t1": T(5.1)}],
         setas=[{"pts": [(0.60, 0.42), (0.34, 0.16)], "t0": T(1.0), "t1": T(2.6), "tipo": "passe", "n": 1},
                {"pts": [(0.34, 0.16), (0.50, 0.0)], "t0": T(4.2), "t1": T(4.9), "tipo": "remate"}],
         destaques=[("ito", T(2.6), d_)])

    # 3. 19', 40', 45+1': Jurásek (vista da defesa do Bayern); 40' cruzamento -> Kubiak de cabeça
    pos = {"ulreich": (0.5, 0.97), "ito": (0.18, 0.88), "kim": (0.38, 0.90), "upa": (0.60, 0.90),
           "stanisic": (0.80, 0.86), "bischof": (0.34, 0.78), "kimmich": (0.64, 0.76), "pavlovic": (0.50, 0.70),
           "diaz": (0.20, 0.64), "olise": (0.80, 0.64), "karl": (0.50, 0.56),
           "markovic": (0.5, 0.15), "nguessan": (0.62, 0.62), "zima": (0.50, 0.58), "holes": (0.38, 0.62),
           "vlcek": (0.14, 0.60), "sadilek": (0.60, 0.72), "nowak": (0.40, 0.72), "suleiman": (0.36, 0.84),
           "ayaosi": (0.48, 0.80)}
    mov = {"jurasek": vai((0.84, 0.58), (0.80, 0.74), T(1.2), T(2.4), 99),
           "kubiak": vai((0.66, 0.72), (0.56, 0.90), T(2.0), T(3.2), 99),
           "ulreich": [(0, 0.5, 0.97), (T(4.2), 0.5, 0.97), (T(4.5), 0.45, 0.97), (99, 0.45, 0.97)]}
    bola = [(0, 0.82, 0.62), (T(1.2), 0.82, 0.62), (T(2.4), 0.80, 0.74), (T(2.7), 0.80, 0.74), (T(3.6), 0.56, 0.90),
            (T(4.0), 0.56, 0.90), (T(4.4), 0.52, 1.0)]
    d_ = REF_VOZ[3] + 0.3
    cena(d_, "19' a 45+1' · O Jurásek|manda no jogo", 3, jogadores(pos, mov, mostrar={"jurasek", "kubiak"}),
         vista="cheio_defesa", placar="1–1", minuto="40'", golo=(T(4.5), "1–2", "Kubiak"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.50, "texto": "19' · 1–1 · Jurásek", "estilo": "escuro",
                  "t0": 0.05, "t1": T(1.6)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.62, "texto": "cruzamento", "estilo": "coral", "t0": T(2.4),
                  "t1": T(3.8)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.50, "texto": "45+1' · 1–3 · Jurásek", "estilo": "coral",
                  "t0": T(5.4), "t1": d_}],
         setas=[{"pts": [(0.80, 0.74), (0.56, 0.90)], "t0": T(2.7), "t1": T(3.6), "tipo": "passe", "n": 1},
                {"pts": [(0.56, 0.90), (0.52, 1.0)], "t0": T(4.0), "t1": T(4.4), "tipo": "remate"}],
         destaques=[("jurasek", T(2.4), d_)])

    # 4. 49' Karl; 64' contra-ataque Jurasek -> Kubiak (vista da defesa)
    pos = {"ulreich": (0.5, 0.97), "ito": (0.18, 0.88), "kim": (0.38, 0.90), "upa": (0.60, 0.90),
           "stanisic": (0.80, 0.86), "bischof": (0.34, 0.74), "kimmich": (0.64, 0.74), "pavlovic": (0.50, 0.62),
           "diaz": (0.22, 0.58), "olise": (0.78, 0.58), "karl": (0.50, 0.50),
           "markovic": (0.5, 0.15), "nguessan": (0.64, 0.47), "zima": (0.50, 0.44), "holes": (0.36, 0.47),
           "vlcek": (0.16, 0.50), "sadilek": (0.60, 0.50), "nowak": (0.40, 0.52), "suleiman": (0.40, 0.70),
           "ayaosi": (0.50, 0.66)}
    mov = {"jurasek": vai((0.82, 0.50), (0.80, 0.74), T(3.4), T(4.6), 99),
           "kubiak": vai((0.66, 0.62), (0.58, 0.88), T(3.6), T(5.0), 99),
           "ulreich": [(0, 0.5, 0.97), (T(6.0), 0.5, 0.97), (T(6.3), 0.56, 0.97), (99, 0.56, 0.97)]}
    bola = [(0, 0.82, 0.50), (T(3.4), 0.82, 0.50), (T(4.6), 0.80, 0.74), (T(4.9), 0.80, 0.74), (T(5.6), 0.58, 0.88),
            (T(5.9), 0.58, 0.88), (T(6.3), 0.62, 1.0)]
    d_ = REF_VOZ[4] + 0.3
    cena(d_, "49' e 64' · A resposta|e o contra-ataque", 4,
         jogadores(pos, mov, mostrar={"jurasek", "kubiak"}, subs=True), vista="cheio_defesa", placar="1–3",
         minuto="64'", golo=(T(6.35), "2–4", "Kubiak"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.50, "texto": "49' · 2–3 · Karl", "estilo": "escuro",
                  "t0": 0.05, "t1": T(2.8)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.62, "texto": "contra-ataque", "estilo": "coral", "t0": T(3.4),
                  "t1": T(5.0)}],
         setas=[{"pts": [(0.80, 0.74), (0.58, 0.88)], "t0": T(4.9), "t1": T(5.6), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.88), (0.62, 1.0)], "t0": T(5.9), "t1": T(6.3), "tipo": "remate"}],
         destaques=[("kubiak", T(5.0), d_)])

    # 5. 76' e 78'
    d_ = REF_VOZ[5] + 0.3
    cena(d_, "76' e 78' · Dois golos|em dois minutos", 5, jogadores(subs=True), vista="cheio", placar="2–4",
         minuto="76'", sobreposicao=golos_final)

    # 6. Jurásek
    d_ = REF_VOZ[6] + 0.3
    cena(d_, "O homem|do jogo", 6, jogadores(mostrar={"jurasek"}, subs=True), vista="cheio", placar="3–5",
         minuto="FIM", sobreposicao=cartao_jurasek)

    # 7. números
    d_ = REF_VOZ[7] + 0.3
    cena(d_, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="3–5",
         minuto="FIM", sobreposicao=numeros)

    # 8. partilha
    c = cena(REF_VOZ[8] + 0.3, "Partilha com o teu|amigo bávaro", 8, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = REF_VOZ[8] - 0.4
    return v, cenas


MEMES = [
    {"modelo": "reacao", "topo": "O Bayern com 71% da bola e 23 remates:", "desenho": "placar:3–5",
     "baixo": "O Slavia fez 5 remates à baliza e marcou 5 golos", "fala": "Eu a achar que a bola ia chegar para ganhar.",
     "legenda": "71% da bola, 23 remates e 3-5 em casa 🤖⚽ #futebol #championsleague #bayern #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Bayern aos 5 minutos", "dir": "Bayern ao intervalo",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:1–3",
     "baixo": "O Agente Claudio dava só 8% ao Slavia. Apanhado de surpresa",
     "legenda": "Do 1-0 ao 1-3 em 40 minutos 📉🤖 #championsleague #bayern #slavia #agenteclaudio +18"},
]
