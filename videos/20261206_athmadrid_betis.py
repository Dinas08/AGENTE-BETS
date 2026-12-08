"""Atlético de Madrid 5-6 Betis, LaLiga (jornada 15), Metropolitano, domingo 6 dez 2026.

Fontes (verificadas a 6 dez 2026): ESPN (summary + keyEvents), El Gol Digital, Infobae/EFE, Flashscore, Goal, VAVEL
(resumos da pesquisa web).
- Marcadores (concordam): Pubill 6' (1-0), Giuliano Simeone 31' (2-0), Isco 39' (2-1), Abde 46' (2-2), Cucho
  Hernández 51' (2-3), Deossa 55' (2-4), Baena 64' (3-4), Jonathan David 67' (4-4, assistência de Julián Álvarez,
  entrado aos 56'), Grimaldo (g.p., 5-4), Parrott 86' (5-5, passe de Ceballos), Abde 90+9' (5-6, contra).
  Intervalo 2-1.
- Divergências: minuto da grande penalidade do Grimaldo (78' no El Gol Digital; 81' na ESPN e na Infobae): segui 81'
  (maioria). Winner aos 99' (ESPN/Infobae/Flashscore) vs 100' (Goal): segui 99'. Ao 1.º remate de Grimaldo, o guarda-redes
  Valles defendeu e o árbitro mandou repetir por invasão da área (ESPN/Infobae); não digo quem invadiu.
- Estatísticas ESPN: posse 61%-39%, remates 15-13, à baliza 7-9 (Atlético-Betis). Atlético: 14 golos sofridos em 15
  jornadas de Liga antes do jogo, 6 neste (El Gol Digital). Não confirmei pontos/classificação (fontes divergem): não digo.
- Previsão do modelo: Betis 17% → falhada: NÃO aparece no vídeo. O CTA vai na cena da pergunta.
Cores: Atlético vermelho/branco, Betis verde/branco (não confirmadas). Só gráficos, sem jogadas.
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
VERDE = (30, 120, 70)
BRANCO = (236, 234, 226)

FALAS = [
    ("O Atlético marcou cinco golos em casa… e perdeu. O último só apareceu aos noventa e nove minutos.",
     "O Atlético marcou 5 golos em casa… e perdeu. O último só apareceu aos 99 minutos."),
    ("Aos seis, o Pubil abre. Aos trinta e um, o Juliano Simeone faz dois a zero. O Betis ainda encurta aos "
     "trinta e nove, com o Isco. Dois a um ao intervalo.",
     "Aos 6', o Pubill abre. Aos 31', o Giuliano Simeone faz 2–0. O Betis ainda encurta aos 39', com o Isco. "
     "2–1 ao intervalo."),
    ("E depois vieram dez minutos de loucura. O Ábde empata aos quarenta e seis. O Cútcho vira aos cinquenta e "
     "um. O Deóssa faz dois a quatro aos cinquenta e cinco. Três golos em dez minutos.",
     "E depois, 10 minutos de loucura. O Abde empata aos 46'. O Cucho vira aos 51'. O Deossa faz 2–4 aos 55'. "
     "3 golos em 10 minutos."),
    ("Fácil para o Betis? Calma. O Baéna marca aos sessenta e quatro, e o Dévid empata aos sessenta e sete, com "
     "passe do Álvares, que tinha entrado aos cinquenta e seis. Quatro a quatro.",
     "Fácil para o Betis? Calma. O Baena marca aos 64' e o David empata aos 67', com passe do Álvarez, que tinha "
     "entrado aos 56'. 4–4."),
    ("Depois, uma grande penalidade. O Grimaldo remata, o Váles defende… mas o árbitro manda repetir por "
     "invasão da área. À segunda, golo: cinco a quatro. Só que aos oitenta e seis, o Párrot faz cinco a cinco.",
     "Depois, uma grande penalidade. O Grimaldo remata, o Valles defende… mas o árbitro manda repetir por "
     "invasão da área. À 2.ª, golo: 5–4. Só que aos 86', o Parrott faz 5–5."),
    ("E já no descontos, numa contra, o Ábde marca outra vez aos noventa e nove. Cinco a seis. O Atlético tinha "
     "sofrido catorze golos em quinze jornadas, e levou seis num só jogo.",
     "E já nos descontos, numa contra, o Abde marca outra vez aos 99'. 5–6. O Atlético tinha sofrido 14 golos "
     "em 15 jornadas, e levou 6 num só jogo."),
    ("Foi o jogo do ano, ou duas defesas de férias? Comenta A ou B. As previsões estão na rede vizinha, "
     "link na bio.",
     "Jogo do ano ou defesas de férias? Comenta A ou B. As previsões estão na rede vizinha, link na bio."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz que o resultado já está feito… e vê o Betis virar três vezes.",
         ["Manda isto ao teu amigo", "que diz «o jogo |já está feito|»", "e vê o |Betis| virar."])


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


def _lista(titulo, golos, grande=None, chip=None, y0=230, passo=100):
    """golos: (minuto, nome, placar, instante, destaque); grande: (texto, instante)."""
    def f(v, q, t):
        ov, d = _fundo_escuro(q)
        d.text((W / 2, CY0 + 110), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
        for i, (m, nome, ex, ti, dest) in enumerate(golos):
            kk = suave((t - T(ti)) / 0.3)
            if kk > 0:
                _linha(d, CY0 + y0 + i * passo, m, nome, ex, int(255 * kk), destaque=dest)
        if grande:
            k = suave((t - T(grande[1])) / 0.3)
            if k > 0:
                d.text((W / 2, CY0 + 720), grande[0], font=fonte(SERIFA_N, int(210 * (1.06 - 0.06 * k))),
                       fill=CREME + (int(255 * k),), anchor="mm")
        if chip:
            k = suave((t - T(chip[1])) / 0.3)
            if k > 0:
                _chip(d, W / 2, CY0 + 870, chip[0], chip[2] if len(chip) > 2 else CREME, k, tam=36)
        q.im.paste(ov, (0, 0), ov)
    return f


def gancho(v, q, t):
    """Frame 0 com o contraste: 5 golos em casa e 5–6."""
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "LALIGA · JORNADA 15", font=fonte(SANS_SB, 32), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2, CY0 + 250), "ATLÉTICO", font=fonte(SANS_SB, 40), fill=CREME + (255,), anchor="mm")
    pulso = 1 + 0.05 * max(0, 1 - t / 0.4)
    d.text((W / 2, CY0 + 400), "5–6", font=fonte(SERIFA_N, int(220 * pulso)), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2, CY0 + 550), "BETIS", font=fonte(SANS_SB, 40), fill=CREME_70 + (255,), anchor="mm")
    _chip(d, W / 2, CY0 + 700, "11 golos · 5 em casa", CREME, 1.0, tam=36)
    k = suave((t - T(3.4)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 800, "o último aos 99'", CORAL, k, tam=40)
    q.im.paste(ov, (0, 0), ov)


parte1 = _lista("1.ª PARTE", [("6'", "Pubill · Atlético", "1–0", 0.8, False),
                              ("31'", "G. Simeone · Atlético", "2–0", 2.7, True),
                              ("39'", "Isco · Betis", "2–1", 6.0, False)],
                grande=("2–1", 7.0), chip=("intervalo", 7.5))
loucura = _lista("10 MINUTOS DE LOUCURA", [("46'", "Abde · Betis", "2–2", 2.7, False),
                                           ("51'", "Cucho · Betis", "2–3", 4.5, False),
                                           ("55'", "Deossa · Betis", "2–4", 6.3, True)],
                 grande=("2–4", 7.1), chip=("3 golos em 10 minutos", 8.2, CORAL))
reacao = _lista("A RESPOSTA", [("64'", "Baena · Atlético", "3–4", 2.4, False),
                               ("67'", "David · Atlético", "4–4", 4.0, True)],
                grande=("4–4", 9.1), chip=("passe de Álvarez (entrou aos 56')", 6.2, CORAL))


def penalti(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 110), "GRANDE PENALIDADE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (txt, ti, cor) in enumerate((("Grimaldo remata", 2.2, VERMELHO), ("Valles defende", 3.3, VERDE),
                                        ("Repetição · invasão da área", 4.9, (90, 90, 90)))):
        k = suave((t - T(ti)) / 0.3)
        if k > 0:
            al = int(255 * k)
            d.rounded_rectangle((120, CY0 + 200 + i * 120, W - 120, CY0 + 295 + i * 120), radius=22, fill=cor + (al,))
            d.text((W / 2, CY0 + 248 + i * 120), txt, font=fonte(SERIFA_N, 44), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(8.0)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.text((W / 2, CY0 + 640), "81'  5–4", font=fonte(SERIFA_N, 110), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(9.7)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 800, "86' · Parrott · 5–5", CORAL, k, tam=40)
    q.im.paste(ov, (0, 0), ov)


def decisivo(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 110), "A CONTRA DO 99'", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.3)) / 0.3)
    if k > 0:
        _linha(d, CY0 + 230, "99'", "Abde · Betis", "5–6", int(255 * k), destaque=True)
    k = suave((t - T(5.6)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.text((W / 2, CY0 + 420), "GOLOS SOFRIDOS DO ATLÉTICO", font=fonte(SANS_SB, 30), fill=CORAL + (al,),
               anchor="mm")
        d.text((W / 2, CY0 + 540), "14 em 15 jornadas", font=fonte(SERIFA_N, 70), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(8.1)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.text((W / 2, CY0 + 700), "6 neste jogo", font=fonte(SERIFA_N, 110), fill=CORAL + (al,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 150), "E TU?", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Jogo", "do ano", 0.5, (40, 90, 60)),
                                                  ("B", "Defesas", "de férias", 1.2, (150, 30, 40)))):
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


REF_VOZ = [5.63, 8.66, 10.48, 10.2, 11.47, 9.82, 6.35]


def construir():
    v = Video("Atlético", "Betis", abrev=("ATM", "BET"),
              fonte_txt="Ilustração · dados ESPN, El Gol Digital, Infobae e Flashscore")
    v.folga, v.bpm = 0.25, 118
    v.sp["fcp"] = sprite(17, VERMELHO, BRANCO, 3)
    v.sp["adv"] = sprite(17, BRANCO, VERDE, 3)
    cenas = []
    durs = [6.5, 9.6, 11.4, 11.1, 12.4, 10.7, 7.3]
    plac = ["5–6", "2–1", "2–4", "4–4", "5–5", "5–6", ""]
    mins = ["99'", "39'", "55'", "67'", "86'", "99'", ""]
    sobs = [gancho, parte1, loucura, reacao, penalti, decisivo, pergunta]
    for i, (dur, s) in enumerate(zip(durs, sobs)):
        voz, leg = FALAS[i]
        c = Cena(dur, "", "", vazio(), voz=voz, legenda=leg, voz_ini=VI, placar=plac[i], minuto=mins[i],
                 sobreposicao=s, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.t_capa = dur - 0.3
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="5–6", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Atlético 5-6 Betis: 5 golos em casa… e perdeu (o último aos 99 minutos)"
MATCH_ID = "20261206-SP1-athmadrid-betis"
HORA = "23:30"
POSTS = {
    "tiktok": "O Atlético marcou 5 golos em casa… e perdeu 🤯 O Betis esteve a perder 2–0 e fez o 5–6 aos 99'. "
              "#futebol #agenteclaudio #laliga #atletico #futeboltiktok",
    "instagram": "Atlético 5–6 Betis: 2–0 aos 31', 2–4 aos 55' (3 golos em 10 minutos), 4–4 aos 67', grande "
                 "penalidade repetida (5–4 aos 81'), Parrott 5–5 aos 86' e o Abde decide na contra aos 99'. "
                 "Jogo do ano ou defesas de férias: A ou B? #laliga #atletico #betis #agenteclaudio +18",
    "youtube": {"titulo": "Atlético 5-6 Betis: 11 golos e o último aos 99' #shorts",
                "descricao": "O Betis venceu no Metropolitano por 5-6, com golo do Abde nos descontos, depois de "
                             "estar a perder por 2-0. Os 11 golos explicados.\n#laliga #atletico #agenteclaudio"},
    "x": "Atlético 5–6 Betis: 2–0, 2–4, 4–4, 5–4, 5–5 e o Abde a decidir aos 99'. 11 golos. "
         "Jogo do ano ou defesas de férias? #LaLiga #AtléticoBetis",
}


def _cinco(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "5 + 6", font=fonte(SERIFA_N, 150), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 100), "e o jogo ainda não tinha acabado", font=fonte(SANS_SB, 34), fill=CREME + (255,),
           anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Atlético, ao intervalo a ganhar 2–1:", "desenho": "placar:5–6",
     "baixo": "Cinco golos marcados e nem isso chegou", "fala": "Eu marquei cinco. Cinco!",
     "legenda": "Cinco golos em casa e… não chegou 🤖⚽ #laliga #atletico #betis #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "Quem disse 'só mais um minuto' ao 90':", "desenho": "relogio:99",
     "baixo": "O Agente Claudio, a ver o 5–6 chegar aos 99'", "fala": "Ainda há tempo para mais um.",
     "legenda": "Onze golos e o último aos 99' ⏱️🤖 #laliga #atletico #betis #agenteclaudio +18"},
]
