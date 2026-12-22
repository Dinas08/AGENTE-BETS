"""Antevisão Rio Ave–Benfica (Liga Portugal, 15.ª jornada, Vila do Conde, segunda 21 dez 2026, 18h45).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 19 dez 2026):
- Sports Mole (preview de 19/12): Benfica 2.º, 37 pontos em 14 jogos, a 3 do Porto; Pavlidis com 16 golos em 14 jogos
  da Liga; Rio Ave 15.º, 2 pontos acima da zona de descida; Rio Ave sem ganhar 10 dos últimos 11 jogos em casa;
  Barreiro (ligamento cruzado) é a baixa do Benfica; Vrousai e Zé Carlos fora no Rio Ave.
- Footballwhispers (preview): Rio Ave 12 pontos, 13 golos marcados e 27 sofridos; Benfica 41 marcados (o melhor ataque),
  20 golos nos últimos 5 jogos; Rio Ave com 18 golos sofridos em 7 jogos em casa (mais do que qualquer equipa);
  Benfica sem perder nos últimos 23 duelos (19 vitórias). Treinadores: Vasco Seabra e Marco Silva.
- Sapo/A Bola (18/12): Marco Silva fez 10 mudanças no onze na Taça com o Tondela; Barreiro continua fora.
- DIVERGÊNCIAS: Sports Mole dá Rio Ave sem ganhar ao Benfica há 17 jogos (último triunfo em 2017); Footballwhispers
  fala em 23 sem perder (inclui empates): uso "23 jogos sem perder". Baixas do Rio Ave (Miszta, Abbey) divergem: não
  as menciono. Não digo se a vitória põe o Benfica na frente (o Porto joga depois): digo "empata em pontos com o Porto".
- Agente Claudio: Benfica 84% / empate 11% / Rio Ave 5%, golos esperados 3,0-0,7. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
VERM = (200, 35, 45)

SLB = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
BRA = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(rio=True, slb=True):
    out = {}
    for ativo, eq, b_ in ((slb, "a", SLB), (rio, "b", BRA)):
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
        pilula(d, W / 2, 680, "BENFICA: 2.º · 37 PONTOS", fonte(PRETO, 60), "creme", int(255 * k), pad=46)
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "A 3 DO PORTO", fonte(PRETO, 64), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "RIO AVE: 15.º · 12 PONTOS", fonte(PRETO, 56), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "A 2 PONTOS DA DESCIDA", fonte(SANS_B, 38), "creme", int(255 * k))


def casa(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 13, 27, CORAL, suave((t - T(2.0)) / 0.3), rotulo="Rio Ave na Liga")
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "18 GOLOS SOFRIDOS EM 7 JOGOS EM CASA", fonte(PRETO, 38), "coral", int(255 * k), pad=36)
    k = suave((t - T(7.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "SEM GANHAR 10 DOS ÚLTIMOS 11", fonte(PRETO, 44), "escuro", int(255 * k), pad=40)
    k = suave((t - T(8.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "BENFICA: 23 JOGOS SEM PERDER", fonte(PRETO, 44), "creme", int(255 * k), pad=40)


def benfica(v, q, t):
    fundo(q, 470, 1450)
    k = suave((t - 0.3) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 620, "41 GOLOS NA LIGA", fonte(PRETO, 70), "coral", int(255 * k), pad=50)
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 800, "O MELHOR ATAQUE", fonte(PRETO, 56), "creme", int(255 * k), pad=44)
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 990, "5 VITÓRIAS · 20 GOLOS", fonte(PRETO, 56), "escuro", int(255 * k), pad=44)
    k = suave((t - T(7.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "BAIXA: BARREIRO", fonte(SANS_B, 40), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Benfica", "Rio Ave", 84, 5, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 11%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Benfica", "Rio Ave", 3.0, 0.7, CORAL, suave((t - T(7.0)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · BENFICA GOLEIA", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · RIO AVE RESISTE", fonte(PRETO, 66), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1160, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        d.text((W / 2, 1250), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · SEGUNDA 18H45", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Dezasseis golos em catorze jogos. O Pavlidis vai a casa da equipa que mais golos sofre em casa. Quem o pára?",
     "16 golos em 14 jogos. O Pavlidis vai a casa da equipa que mais golos sofre em casa. Quem o pára?"),
    ("O Benfica é segundo, com trinta e sete pontos, a três do Porto. O Rio Ave é décimo quinto, com doze, a dois "
     "pontos da zona de descida.",
     "O Benfica é 2.º, com 37 pontos, a 3 do Porto. O Rio Ave é 15.º, com 12, a 2 pontos da zona de descida."),
    ("Em Vila do Conde, o Rio Ave sofreu dezoito golos em sete jogos. Não ganha em casa há dez dos últimos onze "
     "jogos. E o Benfica não perde com eles há vinte e três encontros.",
     "Em Vila do Conde, o Rio Ave sofreu 18 golos em 7 jogos. Não ganha em casa há 10 dos últimos 11 jogos. "
     "E o Benfica não perde com eles há 23 encontros."),
    ("O Benfica tem o melhor ataque da Liga, com quarenta e um golos, e vem de cinco vitórias seguidas, com vinte "
     "golos marcados. Só falta o Barreiro, lesionado. E na Taça o Marco Silva mudou dez jogadores.",
     "O Benfica tem o melhor ataque da Liga, com 41 golos, e vem de 5 vitórias seguidas, com 20 golos marcados. "
     "Só falta o Barreiro, lesionado. E na Taça o Marco Silva mudou 10 jogadores."),
    ("E os números? O Agente Claudio dá oitenta e quatro por cento ao Benfica, onze ao empate e só cinco ao Rio "
     "Ave. Esperam-se três golos para as águias e menos de um para os da casa.",
     "E os números? O Agente Claudio dá 84% ao Benfica, 11% ao empate e só 5% ao Rio Ave. Esperam-se 3 golos "
     "para as águias e menos de 1 para os da casa."),
    ("Goleada benfiquista ou Rio Ave a resistir? Comenta A, o Benfica goleia, ou B, o Rio Ave resiste. As "
     "previsões estão na rede vizinha, link na bio.",
     "Goleada benfiquista ou Rio Ave a resistir? Comenta A, o Benfica goleia, ou B, o Rio Ave resiste. As "
     "previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo benfiquista que já pediu a segunda-feira de folga… só para ver o Pavlidis a "
     "marcar em direto.",
     "Partilha com o teu amigo benfiquista que já pediu a segunda-feira de folga… só para ver o Pavlidis a "
     "marcar em direto."),
]
REF_VOZ = [6.24, 7.67, 9.65, 11.30, 10.09, 8.28, 6.79]


def construir():
    v = VideoV2("Benfica", "Rio Ave", abrev=("SLB", "RAV"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sports Mole, Footballwhispers, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.0, "16 golos|em 14 jogos", 0, jogadores(), vista="cheio", placar="0–0", minuto="18H45",
             sobreposicao=gancho)
    c.t_capa = 4.9
    cena(8.4, "A 3 pontos|do Porto", 1, jogadores(rio=False), vista="cheio", placar="0–0", minuto="2.º",
         sobreposicao=tabela)
    cena(10.4, "Vila do Conde|não perdoa?", 2, jogadores(slb=False), vista="cheio", placar="0–0", minuto="15.º",
         sobreposicao=casa)
    cena(12.0, "O melhor ataque|da Liga", 3, jogadores(rio=False), vista="cheio", placar="0–0", minuto="41",
         sobreposicao=benfica)
    cena(10.8, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0", minuto="18H45",
         sobreposicao=numeros)
    cena(9.0, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="18H45",
         sobreposicao=pergunta)
    c = cena(7.4, "Partilha com o teu|amigo benfiquista", 6, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 7.0
    return v, cenas


TIPO = "antevisao"
TEMA = "Rio Ave vs Benfica: Pavlidis, 16 golos em 14 jogos, contra a equipa que mais sofre em casa (84% para o Benfica)"
MATCH_ID = "20261221-P1-rioave-benfica"
HORA = "20:00"
POSTS = {
    "tiktok": "16 golos em 14 jogos 👀 O Pavlidis vai a casa da equipa que mais golos sofre em casa. Quem o pára? "
              "#futebol #agenteclaudio #benfica #ligaportugal #futeboltiktok",
    "instagram": "Rio Ave vs Benfica (segunda, 18h45): o Benfica (2.º, 37 pts) tem o melhor ataque da Liga (41 golos) e "
                 "o Pavlidis leva 16 em 14 jogos. O Rio Ave (15.º) sofreu 18 golos em 7 jogos em casa, mais do que "
                 "qualquer equipa, e o Benfica não perde com eles há 23 jogos. O Agente Claudio dá 84% ao Benfica, "
                 "11% ao empate e 5% ao Rio Ave. A (goleia) ou B (resiste)? #benfica #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Rio Ave vs Benfica: quem pára o Pavlidis? #shorts",
                "descricao": "16 golos em 14 jogos contra a equipa que mais sofre em casa. Números e a previsão do "
                             "Agente Claudio para Vila do Conde.\n#benfica #ligaportugal #agenteclaudio"},
    "x": "Rio Ave vs Benfica (segunda, 18h45): Pavlidis tem 16 golos em 14 jogos e o Rio Ave é quem mais sofre em "
         "casa. Agente Claudio: 84% Benfica, 11% empate, 5% Rio Ave. A ou B? #benfica #ligaportugal",
}


def _desenho_folga(d, caixa):
    """Calendário com a segunda-feira riscada."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 170, cy - 130, cx + 170, cy + 130), 24, fill=CREME, outline=(34, 33, 31), width=10)
    d.rectangle((cx - 170, cy - 130, cx + 170, cy - 60), fill=CORAL)
    d.text((cx, cy - 95), "DEZEMBRO", font=fonte(PRETO, 38), fill=(34, 33, 31), anchor="mm")
    d.text((cx, cy + 20), "21", font=fonte(PRETO, 120), fill=(34, 33, 31), anchor="mm")
    d.text((cx, cy + 95), "SEGUNDA · 18H45", font=fonte(SANS_B, 30), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Benfica, ao pedir folga na segunda:", "desenho": _desenho_folga,
     "baixo": "Pavlidis: 16 golos em 14 jogos", "fala": "Eu dou 84%. Ele já pediu a folga.",
     "legenda": "Há compromissos que não se falham: segunda, 18h45 🤖⚽ #benfica #ligaportugal #pavlidis "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O ataque do Benfica", "dir": "A defesa do Rio Ave em casa",
     "desenho_esq": "placar:41", "desenho_dir": "placar:18",
     "baixo": "41 golos marcados vs 18 sofridos em 7 jogos em casa · Agente Claudio: 84% Benfica",
     "legenda": "Quando o melhor ataque encontra a defesa que mais sofre em casa 🤖 #benfica #ligaportugal "
                "#rioave #agenteclaudio +18"},
]
