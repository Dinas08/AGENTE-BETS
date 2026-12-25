"""Antevisão Porto–Nacional (Liga Portugal, 16.ª jornada, segunda 28 dez 2026, 20h45, Dragão).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo. Rotina de 25 dez (Natal, sem
jogos acabados nas últimas 36 h; Porto é o grande com o próximo jogo mais próximo e sem antevisão).

Fontes (verificadas a 25 dez 2026):
- ESPN (classificação, 25/12, 15 jogos): Porto 1.º, 43 pts (14V 1E 0D, 38 marcados, 12 sofridos); Benfica 40; Sporting
  33; Nacional 11.º, 17 pts (5V 2E 8D, 15 marcados, 25 sofridos).
- Dia de Jogo (25/12, citando A Bola): Martim Fernandes e Santiago Gimenez lesionados, fora do jogo com o Nacional
  (sem zona nem diagnóstico). Um artigo de 21/12 dava Martim Fernandes apto: sigo o mais recente.
- Dia de Jogo: o jogo é na véspera do Benfica–Sporting (terça 29/12), por isso o Porto pode ver o dérbi com 3 pontos
  de avanço se ganhar.
- DIVERGÊNCIAS / NÃO CONFIRMADO: sem onze, sem conferência de imprensa de Farioli nem informação do Nacional (a
  pesquisa só trouxe artigos de épocas antigas), por isso não falo de táticas nem de baixas do Nacional. Uma fonte de
  apostas dava o jogo a domingo 27/12; sigo Dia de Jogo e o calendário (segunda 28/12, 20h45).
- Agente Claudio: Porto 82% / empate 14% / Nacional 4%, golos esperados 2,5-0,5. Sem cartão (antevisão).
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




def tabela(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "PORTO: 1.º · 43 PONTOS", fonte(PRETO, 60), "coral", int(255 * k), pad=46)
    k = suave((t - T(2.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "A 3 DO BENFICA · A 10 DO SPORTING", fonte(PRETO, 46), "creme", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "NACIONAL: 11.º · 17 PONTOS", fonte(PRETO, 54), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "VÉSPERA DO BENFICA–SPORTING", fonte(SANS_B, 38), "creme", int(255 * k))


def porto(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 38, 12, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Porto na Liga")
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "14 VITÓRIAS · 1 EMPATE", fonte(PRETO, 54), "coral", int(255 * k), pad=44)
    k = suave((t - T(3.9)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "ZERO DERROTAS", fonte(PRETO, 54), "escuro", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "BAIXAS: GIMÉNEZ E MARTIM FERNANDES", fonte(SANS_B, 36), "creme", int(255 * k))


def nacional(v, q, t):
    fundo(q, 470, 1450)
    k = suave((t - 0.3) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 620, "5 VITÓRIAS · 2 EMPATES", fonte(PRETO, 60), "coral", int(255 * k), pad=50)
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 800, "8 DERROTAS EM 15 JOGOS", fonte(PRETO, 52), "creme", int(255 * k), pad=44)
    barra(q, 960, "Marcados", "Sofridos", 15, 25, CORAL, suave((t - T(3.3)) / 0.3), rotulo="Nacional na Liga")
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1230, "UM GOLO POR JOGO, EM MÉDIA", fonte(SANS_B, 32), "escuro", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Nacional", "Porto", 4, 82, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 14%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Nacional", "Porto", 0.5, 2.5, CORAL, suave((t - T(5.6)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · PORTO GOLEIA", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · NACIONAL SEGURA", fonte(PRETO, 58), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1160, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        d.text((W / 2, 1250), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "15 JOGOS SEM PERDER", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "PORTO · 38 GOLOS", f1, "coral", int(255 * k), pad=50)
    k = suave((t - T(3.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "NACIONAL · SÓ 15 MARCADOS", fonte(PRETO, 50), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "ONDE ESTÁ O RISCO?", f1, "coral", int(255 * k))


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
    ("Quinze jogos sem perder, catorze vitórias e um empate. O Nacional só marcou quinze golos em quinze jogos. Onde está o risco para o Porto?",
     "15 jogos sem perder, 14 vitórias e 1 empate. O Nacional só marcou 15 golos em 15 jogos. Onde está o risco para o Porto?"),
    ("O Porto é primeiro, com quarenta e três pontos, a três do Benfica e a dez do Sporting. O Nacional é décimo "
     "primeiro, com dezassete. E o jogo é na véspera do dérbi da Luz.",
     "O Porto é 1.º, com 43 pontos, a 3 do Benfica e a 10 do Sporting. O Nacional é 11.º, com 17. E o jogo é na "
     "véspera do dérbi da Luz."),
    ("O Porto marcou trinta e oito golos e sofreu só doze. Catorze vitórias, um empate, zero derrotas. Mas "
     "faltam o Giménez e o Martim Fernandes, lesionados.",
     "O Porto marcou 38 golos e sofreu só 12. 14 vitórias, 1 empate, 0 derrotas. Mas faltam o Giménez e o Martim "
     "Fernandes, lesionados."),
    ("O Nacional ganhou cinco jogos, empatou dois e perdeu oito. Marcou quinze golos, um por jogo, e sofreu vinte e cinco.",
     "O Nacional ganhou 5 jogos, empatou 2 e perdeu 8. Marcou 15 golos, 1 por jogo, e sofreu 25."),
    ("E os números? O Agente Claudio dá oitenta e dois por cento ao Porto, catorze ao empate e só quatro ao "
     "Nacional. Esperam-se dois golos e meio para os dragões e meio golo para a Madeira.",
     "E os números? O Agente Claudio dá 82% ao Porto, 14% ao empate e só 4% ao Nacional. Esperam-se 2,5 golos "
     "para os dragões e meio golo para a Madeira."),
    ("Porto a golear ou Nacional a segurar? Comenta A, o Porto goleia, ou B, o Nacional segura. As previsões "
     "estão na rede vizinha, link na bio.",
     "Porto a golear ou Nacional a segurar? Comenta A, o Porto goleia, ou B, o Nacional segura. As previsões "
     "estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo portista que já fez as contas ao dérbi da Luz… antes de o Porto entrar em campo.",
     "Partilha com o teu amigo portista que já fez as contas ao dérbi da Luz… antes de o Porto entrar em campo."),
]
REF_VOZ = [7.83, 9.65, 8.61, 6.68, 10.42, 7.89, 6.08]


def construir():
    v = VideoV2("Porto", "Nacional", abrev=("FCP", "NAC"), cor_a=AZUL, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, Dia de Jogo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(8.4, "15 jogos|sem perder", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
             sobreposicao=gancho)
    c.t_capa = 5.2
    cena(10.3, "A 3 pontos|do Benfica", 1, jogadores(fam=False), vista="cheio", placar="0–0", minuto="1.º",
         sobreposicao=tabela)
    cena(9.3, "A defesa que|quase não sofre", 2, jogadores(fam=False), vista="cheio", placar="0–0", minuto="12",
         sobreposicao=porto)
    cena(7.3, "O Nacional marca|pouco", 3, jogadores(fcp=False), vista="cheio", placar="0–0", minuto="11.º",
         sobreposicao=nacional)
    cena(11.0, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
         sobreposicao=numeros)
    cena(8.5, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H45",
         sobreposicao=pergunta)
    c = cena(6.6, "Partilha com o teu|amigo portista", 6, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 6.2
    return v, cenas


TIPO = "antevisao"
TEMA = "Porto vs Nacional: 15 jogos sem perder, 14 vitórias e o Nacional com só 15 golos (82% para o Porto)"
MATCH_ID = "20261228-P1-porto-nacional"
HORA = "12:30"
POSTS = {
    "tiktok": "15 jogos sem perder, 14 vitórias e 1 empate 👀 O Nacional só marcou 15 golos em 15 jogos. Onde está "
              "o risco para o Porto? #futebol #agenteclaudio #fcporto #ligaportugal #futeboltiktok",
    "instagram": "Porto vs Nacional (segunda, 20h45): o Porto (1.º, 43 pts) leva 14 vitórias, 1 empate e 0 derrotas, "
                 "38 golos marcados e 12 sofridos, mas sem Giménez e Martim Fernandes. O Nacional (11.º) marcou só 15 "
                 "golos em 15 jogos. O Agente Claudio dá 82% ao Porto, 14% ao empate e 4% ao Nacional. A (Porto "
                 "goleia) ou B (Nacional segura)? #fcporto #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Porto vs Nacional: 15 jogos sem perder #shorts",
                "descricao": "14 vitórias e 1 empate para o Porto contra o Nacional, com só 15 golos marcados. "
                             "Números e a previsão do Agente Claudio.\n#fcporto #ligaportugal #agenteclaudio"},
    "x": "Porto vs Nacional (segunda, 20h45): 15 jogos sem perder para os dragões; o Nacional só marcou 15 golos. "
         "Agente Claudio: 82% Porto, 14% empate, 4% Nacional. A ou B? #fcporto #ligaportugal",
}


def _desenho_contas(d, caixa):
    """Calculadora com a conta dos pontos de avanço."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc = (34, 33, 31)
    d.rounded_rectangle((cx - 150, cy - 170, cx + 150, cy + 170), 28, fill=CREME, outline=esc, width=10)
    d.rounded_rectangle((cx - 120, cy - 140, cx + 120, cy - 70), 12, fill=AZUL, outline=esc, width=6)
    d.text((cx + 105, cy - 105), "+3", font=fonte(PRETO, 52), fill=CREME, anchor="rm")
    for r in range(3):
        for c in range(3):
            bx, by = cx - 100 + c * 80, cy - 30 + r * 70
            d.rounded_rectangle((bx - 28, by - 24, bx + 28, by + 24), 10, fill=CORAL if (r + c) % 4 == 0 else FUNDO,
                                outline=esc, width=4)


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Porto, véspera do dérbi da Luz:", "desenho": _desenho_contas,
     "baixo": "Já fez a conta: ganhar ao Nacional e ver o dérbi com 3 pontos de avanço",
     "fala": "Eu dou 82%. Ele já tem a calculadora na mão.",
     "legenda": "Contas feitas antes do apito 🤖⚽ #fcporto #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O ataque do Nacional", "dir": "A defesa do Porto",
     "desenho_esq": "placar:15", "desenho_dir": "placar:12",
     "baixo": "15 marcados (Nacional) vs 12 sofridos (Porto) na Liga · Agente Claudio: 82% Porto",
     "legenda": "Quando um golo por jogo encontra a defesa menos batida 🤖 #fcporto #ligaportugal #nacional "
                "#agenteclaudio +18"},
]
