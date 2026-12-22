"""Antevisão Famalicão–Porto (Liga Portugal, 15.ª jornada, segunda 21 dez 2026, 20h45).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 20 dez 2026):
- Sports Mole (preview de 19/12): Porto 1.º, 40 pontos em 14 jogos, a 3 do Benfica; 34 golos marcados e 9 sofridos
  (defesa menos batida); Famalicão 10.º, 17 pontos, 20 marcados e 21 sofridos; Giménez e Vasco Sousa fora; Smalling
  de volta; Famalicão sem vencer o Porto desde junho de 2020; Koutsias com 8 golos na Liga.
- Footballwhispers (preview): 13 vitórias em 14 jogos e 7 jogos sem sofrer golos no Porto; Famalicão com 2 vitórias
  em 6 jogos em casa e 4 golos sofridos nos últimos 2 jogos da Liga; Porto ganhou 24 dos 34 duelos; Samu com 3 golos
  nos últimos 2 jogos.
- Bola na Rede (18/12): Giménez e Vasco Sousa em treino condicionado; Samu e André Silva as opções de ataque.
- DIVERGÊNCIAS: o Porto só perdeu pontos uma vez (Santa Clara, 2-2): deduzido de 13V+1E = 40 pts, as duas fontes
  concordam nos 40 pts. Detalhes de baixas do Famalicão divergem entre fontes: não os menciono.
- Agente Claudio: Porto 69% / empate 21% / Famalicão 10%, golos esperados 2,0-0,7. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
AZUL = (35, 85, 175)

SLB = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
BRA = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(fam=True, fcp=True):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", SLB), (fam, "b", BRA)):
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


def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "16 GOLOS EM 14 JOGOS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "PAVLIDIS", f1, "coral", int(255 * k))
    k = suave((t - T(3.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "RIO AVE: 18 SOFRIDOS EM CASA", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUEM PÁRA ISTO?", f1, "coral", int(255 * k))



def tabela(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "PORTO: 1.º · 40 PONTOS", fonte(PRETO, 60), "coral", int(255 * k), pad=46)
    k = suave((t - T(2.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "A 3 DO BENFICA", fonte(PRETO, 64), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "FAMALICÃO: 10.º · 17 PONTOS", fonte(PRETO, 54), "escuro", int(255 * k), pad=40)
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "A 5 PONTOS DO TOP 5", fonte(SANS_B, 38), "creme", int(255 * k))


def porto(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 34, 9, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Porto na Liga")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "7 JOGOS SEM SOFRER", fonte(PRETO, 54), "coral", int(255 * k), pad=44)
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "SAMU: 3 GOLOS EM 2 JOGOS", fonte(PRETO, 46), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "BAIXAS: GIMÉNEZ E VASCO SOUSA", fonte(SANS_B, 38), "creme", int(255 * k))


def famalicao(v, q, t):
    fundo(q, 470, 1450)
    k = suave((t - 0.3) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 620, "KOUTSIAS: 8 GOLOS", fonte(PRETO, 70), "coral", int(255 * k), pad=50)
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 800, "2 VITÓRIAS EM 6 EM CASA", fonte(PRETO, 52), "creme", int(255 * k), pad=44)
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 990, "4 GOLOS SOFRIDOS EM 2 JOGOS", fonte(PRETO, 48), "escuro", int(255 * k), pad=44)
    k = suave((t - T(7.8)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "SEM GANHAR AO PORTO DESDE 2020", fonte(SANS_B, 38), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Famalicão", "Porto", 10, 69, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 21%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Famalicão", "Porto", 0.7, 2.0, CORAL, suave((t - T(5.7)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · PORTO VENCE", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(3.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · FAMALICÃO TIRA PONTOS", fonte(PRETO, 58), "creme", int(255 * k), pad=60)
    k = suave((t - T(6.7)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1160, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        d.text((W / 2, 1250), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "13 VITÓRIAS EM 14 JOGOS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "PORTO · 9 GOLOS SOFRIDOS", f1, "coral", int(255 * k), pad=50)
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "UM ÚNICO EMPATE", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "PODE SER AQUI?", f1, "coral", int(255 * k))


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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · SEGUNDA 20H45", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Treze vitórias em catorze jogos e só nove golos sofridos. O Porto só perdeu pontos uma vez. Pode ser em Famalicão?",
     "13 vitórias em 14 jogos e só 9 golos sofridos. O Porto só perdeu pontos uma vez. Pode ser em Famalicão?"),
    ("O Porto é primeiro, com quarenta pontos, a três do Benfica. O Famalicão é décimo, com dezassete, a cinco "
     "pontos do top cinco.",
     "O Porto é 1.º, com 40 pontos, a 3 do Benfica. O Famalicão é 10.º, com 17, a 5 pontos do top 5."),
    ("O Porto marcou trinta e quatro golos e sofreu só nove, a defesa menos batida da Liga, com sete jogos sem "
     "sofrer. O Samu leva três golos em dois jogos. Faltam o Giménez e o Vasco Sousa.",
     "O Porto marcou 34 golos e sofreu só 9, a defesa menos batida da Liga, com 7 jogos sem sofrer. O Samu leva 3 "
     "golos em 2 jogos. Faltam o Giménez e o Vasco Sousa."),
    ("O Famalicão tem o Koutsias com oito golos, mas só ganhou dois dos seis jogos em casa e sofreu quatro golos "
     "nos últimos dois. Não vence o Porto desde dois mil e vinte.",
     "O Famalicão tem o Koutsias com 8 golos, mas só ganhou 2 dos 6 jogos em casa e sofreu 4 golos nos últimos 2. "
     "Não vence o Porto desde 2020."),
    ("E os números? O Agente Claudio dá sessenta e nove por cento ao Porto, vinte e um ao empate e só dez ao "
     "Famalicão. Esperam-se dois golos para os dragões e menos de um para os da casa.",
     "E os números? O Agente Claudio dá 69% ao Porto, 21% ao empate e só 10% ao Famalicão. Esperam-se 2 golos "
     "para os dragões e menos de 1 para os da casa."),
    ("Porto a vencer ou Famalicão a tirar pontos? Comenta A, o Porto vence, ou B, o Famalicão tira pontos. As "
     "previsões estão na rede vizinha, link na bio.",
     "Porto a vencer ou Famalicão a tirar pontos? Comenta A, o Porto vence, ou B, o Famalicão tira pontos. As "
     "previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo portista que já escolheu o lugar no sofá… e jura que não é por superstição.",
     "Partilha com o teu amigo portista que já escolheu o lugar no sofá… e jura que não é por superstição."),
]
REF_VOZ = [6.57, 7.17, 10.42, 9.43, 10.31, 8.5, 5.8]


def construir():
    v = VideoV2("Famalicão", "Porto", abrev=("FAM", "FCP"), cor_a=AZUL, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sports Mole, Footballwhispers, Bola na Rede e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.6, "13 vitórias|em 14 jogos", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
             sobreposicao=gancho)
    c.t_capa = 5.2
    cena(8.2, "A 3 pontos|do Benfica", 1, jogadores(fam=False), vista="cheio", placar="0–0", minuto="1.º",
         sobreposicao=tabela)
    cena(11.4, "A defesa que|quase não sofre", 2, jogadores(fam=False), vista="cheio", placar="0–0", minuto="9",
         sobreposicao=porto)
    cena(10.4, "Famalicão em casa|dá luta?", 3, jogadores(fcp=False), vista="cheio", placar="0–0", minuto="10.º",
         sobreposicao=famalicao)
    cena(11.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
         sobreposicao=numeros)
    cena(9.4, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
         sobreposicao=pergunta)
    c = cena(6.8, "Partilha com o teu|amigo portista", 6, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 6.4
    return v, cenas


TIPO = "antevisao"
TEMA = "Famalicão vs Porto: 13 vitórias em 14 jogos e só 9 golos sofridos (69% para o Porto)"
MATCH_ID = "20261221-P1-famalicao-porto"
HORA = "21:30"
POSTS = {
    "tiktok": "13 vitórias em 14 jogos e só 9 golos sofridos 👀 O Porto só perdeu pontos uma vez. Pode ser em "
              "Famalicão? #futebol #agenteclaudio #fcporto #ligaportugal #futeboltiktok",
    "instagram": "Famalicão vs Porto (segunda, 20h45): o Porto (1.º, 40 pts) tem 13 vitórias em 14 jogos, 34 golos "
                 "marcados e só 9 sofridos, a defesa menos batida. O Famalicão (10.º) só ganhou 2 dos 6 jogos em "
                 "casa e não vence o Porto desde 2020. O Agente Claudio dá 69% ao Porto, 21% ao empate e 10% ao "
                 "Famalicão. A (Porto vence) ou B (Famalicão tira pontos)? #fcporto #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Famalicão vs Porto: a defesa menos batida da Liga #shorts",
                "descricao": "13 vitórias em 14 jogos e 9 golos sofridos. Números e a previsão do Agente Claudio "
                             "para Famalicão–Porto.\n#fcporto #ligaportugal #agenteclaudio"},
    "x": "Famalicão vs Porto (segunda, 20h45): 13 vitórias em 14 jogos e só 9 golos sofridos para os dragões. "
         "Agente Claudio: 69% Porto, 21% empate, 10% Famalicão. A ou B? #fcporto #ligaportugal",
}


def _desenho_sofa(d, caixa):
    """Sofá com uma almofada marcada com X (o lugar da sorte)."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc = (34, 33, 31)
    d.rounded_rectangle((cx - 190, cy - 110, cx + 190, cy + 20), 30, fill=AZUL, outline=esc, width=10)
    d.rounded_rectangle((cx - 230, cy - 20, cx + 230, cy + 100), 30, fill=AZUL, outline=esc, width=10)
    d.rounded_rectangle((cx - 60, cy - 60, cx + 60, cy + 40), 16, fill=CREME, outline=esc, width=8)
    d.text((cx, cy - 10), "X", font=fonte(PRETO, 80), fill=CORAL, anchor="mm")
    d.rectangle((cx - 190, cy + 100, cx - 170, cy + 140), fill=esc)
    d.rectangle((cx + 170, cy + 100, cx + 190, cy + 140), fill=esc)


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Porto, segunda às 20h45:", "desenho": _desenho_sofa,
     "baixo": "O lugar da sorte no sofá, já reservado", "fala": "Eu dou 69%. Ele garante com a almofada.",
     "legenda": "Há rituais que não se mudam com a equipa a ganhar 🤖⚽ #fcporto #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A defesa do Porto", "dir": "O ataque do Famalicão",
     "desenho_esq": "placar:9", "desenho_dir": "placar:20",
     "baixo": "9 sofridos (Porto) vs 20 marcados (Famalicão) na Liga · Agente Claudio: 69% Porto",
     "legenda": "Quando a defesa menos batida encontra o 10.º classificado 🤖 #fcporto #ligaportugal #famalicao "
                "#agenteclaudio +18"},
]
