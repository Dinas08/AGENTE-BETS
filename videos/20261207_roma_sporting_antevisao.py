"""Antevisão Roma–Sporting (Liga dos Campeões, 6.ª jornada da fase de liga, Olímpico, terça 8 dez 2026, 20h00).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 7 dez 2026):
- ESPN (summary 401915288): classificação da fase de liga: Sporting 9.º com 10 pontos (5 jogos, +4), Roma 25.ª com
  5 pontos (5 jogos, +2). Últimos 5: Roma 3-0 Sassuolo, 5-1 Parma, 2-2 PSG, 4-0 Monza, 0-1 Bologna (14 marcados,
  4 sofridos); Sporting 1-0 Moreirense, 4-0 União da Serra, 2-2 Man United, 0-2 Porto, 3-2 Marítimo (10 marcados,
  6 sofridos). Onzes ainda não publicados: os jogadores no campo são ilustrativos, sem nomes nem números.
- Goal (preview): Roma 25.ª, 5 pontos; 2-2 em Paris (jornada 5); 0-1 em Bologna na sexta, fim de 13 jogos sem
  perder na Serie A; Sporting sem perder fora na Europa (2-0 em Lens, 1-0 em Shakhtar); 3-2 ao Marítimo depois de
  estar a perder e com 10. O "histórico" da Goal (Roma 2-1 a 23/out) contradiz o ESPN: NÃO o uso.
- A Bola / Sky Sport Italia (via ajustes de 6/12): Wesley (adutor, cerca de 40 dias) fora; Sports Mole/Scores24:
  Pellegrini e Rensch também fora (WhoScored diz que estão perto de voltar: divergem, digo "segundo a imprensa").
  Sporting: Quaresma castigado (expulsão) e Ioannidis lesionado (Goal, A Bola). Treinadores: não nomeados.
- Agente Claudio: modelo Roma 66% / empate 19% / Sporting 15%, golos esperados 2,4-1,2. Sem cartão (antevisão).
"""
import math

from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE_SCP = (20, 130, 75)

FALAS = [
    ("A Roma é a vigésima quinta e precisa de ganhar. O Sporting é nono e ainda não perdeu fora na Europa. "
     "Quem cede amanhã?",
     "A Roma é a 25.ª e precisa de ganhar. O Sporting é 9.º e ainda não perdeu fora na Europa. Quem cede amanhã?"),
    ("A Roma tem cinco pontos em cinco jogos. Empatou dois a dois em Paris, mas na sexta perdeu em Bolonha e "
     "acabou com treze jogos sem perder na Serie A.",
     "A Roma tem 5 pontos em 5 jogos. Empatou 2-2 em Paris, mas na sexta perdeu em Bolonha e acabou com 13 jogos "
     "sem perder na Serie A."),
    ("E chega curta: segundo a imprensa, o Wésli, o Rensh e o Pelegrini estão fora. O Wésli tem uma lesão no "
     "adutor, de cerca de quarenta dias.",
     "E chega curta: segundo a imprensa, o Wesley, o Rensch e o Pellegrini estão fora. O Wesley tem uma lesão no "
     "adutor, de cerca de 40 dias."),
    ("Do outro lado, o Sporting tem dez pontos. Ganhou dois a zero em Lens e um a zero em Shakhtar. Fora de casa, "
     "na Europa, ainda não sofreu golos.",
     "Do outro lado, o Sporting tem 10 pontos. Ganhou 2-0 em Lens e 1-0 em Shakhtar. Fora de casa, na Europa, "
     "ainda não sofreu golos."),
    ("Mas também falha gente: o Quaresma está castigado e o Ioanidis lesionado. E na sexta o Sporting virou o "
     "Marítimo com dez em campo.",
     "Mas também falha gente: o Quaresma está castigado e o Ioannidis lesionado. E na sexta o Sporting virou o "
     "Marítimo com 10 em campo."),
    ("E os números? O Agente Claudio dá sessenta e seis por cento à Roma, dezanove ao empate e quinze ao "
     "Sporting. A Roma marcou catorze golos nos últimos cinco jogos, o Sporting dez.",
     "E os números? O Agente Claudio dá 66% à Roma, 19% ao empate e 15% ao Sporting. A Roma marcou 14 golos nos "
     "últimos 5 jogos, o Sporting 10."),
    ("Mas a Roma já sofreu dois golos em Paris, e o Sporting não perde fora. Quem leva isto? Comenta A, Roma, ou "
     "B, Sporting. As previsões estão na rede vizinha, link na bio.",
     "Mas a Roma já sofreu 2 golos em Paris, e o Sporting não perde fora. Quem leva isto? Comenta A, Roma, ou B, "
     "Sporting. As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo sportinguista que já roeu as unhas todas antes do apito inicial.",
     "Partilha com o teu amigo sportinguista que já roeu as unhas todas antes do apito inicial."),
]
REF_VOZ = [6.79, 8.44, 7.83, 8.11, 7.45, 10.04, 9.54, 5.2]

