"""Antevisão Liverpool–Porto (Liga dos Campeões, 6.ª jornada da fase de liga, Anfield, quarta 9 dez 2026, 20h00).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 8 dez 2026):
- Goal (preview de 8/12) e Sports Mole (preview): classificação da fase de liga: Liverpool 5.º com 12 pontos
  (4 vitórias, 1 derrota), Porto 22.º com 6 pontos (3 derrotas seguidas no arranque, depois 2 vitórias, a última
  1-0 em Feyenoord). Liverpool perdeu 0-3 em Chelsea no sábado (Barcola expulso: castigo só nos jogos da Premier
  League, por isso joga na Champions; Mac Allister também falha só o jogo de Leeds). Porto: 2-2 em Santa Clara.
- Baixas (Sports Mole, Goal, Read Liverpool FC, Liverpool.com): Liverpool sem Gakpo (gémeo) e Gravenberch
  (calcanhar), Ekitike de longa duração, Frimpong dúvida (doente). Porto sem Vasco Sousa (volta em janeiro),
  Smalling fora da lista da Champions, Giménez dúvida (Liverpool.com, DaveOCKOP; o Sports Mole não o refere).
- DIVERGÊNCIAS: o "histórico" da Goal (4V-1E-0D, jogos em 2026) contradiz o Sports Mole (Porto nunca ganhou ao
  Liverpool, último jogo em nov 2021): NÃO uso histórico. Sports Mole diz Porto "9 jogos sem perder"; a Goal diz
  5: digo só "a última vitória foi em Feyenoord". Hora 20h00 em Inglaterra (a Goal mostra 15h00 por fuso).
- Agente Claudio: Liverpool 52% / empate 24% / Porto 24%, golos esperados 1,8-1,3. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (0, 80, 150)

FALAS = [
    ("O Porto é o líder em Portugal, mas é só o vigésimo segundo na Europa. E amanhã joga em Anfield. "
     "Dá para sonhar?",
     "O Porto é líder em Portugal, mas é só o 22.º na Europa. E amanhã joga em Anfield. Dá para sonhar?"),
    ("O Porto perdeu os três primeiros jogos da Champions. Depois ganhou dois, o último um a zero em "
     "Feyenoord, e tem seis pontos.",
     "O Porto perdeu os 3 primeiros jogos da Champions. Depois ganhou 2, o último 1-0 em Feyenoord, e tem 6 pontos."),
    ("Só que chega com baixas: o Vasco Sousa só volta em janeiro, o Smólin nem está na lista da Champions e o "
     "Himénez é dúvida.",
     "Só que chega com baixas: o Vasco Sousa só volta em janeiro, o Smalling nem está na lista da Champions e o "
     "Giménez é dúvida."),
    ("O Liverpool é quinto, com doze pontos. Mas no sábado perdeu três a zero em Chelsea, e o Barcola foi "
     "expulso. Esse castigo só vale na Premier League, por isso joga com o Porto.",
     "O Liverpool é 5.º, com 12 pontos. Mas no sábado perdeu 3-0 em Chelsea, e o Barcola foi expulso. Esse "
     "castigo só vale na Premier League, por isso joga com o Porto."),
    ("E também não está inteiro: o Gakpo e o Gravenberch estão fora, e o Frimpong esteve doente.",
     "E também não está inteiro: o Gakpo e o Gravenberch estão fora, e o Frimpong esteve doente."),
    ("E os números? O Agente Claudio dá cinquenta e dois por cento ao Liverpool, vinte e quatro ao empate e "
     "vinte e quatro ao Porto. Espera-se um golo e oito para um, e um golo e três para o outro.",
     "E os números? O Agente Claudio dá 52% ao Liverpool, 24% ao empate e 24% ao Porto. Esperam-se 1,8 golos "
     "para um e 1,3 para o outro."),
    ("Um Liverpool ferido contra um Porto em crescimento. Quem leva isto? Comenta A, Liverpool, ou B, Porto. "
     "As previsões estão na rede vizinha, link na bio.",
     "Um Liverpool ferido contra um Porto em crescimento. Quem leva isto? Comenta A, Liverpool, ou B, Porto. "
     "As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo portista que já anda a treinar o grito de golo em inglês.",
     "Partilha com o teu amigo portista que já anda a treinar o grito de golo em inglês."),
]
REF_VOZ = [6.41, 7.12, 6.96, 9.93, 5.25, 10.81, 8.61, 4.81]

# Porto "a" ataca para cima; Liverpool "b" em baixo. Onzes ainda não publicados: ilustrativos, sem nomes.
FCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
LIV = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(liv=True, fcp=True, mov=None):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", FCP), (liv, "b", LIV)):
        if not ativo:
            continue
        for jid, xy in b_.items():
            out[eq + jid] = jogador("", eq, "", xy, (mov or {}).get(eq + jid))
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
    pilula(d, W / 2, 760, "PORTO 1.º EM PORTUGAL", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "22.º NA CHAMPIONS", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "6 PONTOS  vs  12", fonte(PRETO, 60), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "DÁ PARA SONHAR?", f1, "coral", int(255 * k))


def serie_porto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    res = [("DERROTA", "creme"), ("DERROTA", "creme"), ("DERROTA", "creme"), ("VITÓRIA", "coral"), ("VITÓRIA", "coral")]
    for i, (n, est) in enumerate(res):
        k = suave((t - [0.4, 1.0, 1.6, 3.2, 4.2][i]) / 0.2)
        if k <= 0:
            continue
        pilula(d, W / 2, 650 + i * 105, f"{i + 1}.º JOGO · {n}", fonte(PRETO, 52), est, int(255 * k), pad=34)
    k = suave((t - T(4.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1230, "ÚLTIMA: 0–1 EM FEYENOORD", fonte(PRETO, 44), "escuro", int(255 * k))
    k = suave((t - T(6.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1310, "6 PONTOS · 22.º", fonte(SANS_B, 36), "coral", int(255 * k))


def lista_baixas(itens, subtitulo, tempos, y_sub=1290):
    def f(v, q, t):
        fundo(q, 560, 1330)
        d = q.d
        for i, (n, m) in enumerate(itens):
            k = suave((t - tempos[i]) / 0.25)
            if k <= 0:
                continue
            y = 670 + i * 170
            pilula(d, W / 2, y, n, fonte(PRETO, 70), "creme", int(255 * k), pad=46)
            d.text((W / 2, y + 80), m.upper(), font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),), anchor="mm")
        k = suave((t - T(0.8)) / 0.25)
        if k > 0:
            pilula(d, W / 2, y_sub, subtitulo, fonte(SANS_B, 34), "escuro", int(255 * k))
    return f


baixas_porto = lista_baixas((("VASCO SOUSA", "perna · volta em janeiro"), ("SMALLING", "fora da lista da UCL"),
                             ("GIMÉNEZ", "dúvida")), "SEGUNDO A IMPRENSA", [1.5, 3.4, 5.5])
baixas_liv = lista_baixas((("GAKPO", "lesão"), ("GRAVENBERCH", "lesão"), ("FRIMPONG", "doente · dúvida")),
                          "SEGUNDO A IMPRENSA", [1.5, 2.2, 3.6])


def serie_liv(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.5) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "5.º · 12 PONTOS", fonte(PRETO, 70), "creme", int(255 * k), pad=46)
    k = suave((t - T(3.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "SÁBADO: CHELSEA 3–0", fonte(PRETO, 58), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "BARCOLA EXPULSO", fonte(PRETO, 56), "escuro", int(255 * k), pad=40)
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "CASTIGO SÓ NA PREMIER LEAGUE", fonte(SANS_B, 36), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Liverpool", "Porto", 52, 24, CORAL, suave((t - T(2.6)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 24%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Liverpool", "Porto", 1.8, 1.3, CORAL, suave((t - T(7.1)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · LIVERPOOL", fonte(PRETO, 80), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.7)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · PORTO", fonte(PRETO, 86), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.6)) / 0.25)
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
        pilula(d, W / 2, 1010, "APITO · 20H00", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Liverpool", "Porto", abrev=("LIV", "POR"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Goal, Sports Mole e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(6.6, "Líder em Portugal|22.º na Europa", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
             sobreposicao=gancho)
    c.t_capa = 6.3
    cena(7.8, "O Porto|arrancou mal", 1, jogadores(liv=False), vista="cheio", placar="0–0", minuto="22.º",
         sobreposicao=serie_porto)
    cena(7.2, "Chega com|baixas", 2, jogadores(liv=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_porto)
    cena(10.2, "O Liverpool|vem ferido", 3, jogadores(fcp=False), vista="cheio", placar="0–0", minuto="5.º",
         sobreposicao=serie_liv)
    cena(6.2, "Também não|está inteiro", 4, jogadores(fcp=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_liv)
    cena(11.4, "Os números que|ninguém te mostrou", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
         sobreposicao=numeros)
    cena(9.8, "A ou B?|Quem leva", 6, jogadores(), vista="cheio", placar="0–0", minuto="20H00",
         sobreposicao=pergunta)
    c = cena(5.4, "Partilha com o teu|amigo portista", 7, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 5.1
    return v, cenas


TIPO = "antevisao"
TEMA = "Liverpool vs Porto: o líder da Liga vai a Anfield sendo 22.º na Champions (52% para o Liverpool)"
MATCH_ID = "20261209-UCL-liverpool-porto"
HORA = "12:30"
POSTS = {
    "tiktok": "O Porto lidera em Portugal mas é só 22.º na Champions… e amanhã joga em Anfield 👀 Dá para sonhar? "
              "#futebol #agenteclaudio #championsleague #fcporto #futeboltiktok",
    "instagram": "Liverpool vs Porto (quarta, 20h): Liverpool 5.º com 12 pontos mas vem de 0-3 em Chelsea; Porto 22.º "
                 "com 6, sem Vasco Sousa e com Giménez em dúvida. O Agente Claudio dá 52% ao Liverpool, 24% ao empate "
                 "e 24% ao Porto. A (Liverpool) ou B (Porto)? #championsleague #fcporto #liverpool #agenteclaudio +18",
    "youtube": {"titulo": "Liverpool vs Porto: dá para sonhar em Anfield? #shorts",
                "descricao": "O Liverpool (5.º, 12 pontos) recebe o Porto (22.º, 6 pontos) na Liga dos Campeões. "
                             "Baixas, números e a previsão do Agente Claudio.\n"
                             "#championsleague #fcporto #agenteclaudio"},
    "x": "Liverpool (5.º) vs Porto (22.º): o Agente Claudio dá 52% ao Liverpool, 24% ao empate e 24% ao Porto. "
         "Vem de 0-3 em Chelsea, o Porto vem de 1-0 em Feyenoord. A ou B? #championsleague #fcporto",
}


def _desenho_grito(d, caixa):
    """Balão de fala com 'GOAL!' — o grito de golo em inglês."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 230, cy - 110, cx + 230, cy + 80), radius=50, fill=CREME)
    d.polygon([(cx - 60, cy + 70), (cx - 120, cy + 150), (cx + 10, cy + 70)], fill=CREME)
    d.text((cx, cy - 15), "GOOOAL!", font=fonte(PRETO, 110), fill=(34, 33, 31), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Porto, a ensaiar para Anfield:", "desenho": _desenho_grito,
     "baixo": "22.º na Champions, líder em Portugal", "fala": "Eu dou 24%. Mas o inglês está treinado.",
     "legenda": "O Porto treina o grito de golo em inglês 😅🤖 #championsleague #fcporto #liverpool "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A classificação (pontos)", "dir": "O que Anfield vai dizer",
     "desenho_esq": "placar:12–6", "desenho_dir": "placar:?–?",
     "baixo": "Antevisão do Agente Claudio: 52% Liverpool, 24% Porto",
     "legenda": "Tabela é tabela, bola é bola ⚽🤖 #championsleague #fcporto #liverpool #agenteclaudio +18"},
]
