"""Antevisão Benfica–Sp. Braga (Liga Portugal, 14.ª jornada, Luz, segunda 14 dez 2026, 20h15).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 14 dez 2026):
- slbenfica.pt (conferência de Marco Silva, 13/12): Bah e Lenglet dúvidas; Durán recuperado mas castigado (vermelho
  com o Santa Clara); Braga vem de derrota na Noruega.
- Flashscore, Dia de Jogo, Bola na Rede, Notícias ao Minuto: Tomás Araújo (5.º amarelo) e Durán castigados; Barreiro
  (cruzado) e Umeh lesionados; Braga sem Gabri Martínez (castigo, vermelho com o Arouca), Niakaté, Marqués e Wind;
  Lagerbielke dúvida (lesão muscular). Treinador do Braga: Franclim Carvalho (saída de Vicens). Árbitro: David Silva.
- Footballwhispers (13/12): Benfica 2.º, 34 pontos, a 3 do Porto, cinco vitórias seguidas na Liga; Braga 8.º, 21 pontos.
  Duelos: 28/12/25 Braga 2-2 Benfica e 11/05/26 Benfica 2-2 Braga (lista do próprio site).
- DIVERGÊNCIAS: Lenglet dado como apto por uns e dúvida por outros: não o menciono. Durán "lesão" (WhoScored) vs
  castigo (maioria): segui o castigo. Forma do Benfica VVVVV (Footballwhispers) vs VDVVV (Notícias ao Minuto) na
  liga/todas as provas: uso "5 vitórias seguidas na Liga" (Footballwhispers, forma só da Liga).
- Agente Claudio: Benfica 58% / empate 24% / Braga 18%, golos esperados 1,9-1,0. Sem cartão (antevisão).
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


def jogadores(bra=True, slb=True):
    out = {}
    for ativo, eq, b_ in ((slb, "a", SLB), (bra, "b", BRA)):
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
    pilula(d, W / 2, 760, "5 VITÓRIAS SEGUIDAS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "NA LIGA", f1, "coral", int(255 * k))
    k = suave((t - T(3.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "COM O BRAGA: 2–2  ·  2–2", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "HOJE QUEBRA?", f1, "coral", int(255 * k))


def tabela(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "BENFICA: 2.º · 34 PONTOS", fonte(PRETO, 60), "creme", int(255 * k), pad=46)
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "A 3 DO PORTO", fonte(PRETO, 64), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "BRAGA: 8.º · 21 PONTOS", fonte(PRETO, 56), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "ÚLTIMO: 0–1 NA NORUEGA", fonte(SANS_B, 36), "creme", int(255 * k))


def lista(itens, subtitulo, tempos):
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
            pilula(d, W / 2, 1290, subtitulo, fonte(SANS_B, 34), "escuro", int(255 * k))
    return f


baixas_slb = lista((("TOMÁS ARAÚJO", "castigo · 5 amarelos"), ("DURÁN", "castigo · vermelho"),
                    ("BARREIRO", "lesão · ligamento cruzado")), "SEGUNDO A IMPRENSA", [1.4, 3.0, 4.8])
baixas_bra = lista((("GABRI MARTÍNEZ", "castigo · vermelho"), ("NIAKATÉ", "lesão · tendão de Aquiles"),
                    ("LAGERBIELKE", "dúvida · lesão muscular")), "SEGUNDO A IMPRENSA", [1.4, 3.2, 5.0])


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Benfica", "Braga", 58, 18, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 24%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Benfica", "Braga", 1.9, 1.0, CORAL, suave((t - T(7.0)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · BENFICA GANHA", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · BRAGA SEGURA", fonte(PRETO, 66), "creme", int(255 * k), pad=60)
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
        pilula(d, W / 2, 1010, "APITO · 20H15", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("O Benfica ganha há cinco jogos seguidos na Liga. Mas os dois últimos duelos com o Braga acabaram em dois a "
     "dois. Hoje quebra?",
     "O Benfica ganha há 5 jogos seguidos na Liga. Mas os dois últimos duelos com o Braga acabaram em 2-2. "
     "Hoje quebra?"),
    ("O Benfica é segundo, com trinta e quatro pontos, a três do Porto. O Braga é oitavo, com vinte e um, e vem de "
     "uma derrota por um a zero na Noruega.",
     "O Benfica é 2.º, com 34 pontos, a 3 do Porto. O Braga é 8.º, com 21, e vem de uma derrota por 1-0 na Noruega."),
    ("Só que a Luz tem baixas: o Tomás Araújo e o Durán estão castigados, e o Barreiro tem uma lesão grave no "
     "joelho.",
     "Só que a Luz tem baixas: o Tomás Araújo e o Durán estão castigados, e o Barreiro tem uma lesão grave no "
     "joelho."),
    ("O Braga, de Franclim Carvalho, também chega desfalcado: o Gabri Martínez está castigado, o Niakaté e o "
     "Marqués estão lesionados e o Lagerbielke é dúvida.",
     "O Braga, de Franclim Carvalho, também chega desfalcado: o Gabri Martínez está castigado, o Niakaté e o "
     "Marqués estão lesionados e o Lagerbielke é dúvida."),
    ("E os números? O Agente Claudio dá cinquenta e oito por cento ao Benfica, vinte e quatro ao empate e "
     "dezoito ao Braga. Esperam-se quase dois golos para as águias e um para os minhotos.",
     "E os números? O Agente Claudio dá 58% ao Benfica, 24% ao empate e 18% ao Braga. Esperam-se quase 2 golos "
     "para as águias e 1 para os minhotos."),
    ("Benfica a manter a série ou Braga a segurar o ponto? Comenta A, vitória do Benfica, ou B, o Braga aguenta. "
     "As previsões estão na rede vizinha, link na bio.",
     "Benfica a manter a série ou Braga a segurar o ponto? Comenta A, vitória do Benfica, ou B, o Braga aguenta. "
     "As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo benfiquista que jura que não está nervoso… mas já ensaiou o festejo do primeiro "
     "golo três vezes.",
     "Partilha com o teu amigo benfiquista que jura que não está nervoso… mas já ensaiou o festejo do 1.º "
     "golo 3 vezes."),
]
REF_VOZ = [7.17, 8.33, 6.41, 8.72, 10.37, 8.83, 6.96]


def construir():
    v = VideoV2("Benfica", "Sp Braga", abrev=("SLB", "SCB"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, SL Benfica, Flashscore, Bola na Rede e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(5.6, "5 vitórias|seguidas", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H15",
             sobreposicao=gancho)
    c.t_capa = 4.9
    cena(8.8, "A 3 pontos|do Porto", 1, jogadores(bra=False), vista="cheio", placar="0–0", minuto="2.º",
         sobreposicao=tabela)
    cena(7.4, "A Luz chega|com baixas", 2, jogadores(bra=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_slb)
    cena(9.4, "E o Braga|também", 3, jogadores(slb=False), vista="cheio", placar="0–0", minuto="8.º",
         sobreposicao=baixas_bra)
    cena(11.2, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0", minuto="20H15",
         sobreposicao=numeros)
    cena(9.8, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H15",
         sobreposicao=pergunta)
    c = cena(7.0, "Partilha com o teu|amigo benfiquista", 6, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 6.6
    return v, cenas


TIPO = "antevisao"
TEMA = "Benfica vs Braga: 5 vitórias seguidas na Liga, mas dois 2-2 com o Braga (58% para o Benfica)"
MATCH_ID = "20261214-P1-benfica-spbraga"
HORA = "19:30"
POSTS = {
    "tiktok": "O Benfica ganha há 5 jogos seguidos… mas os dois últimos com o Braga acabaram 2-2 👀 Hoje quebra? "
              "#futebol #agenteclaudio #benfica #ligaportugal #futeboltiktok",
    "instagram": "Benfica vs Braga (hoje, 20h15, Luz): o Benfica (2.º, 34 pts) leva 5 vitórias seguidas na Liga, mas "
                 "empatou 2-2 nos dois últimos duelos com o Braga (8.º, 21 pts). Sem Tomás Araújo e Durán "
                 "(castigos); o Braga sem Gabri Martínez. O Agente Claudio dá 58% ao Benfica, 24% ao empate e 18% "
                 "ao Braga. A (Benfica) ou B (Braga)? #benfica #ligaportugal #sporting #agenteclaudio +18",
    "youtube": {"titulo": "Benfica vs Braga: a série quebra hoje? #shorts",
                "descricao": "5 vitórias seguidas na Liga, mas dois 2-2 com o Braga. Baixas, números e a previsão "
                             "do Agente Claudio para a Luz.\n#benfica #ligaportugal #agenteclaudio"},
    "x": "Benfica vs Braga (20h15): 5 vitórias seguidas na Liga, mas dois 2-2 com o Braga. Agente Claudio: "
         "58% Benfica, 24% empate, 18% Braga. A ou B? #benfica #ligaportugal",
}


def _desenho_festejo(d, caixa):
    """Bola de futebol com o aviso '1.º golo (ensaio)'."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = 140
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(34, 33, 31), width=10)
    d.regular_polygon((cx, cy, 50), 5, fill=(34, 33, 31))
    d.text((cx, cy + r + 40), "ENSAIO 3/3", font=fonte(PRETO, 54), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Benfica, antes do apito:", "desenho": _desenho_festejo,
     "baixo": "5 vitórias seguidas, mas 2-2 com o Braga", "fala": "Eu dou 58%. Ele ainda está a ensaiar.",
     "legenda": "Confiança é isto: ensaiar o festejo antes do golo 😅🤖 #benfica #ligaportugal #sporting "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A série do Benfica", "dir": "O que a Luz vai dizer",
     "desenho_esq": "placar:5V", "desenho_dir": "placar:?–?",
     "baixo": "Antevisão do Agente Claudio: 58% Benfica, 24% empate, 18% Braga",
     "legenda": "Séries são séries, bola é bola ⚽🤖 #benfica #ligaportugal #braga #agenteclaudio +18"},
]
