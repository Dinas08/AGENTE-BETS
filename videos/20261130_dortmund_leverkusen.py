"""Dortmund 1-2 Leverkusen, Bundesliga (11.ª jornada), Signal Iduna Park, 29 nov 2026. Gancho: invicto até ao golo 100.

Fontes (verificadas a 30 nov 2026; o ESPN e os sites das crónicas estavam bloqueados na sessão, por isso só
resumos de pesquisa web — nada além do que as fontes concordam):
- Resultado e marcadores: Nmecha 8' (assistência de Karetsas, Bundesliga.com), Schick 69' (cabeceamento, canto do
  Aleix García; o seu 100.º golo na Bundesliga) e Equi Fernández 80' (cabeceamento ao 2.º poste, cruzamento
  desviado do Diaby) — Bundesliga.com, Bayer04.de, Goal, Yahoo, news.de, VAVEL.
- Contexto: 1.ª derrota do Dortmund na Bundesliga esta época (várias fontes); Leverkusen com bastante mais posse e
  oportunidades depois do 1-0 (baykusen/news.de); 81 365 adeptos, esgotado, árbitro Daniel Schlager (news.de).
- Números: o xG DIVERGE (Bundesliga.com 1,00 vs 2,47; FotMob 1,02 vs 2,89), por isso só digo "mais do dobro";
  remates 25 vs 13 só vêm do FotMob (uma fonte), mostro-os assim mesmo por serem coerentes com o xG.
- Tabela: as fontes DIVERGEM sobre a distância ao líder (1 ou 2 pontos): não digo posições nem pontos.
- Agente Claudio: dica do canal "Ambas marcam" (60%, mensagem 411) certa. A previsão do modelo dava 28% ao
  Leverkusen; não a mostro como cartão.
Cores: Dortmund amarelo/preto, Leverkusen vermelho/preto (ilustração, sem jogadas desenhadas).
"""
from PIL import Image, ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov = base._ov
_fundo, _chip = bl._fundo, bl._chip
jogadores = tg.jogadores


def vazio():
    return jogadores("slb", {})


BRANCO = (236, 234, 226)


VERMELHO = (200, 40, 50)
AZUL = (40, 80, 170)
AMARELO = (240, 200, 30)
PRETO = (30, 30, 30)

TIPO = "jogo"
TEMA = "Dortmund 1-2 Leverkusen: invicto até ao golo número 100"
MATCH_ID = "20261129-D1-dortmund-leverkusen"
HORA = "12:30"
POSTS = {
    "tiktok": "O Dortmund ia invicto na Bundesliga… até o Schick marcar o golo 100 😳 Leverkusen virou o jogo em "
              "Dortmund. #bundesliga #dortmund #leverkusen #agenteclaudio #futeboltiktok",
    "instagram": "Nmecha abre aos 8', Schick empata aos 69' (golo 100 na Bundesliga) e o Equi Fernández vira aos 80'. "
                 "1.ª derrota do Dortmund na liga esta época. Dica do canal certa: Ambas marcam. Previsões no link "
                 "da bio. #bundesliga #dortmund #leverkusen #agenteclaudio +18",
    "youtube": {"titulo": "Dortmund 1-2 Leverkusen: invicto até ao golo 100 #shorts",
                "descricao": "O Dortmund ia invicto na Bundesliga e perdeu em casa com o golo 100 do Schick. O jogo "
                             "explicado no quadro tático.\n#bundesliga #dortmund #leverkusen #agenteclaudio"},
    "x": "Dortmund invicto, 1-0 aos 8'… e Schick marca o golo 100 na Bundesliga para o Leverkusen virar. "
         "Fernández fecha aos 80'. #BVB #Bundesliga",
}

VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("O Dortmund ia invicto na Bundesliga... e quem acabou com isso foi um golo número cem.",
     "O Dortmund ia invicto na Bundesliga… e quem acabou com isso foi um golo número 100."),
    ("Aos oito minutos, o Nmecha abre o marcador, com assistência do Karetsas. Mas depois, quem tomou conta da "
     "bola foi o Leverkusen. Fácil? Calma.",
     "Aos 8', o Nmecha abre o marcador, com assistência do Karetsas. Mas depois, quem tomou conta da bola foi o "
     "Leverkusen. Fácil? Calma."),
    ("Aos sessenta e nove, canto do Aleix Garcia e cabeçada do Schick: empate, e o golo cem dele na Bundesliga.",
     "Aos 69', canto do Aleix García e cabeçada do Schick: empate, e o golo 100 dele na Bundesliga."),
    ("Aos oitenta, o cruzamento do Diaby desvia, sobra ao segundo poste, e o Equi Fernández cabeceia o dois a um.",
     "Aos 80', o cruzamento do Diaby desvia, sobra ao 2.º poste e o Equi Fernández cabeceia o 2-1."),
    ("O Leverkusen rematou vinte e cinco vezes, contra treze, e teve mais do dobro dos golos esperados do Dortmund.",
     "O Leverkusen rematou 25 vezes, contra 13, e teve mais do dobro dos golos esperados do Dortmund."),
    ("Foi a primeira derrota do Dortmund na liga esta época, diante de oitenta e um mil adeptos. O Agente Claudio "
     "acertou nas duas equipas a marcar, com sessenta por cento. As previsões estão na rede vizinha, link na bio.",
     "Foi a 1.ª derrota do Dortmund na liga esta época, diante de 81 mil adeptos. O Agente Claudio acertou nas "
     "2 equipas a marcar, com 60%. As previsões estão na rede vizinha, link na bio."),
    ("Foi justo o resultado? Comenta.", "Foi justo o resultado? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que ia invicto na dieta... e caiu ao primeiro domingo.",
         ["Manda isto ao teu amigo", "que ia invicto na dieta", "e caiu ao |primeiro| domingo."])

REF_VOZ = [4.97, 8.05, 6.08, 6.18, 6.29, 12.12, 2.0]


