"""Gil Vicente 0-4 Sporting (Liga Portugal, 14.ª jornada, Barcelos, 12 dez 2026, 20h30). Formato V2.

Fontes (verificadas a 12 dez 2026, à noite):
- ESPN (summary 401885372): 0-0 ao intervalo; ao intervalo Zalazar entra para o lugar de João Simões (que tinha
  amarelo aos 45'); 49' Zalazar, livre direto, pé direito, canto inferior direito; 57' grande penalidade defendida
  pelo Kaique a Murilo (pé esquerdo, canto inferior esquerdo); 68' Gonçalo Inácio, de muito perto, assist.
  Felicíssimo após lance de bola parada (golo confirmado pelo VAR); 73' Zalazar, pé direito, centro da área,
  assist. Andersen (passe em profundidade); 77' Zalazar, pé esquerdo, assist. Maxi Araújo (confirmado pelo VAR).
  Remates 15-8 para o Sporting, à baliza 11-2, posse 66-34, cantos 6-1. Onzes e números das camisolas do ESPN.
- Sapo (crónica): mesmos golos e minutos; grande penalidade aos 57'; treinadores Luís Pinto (Gil) e Paulo
  Fonseca (Sporting); Sporting 30 pontos, 3.º, atrás do Porto (37) e do Benfica (34); Gil 21 pontos.
- Pesquisa (Maisfutebol, CNN Portugal, zerozero, Record, O Jogo; só os resumos): confirmam o hat-trick e o
  resultado; o Record chama-lhe "primeiro hat-trick na carreira" (só a legenda de um vídeo: a voz diz "o primeiro
  da carreira, segundo o Record").
- DIVERGÊNCIAS: a CNN dá a grande penalidade aos 55' e o 3.º golo aos 79'; o ESPN e o Sapo dão 57' e 77': segui
  o ESPN/Sapo. Inácio aos 68' (ESPN/Sapo) ou 71' (outra fonte): segui os 68'. Uma fonte troca o treinador do
  Sporting: ignorada (Sapo e ESPN dão Paulo Fonseca). Não consegui abrir Maisfutebol, zerozero nem O Jogo (403).
- Agente Claudio: previsão antes do jogo 53% Sporting (acertou); sem dica do canal neste jogo.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE_SCP = (20, 130, 75)

# Sporting "a" ataca para cima; Gil "b" em baixo da vista inicial (cima no campo cheio)
SCP = {"kaique": ("Kaique", 30, (0.50, 0.95)), "maxi": ("Maxi Araújo", 20, (0.15, 0.80)),
       "inacio": ("Inácio", 25, (0.38, 0.84)), "felic": ("Felicíssimo", 73, (0.62, 0.84)),
       "fresneda": ("Fresneda", 22, (0.85, 0.80)), "altimira": ("Altimira", 5, (0.50, 0.70)),
       "andersen": ("Andersen", 4, (0.34, 0.62)), "simoes": ("João Simões", 8, (0.66, 0.62)),
       "flavio": ("Flávio Gonçalves", 58, (0.20, 0.47)), "suarez": ("Suárez", 97, (0.50, 0.44)),
       "catamo": ("Catamo", 10, (0.80, 0.47))}
GIL = {"lucao": ("Lucão", 30, (0.50, 0.05)), "esgaio": ("Esgaio", 47, (0.15, 0.18)),
       "buatu": ("Buatu", 39, (0.38, 0.15)), "espigares": ("Espigares", 3, (0.62, 0.15)),
       "moreira": ("David Moreira", 45, (0.85, 0.18)), "zecarlos": ("Zé Carlos", 6, (0.50, 0.30)),
       "prioste": ("Prioste", 86, (0.30, 0.32)), "santi": ("Santi García", 10, (0.70, 0.32)),
       "gilm": ("Gil Martins", 20, (0.22, 0.47)), "kaba": ("Kaba", 99, (0.50, 0.48)),
       "murilo": ("Murilo", 77, (0.80, 0.47))}
SUBS = {"simoes": ("Zalazar", 17), "flavio": ("Flávio Gonçalves", 58)}  # só o Zalazar interessa


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SCP), ("b", GIL)):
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


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "0–0 AO INTERVALO", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "0–4 NO FIM", f1, "coral", int(255 * k))
    k = suave((t - T(3.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "UM SUPLENTE · 3 GOLOS", fonte(PRETO, 56), "creme", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUEM FOI?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "BARCELOS · 0–0 · 45'", fonte(PRETO, 60), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "SAI JOÃO SIMÕES", fonte(PRETO, 56), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "ENTRA ZALAZAR", fonte(PRETO, 70), "coral", int(255 * k), pad=50)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1220, "PAULO FONSECA MEXE AO INTERVALO", fonte(SANS_B, 34), "escuro", int(255 * k))


def cartao_zalazar(v, q, t):
    cartao(q, 210, 1080, "Zalazar", "Entrou ao intervalo", "17", VERDE_SCP,
           suave((t - T(0.5)) / 0.25) * suave((T(4.4) - t) / 0.25))


def kaique_cartao(v, q, t):
    cartao(q, 210, 1080, "Kaique", "Guarda-redes", "30", VERDE_SCP, suave((t - T(3.7)) / 0.25))


def hat(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    for i, (txt, tt) in enumerate((("49' · LIVRE", 0.2), ("73' · ANDERSEN", 0.9), ("77' · MAXI ARAÚJO", 1.6))):
        k = suave((t - T(tt)) / 0.2)
        if k > 0:
            pilula(d, W / 2, 680 + i * 130, txt, fonte(PRETO, 56), "creme", int(255 * k), pad=40)
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1110, "HAT-TRICK", fonte(PRETO, 90), "coral", int(255 * k), pad=60)
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1260, "O 1.º DA CARREIRA (RECORD)", fonte(SANS_B, 34), "escuro", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Gil Vicente", "Sporting", 8, 15, VERDE_SCP, suave((t - T(1.5)) / 0.3), rotulo="Remates")
    barra(q, 860, "Gil Vicente", "Sporting", 2, 11, VERDE_SCP, suave((t - T(2.5)) / 0.3), rotulo="À baliza")
    barra(q, 1080, "Gil Vicente", "Sporting", 34, 66, VERDE_SCP, suave((t - T(3.4)) / 0.3), suf="%", rotulo="Posse")
    k = suave((t - T(7.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1290, "AGENTE CLAUDIO: 53% SPORTING ✓", fonte(PRETO, 40), "coral", int(255 * k))


def partilha(v, q, t):
    fundo(q, 300, 1500, 150)
    d = q.d
    if PFP.exists():
        k = suave((t - 0.05) / 0.3)
        r = int(150 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        im.putalpha(m)
        q.im.paste(im, (int(W / 2 - r), int(760 - r)), im)
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "45' · 0–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "77' · 0–4", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Zero a zero ao intervalo. Zero a quatro no fim. O que mudou? Um suplente que fez três golos.",
     "0-0 ao intervalo. 0-4 no fim. O que mudou? Um suplente que fez 3 golos."),
    ("Em Barcelos, o Sporting não passava do zero a zero na primeira parte. Ao intervalo, o Paulo Fonseca tira o João "
     "Simões e mete o Zalazar.",
     "Em Barcelos, o Sporting não passava do 0-0 à primeira parte. Ao intervalo, o Paulo Fonseca tira o João "
     "Simões e mete o Zalazar."),
    ("Aos quarenta e nove, livre direto, pé direito, ao canto. Zero a um. Quatro minutos de jogo.",
     "Aos 49', livre direto, pé direito, ao canto. 0-1. Quatro minutos de jogo."),
    ("Aos cinquenta e sete, grande penalidade para o Gil. O Murilo remata, mas o Cáique defende. Era o "
     "empate.",
     "Aos 57', grande penalidade para o Gil. O Murilo remata, mas o Kaique defende. Era o empate."),
    ("Aos sessenta e oito, o Inácio faz o dois. Aos setenta e três, o Andérsen solta o Zalazar: três a zero.",
     "Aos 68', o Inácio faz o 2-0. Aos 73', o Andersen solta o Zalazar: 3-0."),
    ("E aos setenta e sete, o Maxi Araújo serve outra vez. Zalazar, de pé esquerdo: hat-trick, o primeiro da "
     "carreira, diz o Record. Em vinte e oito minutos.",
     "E aos 77', o Maxi Araújo serve outra vez. Zalazar, de pé esquerdo: hat-trick, o 1.º da carreira, diz o "
     "Record. Em 28 minutos."),
    ("Os números não enganam: quinze remates, onze à baliza e sessenta e seis por cento da bola. O Gil teve "
     "dois à baliza. E o Agente Claudio tinha dado cinquenta e três por cento ao Sporting.",
     "Os números não enganam: 15 remates, 11 à baliza e 66% da bola. O Gil teve 2 à baliza. E o Agente Claudio "
     "tinha dado 53% ao Sporting."),
    ("Partilha com o teu amigo sportinguista que ao intervalo já estava a ver o telemóvel… e depois "
     "esqueceu-se de o pousar. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que ao intervalo já estava a ver o telemóvel… e depois "
     "esqueceu-se de o pousar. As previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.36, 7.78, 5.30, 6.02, 5.91, 8.61, 10.53, 9.49]


def construir():
    v = VideoV2("Gil Vicente", "Sporting", abrev=("GIL", "SCP"), cor_a=VERDE_SCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sapo, Record e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(6.0, "Entrou ao intervalo|e fez três", 0, jogadores(subs=True), vista="cheio",
             placar="0–4", minuto="FIM", sobreposicao=gancho)
    c.t_capa = 5.7

    # 1. o intervalo
    cena(8.2, "O 0-0 e a|troca de Fonseca", 1, jogadores(mostrar={"simoes"}), vista="cheio", placar="0–0",
         minuto="45'", sobreposicao=contexto)

    # 2. 49': livre direto de Zalazar (vista do ataque)
    pos = {"kaique": (0.5, 0.95), "inacio": (0.40, 0.55), "felic": (0.60, 0.55), "simoes": (0.34, 0.20),
           "altimira": (0.50, 0.40), "andersen": (0.30, 0.45), "suarez": (0.50, 0.32), "catamo": (0.78, 0.30),
           "flavio": (0.22, 0.30), "maxi": (0.12, 0.50), "fresneda": (0.88, 0.50),
           "lucao": (0.52, 0.03), "buatu": (0.44, 0.10), "espigares": (0.56, 0.10), "esgaio": (0.34, 0.11),
           "moreira": (0.66, 0.11), "zecarlos": (0.50, 0.17), "prioste": (0.40, 0.22), "santi": (0.60, 0.22),
           "gilm": (0.28, 0.30), "kaba": (0.50, 0.36), "murilo": (0.72, 0.30)}
    bola = [(0, 0.34, 0.20), (T(1.6), 0.34, 0.20), (T(2.4), 0.545, 0.0)]
    cena(5.8, "49' · Livre|direto", 2, jogadores(pos, None, mostrar={"simoes"}, subs=True), vista="cheio_ataque",
         placar="0–0", minuto="49'", golo=(T(2.45), "0–1", "Zalazar"), bola=bola,
         sobreposicao=cartao_zalazar,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.10, "texto": "livre · pé direito", "estilo": "coral",
                  "t0": T(0.8), "t1": T(2.6)},
                 {"tipo": "cone", "de": (0.34, 0.20), "t0": T(1.8), "t1": T(2.6)}],
         setas=[{"pts": [(0.34, 0.20), (0.545, 0.0)], "t0": T(1.6), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("simoes", T(0.6), 5.5)])

    # 3. 57': grande penalidade defendida (vista da defesa do Sporting)
    pos = {"kaique": (0.5, 0.97), "inacio": (0.40, 0.88), "felic": (0.60, 0.88), "maxi": (0.22, 0.86),
           "fresneda": (0.78, 0.86), "altimira": (0.50, 0.78), "andersen": (0.34, 0.76), "simoes": (0.66, 0.76),
           "flavio": (0.20, 0.64), "suarez": (0.50, 0.64), "catamo": (0.80, 0.64),
           "murilo": (0.50, 0.77), "kaba": (0.40, 0.80), "gilm": (0.60, 0.80), "zecarlos": (0.50, 0.70),
           "prioste": (0.30, 0.72), "santi": (0.70, 0.72), "espigares": (0.50, 0.55), "buatu": (0.40, 0.52),
           "esgaio": (0.20, 0.52), "moreira": (0.80, 0.52), "lucao": (0.5, 0.20)}
    mov = {"kaique": [(0, 0.5, 0.97), (T(3.7), 0.5, 0.97), (T(4.1), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.50, 0.77), (T(3.7), 0.50, 0.77), (T(4.1), 0.455, 0.985), (99, 0.455, 0.985)]
    cena(6.6, "57' · A grande|penalidade", 3, jogadores(pos, mov, mostrar={"murilo", "kaique"}, subs=True,
                                                         fora=()), vista="cheio_defesa",
         placar="0–1", minuto="57'", bola=bola, sobreposicao=kaique_cartao,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Grande penalidade · Murilo", "estilo": "escuro",
                  "t0": T(0.8), "t1": T(3.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Defendida!", "estilo": "coral",
                  "t0": T(4.2), "t1": 6.6}],
         setas=[{"pts": [(0.50, 0.77), (0.455, 0.985)], "t0": T(3.7), "t1": T(4.1), "tipo": "remate"}],
         destaques=[("kaique", T(4.1), 6.6)])

    # 4. 68' Inácio (bola parada) e 73' Zalazar (passe de Andersen)
    pos = {"kaique": (0.5, 0.95), "inacio": (0.42, 0.15), "felic": (0.60, 0.22), "maxi": (0.14, 0.50),
           "fresneda": (0.86, 0.50), "altimira": (0.50, 0.50), "andersen": (0.30, 0.45), "simoes": (0.62, 0.20),
           "flavio": (0.22, 0.28), "suarez": (0.50, 0.30), "catamo": (0.78, 0.30),
           "lucao": (0.50, 0.03), "buatu": (0.44, 0.10), "espigares": (0.56, 0.10), "esgaio": (0.34, 0.11),
           "moreira": (0.66, 0.11), "zecarlos": (0.50, 0.17), "prioste": (0.40, 0.22), "santi": (0.60, 0.24),
           "gilm": (0.28, 0.32), "kaba": (0.50, 0.38), "murilo": (0.72, 0.32)}
    bola = [(0, 0.60, 0.22), (T(0.5), 0.60, 0.22), (T(1.1), 0.42, 0.10), (T(1.4), 0.42, 0.10), (T(1.85), 0.50, 0.0),
            (T(2.8), 0.30, 0.45), (T(3.6), 0.30, 0.45), (T(4.4), 0.52, 0.20), (T(4.6), 0.52, 0.20),
            (T(5.0), 0.455, 0.0)]
    mov = {"andersen": vai((0.30, 0.45), (0.30, 0.45), T(2.8), T(3.6), 99),
           "simoes": vai((0.62, 0.20), (0.52, 0.20), T(3.6), T(4.4), 99)}
    cena(6.8, "68' e 73' · Dois|em cinco minutos", 4, jogadores(pos, mov, mostrar={"inacio", "simoes"}, subs=True),
         vista="cheio_ataque", placar="0–1", minuto="68'",
         golo=(T(1.9), "0–2", "Inácio"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.10, "texto": "bola parada", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.2)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.58, "texto": "73' · passe em profundidade", "estilo": "coral",
                  "t0": T(3.0), "t1": 6.8}],
         setas=[{"pts": [(0.60, 0.22), (0.42, 0.10)], "t0": T(0.5), "t1": T(1.1), "tipo": "passe", "n": 1},
                {"pts": [(0.30, 0.45), (0.52, 0.20)], "t0": T(3.6), "t1": T(4.4), "tipo": "passe", "n": 2},
                {"pts": [(0.52, 0.20), (0.455, 0.0)], "t0": T(4.6), "t1": T(5.0), "tipo": "remate"}],
         destaques=[("simoes", T(4.3), 6.8)])

    # 5. 77' Zalazar fecha o hat-trick (lista dos três)
    cena(9.0, "77' · O hat-trick|do suplente", 5, jogadores(subs=True, mostrar={"simoes"}), vista="cheio",
         placar="0–3", minuto="77'", sobreposicao=hat)

    # 6. os números
    cena(11.0, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="0–4",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha
    c = cena(9.9, "Partilha com o teu|amigo sportinguista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 9.5
    return v, cenas


TIPO = "jogo"
TEMA = "Gil Vicente 0-4 Sporting: 0-0 ao intervalo e um suplente com hat-trick"
MATCH_ID = "20261212-P1-gilvicente-splisbon"
HORA = "12:30"
POSTS = {
    "tiktok": "0-0 ao intervalo, 0-4 no fim… e um suplente com três golos 🔥 Quem foi? "
              "#futebol #agenteclaudio #sporting #ligaportugal #zalazar",
    "instagram": "Gil Vicente 0-4 Sporting: 0-0 ao intervalo e Zalazar entra, marca aos 49', 73' e 77'. Pelo meio, "
                 "o Kaique defendeu uma grande penalidade ao Murilo. O Agente Claudio tinha dado 53% ao Sporting. "
                 "Partilha com o teu amigo sportinguista! #sporting #ligaportugal #gilvicente #agenteclaudio +18",
    "youtube": {"titulo": "Gil Vicente 0-4 Sporting: o suplente do hat-trick #shorts",
                "descricao": "0-0 ao intervalo e 0-4 no fim: Zalazar entrou, marcou três e o Kaique defendeu uma "
                             "grande penalidade. A análise no quadro tático.\n#sporting #ligaportugal #agenteclaudio"},
    "x": "Gil Vicente 0-4 Sporting: 0-0 ao intervalo, Zalazar entra e faz hat-trick (49', 73', 77'); o Kaique "
         "defendeu uma grande penalidade ao Murilo. 53% do Agente Claudio para o Sporting acertou. "
         "#sporting #ligaportugal",
}


def _desenho_telemovel(d, caixa):
    """Telemóvel gigante com 'ZZZ' no 0-0 (o adepto ao intervalo)."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 90, cy - 150, cx + 90, cy + 150), radius=26, fill=(34, 33, 31), outline=CREME, width=8)
    d.rounded_rectangle((cx - 72, cy - 120, cx + 72, cy + 110), radius=10, fill=CREME)
    d.text((cx, cy - 10), "0–0", font=fonte(PRETO, 64), fill=(34, 33, 31), anchor="mm")
    d.text((cx + 150, cy - 130), "zzz", font=fonte(PRETO, 60), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Sporting ao intervalo (0–0):", "desenho": _desenho_telemovel,
     "baixo": "Zalazar, aos 49': 'Já posso começar?'", "fala": "Quatro golos depois, já ninguém quer saber do 0-0.",
     "legenda": "0-0 ao intervalo, 0-4 no fim. A segunda parte pediu desculpa à primeira 🤖⚽ #sporting "
                "#ligaportugal #zalazar #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Ao intervalo", "dir": "No fim",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:0–4",
     "baixo": "53% Sporting ✓ · 3 golos do mesmo suplente",
     "legenda": "Quando o suplente decide que o jogo começa agora ⚡🤖 #sporting #ligaportugal #gilvicente "
                "#agenteclaudio +18"},
]
