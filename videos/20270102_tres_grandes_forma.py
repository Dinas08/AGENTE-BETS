"""Quem está em melhor forma: Benfica, Porto ou Sporting? (últimos 5 jogos da Liga, 17.ª jornada a chegar, 2 jan 2027).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Conteúdo geral (duelo de números): os 3 grandes não
jogaram nas últimas 36 h sem vídeo (Porto–Nacional, Benfica–Sporting e os outros já têm) e a antevisão de hoje
(Sporting–Santa Clara) foi feita a 1 jan. Rotina de 2 jan 2027. Formato novo: comparação de forma com 3 equipas.

Fontes (verificadas a 2 jan 2027):
- ESPN (classificação, 16 jogos): Porto 1.º 46 pts (15V, 41-13); Benfica 2.º 43 pts (14V, 49-15, melhor ataque);
  Sporting 3.º 33 pts (10V, 35-19); Santa Clara 29.
- Resultados da Liga (base de dados do projeto, conferidos com os vídeos dos jogos): Benfica 4-0 Famalicão, 4-0 Nacional,
  3-2 Braga, 5-2 Rio Ave, 3-1 Sporting = 15 pts, 19-5. Porto 2-0 Sporting, 2-2 Santa Clara, 3-2 Estrela, 4-3
  Famalicão, 3-1 Nacional = 13 pts, 14-8 (sofreu 5 nos 11 jogos anteriores: 13 menos 8). Sporting 0-2 Porto, 3-2
  Marítimo, 4-0 Gil Vicente, 3-1 Estoril, 1-3 Benfica = 9 pts, 11-8.
- Observador / O Minho (2 jan): Sporting a 10 pts do Benfica e a 13 do Porto; Sporting–Santa Clara hoje, 20h30;
  Suárez castigado. Divergência: egolo.pt conta 15 jogos ao Benfica; ESPN e a base do projeto contam 16 (sigo a
  maioria). Porto "ainda sem perder": 15V + 1E em 16 jogos (46 pts), confere com a ESPN.
- Agente Claudio: Sporting 71% hoje (modelo). Sem cartão de acerto.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
VERM_SLB = (200, 35, 45)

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
    pilula(q.d, W / 2, 760, "BENFICA 5 EM 5", fonte(PRETO, 64), "escuro")  # já no frame 0
    P(q, 910, "PORTO SEM PERDER", fonte(PRETO, 60), "coral", T(3.0), t, 46)
    P(q, 1090, "SPORTING A 13 PONTOS", fonte(PRETO, 54), "creme", T(5.2), t, 40)
    P(q, 1260, "QUEM ESTÁ MELHOR?", fonte(PRETO, 64), "coral", T(6.4), t)


def benfica(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 19, 5, VERM_SLB, suave((t - T(2.6)) / 0.3), rotulo="Benfica · últimos 5")
    P(q, 860, "5 VITÓRIAS EM 5 · 15 PONTOS", fonte(PRETO, 50), "coral", T(1.4), t, 40)
    P(q, 1010, "MELHOR ATAQUE: 49 GOLOS", fonte(PRETO, 50), "escuro", T(5.0), t, 40)
    P(q, 1160, "2.º · 43 PONTOS", fonte(SANS_B, 38), "creme", T(8.2), t)


def porto(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 14, 8, CORAL, suave((t - T(6.0)) / 0.3), rotulo="Porto · últimos 5")
    P(q, 860, "1.º · 46 PONTOS · 15V EM 16", fonte(PRETO, 50), "coral", T(1.1), t, 40)
    P(q, 1010, "AINDA SEM PERDER", fonte(PRETO, 54), "escuro", T(3.9), t, 40)
    P(q, 1160, "8 SOFRIDOS EM 5 · 5 NOS 11 ANTES", fonte(SANS_B, 36), "creme", T(7.2), t, 36)


def sporting(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Marcados", "Sofridos", 11, 8, (0, 128, 70), suave((t - T(2.5)) / 0.3), rotulo="Sporting · últimos 5")
    P(q, 860, "3.º · 33 PONTOS", fonte(PRETO, 54), "coral", T(1.3), t, 40)
    P(q, 1010, "2 DERROTAS: PORTO E BENFICA", fonte(PRETO, 48), "escuro", T(3.6), t, 40)
    P(q, 1160, "A 10 DO BENFICA · A 13 DO PORTO", fonte(SANS_B, 36), "creme", T(6.6), t, 36)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Benfica", "Porto", 15, 13, VERM_SLB, suave((t - T(1.9)) / 0.3), rotulo="Pontos nos últimos 5")
    P(q, 800, "SPORTING: 9", fonte(PRETO, 50), "escuro", T(3.8), t, 40)
    barra(q, 960, "Benfica", "Porto", 19, 14, VERM_SLB, suave((t - T(5.8)) / 0.3), rotulo="Golos marcados")
    P(q, 1150, "MAS O PORTO LIDERA +3", fonte(PRETO, 50), "coral", T(7.6), t, 40)


def pergunta(v, q, t):
    fundo(q, 560, 1400, 150)
    P(q, 690, "A · BENFICA", fonte(PRETO, 64), "coral", T(1.3), t, 60)
    P(q, 850, "B · PORTO", fonte(PRETO, 64), "creme", T(2.4), t, 60)
    P(q, 1010, "C · SPORTING", fonte(PRETO, 64), "escuro", T(3.2), t, 60)
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "coral", int(255 * k))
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
    k = suave((t - T(4.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 200, 1010, "43 PTS", fonte(PRETO, 54), "creme", int(255 * k))
        pilula(d, W / 2 + 200, 1010, "46 PTS", fonte(PRETO, 54), "coral", int(255 * k))
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Três grandes, cinco jogos. Um ganhou os cinco, outro ainda não perdeu na Liga, e o terceiro já vai a treze "
     "pontos do líder. Quem está melhor?",
     "3 grandes, 5 jogos. Um ganhou os 5, outro ainda não perdeu na Liga, e o terceiro já vai a 13 pontos do "
     "líder. Quem está melhor?"),
    ("O Benfica ganhou os últimos cinco da Liga, com dezanove golos marcados e cinco sofridos. Tem o melhor "
     "ataque do campeonato, com quarenta e nove golos, e está a três pontos do líder.",
     "O Benfica ganhou os últimos 5 da Liga, com 19 golos marcados e 5 sofridos. Tem o melhor ataque do "
     "campeonato, com 49 golos, e está a 3 pontos do líder."),
    ("O Porto lidera com quarenta e seis pontos, quinze vitórias em dezasseis jogos e ainda sem perder. Mas nos "
     "últimos cinco sofreu oito golos. Nos onze anteriores tinha sofrido cinco.",
     "O Porto lidera com 46 pontos, 15 vitórias em 16 jogos e ainda sem perder. Mas nos últimos 5 sofreu 8 "
     "golos. Nos 11 anteriores tinha sofrido 5."),
    ("O Sporting é terceiro, com trinta e três pontos. Nos últimos cinco ganhou três e perdeu dois, com o Porto "
     "e com o Benfica. Está a dez pontos de um e a treze do outro.",
     "O Sporting é 3.º, com 33 pontos. Nos últimos 5 ganhou 3 e perdeu 2, com o Porto e com o Benfica. Está a "
     "10 pontos de um e a 13 do outro."),
    ("Nos últimos cinco jogos, o Benfica fez quinze pontos, o Porto treze e o Sporting nove. O Benfica marcou "
     "mais, dezanove golos contra catorze, mas quem lidera é o Porto.",
     "Nos últimos 5 jogos, o Benfica fez 15 pontos, o Porto 13 e o Sporting 9. O Benfica marcou mais, 19 golos "
     "contra 14, mas quem lidera é o Porto."),
    ("Então, quem está melhor? Comenta A, Benfica, B, Porto, ou C, Sporting. E logo à noite o Sporting recebe o "
     "Santa Clara. As previsões estão na rede vizinha, link na bio.",
     "Então, quem está melhor? Comenta A, Benfica, B, Porto, ou C, Sporting. E logo à noite o Sporting recebe o "
     "Santa Clara. As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo benfiquista que já fez as contas todas… e só se esqueceu de que o Porto ainda "
     "não perdeu.",
     "Partilha com o teu amigo benfiquista que já fez as contas todas… e só se esqueceu de que o Porto ainda "
     "não perdeu."),
]
REF_VOZ = [8.05, 10.26, 10.15, 9.43, 9.49, 9.49, 6.57]


def construir():
    v = VideoV2("Benfica", "Porto", abrev=("SLB", "FCP"), cor_a=VERM_SLB, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Observador e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, sob, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(REF_VOZ[i] + 0.3, titulo, "", {}, voz=voz, legenda=leg, voz_ini=VI, vista="cheio",
                   placar="", minuto="", sobreposicao=sob, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(0, "Quem está em|melhor forma?", gancho)
    c.t_capa = 7.0
    cena(1, "Benfica:|5 em 5", benfica)
    cena(2, "Porto:|o líder que cede", porto)
    cena(3, "Sporting:|a 13 pontos", sporting)
    cena(4, "Os números que|ninguém te mostrou", numeros)
    cena(5, "A, B ou C?|Quem está melhor", pergunta)
    c = cena(6, "Partilha com o teu|amigo benfiquista", partilha)
    c.t_capa = 5.0
    return v, cenas


TIPO = "duelo"
TEMA = "Benfica, Porto ou Sporting: quem está em melhor forma nos últimos 5 jogos?"
MATCH_ID = ""
HORA = "12:30"
POSTS = {
    "tiktok": "Benfica 5 em 5, Porto ainda sem perder e Sporting a 13 pontos 👀 Quem está em melhor forma? A, B ou C? "
              "#futebol #agenteclaudio #benfica #fcporto #futeboltiktok",
    "instagram": "Últimos 5 jogos da Liga: Benfica 15 pts (19-5), Porto 13 pts (14-8), Sporting 9 pts (11-8). O Porto "
                 "lidera com 46 (15V em 16, sem perder), o Benfica tem 43 e o melhor ataque (49 golos) e o Sporting "
                 "está a 13. Hoje à noite o Sporting recebe o Santa Clara (Agente Claudio: 71%). A, B ou C? "
                 "#benfica #fcporto #sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Benfica, Porto ou Sporting: quem está melhor? #shorts",
                "descricao": "Os últimos 5 jogos da Liga dos 3 grandes em números: pontos, golos marcados e sofridos.\n"
                             "#benfica #fcporto #sporting #agenteclaudio"},
    "x": "Últimos 5 da Liga: Benfica 15 pts (19-5), Porto 13 (14-8, sem perder na época), Sporting 9 (11-8). "
         "Quem está melhor? A Benfica, B Porto, C Sporting #ligaportugal #futebol",
}

MEMES = [
    {"modelo": "reacao", "topo": "Benfica nos últimos 5 jogos da Liga:", "desenho": "fogo",
     "baixo": "5 vitórias, 19 golos marcados.", "fala": "Isto não é forma. É um incêndio.",
     "legenda": "Cinco em cinco e o Benfica a deitar lume à Liga 🔥🤖 #benfica #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Benfica: o melhor ataque (49)", "dir": "Porto: só 13 sofridos",
     "desenho_esq": "bola", "desenho_dir": "parede",
     "baixo": "Porto 46 · Benfica 43 · Sporting 33",
     "legenda": "A bola contra a parede, versão Liga Portugal 🤖 #benfica #fcporto #agenteclaudio +18"},
]