def _painel(q, titulo):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: invicto vs 1-2."""
    ov, d = _painel(q, "DORTMUND · LEVERKUSEN")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 230, CY0 + 290), "INVICTO", font=fonte(SERIFA_N, int(96 * pulso)), fill=CREME + (255,),
           anchor="mm")
    d.text((W / 2 - 230, CY0 + 400), "até domingo", font=fonte(SANS_SB, 36), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2 + 270, CY0 + 290), "1–2", font=fonte(SERIFA_N, int(170 * pulso)), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2 + 270, CY0 + 400), "em casa", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 560), "o golo número 100", font=fonte(SERIFA_N, 62), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 690), "Bundesliga · Signal Iduna Park", font=fonte(SANS_SB, 38),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _cartoes(d, t, linhas, alt, base, tam_m=50):
    for i, (m, nome, ex, ti) in enumerate(linhas):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = base + i * alt
        d.rounded_rectangle((90, y - 70, W - 90, y + 70), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((150, y), m, font=fonte(SANS_SB, tam_m), fill=CORAL + (al,), anchor="lm")
        d.text((300, y - 16), nome, font=fonte(SERIFA_N, 54), fill=CREME + (al,), anchor="lm")
        d.text((300, y + 36), ex, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")


def golo1(v, q, t):
    ov, d = _painel(q, "DORTMUND 1–0 LEVERKUSEN")
    _cartoes(d, t, [("8'", "Nmecha", "assistência de Karetsas", T(0.9))], 180, CY0 + 330)
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 560), "depois… a bola foi do Leverkusen", font=fonte(SERIFA_N, 50),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 720), "Fácil? Calma.", font=fonte(SERIFA_N, 76), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golo2(v, q, t):
    ov, d = _painel(q, "DORTMUND 1–1 LEVERKUSEN")
    _cartoes(d, t, [("69'", "Schick", "cabeça, canto de Aleix García", T(1.2))], 180, CY0 + 330)
    k = suave((t - T(4.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 600), "100", font=fonte(SERIFA_N, 230), fill=CORAL + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 740), "golos na Bundesliga", font=fonte(SANS_SB, 38), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golo3(v, q, t):
    ov, d = _painel(q, "DORTMUND 1–2 LEVERKUSEN")
    _cartoes(d, t, [("80'", "Equi Fernández", "cabeça ao 2.º poste", T(1.0))], 180, CY0 + 330)
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 560), "cruzamento do Diaby, com desvio", font=fonte(SERIFA_N, 48),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 720), "1–2 final", font=fonte(SERIFA_N, 84), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q, "OS NÚMEROS DO JOGO")
    for i, (num, txt, ti) in enumerate((("25", "remates do Leverkusen", T(0.3)), ("13", "remates do Dortmund", T(1.4)),
                                        ("2×", "golos esperados do Leverkusen", T(3.6)))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        if i < 2:
            cx, cy = W / 2 + (-210 if i == 0 else 210), CY0 + 330
        else:
            cx, cy = W / 2, CY0 + 600
        d.rounded_rectangle((cx - 190, cy - 110, cx + 190, cy + 110), radius=26, fill=(36, 34, 32, al),
                            outline=(CORAL if i != 1 else (70, 66, 60)) + (al,), width=3)
        d.text((cx, cy - 25), num, font=fonte(SERIFA_N, 100), fill=(CORAL if i != 1 else CREME) + (al,),
               anchor="mm")
        d.text((cx, cy + 62), txt, font=fonte(SANS_SB, 25), fill=CREME_70 + (al,), anchor="mm")
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 800), "o 1–2 até foi curto", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def fim(v, q, t):
    ov, d = _painel(q, "BUNDESLIGA")
    k = suave((t - T(0.8)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 300), "1.ª", font=fonte(SERIFA_N, 190), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 440), "derrota do Dortmund na liga", font=fonte(SANS_SB, 38),
               fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 580), "81 mil adeptos em casa", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(7.0)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 730, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "Foi justo o resultado?", font=fonte(SERIFA_N, 62), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Sim", "Leverkusen mereceu", T(0.6), VERMELHO),
                                                  ("B", "Não", "Dortmund ganhava", T(1.1), (90, 86, 80)))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 34), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 24), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(1.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Dortmund", "Leverkusen", abrev=("BVB", "B04"),
              fonte_txt="Ilustração · dados Bundesliga.com, Bayer04.de, Goal e FotMob")
    v.folga, v.bpm = 0.25, 120
    v.sp["slb"] = sprite(17, AMARELO, PRETO, 3)
    v.sp["adv"] = sprite(17, VERMELHO, PRETO, 3)
    cenas = []

    def cena(dur, titulo, i, sobre):
        voz, leg = FALAS[i]
        c = Cena(dur, titulo, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=sobre, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("BVB", "B04")
        c.t_capa = dur - 0.2
        cenas.append(c)
        return c

    cena(7.0, "Bundesliga · Signal Iduna Park", 0, gancho)
    cena(10.0, "Dortmund 1–0 Leverkusen", 1, golo1)
    cena(7.5, "Dortmund 1–1 Leverkusen", 2, golo2)
    cena(8.5, "Dortmund 1–2 Leverkusen", 3, golo3)
    cena(8.5, "Os números", 4, numeros)
    cena(13.0, "Bundesliga", 5, fim)
    cena(3.5, "", 6, pergunta)
    cenas.append(cena_fecho(vazio(), frase=FECHO))
    return v, cenas


MEMES = [
    {"modelo": "reacao", "topo": "O Dortmund, invicto na Bundesliga:", "desenho": "relogio:69",
     "baixo": "Aos 69', o Schick chegou ao golo 100", "fala": "Invicto até ao cem. Muito redondinho.",
     "legenda": "Invicto… até ao golo 100 ⏱️ #bundesliga #dortmund #leverkusen #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que o 1–0 aos 8' prometia", "dir": "O que o Leverkusen fez a seguir",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:1–2", "baixo": "25 remates contra 13",
     "fala": "O modelo dava 28% ao Leverkusen. 28% não é 0%.",
     "legenda": "Expectativa vs realidade em Dortmund 📉 #bundesliga #dortmund #leverkusen #agenteclaudio +18"},
]
