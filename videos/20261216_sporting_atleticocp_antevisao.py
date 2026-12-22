"""Antevisão Sporting–Atlético CP (Taça de Portugal, 5.ª eliminatória/oitavos, Alvalade, quarta 16 dez 2026, 20h45).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 15-16 dez 2026):
- Flashscore PT (conferência de Paulo Fonseca, 15/12): Suárez descansa e não vai com o grupo; Nuno Santos lesionado
  (recaída); Callai na baliza; Fonseca promete "equipa forte" com algumas mudanças.
- Dia de Jogo (15/12), O Jogo, Record: Pedro D'Oliveira, 30 anos, "há três anos estava nos distritais"; Atlético
  (Liga 3) eliminou Olímpico do Montijo, Lagoa, Vizela e Casa Pia; empatou 2-2 com a Covilhã no sábado.
- Pollar/zerozero: 1.º duelo oficial em quase 50 anos; Sporting ganhou 7 de 8 duelos na Taça (último em 1975);
  em todas as provas 54 vitórias do Sporting contra 6 do Atlético (fonte única: não é dito como certo na voz).
- DIVERGÊNCIAS: guarda-redes: Callai (Flashscore, Notícias ao Minuto, SAPO) vs Kanuai (Observador): segui Callai
  (palavra do treinador). Classificação do Sporting dada de forma incoerente: não a menciono.
- ATENÇÃO: o modelo do Agente tem este jogo como "Sp Lisbon vs Athletico-PR" (equipa brasileira, nome trocado);
  por isso NÃO uso as percentagens (86/10/4) nem os golos esperados. Sem cartão do Agente.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
VERM = (20, 130, 75)

SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
ATL = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(bra=True, slb=True):
    out = {}
    for ativo, eq, b_ in ((slb, "a", SCP), (bra, "b", ATL)):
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
    pilula(d, W / 2, 760, "TREINADOR: 30 ANOS", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "HÁ 3 ANOS: DISTRITAIS", f1, "coral", int(255 * k), pad=40)
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "HOJE: ALVALADE", fonte(PRETO, 66), "creme", int(255 * k), pad=44)
    k = suave((t - T(5.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "TAÇA DE PORTUGAL · 20H45", fonte(SANS_B, 38), "escuro", int(255 * k))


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


rota = lista((("LAGOA", "Liga 3 · eliminado"), ("VIZELA", "2.ª Liga · eliminado"),
              ("CASA PIA", "1.ª Liga · eliminado")), "O CAMINHO DO ATLÉTICO", [5.2, 5.8, 6.5])
sporting = lista((("CALLAI", "na baliza"), ("SUÁREZ", "descansa · fora da convocatória"),
                  ("NUNO SANTOS", "lesão · recaída")), "SEGUNDO A IMPRENSA", [4.3, 5.5, 6.7])


def historia(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 700, "NA TAÇA: 7 EM 8", fonte(PRETO, 72), "coral", int(255 * k), pad=44)
    k = suave((t - T(5.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "ÚLTIMO DUELO: 1975", fonte(PRETO, 60), "escuro", int(255 * k), pad=40)
    k = suave((t - T(7.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1100, "1.º DUELO EM QUASE 50 ANOS", fonte(PRETO, 52), "creme", int(255 * k), pad=44)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Sporting", "Atlético", 54, 6, CORAL, suave((t - T(1.6)) / 0.3), rotulo="Vitórias nos duelos")
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1000, "O TREINADOR: «SEM MEDO»", fonte(PRETO, 54), "coral", int(255 * k), pad=44)


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · SPORTING PASSA", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.7)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · SURPRESA", fonte(PRETO, 66), "creme", int(255 * k), pad=60)
    k = suave((t - T(6.6)) / 0.25)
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
        pilula(d, W / 2, 1010, "APITO · 20H45", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Há três anos, este treinador estava nos distritais. Hoje leva o Atlético a Alvalade para tentar eliminar o "
     "Sporting. Como?",
     "Há 3 anos, este treinador estava nos distritais. Hoje leva o Atlético a Alvalade para tentar eliminar o "
     "Sporting. Como?"),
    ("O Atlético é da Liga 3 e tem trinta anos de treinador, o Pedro D'Oliveira. Pelo caminho deixou o Lagoa, o "
     "Vizela e o Casa Pia, que é da primeira divisão.",
     "O Atlético é da Liga 3 e o treinador, Pedro D'Oliveira, tem 30 anos. Pelo caminho deixou o Lagoa, o Vizela e "
     "o Casa Pia, que é da 1.ª divisão."),
    ("O Sporting vem de um quatro a zero ao Gil Vicente e, com o Paulo Fonseca, joga com o Callai na baliza. O Suárez "
     "descansa e o Nuno Santos continua lesionado.",
     "O Sporting vem de um 4-0 ao Gil Vicente e, com Paulo Fonseca, joga com o Callai na baliza. O Suárez "
     "descansa e o Nuno Santos continua lesionado."),
    ("Na Taça, o Sporting ganhou sete dos oito duelos com o Atlético. O último foi em mil novecentos e setenta e "
     "cinco. É o primeiro encontro em quase cinquenta anos.",
     "Na Taça, o Sporting ganhou 7 dos 8 duelos com o Atlético. O último foi em 1975. É o 1.º encontro em quase "
     "50 anos."),
    ("Nas contas de sempre, são cinquenta e quatro vitórias leoninas contra seis do Atlético. Mas a Taça é a "
     "Taça: o treinador jura que não vai com medo.",
     "Nas contas de sempre, são 54 vitórias leoninas contra 6 do Atlético. Mas a Taça é a Taça: o treinador jura "
     "que não vai com medo."),
    ("Sporting a passar sem sustos ou surpresa em Alvalade? Comenta A, o Sporting passa, ou B, a surpresa. "
     "As previsões estão na rede vizinha, link na bio.",
     "Sporting a passar sem sustos ou surpresa em Alvalade? Comenta A, o Sporting passa, ou B, a surpresa. "
     "As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo sportinguista que diz que é só um jogo com a Liga 3… mas já confirmou a hora do "
     "apito quatro vezes.",
     "Partilha com o teu amigo sportinguista que diz que é só um jogo com a Liga 3… mas já confirmou a hora do "
     "apito 4 vezes."),
]
REF_VOZ = [7.01, 8.72, 8.72, 9.10, 8.39, 8.50, 7.12]


def construir():
    v = VideoV2("Sporting", "Atlético CP", abrev=("SCP", "ACP"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Flashscore, Dia de Jogo, Record e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Há 3 anos|nos distritais", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="20H45", sobreposicao=gancho)
    c.t_capa = 4.9
    cena(REF_VOZ[1] + 0.3, "A Liga 3|vai a Alvalade", 1, jogadores(slb=False), vista="cheio", placar="0–0",
         minuto="LIGA 3", sobreposicao=rota)
    cena(REF_VOZ[2] + 0.3, "O Sporting|muda", 2, jogadores(bra=False), vista="cheio", placar="0–0",
         minuto="ONZE", sobreposicao=sporting)
    cena(REF_VOZ[3] + 0.3, "7 em 8|na Taça", 3, jogadores(), vista="cheio", placar="0–0", minuto="1975",
         sobreposicao=historia)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="54–6", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
         sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo sportinguista", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.6
    return v, cenas


TIPO = "antevisao"
TEMA = "Sporting vs Atlético CP: o treinador de 30 anos que há 3 anos estava nos distritais"
MATCH_ID = "20261216-TP-splisbon-athleticopr"
HORA = "19:30"
POSTS = {
    "tiktok": "Há 3 anos estava nos distritais. Hoje leva a Liga 3 a Alvalade para eliminar o Sporting 👀 "
              "#futebol #agenteclaudio #sporting #tacadeportugal #futeboltiktok",
    "instagram": "Sporting vs Atlético CP (hoje, 20h45, Alvalade, Taça de Portugal): o Atlético, da Liga 3, "
                 "eliminou Lagoa, Vizela e Casa Pia e o treinador, Pedro D'Oliveira (30 anos), diz que vai "
                 "para ganhar. O Sporting leva Callai na baliza e sem Suárez, que descansa. 7 vitórias em 8 "
                 "duelos na Taça. A (Sporting passa) ou B (surpresa)? #sporting #tacadeportugal #agenteclaudio +18",
    "youtube": {"titulo": "Sporting vs Atlético CP: a Liga 3 em Alvalade #shorts",
                "descricao": "O treinador de 30 anos que há 3 anos estava nos distritais leva o Atlético a "
                             "Alvalade. Caminho, baixas e história do duelo.\n#sporting #tacadeportugal "
                             "#agenteclaudio"},
    "x": "Sporting vs Atlético CP (20h45): o treinador de 30 anos que há 3 anos estava nos distritais leva a "
         "Liga 3 a Alvalade. A (Sporting passa) ou B (surpresa)? #sporting #tacadeportugal",
}


def _desenho_taca(d, caixa):
    """Bola com o aviso 'distritais' (o mesmo treinador, 3 anos depois)."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = 140
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(34, 33, 31), width=10)
    d.regular_polygon((cx, cy, 50), 5, fill=(34, 33, 31))
    d.text((cx, cy + r + 40), "LIGA 3 → ALVALADE", font=fonte(PRETO, 50), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Atlético, a caminho de Alvalade:", "desenho": _desenho_taca,
     "baixo": "Casa Pia, Vizela e Lagoa já ficaram para trás", "fala": "Eu não tenho medo. Mas tenho mapa.",
     "legenda": "Quando a Taça te põe no mapa, até o GPS tem fé 😅🤖 #sporting #tacadeportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A Liga 3 em Alvalade", "dir": "O que a Taça costuma fazer",
     "desenho_esq": "placar:?–?", "desenho_dir": "placar:7/8",
     "baixo": "Taça de Portugal: Sporting vs Atlético CP, hoje às 20h45",
     "legenda": "Taça é Taça, mas a história pesa ⚽🤖 #sporting #tacadeportugal #agenteclaudio +18"},
]
