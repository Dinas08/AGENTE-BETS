"""Elversberg 5-2 Stuttgart (Bundesliga, 12.ª jornada, Ursapharm-Arena, 6 dez 2026). Formato v2.

Fontes (verificadas a 7 dez 2026):
- ESPN (summary 401884710): 13' Onyeka (pé esquerdo); 19' Futkeu (assist. Petkov); 41' Futkeu; 45'+3' intervalo 3-0;
  56' e 68' Stuttgart muda sete jogadores nas substituições (Undav, Nartey, Pejcinovic, Tomás); 67' entra
  Krattenmacher; 72' Krattenmacher (4-0); 74' Undav (assist. Pejcinovic); 76' Pejcinovic de cabeça (assist.
  El Khannouss); 79' Günther (assist. Krattenmacher). Posse 35-65, remates 24-21, à baliza 10-4, cantos 6-7.
  Onzes e números das camisolas do ESPN (Elversberg 4-2-3-1, Stuttgart 3-5-2).
- Eurosport.de (relato): Elversberg vinha de 3 derrotas seguidas na Liga; Stuttgart sem ganhar há 3 jogos de Liga e
  nos quartos da Taça na semana; os golos de Futkeu e de Krattenmacher nasceram de perdas de bola na saída; Futkeu
  marcou no dia do 24.º aniversário; Hoeneß: "sem desculpas", pediu desculpa aos adeptos.
- Get Football News Germany: Hoeneß assumiu a decisão de pôr o central Al-Dakhil (1.º jogo a titular em mais de
  um ano) no meio da linha de três: "não foi a decisão certa", para aproveitar a saída de bola. Stuttgart é
  12.º com 14 pontos; a seguir, Lille na Champions (quarta, 9 dez) e Union Berlin.
- Divergência: um site diz "sexta-feira"; ESPN, VfB e Bundesliga.com dão domingo 6 dez. Segui a maioria.
- Sem nomear culpados na voz (só a decisão do treinador). Cores: Elversberg vermelho (equipamento não confirmado);
  Stuttgart a creme. As jogadas são ilustrações.
- Agente Claudio: o modelo dava só 28% ao Elversberg e falhou: não há cartão de previsão.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (190, 45, 55)

TIPO = "jogo"
TEMA = "Elversberg 5-2 Stuttgart: o promovido com 3 derrotas seguidas que goleou"
MATCH_ID = "20261206-D1-elversberg-stuttgart"
HORA = "12:30"
POSTS = {
    "tiktok": "3 derrotas seguidas… e 5 golos ao Stuttgart. Como? 🤯⚽ #futebol #bundesliga #stuttgart #agenteclaudio",
    "instagram": "Um promovido com 3 derrotas seguidas goleou o Stuttgart por 5-2 e o Stuttgart tinha 65% da bola. "
                 "O treinador assumiu a culpa. O Agente Claudio explica no quadro tático 🤖 "
                 "#futebol #bundesliga #stuttgart #elversberg #agenteclaudio +18",
    "youtube": {"titulo": "3 derrotas seguidas… e 5 golos ao Stuttgart! #shorts",
                "descricao": "Elversberg 5-2 Stuttgart explicado no quadro tático: perdas de bola, 65% de posse e "
                             "uma decisão que o treinador assumiu.\n#futebol #bundesliga #stuttgart #agenteclaudio"},
    "x": "Elversberg (3 derrotas seguidas) 5-2 Stuttgart (65% da bola). O modelo dava 28% ao promovido. "
         "Quarta há Stuttgart–Lille na Champions 🤖 #Bundesliga #agenteclaudio +18",
}

FALAS = [
    ("Três derrotas seguidas. E cinco golos ao Chtútgart. Como?",
     "3 derrotas seguidas. E 5 golos ao Stuttgart. Como?"),
    ("O Elversberg, acabado de subir, vinha de três derrotas. O Chtútgart, de três jogos sem ganhar.",
     "O Elversberg, acabado de subir, vinha de 3 derrotas. O Stuttgart, de 3 jogos sem ganhar."),
    ("Aos treze minutos, o Oniéca, de dezanove anos, aproveita um início fraco do Chtútgart e abre o marcador.",
     "Aos 13', o Onyeka, de 19 anos, aproveita um início fraco do Stuttgart e abre o marcador."),
    ("Aos dezanove, uma bola perdida na saída dá o segundo ao Fútkeu, no dia em que fazia vinte e quatro anos. "
     "E aos quarenta e um, o terceiro.",
     "Aos 19', uma bola perdida na saída dá o 2.º ao Futkeu, no dia em que fazia 24 anos. E aos 41', o 3.º."),
    ("Aos setenta e dois, outra perda de bola na saída, e o Cratenmácher, que tinha acabado de entrar, faz o "
     "quatro a zero.",
     "Aos 72', outra perda de bola na saída, e o Krattenmacher, que tinha acabado de entrar, faz o 4-0."),
    ("O Chtútgart reage: o Úndav e o Pechinóvitch marcam em dois minutos. Mas aos setenta e nove, em "
     "contra-ataque, o Günter fecha a conta.",
     "O Stuttgart reage: o Undav e o Pejcinovic marcam em 2 minutos. Mas aos 79', em contra-ataque, o Günther "
     "fecha a conta."),
    ("O treinador Hoenés assumiu: pôr um central a sair a jogar no meio não foi a decisão certa. E pediu "
     "desculpa aos adeptos.",
     "O treinador Hoeneß assumiu: pôr um central a sair a jogar no meio não foi a decisão certa. E pediu "
     "desculpa aos adeptos."),
    ("O Chtútgart teve sessenta e cinco por cento da bola. Mas o Elversberg rematou mais, vinte e quatro contra "
     "vinte e um, e dez à baliza contra quatro.",
     "O Stuttgart teve 65% da bola. Mas o Elversberg rematou mais, 24 contra 21, e 10 à baliza contra 4."),
    ("Partilha com o teu amigo que jura que ter a bola chega. As previsões do Agente Claudio estão "
     "na rede vizinha, link na bio.",
     "Partilha com o teu amigo que jura que ter a bola chega. As previsões do Agente Claudio estão "
     "na rede vizinha, link na bio."),
]
REF_VOZ = [3.44, 5.47, 6.02, 7.83, 6.73, 7.62, 6.90, 8.39, 7.01]

ELV = {"kristof": ("Kristof", 20, (0.50, 0.95)), "gunther": ("Günther", 21, (0.15, 0.80)),
       "rohr": ("Rohr", 31, (0.38, 0.84)), "pinckert": ("Pinckert", 19, (0.62, 0.84)),
       "sirch": ("Sirch", 26, (0.85, 0.80)), "poreba": ("Poreba", 8, (0.38, 0.66)),
       "keidel": ("Keidel", 43, (0.62, 0.66)), "zimmer": ("Zimmerschied", 29, (0.20, 0.48)),
       "onyeka": ("Onyeka", 40, (0.50, 0.50)), "petkov": ("Petkov", 25, (0.80, 0.48)),
       "futkeu": ("Futkeu", 9, (0.50, 0.40))}
STU = {"seimen": ("Seimen", 41, (0.50, 0.05)), "aldakhil": ("Al-Dakhil", 2, (0.50, 0.15)),
       "hendriks": ("Hendriks", 3, (0.30, 0.17)), "jaquez": ("Jaquez", 14, (0.70, 0.17)),
       "stiller": ("Stiller", 6, (0.36, 0.28)), "promel": ("Prömel", 21, (0.64, 0.28)),
       "karazor": ("Karazor", 16, (0.50, 0.33)), "fuhrich": ("Führich", 10, (0.12, 0.30)),
       "leweling": ("Leweling", 18, (0.88, 0.30)), "khannouss": ("El Khannouss", 11, (0.40, 0.44)),
       "demirovic": ("Demirović", 9, (0.60, 0.44))}
# depois das substituições (até ~76')
SUBS = {"zimmer": ("Krattenmacher", 7), "onyeka": ("Darvich", 10), "futkeu": ("Mokwa", 42),
        "demirovic": ("Undav", 26), "promel": ("Nartey", 28), "karazor": ("Pejcinovic", 17),
        "leweling": ("Tomás", 8)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", ELV), ("b", STU)):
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


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "ELVERSBERG · 3 DERROTAS", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "VS STUTTGART", f1, "coral", int(255 * k))
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "5–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(3.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_hoeness(v, q, t):
    cartao(q, 210, 1080, "Hoeneß", "Treinador · Stuttgart", "", CREME, suave((t - T(0.3)) / 0.25))


def golos_cinco(v, q, t):
    d = q.d
    f = fonte(PRETO, 54)
    for i, (t0, txt, est) in enumerate([(T(1.0), "74' · 4–1 · UNDAV", "creme"), (T(1.8), "76' · 4–2 · PEJCINOVIC", "creme"),
                                        (T(5.6), "79' · 5–2 · GÜNTHER", "coral")]):
        k = suave((t - t0) / 0.2)
        if k > 0:
            pilula(d, W / 2, 800 + i * 130, txt, f, est, int(255 * k))
    k = suave((t - T(4.7)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1230, "CONTRA-ATAQUE", fonte(SANS_B, 40), "escuro", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 600, "Elversberg", "Stuttgart", 35, 65, VERM, suave((t - T(1.0)) / 0.3), suf="%", rotulo="Posse")
    barra(q, 800, "Elversberg", "Stuttgart", 24, 21, VERM, suave((t - T(4.4)) / 0.3), rotulo="Remates")
    barra(q, 1000, "Elversberg", "Stuttgart", 10, 4, VERM, suave((t - T(6.0)) / 0.3), rotulo="À baliza")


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
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "POSSE · 65%", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "GOLOS · 2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Elversberg", "Stuttgart", abrev=("ELV", "VFB"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Eurosport, Get Football News Germany e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.5, "Três derrotas seguidas|e cinco golos?", 0, jogadores(), vista="cheio", placar="5–2",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = REF_VOZ[0] + 0.2

    cena(REF_VOZ[1] + 0.3, "O contexto|do jogo", 1, jogadores(mostrar={"futkeu", "demirovic"}), vista="cheio",
         placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Stuttgart · 3-5-2 · sem ganhar há 3", "estilo": "escuro",
                  "t0": T(3.0), "t1": 9},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Elversberg · promovido · 3 derrotas", "estilo": "escuro",
                  "t0": T(0.3), "t1": 9}])

    # 13': Onyeka remata de pé esquerdo (vista do ataque)
    pos = {"seimen": (0.5, 0.03), "aldakhil": (0.50, 0.12), "hendriks": (0.30, 0.14), "jaquez": (0.70, 0.14),
           "stiller": (0.40, 0.28), "promel": (0.60, 0.28), "karazor": (0.50, 0.32), "fuhrich": (0.14, 0.26),
           "leweling": (0.86, 0.26), "khannouss": (0.40, 0.44), "demirovic": (0.60, 0.44),
           "poreba": (0.40, 0.50), "keidel": (0.60, 0.50)}
    mov = {"onyeka": vai((0.50, 0.40), (0.38, 0.20), T(1.4), T(2.5), 99),
           "seimen": [(0, 0.5, 0.03), (T(5.0), 0.5, 0.03), (T(5.3), 0.45, 0.03), (99, 0.45, 0.03)]}
    bola = [(0, 0.40, 0.50), (T(1.3), 0.40, 0.50), (T(2.5), 0.38, 0.20), (T(4.2), 0.38, 0.20), (T(4.9), 0.55, 0.0)]
    d_ = REF_VOZ[2] + 0.3
    cena(d_, "13' · Início|fraco, golo", 2, jogadores(pos, mov, mostrar={"onyeka"}), vista="cheio_ataque",
         placar="0–0", minuto="13'", golo=(T(5.0), "1–0", "Onyeka"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.13, "texto": "pé esquerdo", "estilo": "coral", "t0": T(4.0),
                  "t1": d_},
                 {"tipo": "cone", "de": (0.38, 0.20), "t0": T(4.5), "t1": T(5.1)}],
         setas=[{"pts": [(0.40, 0.50), (0.38, 0.20)], "t0": T(1.3), "t1": T(2.5), "tipo": "passe", "n": 1},
                {"pts": [(0.38, 0.20), (0.55, 0.0)], "t0": T(4.2), "t1": T(4.9), "tipo": "remate"}],
         destaques=[("onyeka", T(2.5), d_)])

    # 19' bola perdida na saída -> Futkeu (assist. Petkov); depois 41'
    pos = {"seimen": (0.5, 0.03), "aldakhil": (0.50, 0.16), "hendriks": (0.30, 0.15), "jaquez": (0.70, 0.15),
           "stiller": (0.40, 0.30), "promel": (0.60, 0.30), "karazor": (0.50, 0.36), "fuhrich": (0.14, 0.28),
           "leweling": (0.86, 0.28), "khannouss": (0.40, 0.44), "demirovic": (0.60, 0.44),
           "poreba": (0.40, 0.50), "keidel": (0.60, 0.50), "onyeka": (0.50, 0.42), "zimmer": (0.22, 0.40)}
    mov = {"futkeu": vai((0.50, 0.30), (0.54, 0.10), T(1.3), T(2.2), 99),
           "petkov": vai((0.78, 0.40), (0.62, 0.22), T(0.8), T(1.5), 99)}
    bola = [(0, 0.50, 0.22), (T(0.7), 0.50, 0.22), (T(1.3), 0.62, 0.22), (T(1.5), 0.62, 0.22), (T(2.1), 0.54, 0.10),
            (T(2.8), 0.54, 0.10), (T(3.2), 0.48, 0.0)]
    d_ = REF_VOZ[3] + 0.3
    cena(d_, "19' · A bola perdida|na saída", 3, jogadores(pos, mov, mostrar={"futkeu", "petkov"}),
         vista="cheio_ataque", placar="1–0", minuto="19'", golo=(T(3.3), "2–0", "Futkeu"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.22, "texto": "bola perdida", "estilo": "coral", "t0": T(0.5),
                  "t1": T(2.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "41' · 3–0 · outra vez Futkeu", "estilo": "escuro",
                  "t0": T(6.0), "t1": d_},
                 {"tipo": "cone", "de": (0.54, 0.10), "t0": T(2.7), "t1": T(3.3)}],
         setas=[{"pts": [(0.50, 0.22), (0.62, 0.22)], "t0": T(0.7), "t1": T(1.3), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.22), (0.54, 0.10)], "t0": T(1.5), "t1": T(2.1), "tipo": "passe", "n": 2},
                {"pts": [(0.54, 0.10), (0.48, 0.0)], "t0": T(2.8), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("futkeu", T(2.0), d_)])

    # 72': perda de bola na saída -> Krattenmacher (4-0)
    pos = {"seimen": (0.5, 0.03), "aldakhil": (0.50, 0.14), "hendriks": (0.30, 0.15), "jaquez": (0.70, 0.15),
           "stiller": (0.40, 0.30), "promel": (0.60, 0.30), "karazor": (0.50, 0.34), "fuhrich": (0.14, 0.28),
           "leweling": (0.86, 0.28), "khannouss": (0.40, 0.44), "demirovic": (0.60, 0.44),
           "poreba": (0.40, 0.52), "keidel": (0.60, 0.52), "onyeka": (0.50, 0.42), "petkov": (0.80, 0.40)}
    mov = {"zimmer": vai((0.30, 0.46), (0.46, 0.12), T(2.0), T(3.2), 99)}
    bola = [(0, 0.50, 0.10), (T(1.0), 0.50, 0.10), (T(1.6), 0.50, 0.10), (T(3.2), 0.46, 0.12), (T(5.1), 0.46, 0.12),
            (T(5.6), 0.52, 0.0)]
    d_ = REF_VOZ[4] + 0.3
    cena(d_, "72' · Outra bola|perdida", 4, jogadores(pos, mov, mostrar={"zimmer"}, subs=True),
         vista="cheio_ataque", placar="3–0", minuto="72'", golo=(T(5.6), "4–0", "Krattenmacher"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.28, "y": 0.18, "texto": "entrou aos 67'", "estilo": "coral", "t0": T(3.8),
                  "t1": T(5.4)},
                 {"tipo": "cone", "de": (0.46, 0.12), "t0": T(5.1), "t1": T(5.7)}],
         setas=[{"pts": [(0.50, 0.10), (0.46, 0.12)], "t0": T(1.6), "t1": T(3.2), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.12), (0.52, 0.0)], "t0": T(5.1), "t1": T(5.6), "tipo": "remate"}],
         destaques=[("zimmer", T(3.0), d_)])

    # 74'-79': três golos em 5 minutos
    d_ = REF_VOZ[5] + 0.3
    cena(d_, "74' a 79' · Reação|e contra-ataque", 5, jogadores(subs=True), vista="cheio", placar="4–0",
         minuto="74'", sobreposicao=golos_cinco)

    # treinador
    d_ = REF_VOZ[6] + 0.3
    cena(d_, "O treinador|assume a culpa", 6, jogadores(mostrar={"aldakhil"}, subs=True), vista="cheio",
         placar="5–2", minuto="FIM", sobreposicao=cartao_hoeness,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "central a sair a jogar", "estilo": "coral",
                  "t0": T(2.0), "t1": d_},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "\"Não foi a decisão certa\"", "estilo": "escuro",
                  "t0": T(4.0), "t1": d_}])

    d_ = REF_VOZ[7] + 0.3
    cena(d_, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="5–2",
         minuto="FIM", sobreposicao=numeros)

    c = cena(REF_VOZ[8] + 0.3, "Partilha com o teu|amigo da posse", 8, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = REF_VOZ[8] - 0.4
    return v, cenas


MEMES = [
    {"modelo": "reacao", "topo": "O Stuttgart com 65% da bola:", "desenho": "placar:2–5",
     "baixo": "A posse de bola não marca golos, os remates marcam", "fala": "Eu tinha a bola. Eles tinham os golos.",
     "legenda": "65% da bola e 5 golos sofridos 🤖⚽ #futebol #bundesliga #stuttgart #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Elversberg: 3 derrotas seguidas", "dir": "Elversberg ao intervalo",
     "desenho_esq": "zero", "desenho_dir": "placar:3–0",
     "baixo": "O Agente Claudio dava só 28% ao Elversberg. Apanhado de surpresa",
     "legenda": "Do zero ao 3-0 ao intervalo 📈🤖 #bundesliga #elversberg #agenteclaudio +18"},
]
