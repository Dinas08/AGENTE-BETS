"""Man United 0-4 Brentford, Premier League, Old Trafford, 28 nov 2026. Gancho: 8 remates enquadrados contra 4 e 0-4.

Fontes (verificadas a 29 nov 2026; o ESPN e os sites das crónicas estavam bloqueados na sessão, por isso só
resumos de pesquisa web — nada além do que as fontes concordam):
- Resultado e marcadores: Callum Wilson 19' e 32' (bis), Ajer 82', Schade já nos descontos (sem minuto exato:
  não o digo) — ESPN UK, Sky Sports, NBC Sports, Brentford FC, Sofascore, Goal. Ouattara fez 3 assistências
  (Sofascore). 2-0 ao intervalo. Igor Thiago estava suspenso, por isso Wilson jogou de início.
- Números: United 59% de posse, 8 remates à baliza contra 4 do Brentford, e o Brentford marcou com os 4 (várias
  fontes). O xG DIVERGE entre fontes (2,3-2,6 para ambos): não mostro xG.
- Contexto: 1.ª vitória do Brentford em Old Trafford desde 1937 (89 anos); 1.º jogo em casa de Pochettino, 2.º
  0-4 seguido (antes 0-4 em Liverpool); United 19.º com 8 pontos em 12 jogos; Brentford 5.º com 20 pontos
  (101greatgoals, Sofascore). Adeptos assobiaram e saíram cedo (NBC/Sky).
- Pochettino (Yahoo/Football365): resultado «tão doloroso»; primeiros 15-20 minutos sólidos.
- Agente Claudio: sem cartão (não há dica nem previsão certa publicada neste jogo).
Cores: United vermelho, Brentford branco (ilustração, sem jogadas desenhadas).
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

TIPO = "jogo"
TEMA = "Man United 0-4 Brentford: 8 remates à baliza e 0 golos"
MATCH_ID = "20261128-E0-manunited-brentford"
HORA = "12:30"
POSTS = {
    "tiktok": "8 remates à baliza, 59% da bola… e 0-4 em casa 😳 O United de Pochettino, explicado no quadro. "
              "#manutd #premierleague #futebol #agenteclaudio #futeboltiktok",
    "instagram": "O United teve 59% da bola e 8 remates à baliza. O Brentford teve 4… e marcou 4. Primeira vitória "
                 "do Brentford em Old Trafford desde 1937. Previsões no link da bio. "
                 "#manutd #premierleague #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Man United 0-4 Brentford: 8 remates, 0 golos #shorts",
                "descricao": "O United rematou 8 vezes à baliza e perdeu 0-4 em casa. O jogo explicado no quadro "
                             "tático.\n#manutd #premierleague #futebol #agenteclaudio"},
    "x": "8 remates à baliza. 0 golos. O Brentford teve 4 e marcou 4: a 1.ª vitória em Old Trafford desde 1937. "
         "#MUFC #PremierLeague",
}

VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("O Manchester United rematou oito vezes à baliza... e não marcou. O Brentford rematou quatro, e marcou quatro.",
     "O Man United rematou 8 vezes à baliza… e não marcou. O Brentford rematou 4 e marcou 4."),
    ("Aos dezanove minutos, o Callum Wilson abre o marcador. Aos trinta e dois, bisa. Dois a zero ao intervalo, "
     "com três assistências do Ouattara no jogo. Fácil? Calma.",
     "Aos 19', o Callum Wilson abre o marcador. Aos 32', bisa. 2-0 ao intervalo, com 3 assistências do Ouattara "
     "no jogo. Fácil? Calma."),
    ("O United tentou reagir, mas aos oitenta e dois o Ajer faz o três a zero, e já nos descontos o Schade fecha "
     "o quatro a zero.",
     "O United tentou reagir, mas aos 82' o Ajer faz o 3-0 e, já nos descontos, o Schade fecha o 4-0."),
    ("Cinquenta e nove por cento da bola, oito remates enquadrados, mas só um dos lados foi eficaz: o Brentford "
     "marcou com todos os que fez à baliza.",
     "59% da bola, 8 remates enquadrados, mas só um dos lados foi eficaz: o Brentford marcou com todos os que "
     "fez à baliza."),
    ("Foi a primeira vitória do Brentford em Old Trafford desde mil novecentos e trinta e sete. E o Pochettino "
     "disse que a derrota foi tão dolorosa.",
     "Foi a 1.ª vitória do Brentford em Old Trafford desde 1937. E o Pochettino disse que a derrota foi "
     "«tão dolorosa»."),
    ("O United é décimo nono, com oito pontos em doze jogos. O Brentford sobe ao quinto lugar. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "O United é 19.º, com 8 pontos em 12 jogos. O Brentford sobe ao 5.º lugar. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio."),
    ("O problema do United é a finalização, ou a defesa? Comenta.",
     "O problema do United é a finalização ou a defesa? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que faz oito remates ao alvo... e o rival só precisa de quatro.",
         ["Manda isto ao teu amigo", "que faz 8 remates ao alvo", "e o rival só precisa de |4|."])

REF_VOZ = [6.29, 9.21, 7.06, 8.17, 8.11, 8.83, 3.54]


def _painel(q, titulo):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 8 remates à baliza vs 0-4."""
    ov, d = _painel(q, "MAN UNITED · BRENTFORD")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 230, CY0 + 290), "8", font=fonte(SERIFA_N, int(170 * pulso)), fill=CREME + (255,), anchor="mm")
    d.text((W / 2 - 230, CY0 + 400), "remates à baliza", font=fonte(SANS_SB, 36), fill=CREME_70 + (255,),
           anchor="mm")
    d.text((W / 2 + 230, CY0 + 290), "0–4", font=fonte(SERIFA_N, int(170 * pulso)), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2 + 230, CY0 + 400), "no marcador", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 540), "Brentford: 4 remates, 4 golos", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 660), "Premier League · Old Trafford", font=fonte(SANS_SB, 38),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _cartoes(d, t, titulo_y, linhas, alt, base, tam_m=50):
    for i, (m, nome, ex, ti) in enumerate(linhas):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = base + i * alt
        d.rounded_rectangle((90, y - 70, W - 90, y + 70), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        if m:
            d.text((150, y), m, font=fonte(SANS_SB, tam_m), fill=CORAL + (al,), anchor="lm")
        d.text((300, y - 16), nome, font=fonte(SERIFA_N, 54), fill=CREME + (al,), anchor="lm")
        d.text((300, y + 36), ex, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")


def golos_a(v, q, t):
    ov, d = _painel(q, "UNITED 0–2 BRENTFORD")
    _cartoes(d, t, 0, [("19'", "Callum Wilson", "abre o marcador", T(0.9)),
                       ("32'", "Callum Wilson", "bis · 2–0 ao intervalo", T(2.9))], 180, CY0 + 330)
    k = suave((t - T(6.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 620), "3 assistências do Ouattara", font=fonte(SANS_SB, 40),
               fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(7.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 760), "Fácil? Calma.", font=fonte(SERIFA_N, 70), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golos_b(v, q, t):
    ov, d = _painel(q, "UNITED 0–4 BRENTFORD")
    _cartoes(d, t, 0, [("82'", "Ajer", "3–0", T(2.4)), ("90'+", "Schade", "4–0 · já nos descontos", T(5.0))],
             180, CY0 + 340)
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 700), "0–4 final", font=fonte(SERIFA_N, 84), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q, "OS NÚMEROS DO JOGO")
    for i, (num, txt, ti) in enumerate((("59%", "posse do United", T(0.1)), ("8", "remates à baliza do United", T(1.0)),
                                        ("4", "remates à baliza do Brentford", T(4.6)),
                                        ("4", "golos do Brentford", T(5.6)))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx = W / 2 + (-210 if i % 2 == 0 else 210)
        cy = CY0 + 330 + (i // 2) * 270
        d.rounded_rectangle((cx - 190, cy - 110, cx + 190, cy + 110), radius=26, fill=(36, 34, 32, al),
                            outline=(CORAL if i >= 2 else (70, 66, 60)) + (al,), width=3)
        d.text((cx, cy - 25), num, font=fonte(SERIFA_N, 100), fill=(CORAL if i >= 2 else CREME) + (al,),
               anchor="mm")
        d.text((cx, cy + 62), txt, font=fonte(SANS_SB, 25), fill=CREME_70 + (al,), anchor="mm")
    k = suave((t - T(7.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 800), "muita bola, pouca pontaria", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def historia(v, q, t):
    ov, d = _painel(q, "OLD TRAFFORD")
    k = suave((t - T(2.9)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 330), "1937", font=fonte(SERIFA_N, 200), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 470), "última vez que o Brentford ganhou aqui", font=fonte(SANS_SB, 32),
               fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        al = int(255 * k)
        d.rounded_rectangle((70, CY0 + 560, W - 70, CY0 + 800), radius=26, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((W / 2, CY0 + 610), "Pochettino", font=fonte(SANS_SB, 34), fill=CORAL + (al,), anchor="mm")
        d.text((W / 2, CY0 + 700), "«tão doloroso»", font=fonte(SERIFA_N, 64), fill=CREME + (al,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q, "PREMIER LEAGUE")
    k = suave((t - T(1.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 300), "19.º", font=fonte(SERIFA_N, 190), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 440), "United · 8 pontos em 12 jogos", font=fonte(SANS_SB, 38),
               fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 580), "Brentford sobe ao 5.º", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 730, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "O problema do United?", font=fonte(SERIFA_N, 62), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "A finalização", "8 ao alvo, 0 golos", T(0.9), AZUL),
                                                  ("B", "A defesa", "4 golos sofridos", T(1.6),
                                                   (90, 86, 80)))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 34), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 24), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Man United", "Brentford", abrev=("MUN", "BRE"),
              fonte_txt="Ilustração · dados ESPN, Sky Sports, NBC Sports e Sofascore")
    v.folga, v.bpm = 0.25, 120
    v.sp["slb"] = sprite(17, VERMELHO, BRANCO, 3)
    v.sp["adv"] = sprite(17, BRANCO, VERMELHO, 3)
    cenas = []

    def cena(dur, titulo, i, sobre):
        voz, leg = FALAS[i]
        c = Cena(dur, titulo, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=sobre, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("MUN", "BRE")
        c.t_capa = dur - 0.2
        cenas.append(c)
        return c

    cena(7.0, "Premier League · Old Trafford", 0, gancho)
    cena(10.6, "United 0–2 Brentford", 1, golos_a)
    cena(8.6, "United 0–4 Brentford", 2, golos_b)
    cena(9.0, "Os números", 3, numeros)
    cena(9.0, "Old Trafford", 4, historia)
    cena(10.2, "Premier League", 5, tabela)
    cena(4.4, "", 6, pergunta)
    cenas.append(cena_fecho(vazio(), frase=FECHO))
    return v, cenas


MEMES = [
    {"modelo": "reacao", "topo": "O Man United em casa contra o Brentford:", "desenho": "bola",
     "baixo": "8 remates à baliza, 0 golos", "fala": "Muita pontaria... para o lado errado do marcador.",
     "legenda": "Muita bola, zero golos ⚽ #manutd #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que a posse de bola prometia", "dir": "O que o marcador mostrou",
     "desenho_esq": "bola", "desenho_dir": "placar:0–4", "baixo": "Posse de bola: 59%. Pontos: 0.",
     "fala": "Eu só medi a posse. Os golos eram do Brentford.",
     "legenda": "Expectativa vs realidade em Old Trafford 📉 #manutd #premierleague #futebol #agenteclaudio +18"},
]
