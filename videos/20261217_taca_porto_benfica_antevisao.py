"""Antevisão dupla da Taça de Portugal (oitavos): Leiria–Porto (qui 17 dez 2026, 19h00, Estádio Magalhães Pessoa) e
Benfica–Tondela (20h45, Luz). Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo destes jogos.

Fontes (verificadas a 17 dez 2026):
- Leiria–Porto: O Jogo, A Bola, Sapo, Dia de Jogo (conferência de Farioli, 16/12): Giménez fora (tornozelo
  esquerdo), Vasco Sousa em trabalho condicionado, Prpic e Gabriel Mec fora por opção técnica; Smalling e Francisco
  Moura convocados; Cláudio Ramos na baliza; Farioli avisa que a complacência é um risco depois do Paredes (passou nas
  grandes penalidades). Luís Tralhão (Leiria): chegou há menos de uma semana, estreia-se contra o Porto, ganhou a Taça
  com o Torreense (Sapo: "treinador detentor da Taça"); "defender a baliza como o Castelo de Leiria" (Observador,
  Dia de Jogo, CNN). Leiria passou o Leça com 4 golos num jogo decidido no prolongamento (um só resumo: não uso na voz).
- Benfica–Tondela: A Bola, Observador, Sapo, Record, O Jogo (16-17/12): Durán e Tomás Araújo disponíveis (Tomás
  Araújo cumpriu o castigo no Braga), Barreiro fora (lesão longa), Sudakov deve voltar, Samuel Soares provável na
  baliza (A Bola/Observador); treinador Marco Silva. Tondela: 6.º da Liga 2 (Record/O Jogo), treinador Ricardo
  Costa: "vamos à Luz com uma estratégia para ganhar", bloco baixo; nunca se defrontaram na Taça (Sapo/O Jogo).
- DIVERGÊNCIA: o onze provável varia entre fontes: não nomeio onzes, só ausentes/regressos confirmados.
- Agente Claudio: Porto 75% (golos esperados Leiria 0,85-Porto 2,51) e Benfica 85% (3,55-1,02), dados limitados.
  Antevisão: sem cartão de acerto.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
AZUL_FCP = (35, 85, 175)

POR = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
OUT = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(a=True, b=True):
    out = {}
    for ativo, eq, b_ in ((a, "a", POR), (b, "b", OUT)):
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
    f1 = fonte(PRETO, 60)
    pilula(d, W / 2, 760, "PORTO · LIGA 3 · PENÁLTIS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "HOJE: TREINADOR CAMPEÃO DA TAÇA", fonte(PRETO, 50), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "E O BENFICA?", fonte(PRETO, 76), "creme", int(255 * k), pad=50)
    k = suave((t - T(5.8)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "TAÇA DE PORTUGAL · 19H00 E 20H45", fonte(SANS_B, 38), "escuro", int(255 * k))


def lista(itens, subtitulo, tempos):
    def f(v, q, t):
        fundo(q, 560, 1330)
        d = q.d
        for i, (n, m) in enumerate(itens):
            k = suave((t - tempos[i]) / 0.25)
            if k <= 0:
                continue
            y = 670 + i * 170
            pilula(d, W / 2, y, n, fonte(PRETO, 66), "creme", int(255 * k), pad=46)
            d.text((W / 2, y + 80), m.upper(), font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),), anchor="mm")
        k = suave((t - T(0.8)) / 0.25)
        if k > 0:
            pilula(d, W / 2, 1290, subtitulo, fonte(SANS_B, 34), "escuro", int(255 * k))
    return f


leiria = lista((("TRALHÃO", "chegou há menos de 1 semana"), ("ESTREIA", "contra o Porto"),
                ("GANHOU A TAÇA", "com o Torreense")), "UNIÃO DE LEIRIA · 19H00", [3.6, 5.2, 6.8])
porto = lista((("GIMÉNEZ", "fora · tornozelo"), ("VASCO SOUSA", "trabalho condicionado"),
               ("SMALLING · MOURA", "convocados")), "FC PORTO · AVISO DO PAREDES", [3.0, 4.4, 5.8])
tondela = lista((("6.º DA LIGA 2", "Tondela"), ("BLOCO BAIXO", "estratégia para ganhar"),
                 ("1.º DUELO NA TAÇA", "nunca se defrontaram")), "BENFICA · TONDELA · 20H45", [3.0, 4.6, 6.4])
benfica = lista((("DURÁN", "regressa"), ("TOMÁS ARAÚJO", "regressa"), ("BARREIRO", "continua fora")),
                "SEGUNDO A IMPRENSA", [2.6, 3.8, 5.0])


def numeros(v, q, t):
    fundo(q, 470, 1450)
    d = q.d
    k = suave((t - T(1.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 640, "LEIRIA–PORTO", fonte(SANS_B, 36), "escuro", int(255 * k))
        pilula(d, W / 2, 770, "PORTO 75%", fonte(PRETO, 80), "coral", int(255 * k), pad=56)
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 960, "BENFICA–TONDELA", fonte(SANS_B, 36), "escuro", int(255 * k))
        pilula(d, W / 2, 1090, "BENFICA 85%", fonte(PRETO, 80), "creme", int(255 * k), pad=56)
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1290, "COM ROTAÇÃO, A TAÇA JÁ ASSUSTOU", fonte(PRETO, 44), "coral", int(255 * k), pad=40)


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · PORTO EM LEIRIA", fonte(PRETO, 68), "coral", int(255 * k), pad=60)
    k = suave((t - T(3.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · BENFICA NA LUZ", fonte(PRETO, 68), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.3)) / 0.25)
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
        pilula(d, W / 2, 1010, "3 ALARMES · 19H00", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")




FALAS = [
    ("O Porto só passou a Liga três nos penáltis. Hoje apanha o treinador que ganhou a Taça. E o Benfica? Também tem "
     "armadilha.",
     "O Porto só passou a Liga 3 nos penáltis. Hoje apanha o treinador que ganhou a Taça. E o Benfica? Também tem "
     "armadilha."),
    ("O Tralhão chegou a Leiria há menos de uma semana e estreia-se contra o Porto. Ganhou a Taça com o Torreense "
     "e quer defender a baliza como o Castelo de Leiria.",
     "O Tralhão chegou a Leiria há menos de 1 semana e estreia-se contra o Porto. Ganhou a Taça com o Torreense "
     "e quer defender a baliza como o Castelo de Leiria."),
    ("O Porto leva o aviso do Paredes. O Giménez e o Vasco Sousa ficam fora, o Smalling e o Moura foram "
     "convocados, e o Cláudio Ramos joga na baliza.",
     "O Porto leva o aviso do Paredes. O Giménez e o Vasco Sousa ficam fora, o Smalling e o Moura foram "
     "convocados, e o Cláudio Ramos joga na baliza."),
    ("Na Luz, o Tondela, sexto da Liga dois, promete bloco baixo e uma estratégia para ganhar. Nunca se "
     "defrontaram na Taça.",
     "Na Luz, o Tondela, 6.º da Liga 2, promete bloco baixo e uma estratégia para ganhar. Nunca se "
     "defrontaram na Taça."),
    ("O Benfica recupera o Durán e o Tomás Araújo. O Barreiro continua fora e o Marco Silva pode mexer mais no onze.",
     "O Benfica recupera o Durán e o Tomás Araújo. O Barreiro continua fora e o Marco Silva pode mexer mais no onze."),
    ("A previsão do Agente: Porto setenta e cinco por cento em Leiria, Benfica oitenta e cinco com o Tondela. "
     "Mas com rotação, a Taça já assustou.",
     "A previsão do Agente: Porto 75% em Leiria, Benfica 85% com o Tondela. Mas com rotação, a Taça já assustou."),
    ("Quem dá mais susto? A, o Porto em Leiria, ou B, o Benfica na Luz? As previsões estão na rede vizinha, link "
     "na bio.",
     "Quem dá mais susto? A, o Porto em Leiria, ou B, o Benfica na Luz? As previsões estão na rede vizinha, link "
     "na bio."),
    ("Partilha com o teu amigo portista, ou benfiquista, que jura que a Taça é um passeio… mas pôs três alarmes "
     "para o apito.",
     "Partilha com o teu amigo portista, ou benfiquista, que jura que a Taça é um passeio… mas pôs 3 alarmes "
     "para o apito."),
]
REF_VOZ = [6.79, 8.99, 8.17, 6.79, 6.35, 8.00, 6.57, 6.84]


def construir():
    v = VideoV2("Porto", "Leiria", abrev=("FCP", "UDL"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, O Jogo, Dia de Jogo, Record e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Dois grandes|duas armadilhas", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="TAÇA", sobreposicao=gancho)
    c.t_capa = 5.0
    cena(REF_VOZ[1] + 0.3, "O treinador|campeão da Taça", 1, jogadores(a=False), vista="cheio", placar="0–0",
         minuto="19H00", sobreposicao=leiria)
    cena(REF_VOZ[2] + 0.3, "O Porto|e o aviso", 2, jogadores(b=False), vista="cheio", placar="0–0",
         minuto="ONZE", sobreposicao=porto)
    cena(REF_VOZ[3] + 0.3, "O Tondela|vai à Luz", 3, jogadores(a=False), vista="cheio", placar="0–0",
         minuto="20H45", sobreposicao=tondela)
    cena(REF_VOZ[4] + 0.3, "O Benfica|e as voltas", 4, jogadores(b=False), vista="cheio", placar="0–0",
         minuto="ONZE", sobreposicao=benfica)
    cena(REF_VOZ[5] + 0.3, "Os números que|ninguém te mostrou", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="%", sobreposicao=numeros)
    cena(REF_VOZ[6] + 0.3, "A ou B?|Quem dá susto", 6, jogadores(), vista="cheio", placar="0–0", minuto="TAÇA",
         sobreposicao=pergunta)
    c = cena(REF_VOZ[7] + 0.3, "Partilha com o teu|amigo portista", 7, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.0
    return v, cenas


TIPO = "antevisao"
TEMA = "Taça: o Porto de Liga 3 aos penáltis e o treinador campeão que o espera em Leiria (e o Benfica na Luz)"
MATCH_ID = "20261217-TP-uniaoleiria-porto"
HORA = "18:00"
POSTS = {
    "tiktok": "O Porto só passou a Liga 3 nos penáltis. Hoje apanha o treinador que ganhou a Taça. E o Benfica? "
              "👀 #futebol #agenteclaudio #fcporto #benfica #tacadeportugal",
    "instagram": "Taça de Portugal, hoje: Leiria–Porto às 19h00 (Tralhão estreia-se, campeão da Taça com o "
                 "Torreense; Giménez fora, Smalling e Moura convocados) e Benfica–Tondela às 20h45 (Tondela, 6.º "
                 "da Liga 2, vai com bloco baixo; Durán e Tomás Araújo voltam). O Agente dá 75% ao Porto e 85% "
                 "ao Benfica. Quem dá mais susto: A (Porto) ou B (Benfica)? #fcporto #benfica "
                 "#tacadeportugal #agenteclaudio +18",
    "youtube": {"titulo": "Taça: Leiria–Porto e Benfica–Tondela, quem dá susto? #shorts",
                "descricao": "O Porto só passou o Paredes nos penáltis e hoje apanha o treinador campeão da "
                             "Taça. O Benfica recebe o Tondela. Ausências, regressos e previsão do Agente.\n"
                             "#fcporto #benfica #tacadeportugal #agenteclaudio"},
    "x": "Taça hoje: Leiria–Porto (19h00) e Benfica–Tondela (20h45). O Porto só passou a Liga 3 nos penáltis. "
         "Quem dá mais susto: A (Porto) ou B (Benfica)? #fcporto #benfica #tacadeportugal",
}


def _desenho_alarmes(d, caixa):
    """Três relógios de alarme alinhados (o adepto que não está nervoso)."""
    x0, y0, x1, y1 = caixa
    cy = (y0 + y1) / 2
    for i in range(3):
        cx = x0 + (x1 - x0) * (i + 1) / 4
        r = 95
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(34, 33, 31), width=9)
        d.line((cx, cy, cx, cy - 62), fill=(34, 33, 31), width=9)
        d.line((cx, cy, cx + 45, cy + 20), fill=CORAL, width=9)
        d.ellipse((cx - 70, cy - r - 30, cx - 20, cy - r + 20), fill=CORAL)
        d.ellipse((cx + 20, cy - r - 30, cx + 70, cy - r + 20), fill=CORAL)


MEMES = [
    {"modelo": "reacao", "topo": "O Porto a caminho de Leiria, depois do Paredes:", "desenho": "trofeu",
     "baixo": "Desta vez, os penáltis ficam no autocarro", "fala": "Eu quero acabar aos noventa. Obrigado.",
     "legenda": "Taça é Taça: Leiria–Porto às 19h00 e Benfica–Tondela às 20h45 🏆🤖 "
                "#fcporto #benfica #tacadeportugal #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "O adepto: \"É só um jogo com a Liga 2\"", "desenho": _desenho_alarmes,
     "baixo": "Também o adepto: três alarmes para o apito", "fala": "Calma. Eu ponho o quarto.",
     "legenda": "Quem nunca? 😅🤖 Marca o amigo que vê a Taça com o coração na boca "
                "#fcporto #benfica #tacadeportugal #agenteclaudio +18"},
]
