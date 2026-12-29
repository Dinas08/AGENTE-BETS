"""Antevisão do dérbi Benfica–Sporting, versão "dia do jogo" (Liga Portugal, 16.ª jornada, terça 29 dez 2026, 20h45,
Luz). Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Ângulo novo face ao vídeo de 25/12: as dúvidas
acabaram (Durán, Rafa e Barreiro aptos) + duelo Pavlidis–Suárez. Rotina de 29 dez de manhã; ainda não há jogo.
Tipo antevisão, não é um vídeo do resultado.

Fontes (verificadas a 29 dez 2026):
- ESPN (classificação, 29/12): Porto 46 pts (16 j), Benfica 40 (15 j; 46 golos marcados, 14 sofridos), Sporting 33 (15 j;
  34-16). Marcadores (ESPN, vídeo de 26/12): Pavlidis 18, Suárez 9.
- Plataforma Media (29/12) e A Bola (29/12): Marco Silva confirma Rafa, Durán e Barreiro disponíveis; título «Marco Silva a
  pedir calma e Paulo Fonseca a rejeitar empate». Dia de Jogo (29/12, 08:56): sem ausências por lesão ou castigo nos
  dois lados; árbitro Fábio Veríssimo (também RTP e Plataforma Media).
- DIVERGÊNCIAS: o Flashscore ainda dá Rafa e Durán lesionados (desatualizado, sigo a maioria). A RTP troca o
  adversário do Nacional e dá 1 ponto entre Sporting e Santa Clara (o ESPN dá 4): não uso esses números. Sem onzes
  oficiais, por isso não nomeio titulares.
- Agente Claudio (run.py lista, 29/12 10h): Benfica 52% / empate 22% / Sporting 25%, golos esperados 2,0-1,4. Os
  ajustes.json ainda tinham Durán e Rafa como lesionados (28/12); as percentagens podem subir depois da rotina das 10h30.
  Sem cartão (antevisão).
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
    pilula(q.d, W / 2, 760, "DURÁN E RAFA: APTOS", fonte(PRETO, 64), "escuro")  # já no frame 0
    P(q, 910, "SPORTING: PLANTEL COMPLETO", fonte(PRETO, 54), "coral", T(4.4), t, 50)
    P(q, 1090, "DÉRBI HOJE · 20H45", fonte(PRETO, 58), "creme", T(5.6), t, 40)
    P(q, 1260, "QUEM GANHA?", fonte(PRETO, 64), "coral", T(6.2), t)


def tabela(v, q, t):
    fundo(q, 560, 1330)
    P(q, 680, "BENFICA: 2.º · 40 PONTOS", fonte(PRETO, 60), "coral", 0.3, t, 46)
    P(q, 860, "SPORTING: 3.º · 33 PONTOS", fonte(PRETO, 60), "creme", T(2.4), t, 40)
    P(q, 1040, "7 PONTOS DE DIFERENÇA", fonte(PRETO, 54), "escuro", T(4.7), t, 40)
    P(q, 1200, "FC PORTO LÍDER · 46", fonte(SANS_B, 38), "creme", T(7.3), t)


def duelo(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Suárez", "Pavlidis", 9, 18, CORAL, suave((t - T(1.2)) / 0.3), rotulo="Golos na Liga")
    P(q, 860, "PAVLIDIS · 18 GOLOS", fonte(PRETO, 54), "coral", T(1.5), t)
    P(q, 1010, "SUÁREZ · 9 GOLOS", fonte(PRETO, 54), "creme", T(3.0), t, 50)
    P(q, 1160, "MELHOR ATAQUE: 46 GOLOS", fonte(SANS_B, 38), "escuro", T(6.2), t)


def treinadores(v, q, t):
    fundo(q, 470, 1450)
    P(q, 680, "MARCO SILVA · CALMA", fonte(PRETO, 58), "coral", T(0.5), t, 46)
    P(q, 860, "PAULO FONSECA · SEM EMPATE", fonte(PRETO, 54), "creme", T(1.8), t, 40)
    P(q, 1040, "ÁRBITRO: FÁBIO VERÍSSIMO", fonte(SANS_B, 40), "escuro", T(3.6), t, 40)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Sporting", "Benfica", 25, 52, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    P(q, 790, "EMPATE 22%", fonte(PRETO, 44), "escuro", T(3.7), t, 40)
    barra(q, 960, "Sporting", "Benfica", 1.4, 2.0, CORAL, suave((t - T(6.8)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    P(q, 700, "A · BENFICA GANHA", fonte(PRETO, 68), "coral", T(0.3), t, 60)
    P(q, 900, "B · SPORTING OU EMPATE", fonte(PRETO, 58), "creme", T(1.5), t, 60)
    P(q, 1060, "GUARDA PARA O APITO FINAL", fonte(SANS_B, 36), "escuro", T(3.7), t)
    k = suave((t - T(6.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        q.d.text((W / 2, 1290), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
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
        pilula(d, W / 2, 1010, "DÉRBI · HOJE 20H45", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Há quatro dias, dois avançados do Benfica estavam em dúvida para o dérbi. Hoje? Estão aptos. E o Sporting "
     "tem o plantel completo.",
     "Há 4 dias, 2 avançados do Benfica estavam em dúvida para o dérbi. Hoje? Estão aptos. E o Sporting tem o "
     "plantel completo."),
    ("O Benfica é segundo, com quarenta pontos. O Sporting é terceiro, com trinta e três. São sete pontos de "
     "diferença, e o líder, o Porto, já tem quarenta e seis.",
     "O Benfica é 2.º, com 40 pontos. O Sporting é 3.º, com 33. São 7 pontos de diferença, e o líder, o Porto, "
     "já tem 46."),
    ("Nos golos, o Pavlidis tem dezoito na Liga. O Suárez, o melhor marcador do Sporting, tem nove. E o Benfica "
     "tem o melhor ataque do campeonato, com quarenta e seis golos.",
     "Nos golos, o Pavlidis tem 18 na Liga. O Suárez, o melhor marcador do Sporting, tem 9. E o Benfica tem o "
     "melhor ataque do campeonato, com 46 golos."),
    ("O Marco Silva pede calma. O Paulo Fonseca rejeita o empate. O árbitro é o Fábio Veríssimo, e não há "
     "castigados em nenhuma das equipas.",
     "O Marco Silva pede calma. O Paulo Fonseca rejeita o empate. O árbitro é o Fábio Veríssimo, e não há "
     "castigados em nenhuma das equipas."),
    ("E os números? O Agente Claudio dá cinquenta e dois por cento ao Benfica, vinte e dois ao empate e vinte e "
     "cinco ao Sporting. Esperam-se dois golos para o Benfica e um e meio para o Sporting.",
     "E os números? O Agente Claudio dá 52% ao Benfica, 22% ao empate e 25% ao Sporting. Esperam-se 2 golos "
     "para o Benfica e 1,5 para o Sporting."),
    ("A, o Benfica ganha. Ou B, o Sporting ganha ou empata. Comenta e guarda este vídeo para voltares a ele no "
     "apito final. As previsões estão na rede vizinha, link na bio.",
     "A, o Benfica ganha. Ou B, o Sporting ganha ou empata. Comenta e guarda este vídeo para voltares a ele no "
     "apito final. As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo benfiquista ou sportinguista que diz que está calmo… e já vai no terceiro café.",
     "Partilha com o teu amigo benfiquista ou sportinguista que diz que está calmo… e já vai no 3.º café."),
]
REF_VOZ = [7.39, 8.94, 9.49, 7.67, 10.75, 9.43, 6.02]


def construir():
    v = VideoV2("Benfica", "Sporting", abrev=("SLB", "SCP"), cor_a=VERMELHO, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Plataforma Media, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Dérbi hoje|sem dúvidas", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="20H45", sobreposicao=gancho)
    c.t_capa = 5.2
    cena(REF_VOZ[1] + 0.3, "2.º contra|o 3.º", 1, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="2.º", sobreposicao=tabela)
    cena(REF_VOZ[2] + 0.3, "Pavlidis contra|Suárez", 2, jogadores(), vista="cheio", placar="0–0",
         minuto="18", sobreposicao=duelo)
    cena(REF_VOZ[3] + 0.3, "Dois treinadores|e um dérbi", 3, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=treinadores)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|Quem ganha", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo do dérbi", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.4
    return v, cenas


TIPO = "antevisao"
TEMA = "Dérbi hoje: Durán e Rafa aptos, Sporting completo e Pavlidis (18) contra Suárez (9) (Benfica 52%)"
MATCH_ID = "20261229-P1-benfica-splisbon"
HORA = "19:00"
POSTS = {
    "tiktok": "Há 4 dias o Benfica tinha 2 avançados em dúvida. Hoje estão os dois aptos 👀 Dérbi às 20h45: "
              "quem ganha? #futebol #agenteclaudio #benfica #sporting #futeboltiktok",
    "instagram": "Dérbi hoje, 20h45, na Luz: Durán, Rafa e Barreiro aptos, Sporting com plantel completo. Pavlidis tem "
                 "18 golos na Liga, Suárez 9. O Agente Claudio dá 52% ao Benfica, 22% ao empate e 25% ao Sporting. "
                 "A (Benfica ganha) ou B (Sporting ou empate)? Guarda e volta no apito final. "
                 "#benfica #sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Dérbi hoje: Benfica vs Sporting sem dúvidas #shorts",
                "descricao": "Durán e Rafa aptos, Sporting completo, Pavlidis contra Suárez e a previsão do Agente "
                             "Claudio.\n#benfica #sporting #ligaportugal #agenteclaudio"},
    "x": "Dérbi hoje, 20h45: Durán e Rafa aptos, Sporting completo. Agente Claudio: 52% Benfica, 22% empate, 25% "
         "Sporting. A ou B? #benfica #sporting",
}

MEMES = [
    {"modelo": "reacao", "topo": "Dérbi às 20h45. Eu desde as 10h da manhã:", "desenho": "relogio:45",
     "baixo": "Faltam dez horas e meia.", "fala": "Eu dou 52% ao Benfica. O meu relógio dá 100% de ansiedade.",
     "legenda": "Há dias que o relógio anda mais devagar 🤖⚽ #benfica #sporting #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Segunda-feira: «é só mais um jogo»", "dir": "Terça, 20h44",
     "desenho_esq": "bola", "desenho_dir": "fogo",
     "baixo": "Agente Claudio: Benfica 52%, empate 22%, Sporting 25%",
     "legenda": "Num dérbi ninguém está calmo 🤖 #benfica #sporting #ligaportugal #agenteclaudio +18"},
]
