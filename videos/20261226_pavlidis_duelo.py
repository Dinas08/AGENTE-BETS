"""Conteúdo geral (duelo de números): Pavlidis, 18 golos em 15 jogos, contra os marcadores do resto da Liga (26 dez
2026). Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py), sem jogadores: campo, pílulas e barras.
Sem jogo dos 3 grandes acabado nas últimas 36 h; a antevisão do dérbi e a do Porto–Nacional já têm vídeo.

Fontes (verificadas a 26 dez 2026):
- ESPN (core API, leaders por.1 2026, lido a 26/12): golos: Pavlidis (Benfica) 18 em 15 jogos; Luis Suárez (Sporting) 9;
  Prestianni (Benfica), Koutsias (Famalicão), Barbero (Arouca) e Borja Sainz (Porto) 8 cada. Assistências: Pepê (Porto) 8.
  Golos do Benfica na Liga: 46 (classificação ESPN, 15 jogos). 18/46 = 39%; 18/15 = 1,2 por jogo; 9 + 8 = 17.
- Dia de Jogo (21/12, «Pavlidis chega aos 18 golos e lidera os marcadores») e Mais Futebol («Pavlidis já fatura o dobro do
  segundo melhor marcador»): mesmos números (18 golos, 15 jogos, Suárez 9). O Suárez jogou depois (Sporting 3-1 Estoril)
  e o ESPN continua a dar-lhe 9. Mais Futebol deu 403 ao abrir, usei o resumo da pesquisa.
- Sem divergências nos números. Não há tática nem polémica. Agente Claudio: sem cartão (conteúdo geral).
Cores: Benfica vermelho; o resto a creme.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
VERM = (200, 35, 45)
VI = 0.15

FALAS = [
    ("Sozinho, o Pavlidis marcou mais golos do que o Suárez e o Sainz juntos. Como é possível?",
     "Sozinho, o Pavlidis marcou mais golos do que o Suárez e o Sainz juntos. Como é possível?"),
    ("É que o Pavlidis leva dezoito golos em quinze jogos. Um vírgula dois golos por jogo.",
     "É que o Pavlidis leva 18 golos em 15 jogos. 1,2 golos por jogo."),
    ("O segundo melhor marcador da Liga é o Suárez, do Sporting, com nove. Metade.",
     "O 2.º melhor marcador da Liga é o Suárez, do Sporting, com 9. Metade."),
    ("O Sainz, do Porto, tem oito. Tal como o Prestianni, colega de equipa do Pavlidis, o Koutsias e o Barbero.",
     "O Sainz, do Porto, tem 8. Tal como o Prestianni, colega do Pavlidis, o Koutsias e o Barbero."),
    ("E há mais: o Benfica marcou quarenta e seis golos na Liga, e dezoito são dele. Quase quatro em cada dez.",
     "E há mais: o Benfica marcou 46 golos na Liga, e 18 são dele. Quase 4 em cada 10."),
    ("Mas o Pavlidis não é só golos: tem cinco assistências. Quem lidera os passes para golo é o Pepê, do Porto, com "
     "oito.",
     "Mas o Pavlidis não é só golos: tem 5 assistências. Quem lidera os passes para golo é o Pepê, do Porto, com 8."),
    ("Nove mais oito dá dezassete. Dezoito é mais. Faz as contas.",
     "9 + 8 = 17. 18 é mais. Faz as contas."),
    ("Então, o Pavlidis é o melhor marcador da Liga ou o Benfica depende demasiado dele? Diz nos comentários.",
     "Então, o Pavlidis é o melhor marcador da Liga ou o Benfica depende demasiado dele? Diz nos comentários."),
    ("Partilha com o teu amigo benfiquista que já pediu mais um Pavlidis ao Pai Natal. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que já pediu mais um Pavlidis ao Pai Natal. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.14, 4.8, 4.48, 6.08, 6.02, 6.4, 3.54, 5.96, 8.39]  # ajustado com medir_voz --estimar


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def linhas(itens):
    """itens: [(t0, y, texto, tamanho, estilo)] em pílulas que aparecem em t0 (t0=0 já no frame 0)."""
    def f(v, q, t):
        for t0, y, txt, tam, est in itens:
            k = 1.0 if t0 == 0 else suave((t - T(t0)) / 0.2)
            if k > 0:
                pilula(q.d, W / 2, y, txt, fonte(PRETO, tam), est, int(255 * k))
    return f


def duelo(v, q, t):
    fundo(q, 470, 1450)
    d = q.d
    itens = [("PAVLIDIS · BENFICA", 18, 0.2), ("SUÁREZ · SPORTING", 9, 0.9), ("SAINZ · PORTO", 8, 1.6)]
    for i, (n, g, t0) in enumerate(itens):
        k = suave((t - T(t0)) / 0.3)
        if k > 0:
            pilula(d, W / 2, 620 + 170 * i, f"{n} · {g}", fonte(PRETO, 52), "coral" if i == 0 else "escuro", int(255 * k))
    k = suave((t - T(2.6)) / 0.3)
    if k > 0:
        pilula(d, W / 2, 1160, "9 + 8 = 17 < 18", fonte(PRETO, 76), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Pavlidis", "Suárez", 18, 9, VERM, suave((t - T(0.4)) / 0.3), rotulo="Golos na Liga")
    barra(q, 860, "Pavlidis", "Resto do Benfica", 18, 28, VERM, suave((t - T(2.4)) / 0.3), rotulo="Golos do Benfica (46)")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1120, "18 DE 46 · 39%", fonte(PRETO, 60), "coral", int(255 * k))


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
        pilula(d, W / 2, 1010, "PEDIDO AO PAI NATAL · +1 PAVLIDIS", fonte(PRETO, 40), "creme", int(255 * k))
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Benfica", "Resto da Liga", abrev=("SLB", "LIG"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Dia de Jogo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", {}, voz=voz, legenda=leg, voz_ini=VI, vista="cheio", **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(5.6, "Pavlidis contra|dois craques", 0, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0, 760, "PAVLIDIS 18 GOLOS", 64, "coral"), (0, 920, "SUÁREZ 9 + SAINZ 8", 56, "escuro"),
        (2.8, 1090, "COMO?", 110, "creme")]))
    c.t_capa = 5.2
    cena(5.6, "18 golos em|15 jogos", 1, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0.3, 760, "15 JOGOS · 18 GOLOS", 56, "escuro"), (2.4, 920, "1,2 POR JOGO", 80, "coral")]))
    cena(5.2, "O segundo tem|metade", 2, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0.3, 760, "SUÁREZ · SPORTING", 56, "escuro"), (1.8, 920, "9 GOLOS", 90, "coral"),
        (3.4, 1090, "METADE", 64, "creme")]))
    cena(7.2, "Os outros ficam|nos oito", 3, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0.3, 720, "SAINZ · PORTO · 8", 54, "escuro"), (2.6, 880, "PRESTIANNI · 8", 54, "escuro"),
        (4.0, 1040, "KOUTSIAS · BARBERO · 8", 50, "creme")]))
    cena(7.2, "Quase 4 em|cada 10", 4, placar="18", minuto="GOLOS", sobreposicao=numeros)
    cena(7.0, "Não é só|golos", 5, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0.3, 760, "PAVLIDIS · 5 ASSISTÊNCIAS", 50, "escuro"), (3.0, 920, "PEPÊ · PORTO · 8", 60, "coral"),
        (5.0, 1090, "LÍDER DE PASSES", 56, "creme")]))
    cena(5.2, "Faz as|contas", 6, placar="18", minuto="GOLOS", sobreposicao=duelo)
    cena(7.2, "Melhor marcador ou|demasiada dependência?", 7, placar="18", minuto="GOLOS", sobreposicao=linhas([
        (0.3, 760, "MELHOR MARCADOR", 56, "escuro"), (2.6, 920, "OU DEPENDÊNCIA?", 56, "coral"),
        (4.6, 1090, "COMENTA A OU B", 56, "creme")]))
    c = cena(9.4, "Partilha com o teu|amigo benfiquista", 7, sobreposicao=partilha)
    c.t_capa = 8.8
    return v, cenas


TIPO = "duelo"
TEMA = "Pavlidis, 18 golos em 15 jogos: mais do que Suárez e Sainz juntos (9 + 8 = 17)"
MATCH_ID = ""
HORA = "12:30"
POSTS = {
    "tiktok": "Sozinho, o Pavlidis marcou mais golos do que o Suárez e o Sainz juntos 👀 9 + 8 = 17. Ele leva 18. "
              "Melhor marcador ou o Benfica depende dele? #futebol #ligaportugal #benfica #pavlidis #agenteclaudio",
    "instagram": "18 golos em 15 jogos. O 2.º melhor marcador da Liga (Suárez, Sporting) tem 9, o Sainz (Porto) tem 8: "
                 "9 + 8 = 17, e o Pavlidis leva 18, quase 4 em cada 10 golos do Benfica (18 de 46). Melhor marcador "
                 "ou dependência a mais? Diz nos comentários 👇 #ligaportugal #benfica #pavlidis #agenteclaudio "
                 "+18 · joga com responsabilidade",
    "youtube": {"titulo": "Pavlidis marcou mais do que Suárez e Sainz juntos #shorts",
                "descricao": "18 golos em 15 jogos: o dobro do 2.º melhor marcador da Liga. Os números do Pavlidis.\n"
                             "#ligaportugal #benfica #agenteclaudio"},
    "x": "Pavlidis: 18 golos em 15 jogos. Suárez (9) + Sainz (8) = 17. Quase 4 em cada 10 golos do Benfica (18 de 46). "
         "Melhor marcador ou dependência? #ligaportugal #benfica",
}


def _desenho_balanca(d, caixa):
    """Balança: de um lado o 18, do outro 9 + 8."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.polygon([(cx, cy - 20), (cx - 50, cy + 190), (cx + 50, cy + 190)], fill=CREME)
    d.line((cx - 260, cy - 90, cx + 260, cy - 130), fill=CREME, width=14)
    for sx, sy, txt, cor in ((cx - 260, cy - 90, "9+8", CREME), (cx + 260, cy - 130, "18", CORAL)):
        d.line((sx, sy, sx - 70, sy + 150), fill=CREME, width=5)
        d.line((sx, sy, sx + 70, sy + 150), fill=CREME, width=5)
        d.ellipse((sx - 100, sy + 130, sx + 100, sy + 230), fill=cor)
        d.text((sx, sy + 180), txt, font=fonte(PRETO, 60), fill=FUNDO, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "A balança dos marcadores da Liga:", "desenho": _desenho_balanca,
     "baixo": "9 + 8 de um lado, 18 do outro",
     "fala": "Fiz as contas três vezes. Dezoito continua a ser mais.",
     "legenda": "Pavlidis contra o resto da Liga ⚖️🤖 #ligaportugal #benfica #pavlidis #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O 2.º melhor marcador", "dir": "O Pavlidis",
     "desenho_esq": "placar:9 G", "desenho_dir": "placar:18 G",
     "baixo": "Quem marca mais? Aqui a conta é fácil",
     "legenda": "O dobro do 2.º ⚽🤖 #ligaportugal #benfica #pavlidis #agenteclaudio +18"},
]
