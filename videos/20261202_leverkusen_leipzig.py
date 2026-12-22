"""Bayer Leverkusen 4-5 RB Leipzig (a.p.), oitavos da Taça da Alemanha (DFB-Pokal), BayArena, quarta 2 dez 2026.

Fontes (verificadas a 2 dez 2026; ESPN, kicker, Sport1, t-online e rbleipzig.com estavam bloqueados no fetch, por
isso só resumos da pesquisa web — Sport1 e kicker (tickers), t-online, rbleipzig.com, fussballnationalmannschaft.net,
hasepost — e a base de dados do projeto):
- Resultado e marcadores (concordam): Schick 17' (1-0), Nusa 36' (1-1), Banzuzi 38' (1-2), Quansah 53' (2-2),
  Maza 66' (3-2), Reitz 74' (3-3), Henrichs 105' (3-4), Kofane 113' (4-4), Nkunku 119' (4-5, de cabeça).
  Intervalo 1-2 (base de dados, bate com a sequência). 3-3 aos 90', prolongamento.
- Divergências: minuto do golo do Nkunku (118' ou 119'): segui 119' (maioria). Hora do pontapé de saída (18h00 vs
  09h00 em tickers): não menciono. Os vermelhos (Medina, Leverkusen, e Gruda, Leipzig, depois de uma confusão junto
  à linha) vêm de kicker e de um resumo; o minuto não está confirmado: não o digo. Amarelos 5-1 e cantos 11-10:
  base de dados (ESPN).
- Previsão do modelo: Leverkusen 48%, Leipzig 30% → falhada: NÃO aparece no vídeo. O CTA vai na cena da pergunta.
- Não confirmei táticas nem substituições (uma fonte fala em golos de suplentes): não menciono.
Cores: Leverkusen vermelho, Leipzig branco/vermelho (não confirmadas). Só gráficos, sem jogadas.
"""
from PIL import ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov = base._ov
_chip = bl._chip
vazio, T = tg.vazio, tg.T
VI = tg.VI
VERMELHO = (200, 40, 50)
BRANCO = (236, 234, 226)

FALAS = [
    ("Nove golos. Dois vermelhos. E o último só apareceu aos cento e dezanove minutos.",
     "9 golos. 2 vermelhos. E o último só apareceu aos 119 minutos."),
    ("Aos dezassete, o Chick abre para o Lêverkuzen. Mas aos trinta e seis e aos trinta e oito, o Núsa e o "
     "Bânzuzi viram para o Leipzig. Um a dois ao intervalo.",
     "Aos 17', o Schick abre para o Leverkusen. Mas aos 36' e 38', o Nusa e o Banzuzi viram para o Leipzig. "
     "1–2 ao intervalo."),
    ("Na segunda parte, o Quânsa empata aos cinquenta e três, e o Máza vira aos sessenta e seis. Fácil? Calma: "
     "aos setenta e quatro, o Ráits faz três a três.",
     "Na 2.ª parte, o Quansah empata aos 53' e o Maza vira aos 66'. Fácil? Calma: aos 74', o Reitz faz 3–3."),
    ("Prolongamento. O Hénriks põe o Leipzig na frente aos cento e cinco. O Cofáne empata aos cento e treze. "
     "Quatro a quatro.",
     "Prolongamento. O Henrichs põe o Leipzig na frente aos 105'. O Kofane empata aos 113'. 4–4."),
    ("E aos cento e dezanove, de cabeça, o Encúncu faz o cinco a quatro. O Leipzig está nos quartos de final.",
     "E aos 119', de cabeça, o Nkunku faz o 5–4. O Leipzig está nos quartos de final."),
    ("Depois de uma confusão junto à linha, viram vermelho o Medina, do Lêverkuzen, e o Grúda, do Leipzig. "
     "Cinco amarelos para a casa, um para os visitantes.",
     "Depois de uma confusão junto à linha, veem vermelho o Medina (Leverkusen) e o Gruda (Leipzig). "
     "5 amarelos para a casa, 1 para os visitantes."),
    ("Foi um jogo de loucos, ou duas defesas a dormir? Comenta A ou B. As previsões estão na rede vizinha, "
     "link na bio.",
     "Jogo de loucos ou defesas a dormir? Comenta A ou B. As previsões estão na rede vizinha, link na bio."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz só mais um minuto... e fica até aos cento e dezanove.",
         ["Manda isto ao teu amigo", "que diz «só mais |um minuto|»", "e fica até aos |119'|."])


def _fundo_escuro(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.92), fill=(20, 20, 19, 238))
    return ov, d


