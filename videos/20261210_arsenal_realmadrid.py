"""Arsenal 2-4 Real Madrid (Liga dos Campeões, fase de liga, Emirates, quarta 9 dez 2026, 20h00). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py).

Fontes (verificadas a 10 dez 2026):
- ESPN (summary 401915367): 2' Mbappé (pé direito, lado esquerdo da área, ângulo superior direito, assist. Diomande);
  4' Diomande (pé direito, centro da área, canto inferior direito, assist. Camavinga); 13' Ødegaard (pé esquerdo,
  assist. Lewis-Skelly); 19' Mbappé (pé esquerdo, centro da área, canto inferior esquerdo); 38' Gyökeres (cabeça,
  assist. Rice); 45+3' Bellingham (de muito perto, assist. Huijsen). 4-2 ao intervalo, 0 golos na 2.ª parte.
  Ao intervalo saem Lewis-Skelly (entra Bruno Guimarães) e Konsa (entra Saliba). Remates 17-11, à baliza 3-6, cantos
  9-4, posse 50-50. Onzes e números das camisolas do ESPN.
- Sky Sports (reportagem): Mbappé deixa Konsa para trás no 2.º golo; Gyökeres cabeceia um canto do Rice; Bellingham
  marca num canto. ESPN/NBC/Madridista: primeiro clube da história da Champions a perder por 2-0 nos primeiros 4
  minutos em casa; Arteta: início "impossível de imaginar" (título do ESPN). Madrid 6 vitórias em 6.
- Fontes divergem no treinador do Real Madrid e em séries de resultados do Arsenal: não os uso na voz.
- Agente Claudio: sem cartão (previsão do jogo não conferida/publicada neste vídeo).
Cores: Real Madrid azul-violeta (ilustração); Arsenal a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_RMA = (85, 100, 185)

FALAS = [
    ("Dois a zero ao minuto quatro, no Emirates. Quatro a dois ao intervalo. O que aconteceu ao Arsenal?",
     "2-0 ao minuto 4, no Emirates. 4-2 ao intervalo. O que aconteceu ao Arsenal?"),
    ("O Real Madrid chegava com seis vitórias em seis. O Arsenal, ainda sem perder na Champions.",
     "O Real Madrid chegava com 6 vitórias em 6. O Arsenal, ainda sem perder na Champions."),
    ("Aos dois minutos, o Diomandê serve o Embapé, que remata ao ângulo. Aos quatro, o Camavinga abre para o "
     "Diomandê. Zero a dois.",
     "Aos 2', o Diomande serve o Mbappé, que remata ao ângulo. Aos 4', o Camavinga abre para o Diomande. 0-2."),
    ("Aos treze, o Ódegor reduz. Mas aos dezanove o Embapé arranca, vira para dentro e marca outra vez. Um a três.",
     "Aos 13', o Ødegaard reduz. Mas aos 19' o Mbappé arranca, vira para dentro e marca outra vez. 1-3."),
    ("Aos trinta e oito, o Iókeres cabeceia um canto do Rais. Dois a três. Mas ainda antes do intervalo, o "
     "Béllingam responde, de muito perto. Quatro a dois.",
     "Aos 38', o Gyökeres cabeceia um canto do Rice. 2-3. Mas ainda antes do intervalo, o Bellingham responde, de "
     "muito perto. 4-2."),
    ("A segunda parte foi outro jogo: ninguém marcou. O Arsenal acabou com dezassete remates, mas só três à "
     "baliza. O Madrid, onze remates, seis à baliza.",
     "A 2.ª parte foi outro jogo: ninguém marcou. O Arsenal acabou com 17 remates, mas só 3 à baliza. O Madrid, 11 "
     "remates, 6 à baliza."),
    ("O Artéta falou num início impossível de imaginar. É o primeiro "
     "clube da Champions a perder por dois a zero nos quatro primeiros minutos em casa.",
     "O Arteta falou num início impossível de imaginar. É o 1.º "
     "clube da Champions a perder por 2-0 nos 4 primeiros minutos em casa."),
    ("Partilha com o teu amigo gunner que só se sentou aos cinco minutos e já estava a perder por dois a zero. As "
     "previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo gunner que só se sentou aos 5 minutos e já estava a perder por 2-0. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.7, 5.3, 7.2, 6.2, 8.6, 8.4, 8.2, 9.7]

# ------------------------------------------------------------------ onzes (Real Madrid ataca para cima)
RMA = {"courtois": ("Courtois", 1, (0.50, 0.95)), "huijsen": ("Huijsen", 4, (0.38, 0.84)),
       "konate": ("Konaté", 16, (0.62, 0.84)), "cucurella": ("Cucurella", 17, (0.14, 0.80)),
       "valverde": ("Valverde", 8, (0.86, 0.80)), "camavinga": ("Camavinga", 6, (0.40, 0.70)),
       "tchouameni": ("Tchouaméni", 14, (0.60, 0.70)), "bellingham": ("Bellingham", 5, (0.50, 0.60)),
       "diomande": ("Diomande", 25, (0.20, 0.50)), "guler": ("Güler", 15, (0.80, 0.50)),
       "mbappe": ("Mbappé", 10, (0.50, 0.44))}
ARS = {"raya": ("Raya", 1, (0.50, 0.05)), "timber": ("Timber", 12, (0.14, 0.20)),
       "gabriel": ("Gabriel", 6, (0.38, 0.16)), "konsa": ("Konsa", 15, (0.62, 0.16)),
       "hincapie": ("Hincapié", 5, (0.86, 0.20)), "rice": ("Rice", 41, (0.40, 0.29)),
       "lewis": ("Lewis-Skelly", 49, (0.60, 0.29)), "tzolis": ("Tzolis", 17, (0.20, 0.38)),
       "odegaard": ("Ødegaard", 8, (0.50, 0.36)), "madueke": ("Madueke", 20, (0.80, 0.38)),
       "gyokeres": ("Gyökeres", 14, (0.50, 0.48))}
SUBS = {"lewis": ("Bruno Guimarães", 39), "konsa": ("Saliba", 2)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", RMA), ("b", ARS)):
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
    pilula(d, W / 2, 760, "ARSENAL EM CASA", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "0–2 AOS 4'", f1, "coral", int(255 * k))
    k = suave((t - T(3.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–4", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "AO INTERVALO", f1, "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Arsenal", "Real Madrid", 17, 11, AZUL_RMA, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 820, "Arsenal", "Real Madrid", 3, 6, AZUL_RMA, suave((t - T(2.4)) / 0.3), rotulo="À baliza")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "2.ª PARTE: 0–0", fonte(PRETO, 60), "coral", int(255 * k))
        pilula(q.d, W / 2, 1190, "NINGUÉM MARCOU", fonte(SANS_B, 36), "escuro", int(255 * k))


def recorde(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    k = suave((t - T(0.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 800, "1.º A PERDER POR 2–0", fonte(PRETO, 54), "coral", int(255 * k))
        pilula(q.d, W / 2, 920, "NOS 4 PRIMEIROS MINUTOS EM CASA", fonte(SANS_B, 36), "escuro", int(255 * k))
        pilula(q.d, W / 2, 1100, "ARTETA: «IMPOSSÍVEL DE IMAGINAR»", fonte(SANS_B, 34), "creme", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "5' · NO SOFÁ", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "0–2 JÁ", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas
def construir():
    v = VideoV2("Arsenal", "Real Madrid", abrev=("ARS", "RMA"), cor_a=AZUL_RMA, cor_b=CREME,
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
    c = cena(6.4, "O que aconteceu|ao Arsenal?", 0, jogadores(), vista="cheio", placar="2–4", minuto="45+3'",
             sobreposicao=gancho)
    c.t_capa = 6.0

    # 1. contexto
    cena(5.4, "O contexto|do jogo", 1, jogadores(mostrar={"mbappe", "gyokeres"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Madrid · 6 em 6", "estilo": "coral",
                  "t0": T(0.5), "t1": 5.4},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Arsenal · sem derrotas na Champions",
                  "estilo": "escuro", "t0": T(1.8), "t1": 5.4}])

    # 2. 2' e 4': dois golos em dois minutos (vista do ataque do Madrid)
    pos = {"raya": (0.5, 0.03), "timber": (0.16, 0.12), "gabriel": (0.40, 0.10), "konsa": (0.60, 0.10),
           "hincapie": (0.84, 0.12), "rice": (0.42, 0.24), "lewis": (0.60, 0.24), "tzolis": (0.24, 0.32),
           "odegaard": (0.50, 0.30), "madueke": (0.78, 0.32), "gyokeres": (0.50, 0.42),
           "courtois": (0.5, 0.95), "huijsen": (0.40, 0.62), "konate": (0.60, 0.62), "cucurella": (0.16, 0.52),
           "valverde": (0.84, 0.52), "camavinga": (0.44, 0.40), "tchouameni": (0.58, 0.46),
           "bellingham": (0.50, 0.36), "diomande": (0.22, 0.34), "guler": (0.78, 0.34), "mbappe": (0.50, 0.30)}
    mov = {"mbappe": vai((0.50, 0.30), (0.30, 0.13), T(0.5), T(1.3), 99),
           "diomande": vai((0.22, 0.34), (0.48, 0.14), T(3.6), T(4.4), 99)}
    bola = [(0, 0.22, 0.34), (T(0.5), 0.22, 0.34), (T(1.2), 0.30, 0.13), (T(1.5), 0.30, 0.13), (T(1.9), 0.56, 0.0),
            (T(2.3), 0.50, 0.50), (T(3.0), 0.44, 0.40), (T(3.6), 0.44, 0.40), (T(4.2), 0.48, 0.14),
            (T(4.5), 0.48, 0.14), (T(4.8), 0.54, 0.0)]
    c = cena(7.4, "2' e 4' · Dois golos|em dois minutos", 2,
             jogadores(pos, mov, mostrar={"mbappe", "diomande", "camavinga"}), vista="cheio_ataque",
             placar="0–0", minuto="2'", bola=bola,
             formas=[{"tipo": "cone", "de": (0.30, 0.13), "t0": T(1.5), "t1": T(2.0)},
                     {"tipo": "cone", "de": (0.48, 0.14), "t0": T(4.5), "t1": T(4.9)}],
             setas=[{"pts": [(0.22, 0.34), (0.30, 0.13)], "t0": T(0.5), "t1": T(1.2), "tipo": "passe", "n": 1},
                    {"pts": [(0.30, 0.13), (0.56, 0.0)], "t0": T(1.5), "t1": T(1.9), "tipo": "remate"},
                    {"pts": [(0.44, 0.40), (0.48, 0.14)], "t0": T(3.6), "t1": T(4.2), "tipo": "passe", "n": 1},
                    {"pts": [(0.48, 0.14), (0.54, 0.0)], "t0": T(4.5), "t1": T(4.8), "tipo": "remate"}],
             destaques=[("mbappe", T(1.2), 3.4), ("diomande", T(4.2), 7.4)])
    c.golos = [(T(1.95), "0–1", "Mbappé"), (T(4.85), "0–2", "Diomande")]
    c.golo = c.golos[0]

    # 3. 13' Ødegaard reduz, 19' Mbappé (vista do ataque do Madrid)
    pos2 = dict(pos)
    pos2.update({"mbappe": (0.50, 0.34), "diomande": (0.24, 0.30)})
    mov = {"odegaard": vai((0.50, 0.30), (0.50, 0.15), T(0.5), T(1.3), 99),
           "mbappe": vai((0.50, 0.34), (0.46, 0.14), T(4.0), T(5.2), 99)}
    bola = [(0, 0.60, 0.24), (T(0.5), 0.60, 0.24), (T(1.3), 0.50, 0.15), (T(1.6), 0.50, 0.15), (T(1.9), 0.50, 0.0),
            (T(2.2), 0.50, 0.50), (T(4.0), 0.50, 0.34), (T(5.2), 0.46, 0.14), (T(5.5), 0.46, 0.14), (T(5.8), 0.42, 0.0)]
    c = cena(7.0, "13' e 19' · A resposta|durou 6 minutos", 3,
             jogadores(pos2, mov, mostrar={"odegaard", "mbappe"}), vista="cheio_ataque", placar="0–2", minuto="13'",
             bola=bola,
             setas=[{"pts": [(0.60, 0.24), (0.50, 0.15)], "t0": T(0.5), "t1": T(1.3), "tipo": "passe", "n": 1},
                    {"pts": [(0.50, 0.15), (0.50, 0.0)], "t0": T(1.6), "t1": T(1.9), "tipo": "remate"},
                    {"pts": [(0.50, 0.34), (0.46, 0.14)], "t0": T(4.0), "t1": T(5.2), "tipo": "passe", "n": 1},
                    {"pts": [(0.46, 0.14), (0.42, 0.0)], "t0": T(5.5), "t1": T(5.8), "tipo": "remate"}],
             destaques=[("odegaard", T(1.3), 3.0), ("mbappe", T(5.0), 7.0)])
    c.golos = [(T(1.95), "1–2", "Ødegaard"), (T(5.85), "1–3", "Mbappé")]
    c.golo = c.golos[0]

    # 4. 38' Gyökeres de cabeça, 45+3' Bellingham
    mov = {"gyokeres": vai((0.50, 0.44), (0.56, 0.10), T(0.5), T(1.4), 99),
           "bellingham": vai((0.50, 0.36), (0.50, 0.06), T(4.2), T(5.2), 99)}
    bola = [(0, 0.98, 0.0), (T(0.3), 0.98, 0.0), (T(1.4), 0.56, 0.10), (T(1.6), 0.56, 0.10), (T(1.9), 0.52, 0.0),
            (T(2.2), 0.50, 0.50), (T(4.0), 0.60, 0.14), (T(4.6), 0.60, 0.14), (T(5.2), 0.50, 0.06), (T(5.6), 0.50, 0.0)]
    c = cena(7.6, "38' e 45+3' · Cabeça|e resposta", 4,
             jogadores(None, mov, mostrar={"gyokeres", "bellingham"}), vista="cheio_ataque", placar="1–3",
             minuto="38'", bola=bola,
             formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "canto do Rice", "estilo": "coral",
                      "t0": T(0.4), "t1": T(2.0)}],
             setas=[{"pts": [(0.98, 0.0), (0.56, 0.10)], "t0": T(0.3), "t1": T(1.4), "tipo": "passe", "n": 1},
                    {"pts": [(0.56, 0.10), (0.52, 0.0)], "t0": T(1.6), "t1": T(1.9), "tipo": "remate"},
                    {"pts": [(0.60, 0.14), (0.50, 0.06)], "t0": T(4.0), "t1": T(5.2), "tipo": "passe", "n": 1}],
             destaques=[("gyokeres", T(1.4), 3.0), ("bellingham", T(5.0), 7.6)])
    c.golos = [(T(1.95), "2–3", "Gyökeres"), (T(5.65), "2–4", "Bellingham")]
    c.golo = c.golos[0]

    # 5. números da 2.ª parte e do jogo
    cena(7.8, "Mais remates,|menos golos", 5, jogadores(subs=True), vista="cheio", placar="2–4", minuto="FIM",
         sobreposicao=numeros)

    # 6. recorde e cantos
    cena(8.2, "Um início|sem precedentes", 6, jogadores(subs=True), vista="cheio", placar="2–4", minuto="FIM",
         sobreposicao=recorde)

    # 7. partilha
    c = cena(9.8, "Partilha com o teu|amigo gunner", 7, jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = 9.4
    return v, cenas


TIPO = "jogo"
TEMA = "Arsenal 2-4 Real Madrid: 0-2 aos 4 minutos, 2-4 ao intervalo e nenhum golo na 2.ª parte"
MATCH_ID = "20261209-UCL-arsenal-realmadrid"
HORA = "12:30"
POSTS = {
    "tiktok": "Arsenal em casa: 0-2 aos 4 minutos e 2-4 ao intervalo… e depois nenhum golo 👀 O que aconteceu? "
              "#futebol #agenteclaudio #championsleague #arsenal #realmadrid",
    "instagram": "Arsenal 2-4 Real Madrid: o Mbappé marcou aos 2' e aos 19', o Diomande aos 4' e o Bellingham aos "
                 "45+3'. O Arsenal reduziu com Ødegaard e Gyökeres, teve 17 remates e 9 cantos, mas ninguém marcou na "
                 "2.ª parte. O Madrid tem 6 vitórias em 6 🤖 #championsleague #arsenal #realmadrid #agenteclaudio "
                 "#futebol +18",
    "youtube": {"titulo": "Arsenal 2-4 Real Madrid: 6 golos na 1.ª parte #shorts",
                "descricao": "0-2 aos 4 minutos, 2-4 ao intervalo e nada na 2.ª parte. Os golos no quadro tático "
                             "do Agente Claudio. #championsleague #arsenal #realmadrid #shorts"},
    "x": "Arsenal 2-4 Real Madrid: 6 golos na 1.ª parte, 0 na 2.ª. O Arsenal teve 17 remates… e perdeu por 2-0 "
         "nos primeiros 4 minutos em casa, algo inédito na Champions 🤖 #championsleague #arsenal",
}




MEMES = [
    {"modelo": "expectativa", "esq": "Quem chegou aos 5 minutos", "dir": "O que viu ao chegar",
     "desenho_esq": "relogio:5", "desenho_dir": "placar:0–2",
     "baixo": "No Emirates, o jogo começou cedo",
     "fala": "Foi só ir buscar uma bebida.",
     "legenda": "Quem se atrasou 5 minutos perdeu meio jogo 😅🤖 Arsenal 2-4 Real Madrid explicado no vídeo. "
                "#championsleague #arsenal #realmadrid #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "17 remates, 9 cantos e 50% de posse:", "desenho": "bola",
     "baixo": "O Arsenal: «A bola era nossa, só faltou ela entrar»",
     "fala": "A estatística pediu golos. A bola não ouviu.",
     "legenda": "Muito jogo, pouco golo na 2.ª parte 🤖⚽ #championsleague #arsenal #agenteclaudio +18"},
]
