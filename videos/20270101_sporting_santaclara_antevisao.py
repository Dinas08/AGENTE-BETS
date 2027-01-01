"""Antevisão Sporting–Santa Clara (Liga Portugal, 17.ª jornada, sábado 2 jan 2027, 20h30, Alvalade).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo; os 3 grandes não jogaram nas
últimas 36 h, por isso antevisão do jogo grande seguinte. Rotina de 1 jan 2027.

Fontes (verificadas a 1 jan 2027):
- ESPN (classificação, 16 jogos): Sporting 3.º, 33 pts (10V 3E 3D, 35 marcados, 19 sofridos); Santa Clara 4.º, 29 pts
  (8V 5E 3D, 25 marcados, 13 sofridos, a defesa menos batida da Liga, igual ao Porto).
- SAPO (1 jan, «Sporting prepara-se para o Santa Clara…»): Suárez falha o jogo (5.º amarelo na derrota 3-1 com o
  Benfica); plantel completo no último treino do ano; conferência de Paulo Fonseca na sexta, 12h30.
- A Bola (30 dez): Santa Clara, treinador Petit, 8 jogos sem sofrer em 16 (7 com Lucas França, 1 com Neneca); vitória
  daria 32 pts, a melhor primeira volta de sempre (31 em 2024/25).
- DIVERGÊNCIAS: um resultado de pesquisa dizia «sexta»; A Bola, SAPO e Dia de Jogo dizem sábado 2 jan (é sábado).
  Lesões no Santa Clara (Lucas Soares, Vinícius Lopes em dúvida, Dia de Jogo) não confirmadas: não uso. Sem onzes.
- Agente Claudio: Sporting 71% / empate 19% / Santa Clara 10%, golos esperados 2,2-0,8. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
VERDE_SCP = (0, 128, 70)
VERDE = (20, 130, 75)

SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
SCL = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(fam=True, fcp=True):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", SCP), (fam, "b", SCL)):
        if not ativo:
            continue
        for jid, xy in b_.items():
            out[eq + jid] = jogador("", eq, "", xy)
    return out


VI = 0.15


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def P(q, y, txt, f, estilo, t0, t, pad=44):
    k = suave((t - t0) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, y, txt, f, estilo, int(255 * k), pad=pad)


VI = 0.15


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def P(q, y, txt, f, estilo, t0, t, pad=44):
    k = suave((t - t0) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, y, txt, f, estilo, int(255 * k), pad=pad)


def gancho(v, q, t):
    pilula(q.d, W / 2, 760, "SPORTING SEM SUÁREZ", fonte(PRETO, 64), "escuro")  # já no frame 0
    P(q, 910, "SANTA CLARA: 8 JOGOS A ZERO", fonte(PRETO, 54), "coral", T(2.0), t, 46)
    P(q, 1090, "ALVALADE · SÁBADO", fonte(PRETO, 54), "creme", T(3.1), t, 40)
    P(q, 1260, "QUEM GANHA?", fonte(PRETO, 64), "coral", T(3.6), t)


def tabela(v, q, t):
    fundo(q, 560, 1330)
    P(q, 680, "SPORTING: 3.º · 33 PONTOS", fonte(PRETO, 60), "coral", 0.3, t, 46)
    P(q, 860, "SANTA CLARA: 4.º · 29", fonte(PRETO, 60), "creme", T(2.5), t, 40)
    P(q, 1040, "SÓ 4 PONTOS DE DIFERENÇA", fonte(PRETO, 54), "escuro", T(4.5), t, 40)
    P(q, 1200, "VITÓRIA = 32 · RECORDE", fonte(SANS_B, 38), "creme", T(6.4), t)


def sporting(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 35, 19, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Sporting na Liga")
    P(q, 860, "DERROTA 3-1 NA LUZ", fonte(PRETO, 54), "coral", T(2.9), t)
    P(q, 1010, "SUÁREZ · 5.º AMARELO", fonte(PRETO, 54), "escuro", T(4.5), t)
    P(q, 1160, "RESTO DO PLANTEL APTO", fonte(SANS_B, 38), "creme", T(7.3), t)


def santaclara(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 25, 13, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Santa Clara na Liga")
    P(q, 860, "DEFESA MENOS BATIDA", fonte(PRETO, 54), "coral", T(3.6), t)
    P(q, 1010, "8 JOGOS SEM SOFRER", fonte(PRETO, 54), "escuro", T(5.5), t)
    P(q, 1160, "TREINADOR: PETIT", fonte(SANS_B, 38), "creme", T(1.9), t)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Santa Clara", "Sporting", 10, 71, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    P(q, 790, "EMPATE 19%", fonte(PRETO, 44), "escuro", T(3.6), t, 40)
    barra(q, 960, "Santa Clara", "Sporting", 0.8, 2.2, CORAL, suave((t - T(6.2)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    P(q, 700, "A · SPORTING GANHA", fonte(PRETO, 68), "coral", T(2.6), t, 60)
    P(q, 900, "B · SANTA CLARA PONTUA", fonte(PRETO, 58), "creme", T(4.0), t, 60)
    k = suave((t - T(5.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        q.d.text((W / 2, 1250), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
                 fill=CREME_70 + (int(255 * k),), anchor="mm")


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
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · SÁBADO 20H30", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("O Sporting joga sem o Suárez contra a defesa menos batida da Liga. Quem ganha em Alvalade?",
     "O Sporting joga sem o Suárez contra a defesa menos batida da Liga. Quem ganha em Alvalade?"),
    ("O Sporting é terceiro, com trinta e três pontos. O Santa Clara é quarto, com vinte e nove. São só quatro "
     "pontos de diferença, e uma vitória dos açorianos dá-lhes a melhor primeira volta de sempre.",
     "O Sporting é 3.º, com 33 pontos. O Santa Clara é 4.º, com 29. São só 4 pontos de diferença, e uma vitória "
     "dos açorianos dá-lhes a melhor primeira volta de sempre."),
    ("O Sporting marcou trinta e cinco e sofreu dezanove. Vem de uma derrota por três a um na Luz, e o Suárez viu "
     "o quinto amarelo e está castigado. O resto do plantel treinou todo.",
     "O Sporting marcou 35 e sofreu 19. Vem de uma derrota por 3-1 na Luz, e o Suárez viu o 5.º amarelo e está "
     "castigado. O resto do plantel treinou todo."),
    ("Do outro lado, o Santa Clara do Petit sofreu só treze golos, a defesa menos batida da Liga, e em oito dos "
     "dezasseis jogos nem deixou marcar.",
     "Do outro lado, o Santa Clara de Petit sofreu só 13 golos, a defesa menos batida da Liga, e em 8 dos 16 jogos "
     "nem deixou marcar."),
    ("E os números? O Agente Claudio dá setenta e um por cento ao Sporting, dezanove ao empate e dez ao Santa "
     "Clara. Esperam-se dois golos para o Sporting e menos de um para os açorianos.",
     "E os números? O Agente Claudio dá 71% ao Sporting, 19% ao empate e 10% ao Santa Clara. Esperam-se 2 golos "
     "para o Sporting e menos de 1 para os açorianos."),
    ("Ganha o Sporting, ou o Santa Clara pontua? Comenta A, vitória do Sporting, ou B, Santa Clara pontua. As "
     "previsões estão na rede vizinha, link na bio.",
     "Ganha o Sporting, ou o Santa Clara pontua? Comenta A, vitória do Sporting, ou B, Santa Clara pontua. As "
     "previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo sportinguista que jura que o Sporting ganha na mesma sem o Suárez… e ainda não "
     "contou os jogos a zero dos açorianos.",
     "Partilha com o teu amigo sportinguista que jura que o Sporting ganha na mesma sem o Suárez… e ainda não "
     "contou os jogos a zero dos açorianos."),
]
REF_VOZ = [5.25, 11.08, 9.93, 8.0, 10.26, 8.5, 8.05]


def construir():
    v = VideoV2("Sporting", "Santa Clara", abrev=("SCP", "SCL"), cor_a=VERDE_SCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, SAPO, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Sem Suárez|contra a muralha", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="20H30", sobreposicao=gancho)
    c.t_capa = 5.2
    cena(REF_VOZ[1] + 0.3, "3.º contra|o 4.º", 1, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="3.º", sobreposicao=tabela)
    cena(REF_VOZ[2] + 0.3, "O Sporting|e o castigo", 2, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="33", sobreposicao=sporting)
    cena(REF_VOZ[3] + 0.3, "A defesa|dos Açores", 3, jogadores(fcp=False), vista="cheio", placar="0–0",
         minuto="29", sobreposicao=santaclara)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="20H30", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|Quem ganha", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="20H30", sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo sportinguista", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.4
    return v, cenas


TIPO = "antevisao"
TEMA = "Sporting vs Santa Clara: sem Suárez contra a defesa menos batida da Liga (Sporting 71%)"
MATCH_ID = "20270102-P1-splisbon-santaclara"
HORA = "20:00"
POSTS = {
    "tiktok": "O Sporting sem Suárez contra a defesa menos batida da Liga 👀 Sábado em Alvalade: quem ganha? "
              "#futebol #agenteclaudio #sporting #ligaportugal #futeboltiktok",
    "instagram": "Sporting vs Santa Clara (sábado, 20h30, Alvalade): Suárez castigado, o Santa Clara (4.º, 29 pts) "
                 "tem a defesa menos batida da Liga (13 golos) e 8 jogos sem sofrer. O Agente Claudio dá 71% ao "
                 "Sporting, 19% ao empate e 10% ao Santa Clara. A (Sporting ganha) ou B (Santa Clara pontua)? "
                 "#sporting #santaclara #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Sporting vs Santa Clara: sem Suárez em Alvalade #shorts",
                "descricao": "Suárez castigado, a defesa menos batida da Liga e a previsão do Agente Claudio "
                             "para o jogo de sábado.\n#sporting #santaclara #ligaportugal #agenteclaudio"},
    "x": "Sporting vs Santa Clara (sábado, 20h30): Suárez castigado, e o Santa Clara tem a defesa menos batida da "
         "Liga. Agente Claudio: 71% Sporting, 19% empate, 10% Santa Clara. A ou B? #sporting #ligaportugal",
}

MEMES = [
    {"modelo": "reacao", "topo": "A defesa do Santa Clara a ver o Sporting chegar:", "desenho": "parede",
     "baixo": "8 jogos sem sofrer em 16.", "fala": "Eu dou 71% ao Sporting. A parede dá 0 golos… por enquanto.",
     "legenda": "Quando a muralha dos Açores vai a Alvalade 🤖⚽ #sporting #santaclara #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O Sporting sem Suárez", "dir": "A defesa menos batida da Liga",
     "desenho_esq": "bola", "desenho_dir": "parede",
     "baixo": "Agente Claudio: Sporting 71%, empate 19%, Santa Clara 10%",
     "legenda": "Sábado em Alvalade: a bola contra a parede 🤖 #sporting #ligaportugal #agenteclaudio +18"},
]
