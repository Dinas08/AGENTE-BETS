"""Antevisão Benfica–Sporting (dérbi, Liga Portugal, 16.ª jornada, terça 29 dez 2026, 20h45, Estádio da Luz).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo. Rotina de 25 dez (Natal, sem
jogos acabados nas últimas 36 h).

Fontes (verificadas a 25 dez 2026):
- ESPN (classificação, 25/12, 15 jogos): Benfica 40 pts (13V 1E 1D, 46 marcados, 14 sofridos); Sporting 33 pts
  (10V 3E 2D, 34 marcados, 16 sofridos); Porto 43.
- A Bola (22/12, «há dores de cabeça para o dérbi») e Dia de Jogo (23/12): Durán (entorse do tornozelo esquerdo) e Rafa
  (contusão muscular na perna direita) falharam o Rio Ave e estão em dúvida; lesões não graves, sem prazo.
  Anísio Cabral (18 anos) seria a opção no ataque (A Bola).
- O Jogo / Record (23-24/12): Sporting sem lesionados no boletim clínico, «na máxima força»; venceu o Estoril por 3-1.
- DIVERGÊNCIAS: o dia da semana vem trocado em algumas peças (segunda); 29/12/2026 é terça, sigo A Bola e o calendário.
  Textos que falam de Barreiro na convocatória não os uso (não confirmados). Sem onzes nem árbitro.
- Agente Claudio: Benfica 49% / empate 22% / Sporting 28%, golos esperados 2,0-1,6. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
VERMELHO = (200, 35, 45)
VERDE = (20, 130, 75)

BEN = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
EST = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(fam=True, fcp=True):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", BEN), (fam, "b", EST)):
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


def gancho(v, q, t):
    pilula(q.d, W / 2, 760, "BENFICA: 2 EM DÚVIDA", fonte(PRETO, 64), "escuro")  # já no frame 0
    P(q, 910, "SPORTING: 0 LESIONADOS", fonte(PRETO, 58), "coral", T(2.8), t, 50)
    P(q, 1090, "DÉRBI NA LUZ · TERÇA", fonte(PRETO, 54), "creme", T(4.9), t, 40)
    P(q, 1260, "QUEM LEVA VANTAGEM?", fonte(PRETO, 64), "coral", T(5.7), t)


def tabela(v, q, t):
    fundo(q, 560, 1330)
    P(q, 680, "BENFICA: 2.º · 40 PONTOS", fonte(PRETO, 60), "coral", 0.3, t, 46)
    P(q, 860, "SPORTING: 3.º · 33 PONTOS", fonte(PRETO, 60), "creme", T(2.4), t, 40)
    P(q, 1040, "7 PONTOS DE DIFERENÇA", fonte(PRETO, 54), "escuro", T(4.7), t, 40)
    P(q, 1200, "APITO · TERÇA 20H45", fonte(SANS_B, 38), "creme", T(7.3), t)


def benfica(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 46, 14, CORAL, suave((t - T(1.2)) / 0.3), rotulo="Benfica na Liga")
    P(q, 860, "DURÁN · ENTORSE", fonte(PRETO, 54), "coral", T(4.6), t)
    P(q, 1010, "RAFA · CONTUSÃO", fonte(PRETO, 54), "escuro", T(6.3), t)
    P(q, 1160, "AMBOS EM DÚVIDA", fonte(SANS_B, 38), "creme", T(10.1), t)


def sporting(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 34, 16, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Sporting na Liga")
    P(q, 860, "3-1 AO ESTORIL", fonte(PRETO, 54), "coral", T(2.9), t)
    P(q, 1010, "BOLETIM CLÍNICO VAZIO", fonte(PRETO, 50), "escuro", T(5.5), t)
    P(q, 1160, "10 VITÓRIAS · 3 EMPATES", fonte(SANS_B, 38), "creme", T(8.0), t)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Sporting", "Benfica", 28, 49, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    P(q, 790, "EMPATE 22%", fonte(PRETO, 44), "escuro", T(3.7), t, 40)
    barra(q, 960, "Sporting", "Benfica", 1.6, 2.0, CORAL, suave((t - T(6.8)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    P(q, 700, "A · BENFICA GANHA", fonte(PRETO, 68), "coral", T(2.6), t, 60)
    P(q, 900, "B · SPORTING OU EMPATE", fonte(PRETO, 58), "creme", T(3.8), t, 60)
    k = suave((t - T(6.5)) / 0.25)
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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · TERÇA 20H45", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Dois avançados do Benfica em dúvida para o dérbi. E o Sporting sem um único lesionado. Quem leva vantagem na Luz?",
     "2 avançados do Benfica em dúvida para o dérbi. E o Sporting sem um único lesionado. Quem leva vantagem na Luz?"),
    ("O Benfica é segundo, com quarenta pontos. O Sporting é terceiro, com trinta e três. São sete pontos de "
     "diferença, e o apito é na terça, às vinte e quarenta e cinco.",
     "O Benfica é 2.º, com 40 pontos. O Sporting é 3.º, com 33. São 7 pontos de diferença, e o apito é na terça, "
     "às 20h45."),
    ("As águias têm o melhor ataque da Liga, quarenta e seis golos, e só sofreram catorze. Mas o Durán tem uma "
     "entorse no tornozelo, o Rafa uma contusão muscular, e os dois falharam o Rio Ave. Estão em dúvida.",
     "As águias têm o melhor ataque da Liga, 46 golos, e só sofreram 14. Mas o Durán tem uma entorse no "
     "tornozelo, o Rafa uma contusão muscular, e os dois falharam o Rio Ave. Estão em dúvida."),
    ("O Sporting marcou trinta e quatro e sofreu dezasseis. Vem de um três a um ao Estoril e, segundo a "
     "imprensa, o boletim clínico do Paulo Fonseca está vazio.",
     "O Sporting marcou 34 e sofreu 16. Vem de um 3-1 ao Estoril e, segundo a imprensa, o boletim clínico de "
     "Paulo Fonseca está vazio."),
    ("E os números? O Agente Claudio dá quarenta e nove por cento ao Benfica, vinte e dois ao empate e vinte e "
     "oito ao Sporting. Esperam-se dois golos para o Benfica e um e meio para o Sporting.",
     "E os números? O Agente Claudio dá 49% ao Benfica, 22% ao empate e 28% ao Sporting. Esperam-se 2 golos "
     "para o Benfica e 1,5 para o Sporting."),
    ("Ganha o Benfica, ou o Sporting não perde? Comenta A, vitória do Benfica, ou B, Sporting ou empate. As "
     "previsões estão na rede vizinha, link na bio.",
     "Ganha o Benfica, ou o Sporting não perde? Comenta A, vitória do Benfica, ou B, Sporting ou empate. As "
     "previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo benfiquista que já jura que o Durán joga… e ainda nem viu o boletim clínico.",
     "Partilha com o teu amigo benfiquista que já jura que o Durán joga… e ainda nem viu o boletim clínico."),
]
REF_VOZ = [6.51, 9.32, 11.47, 8.77, 10.64, 8.39, 5.85]


def construir():
    v = VideoV2("Benfica", "Sporting", abrev=("SLB", "SCP"), cor_a=VERMELHO, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, O Jogo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Dérbi na Luz|2 dúvidas contra 0", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="20H45", sobreposicao=gancho)
    c.t_capa = 5.2
    cena(REF_VOZ[1] + 0.3, "2.º contra|o 3.º", 1, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="2.º", sobreposicao=tabela)
    cena(REF_VOZ[2] + 0.3, "O Benfica|e as dúvidas", 2, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="40", sobreposicao=benfica)
    cena(REF_VOZ[3] + 0.3, "O Sporting|na máxima força", 3, jogadores(fcp=False), vista="cheio", placar="0–0",
         minuto="33", sobreposicao=sporting)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|Quem ganha", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo benfiquista", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.4
    return v, cenas


TIPO = "antevisao"
TEMA = "Benfica vs Sporting: o dérbi da Luz, 2 dúvidas no ataque encarnado e 0 lesionados no Sporting (Benfica 49%)"
MATCH_ID = "20261229-P1-benfica-splisbon"
HORA = "20:00"
POSTS = {
    "tiktok": "Dois avançados do Benfica em dúvida. O Sporting sem um único lesionado 👀 Dérbi na Luz na terça: "
              "quem leva vantagem? #futebol #agenteclaudio #benfica #sporting #futeboltiktok",
    "instagram": "Benfica vs Sporting (terça, 20h45, Luz): o Benfica (2.º, 40 pts) tem o melhor ataque da Liga (46 "
                 "golos) mas Durán e Rafa estão em dúvida; o Sporting (3.º, 33 pts) vem de 3-1 ao Estoril e sem "
                 "lesionados. O Agente Claudio dá 49% ao Benfica, 22% ao empate e 28% ao Sporting. A (Benfica "
                 "ganha) ou B (Sporting ou empate)? #benfica #sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Benfica vs Sporting: o dérbi da Luz em números #shorts",
                "descricao": "Durán e Rafa em dúvida, o Sporting sem lesionados e a previsão do Agente Claudio "
                             "para o dérbi.\n#benfica #sporting #ligaportugal #agenteclaudio"},
    "x": "Benfica vs Sporting (terça, 20h45): Durán e Rafa em dúvida, o Sporting sem lesionados. Agente Claudio: "
         "49% Benfica, 22% empate, 28% Sporting. A ou B? #benfica #sporting",
}


def _desenho_boletim(d, caixa):
    """Prancheta de boletim clínico em branco (Sporting) com uma cruz de dúvida."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc = (34, 33, 31)
    d.rounded_rectangle((cx - 110, cy - 150, cx + 110, cy + 150), 20, fill=CREME, outline=esc, width=10)
    d.rounded_rectangle((cx - 45, cy - 170, cx + 45, cy - 130), 12, fill=CORAL, outline=esc, width=6)
    for r in range(4):
        d.line((cx - 80, cy - 80 + r * 55, cx + 80, cy - 80 + r * 55), fill=esc, width=5)
    d.text((cx, cy + 120), "0", font=fonte(PRETO, 70), fill=VERDE, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O boletim clínico do Sporting antes do dérbi:", "desenho": _desenho_boletim,
     "baixo": "Em branco. Nem uma linha.", "fala": "Eu dou 28% ao Sporting. O boletim dá 100% de moral.",
     "legenda": "Quando o boletim clínico é a melhor notícia da semana 🤖⚽ #sporting #benfica #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Os pontos que separam os dois", "dir": "O que vale um dérbi",
     "desenho_esq": "placar:7", "desenho_dir": "placar:0",
     "baixo": "7 pontos de diferença na Liga · Agente Claudio: Benfica 49%, empate 22%, Sporting 28%",
     "legenda": "Num dérbi a tabela fica à porta 🤖 #benfica #sporting #ligaportugal #agenteclaudio +18"},
]