# ------------------------------------------------------------------ onzes ilustrativos (Sporting "a" ataca para cima)
SCP = {"gr": (0.50, 0.95), "d1": (0.28, 0.84), "d2": (0.50, 0.86), "d3": (0.72, 0.84), "e1": (0.14, 0.68),
       "m1": (0.38, 0.70), "m2": (0.62, 0.70), "e2": (0.86, 0.68), "a1": (0.36, 0.52), "a2": (0.64, 0.52),
       "pl": (0.50, 0.44)}
ROM = {"gr": (0.50, 0.05), "d1": (0.28, 0.16), "d2": (0.50, 0.14), "d3": (0.72, 0.16), "e1": (0.14, 0.31),
       "m1": (0.38, 0.30), "m2": (0.62, 0.30), "e2": (0.86, 0.31), "a1": (0.36, 0.42), "a2": (0.64, 0.42),
       "pl": (0.50, 0.50)}


def jogadores(roma=True, scp=True, mov=None, nomes=None):
    out = {}
    for ativo, eq, base_ in ((scp, "a", SCP), (roma, "b", ROM)):
        if not ativo:
            continue
        for jid, xy in base_.items():
            out[eq + jid] = jogador((nomes or {}).get(eq + jid, ""), eq, "", xy, (mov or {}).get(eq + jid))
    return out


VI = 0.15


def T(x):
    return x + VI


# ------------------------------------------------------------------ sobreposições

def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 108)
    pilula(d, W / 2, 760, "ROMA 25.ª · SPORTING 9.º", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "5 PONTOS  vs  10 PONTOS", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "0 GOLOS SOFRIDOS FORA", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.3)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUEM CEDE?", f1, "coral", int(255 * k))


def serie_roma(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    res = [("3–0", "Sassuolo", True), ("5–1", "Parma", True), ("2–2", "PSG", None), ("4–0", "Monza", True),
           ("0–1", "Bologna", False)]
    for i, (r, n, ok) in enumerate(res):
        k = suave((t - [0.6, 1.3, 2.6, 3.3, 4.6][i]) / 0.2)
        if k <= 0:
            continue
        y = 640 + i * 120
        estilo = "coral" if ok is False else "creme" if ok else "escuro"
        pilula(d, W / 2 - 230, y, r, fonte(PRETO, 64), estilo, int(255 * k), pad=34)
        d.text((W / 2 - 60, y), n.upper(), font=fonte(SANS_B, 44), fill=CREME + (int(255 * k),), anchor="lm")
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1290, "FIM DE 13 JOGOS SEM PERDER", fonte(SANS_B, 38), "coral", int(255 * k))