def _linha(d, y, minuto, nome, extra, al, destaque=False):
    d.rounded_rectangle((110, y - 38, W - 110, y + 38), radius=18, fill=(36, 34, 32, al))
    d.text((150, y), minuto, font=fonte(SANS_SB, 34), fill=CORAL + (al,), anchor="lm")
    d.text((290, y), nome, font=fonte(SERIFA_N, 40), fill=(CORAL if destaque else CREME) + (al,), anchor="lm")
    if extra:
        d.text((W - 140, y), extra, font=fonte(SANS, 30), fill=CREME_70 + (al,), anchor="rm")


def _lista(titulo, golos, grande=None, chip=None):
    """golos: (minuto, nome, placar, instante, destaque); grande: (texto, instante)."""
    def f(v, q, t):
        ov, d = _fundo_escuro(q)
        d.text((W / 2, CY0 + 110), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
        for i, (m, nome, ex, ti, dest) in enumerate(golos):
            kk = suave((t - T(ti)) / 0.3)
            if kk > 0:
                _linha(d, CY0 + 230 + i * 100, m, nome, ex, int(255 * kk), destaque=dest)
        if grande:
            k = suave((t - T(grande[1])) / 0.3)
            if k > 0:
                d.text((W / 2, CY0 + 700), grande[0], font=fonte(SERIFA_N, int(210 * (1.06 - 0.06 * k))),
                       fill=CREME + (int(255 * k),), anchor="mm")
        if chip:
            k = suave((t - T(chip[1])) / 0.3)
            if k > 0:
                _chip(d, W / 2, CY0 + 860, chip[0], chip[2] if len(chip) > 2 else CREME, k, tam=36)
        q.im.paste(ov, (0, 0), ov)
    return f


def gancho(v, q, t):
    """Frame 0 com o contraste: 4–5 e 119'. Sem fade-in."""
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "TAÇA DA ALEMANHA · OITAVOS", font=fonte(SANS_SB, 32), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2, CY0 + 250), "LEVERKUSEN", font=fonte(SANS_SB, 40), fill=CREME + (255,), anchor="mm")
    pulso = 1 + 0.05 * max(0, 1 - t / 0.4)
    d.text((W / 2, CY0 + 400), "4–5", font=fonte(SERIFA_N, int(220 * pulso)), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2, CY0 + 550), "LEIPZIG", font=fonte(SANS_SB, 40), fill=CREME_70 + (255,), anchor="mm")
    _chip(d, W / 2, CY0 + 700, "9 golos · 2 vermelhos", CREME, 1.0, tam=36)
    k = suave((t - T(3.4)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 800, "o último aos 119'", CORAL, k, tam=40)
    q.im.paste(ov, (0, 0), ov)


parte1 = _lista("1.ª PARTE", [("17'", "Schick · Leverkusen", "1–0", 0.8, True),
                              ("36'", "Nusa · Leipzig", "1–1", 3.3, False),
                              ("38'", "Banzuzi · Leipzig", "1–2", 5.0, False)],
                grande=("1–2", 6.9), chip=("intervalo", 7.2))
parte2 = _lista("2.ª PARTE", [("53'", "Quansah · Leverkusen", "2–2", 1.3, False),
                              ("66'", "Maza · Leverkusen", "3–2", 3.6, True),
                              ("74'", "Reitz · Leipzig", "3–3", 7.0, False)],
                grande=None, chip=("3–3 aos 90' · prolongamento", 7.6, CORAL))
prolong = _lista("PROLONGAMENTO", [("105'", "Henrichs · Leipzig", "3–4", 3.2, False),
                                   ("113'", "Kofane · Leverkusen", "4–4", 5.0, True)],
                 grande=("4–4", 5.8), chip=None)
decisivo = _lista("O GOLO DA DECISÃO", [("119'", "Nkunku · Leipzig", "de cabeça", 0.4, True)],
                  grande=("4–5", 2.5), chip=("Leipzig nos quartos de final", 3.4, CORAL))


def vermelhos(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "DEPOIS DE UMA CONFUSÃO", font=fonte(SANS_SB, 34), fill=CORAL + (255,),
           anchor="mm")
    for i, (txt, ti) in enumerate((("Medina · Leverkusen", 2.9), ("Gruda · Leipzig", 4.0))):
        k = suave((t - T(ti)) / 0.3)
        if k > 0:
            al = int(255 * k)
            d.rounded_rectangle((150, CY0 + 220 + i * 130, W - 150, CY0 + 320 + i * 130), radius=22,
                                fill=VERMELHO + (al,))
            d.text((W / 2, CY0 + 270 + i * 130), txt, font=fonte(SERIFA_N, 48), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(5.3)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.text((W / 2, CY0 + 600), "AMARELOS", font=fonte(SANS_SB, 32), fill=CORAL + (al,), anchor="mm")
        d.text((W / 2, CY0 + 720), "5 – 1", font=fonte(SERIFA_N, 190), fill=CREME + (al,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 150), "E TU?", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Jogo", "de loucos", 0.5, (40, 90, 60)),
                                                  ("B", "Defesas", "a dormir", 1.2, (150, 30, 40)))):
        kk = suave((t - T(ti)) / 0.3)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 38), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 30), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(2.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 640), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 780, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


