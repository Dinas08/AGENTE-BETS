"""Antevisão Sporting–Estoril (Liga Portugal, 15.ª jornada, terça 22 dez 2026, 20h45, Alvalade).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 20 dez 2026):
- ESPN (classificação, 20/12): Sporting 3.º, 30 pontos em 14 jogos, 31 golos marcados e 15 sofridos; Porto 40 e
  Benfica 37; Estoril 18.º e último, 6 pontos em 13 jogos, 1 vitória, 8 golos marcados e 23 sofridos.
- A Bola (19 e 20/12): Nuno Santos com lesão muscular e Maxi Araújo castigado (5.º amarelo com o Gil Vicente) são as
  duas baixas confirmadas, salvo surpresa; conferência de Paulo Fonseca segunda 12h30; dérbi na Luz a 29 de dezembro;
  plantel bem-disposto após o 7-1 ao Atlético CP na Taça.
- WhoScored (preview): Sporting marcou 2+ golos em 7 dos últimos 9 jogos com o Estoril (fonte única, não uso).
- Ficha do Estoril: a única vitória foi 2-0 ao Santa Clara a 12/12.
- DIVERGÊNCIAS: nenhuma nos números usados. Onze provável por confirmar: não o menciono.
- Agente Claudio: Sporting 89% / empate 8% / Estoril 4%, golos esperados 3,7-0,9. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
VERDE = (20, 130, 75)

SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
EST = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(fam=True, fcp=True):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", SCP), (fam, "b", EST)):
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
    pilula(d, W / 2, 760, "ÚLTIMO: 8 GOLOS EM 13 JOGOS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "ESTORIL · 1 VITÓRIA", f1, "coral", int(255 * k), pad=50)
    k = suave((t - T(5.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "SPORTING: 7-1 NA TAÇA", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(7.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUANTOS HOJE?", f1, "coral", int(255 * k))


def tabela(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "SPORTING: 3.º · 30 PONTOS", fonte(PRETO, 60), "coral", int(255 * k), pad=46)
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 860, "A 7 DO BENFICA", fonte(PRETO, 64), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "ESTORIL: 18.º · 6 PONTOS", fonte(PRETO, 54), "escuro", int(255 * k), pad=40)
    k = suave((t - T(5.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "DÉRBI NA LUZ A 29 DEZ", fonte(SANS_B, 38), "creme", int(255 * k))


def sporting(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 31, 15, CORAL, suave((t - T(1.2)) / 0.3), rotulo="Sporting na Liga")
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "SEM MAXI ARAÚJO", fonte(PRETO, 54), "coral", int(255 * k), pad=44)
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "CASTIGADO · 5.º AMARELO", fonte(PRETO, 44), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "NUNO SANTOS: LESÃO MUSCULAR", fonte(SANS_B, 38), "creme", int(255 * k))


def estoril(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 8, 23, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Estoril na Liga")
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "A ÚNICA VITÓRIA: 2-0", fonte(PRETO, 54), "coral", int(255 * k), pad=44)
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "AO SANTA CLARA · 12 DEZ", fonte(PRETO, 44), "escuro", int(255 * k), pad=40)
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "9 DERROTAS EM 13 JOGOS", fonte(SANS_B, 38), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Estoril + empate", "Sporting", 12, 89, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "ESTORIL 4% · EMPATE 8%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Estoril", "Sporting", 0.9, 3.7, CORAL, suave((t - T(6.3)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · 3 GOLOS OU MAIS", fonte(PRETO, 68), "coral", int(255 * k), pad=60)
    k = suave((t - T(3.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · O ESTORIL SEGURA", fonte(PRETO, 58), "creme", int(255 * k), pad=60)
    k = suave((t - T(6.5)) / 0.25)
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
        pilula(d, W / 2, 1010, "APITO · TERÇA 20H45", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("O último da Liga só marcou oito golos em treze jogos e só ganhou uma vez. Agora vai a Alvalade, onde o "
     "Sporting acabou de marcar sete. Quantos vão ser hoje?",
     "O último da Liga só marcou 8 golos em 13 jogos e só ganhou uma vez. Agora vai a Alvalade, onde o Sporting "
     "acabou de marcar 7. Quantos vão ser hoje?"),
    ("O Sporting é terceiro, com trinta pontos, a sete do Benfica. O Estoril é último, com seis. E o dérbi na Luz "
     "está marcado para vinte e nove de dezembro.",
     "O Sporting é 3.º, com 30 pontos, a 7 do Benfica. O Estoril é último, com 6. E o dérbi na Luz está marcado "
     "para 29 de dezembro."),
    ("Os leões marcaram trinta e um golos e sofreram quinze. Mas o Paulo Fonseca não conta com o Maxi Araújo, "
     "castigado, nem com o Nuno Santos, lesionado.",
     "Os leões marcaram 31 golos e sofreram 15. Mas Paulo Fonseca não conta com o Maxi Araújo, castigado, nem com "
     "o Nuno Santos, lesionado."),
    ("O Estoril marcou oito golos e sofreu vinte e três, com nove derrotas em treze jogos. A única vitória foi "
     "dois a zero ao Santa Clara, a doze de dezembro.",
     "O Estoril marcou 8 golos e sofreu 23, com 9 derrotas em 13 jogos. A única vitória foi 2-0 ao Santa Clara, a "
     "12 de dezembro."),
    ("E os números? O Agente Claudio dá oitenta e nove por cento ao Sporting, oito ao empate e só quatro ao "
     "Estoril. Esperam-se quase quatro golos para os leões e menos de um para o Estoril.",
     "E os números? O Agente Claudio dá 89% ao Sporting, 8% ao empate e só 4% ao Estoril. Esperam-se quase 4 "
     "golos para os leões e menos de 1 para o Estoril."),
    ("Três golos ou mais, ou o Estoril aguenta? Comenta A, três golos ou mais, ou B, o Estoril segura. As "
     "previsões estão na rede vizinha, link na bio.",
     "3 golos ou mais, ou o Estoril aguenta? Comenta A, 3 golos ou mais, ou B, o Estoril segura. As previsões "
     "estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo sportinguista que já está a contar os golos… e ainda nem se sentou no sofá.",
     "Partilha com o teu amigo sportinguista que já está a contar os golos… e ainda nem se sentou no sofá."),
]
REF_VOZ = [8.88, 8.61, 8.44, 8.66, 10.42, 8.28, 5.8]


def construir():
    v = VideoV2("Sporting", "Estoril", abrev=("SCP", "EST"), cor_a=VERDE, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "O último da Liga|em Alvalade", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="20H45", sobreposicao=gancho)
    c.t_capa = 5.2
    cena(REF_VOZ[1] + 0.3, "3.º contra|o último", 1, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="3.º", sobreposicao=tabela)
    cena(REF_VOZ[2] + 0.3, "O Sporting|sem dois", 2, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="15", sobreposicao=sporting)
    cena(REF_VOZ[3] + 0.3, "O Estoril|e a única vitória", 3, jogadores(fcp=False), vista="cheio", placar="0–0",
         minuto="18.º", sobreposicao=estoril)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|Quantos golos", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo sportinguista", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.4
    return v, cenas


TIPO = "antevisao"
TEMA = "Sporting vs Estoril: o último da Liga, 8 golos em 13 jogos, vai a Alvalade (89% para o Sporting)"
MATCH_ID = "20261222-P1-splisbon-estoril"
HORA = "20:00"
POSTS = {
    "tiktok": "O último da Liga só marcou 8 golos em 13 jogos 👀 E vai a Alvalade, onde o Sporting acabou de "
              "marcar 7. Quantos hoje? #futebol #agenteclaudio #sporting #ligaportugal #futeboltiktok",
    "instagram": "Sporting vs Estoril (terça, 20h45, Alvalade): o Sporting (3.º, 30 pts) tem 31 golos marcados e 15 "
                 "sofridos, mas sem Maxi Araújo (castigado) e Nuno Santos (lesão). O Estoril (18.º, 6 pts) tem 1 "
                 "vitória e 8 golos em 13 jogos. O Agente Claudio dá 89% ao Sporting, 8% ao empate e 4% ao "
                 "Estoril. A (3+ golos) ou B (o Estoril segura)? #sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Sporting vs Estoril: o último da Liga vai a Alvalade #shorts",
                "descricao": "8 golos em 13 jogos contra o ataque que fez 7 na Taça. Números e a previsão do "
                             "Agente Claudio para Sporting–Estoril.\n#sporting #ligaportugal #agenteclaudio"},
    "x": "Sporting vs Estoril (terça, 20h45): o último da Liga, com 8 golos em 13 jogos, vai a Alvalade. Agente "
         "Claudio: 89% Sporting, 8% empate, 4% Estoril. A ou B? #sporting #ligaportugal",
}


def _desenho_calc(d, caixa):
    """Calculadora com 0 golos... a contar muito."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc = (34, 33, 31)
    d.rounded_rectangle((cx - 120, cy - 150, cx + 120, cy + 150), 24, fill=CREME, outline=esc, width=10)
    d.rectangle((cx - 95, cy - 125, cx + 95, cy - 50), fill=VERDE, outline=esc, width=6)
    d.text((cx + 85, cy - 88), "7+", font=fonte(PRETO, 60), fill=CREME, anchor="rm")
    for r in range(3):
        for c in range(3):
            d.ellipse((cx - 85 + c * 65, cy - 20 + r * 55, cx - 45 + c * 65, cy + 20 + r * 55), fill=CORAL, outline=esc, width=4)


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Sporting, terça às 20h45:", "desenho": _desenho_calc,
     "baixo": "A calculadora aquecida para contar golos", "fala": "Eu dou 89%. Ele já tem a conta feita.",
     "legenda": "Há contas que se fazem antes do apito 🤖⚽ #sporting #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Os golos do Estoril em 13 jogos", "dir": "Os golos do Sporting numa noite",
     "desenho_esq": "placar:8", "desenho_dir": "placar:7",
     "baixo": "8 do Estoril na Liga vs 7 do Sporting na Taça (7-1) · Agente Claudio: 89% Sporting",
     "legenda": "Quando o pior ataque da Liga chega a Alvalade 🤖 #sporting #ligaportugal #estoril "
                "#agenteclaudio +18"},
]