def baixas_roma(v, q, t):
    fundo(q, 560, 1200)
    d = q.d
    for i, (n, m) in enumerate((("WESLEY", "adutor · ~40 dias"), ("RENSCH", "adutor"), ("PELLEGRINI", "lesão"))):
        k = suave((t - [1.9, 2.5, 3.1][i]) / 0.25)
        if k <= 0:
            continue
        y = 670 + i * 170
        pilula(d, W / 2, y, n, fonte(PRETO, 70), "creme", int(255 * k), pad=46)
        d.text((W / 2, y + 80), m.upper(), font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(0.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1290, "SEGUNDO A IMPRENSA", fonte(SANS_B, 34), "escuro", int(255 * k))


def serie_scp(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    linhas = [("2–0", "LENS (FORA)", "creme"), ("1–0", "SHAKHTAR (FORA)", "creme")]
    for i, (r, n, est) in enumerate(linhas):
        k = suave((t - [2.7, 3.5][i]) / 0.2)
        if k <= 0:
            continue
        y = 700 + i * 140
        pilula(d, W / 2 - 250, y, r, fonte(PRETO, 70), est, int(255 * k), pad=36)
        d.text((W / 2 - 80, y), n, font=fonte(SANS_B, 40), fill=CREME + (int(255 * k),), anchor="lm")
    k = suave((t - T(6.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "0 GOLOS SOFRIDOS", fonte(PRETO, 66), "coral", int(255 * k), pad=40)
    k = suave((t - T(1.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "9.º · 10 PONTOS", fonte(SANS_B, 40), "escuro", int(255 * k))


def baixas_scp(v, q, t):
    fundo(q, 560, 1250)
    d = q.d
    for i, (n, m) in enumerate((("QUARESMA", "castigo (expulsão)"), ("IOANNIDIS", "lesão muscular"))):
        k = suave((t - [1.4, 2.7][i]) / 0.25)
        if k <= 0:
            continue
        y = 690 + i * 180
        pilula(d, W / 2, y, n, fonte(PRETO, 70), "creme", int(255 * k), pad=46)
        d.text((W / 2, y + 80), m.upper(), font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1120, "SEXTA: 3–2 AO MARÍTIMO", fonte(PRETO, 50), "coral", int(255 * k), pad=36)
        pilula(d, W / 2, 1220, "A PERDER E COM 10", fonte(SANS_B, 36), "escuro", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Roma", "Sporting", 66, 15, CORAL, suave((t - T(0.6)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 19%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Roma", "Sporting", 14, 10, CORAL, suave((t - T(5.6)) / 0.3), rotulo="Golos nos últimos 5 jogos")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · ROMA", fonte(PRETO, 86), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · SPORTING", fonte(PRETO, 86), "coral", int(255 * k), pad=60)
    k = suave((t - T(6.4)) / 0.25)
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
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · 20H00", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Roma", "Sporting", abrev=("ROM", "SCP"), cor_a=VERDE_SCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Goal, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.2, "Quem cede|amanhã?", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
             sobreposicao=gancho)
    c.t_capa = 6.9
    cena(8.8, "A Roma|em apuros", 1, jogadores(scp=False), vista="cheio", placar="0–0", minuto="25.ª",
         sobreposicao=serie_roma)
    cena(8.2, "Chega curta|à noite", 2, jogadores(scp=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_roma)
    cena(8.5, "O Sporting|não perde fora", 3, jogadores(roma=False), vista="cheio", placar="0–0", minuto="9.º",
         sobreposicao=serie_scp)
    cena(7.8, "Mas também|tem baixas", 4, jogadores(roma=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_scp)
    cena(10.4, "Os números que|ninguém te mostrou", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
         sobreposicao=numeros)
    cena(9.9, "A ou B?|Quem leva", 6, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
         sobreposicao=pergunta)
    c = cena(5.6, "Partilha com o teu|amigo sportinguista", 7, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 5.3
    return v, cenas


TIPO = "antevisao"
TEMA = "Roma vs Sporting: a 25.ª precisa de ganhar, o 9.º nunca perdeu fora (66% para a Roma)"
MATCH_ID = "20261208-UCL-roma-splisbon"
HORA = "19:30"
POSTS = {
    "tiktok": "A Roma é 25.ª e precisa de ganhar. O Sporting nunca perdeu fora na Europa 👀 Quem cede amanhã? "
              "#futebol #agenteclaudio #championsleague #sporting #futeboltiktok",
    "instagram": "Roma vs Sporting (terça, 20h): Roma 25.ª com 5 pontos, Sporting 9.º com 10 e sem sofrer golos fora "
                 "na Europa. O Agente Claudio dá 66% à Roma, 19% ao empate e 15% ao Sporting. Tu vais com quem: "
                 "A (Roma) ou B (Sporting)? #championsleague #sporting #roma #agenteclaudio +18",
    "youtube": {"titulo": "Roma vs Sporting: quem cede na Champions? #shorts",
                "descricao": "A Roma (25.ª, 5 pontos) recebe o Sporting (9.º, 10 pontos e 0 golos sofridos fora) "
                             "na Liga dos Campeões. Baixas, números e a previsão do Agente Claudio.\n"
                             "#championsleague #sporting #agenteclaudio"},
    "x": "Roma (25.ª) vs Sporting (9.º): o Agente Claudio dá 66% à Roma, mas o Sporting ainda não sofreu golos fora "
         "na Europa. A ou B? #championsleague #sporting",
}


def _desenho_unhas(d, caixa):
    """Mão de robô a roer unhas: um 'dedo' e uma bola de relógio a contar."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline=CORAL, width=14, fill=(34, 33, 31))
    for a in range(12):
        ang = math.radians(a * 30)
        d.line((cx + 120 * math.sin(ang), cy - 120 * math.cos(ang), cx + 140 * math.sin(ang),
                cy - 140 * math.cos(ang)), fill=CREME, width=8)
    d.line((cx, cy, cx, cy - 95), fill=CREME, width=12)
    d.line((cx, cy, cx + 70, cy + 30), fill=CORAL, width=12)
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=CREME)


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Sporting, a 24 horas do apito:", "desenho": _desenho_unhas,
     "baixo": "Roma em casa, 25.ª e a precisar de ganhar", "fala": "Calma. Eu só dou 15%. Mas ainda ninguém "
     "marcou fora.",
     "legenda": "A Roma precisa, o Sporting não perde fora… e o adepto não dorme 😅🤖 #championsleague #sporting "
                "#roma #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A tabela (pontos)", "dir": "O que a noite vai dizer",
     "desenho_esq": "placar:5–10", "desenho_dir": "placar:?–?",
     "baixo": "Antevisão do Agente Claudio: 66% Roma, 15% Sporting",
     "legenda": "Tabela é tabela, bola é bola ⚽🤖 #championsleague #sporting #roma #agenteclaudio +18"},
]