REF_VOZ = [4.7, 8.77, 8.61, 6.84, 5.96, 8.61, 6.51]


def construir():
    v = Video("Leverkusen", "RB Leipzig", abrev=("LEV", "RBL"),
              fonte_txt="Ilustração · dados Sport1, kicker, t-online e rbleipzig.com")
    v.folga, v.bpm = 0.25, 118
    v.sp["fcp"] = sprite(17, VERMELHO, (30, 30, 30), 3)
    v.sp["adv"] = sprite(17, BRANCO, VERMELHO, 3)
    cenas = []
    durs = [5.6, 9.8, 9.6, 7.9, 7.0, 9.6, 7.6]
    plac = ["4–5", "1–2", "3–3", "4–4", "4–5", "4–5", ""]
    mins = ["119'", "38'", "74'", "113'", "119'", "FIM", ""]
    sobs = [gancho, parte1, parte2, prolong, decisivo, vermelhos, pergunta]
    for i, (dur, s) in enumerate(zip(durs, sobs)):
        voz, leg = FALAS[i]
        c = Cena(dur, "", "", vazio(), voz=voz, legenda=leg, voz_ini=VI, placar=plac[i], minuto=mins[i],
                 sobreposicao=s, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.t_capa = dur - 0.3
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="4–5", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Leverkusen 4-5 Leipzig: 9 golos, 2 vermelhos e o último aos 119 minutos"
MATCH_ID = "20261202-DFB-leverkusen-rbleipzig"
HORA = "12:30"
POSTS = {
    "tiktok": "9 golos, 2 vermelhos… e o último só aos 119 minutos 🤯 Leipzig vence 5–4 em Leverkusen. "
              "#futebol #agenteclaudio #dfbpokal #bundesliga #futeboltiktok",
    "instagram": "Leverkusen 4–5 Leipzig nos oitavos da Taça da Alemanha: o Leipzig virou antes do intervalo, "
                 "o Leverkusen voltou a empatar (3–3 aos 90'), o Henrichs marcou aos 105', o Kofane empatou aos 113' "
                 "e o Nkunku decidiu de cabeça aos 119'. Dois vermelhos (Medina e Gruda). Jogo de loucos ou defesas "
                 "a dormir: A ou B? #dfbpokal #bundesliga #agenteclaudio +18",
    "youtube": {"titulo": "Leverkusen 4-5 Leipzig: 9 golos e o último aos 119' #shorts",
                "descricao": "O Leipzig venceu em Leverkusen por 5-4 no prolongamento da Taça da Alemanha, com "
                             "golo de Nkunku aos 119' e dois vermelhos. Do 1-2 ao 3-3 e ao 4-4, explicado.\n"
                             "#dfbpokal #bundesliga #agenteclaudio"},
    "x": "Leverkusen 4–5 Leipzig (a.p.): 9 golos, 2 vermelhos e o Nkunku a decidir de cabeça aos 119'. "
         "Jogo de loucos ou defesas a dormir? #DFBPokal #Bundesliga",
}


def _nove(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "119'", font=fonte(SERIFA_N, 170), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 100), "e ninguém foi para casa", font=fonte(SANS_SB, 38), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Quem ia ver só até aos 90':", "desenho": "relogio:119",
     "baixo": "O Agente Claudio, a ver o prolongamento", "fala": "Só mais um minuto, prometo.",
     "legenda": "Nove golos e o último aos 119' ⏱️🤖 #dfbpokal #bundesliga #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "As duas defesas ao fim de 9 golos:", "desenho": "placar:4–5",
     "baixo": "Nove golos e dois vermelhos: tudo na mesma noite", "fala": "Isto não era um jogo, era um ping-pong.",
     "legenda": "Leverkusen 4–5 Leipzig: defender? Nunca ouvi falar 🤖⚽ #dfbpokal #bundesliga #agenteclaudio +18"},
]
