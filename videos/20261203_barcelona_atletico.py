"""Barcelona 2-1 Atlético Madrid, LaLiga, Spotify Camp Nou, 2 dez 2026.
Gancho: os dois golos do Barça nascem do mesmo jogador (Yamal ganha a grande penalidade e marca o 2.º), revelado na 2.ª fala.

Fontes (verificadas a 3 dez 2026; ESPN summary 401882700 + 2 crónicas):
- ESPN (keyEvents): Raphinha, grande penalidade, 27'; Yamal 50' (assist. Olmo, "fast break"); Jonathan David 88'
  (assist. Julián Álvarez); Yamal substituído aos 62' por lesão (Adeyemi); Koundé saiu aos 86' por lesão. Compensação
  até ao 90+7. Posse 57-43, remates 13-10 (7-5 à baliza), cantos 5-7, 5 defesas de Oblak. Onzes: Barça 4-2-3-1,
  Atlético 4-4-2.
- FC Barcelona (site oficial): Yamal passa por Hancko e Grimaldo e é derrubado por Koke; Raphinha marca; Le Normand
  à barra num canto (aos 43'); 2-0 Yamal a cortar da direita para o pé esquerdo; Barça aguentou seis minutos de
  compensação; 42 pontos, 6 à frente do Real Madrid e 8 do Atlético.
- Sport News Africa: 27', 43', 50' (Olmo para Yamal), 88' (passe de Álvarez, bola à barra e dentro), 90+6' Adeyemi
  falha o 3-0; confirma 6 pts sobre o Madrid e 8 sobre o Atlético.
- DIVERGÊNCIA: minuto da grande penalidade 25' (FC Barcelona, Win Big Bet) vs 27' (ESPN, SNA, maioria): uso 27'.
  Origem do 2-0: ESPN diz contra-ataque, SNA diz saída desde trás: digo só "passe do Olmo".
- NÃO usado por uma só fonte/sem confirmar: xG (2,28 vs 0,48), pormenores da lesão do Yamal (não digo nada sobre ela).
- Agente Claudio: previsão do modelo "Vitória Barcelona" 70% saiu certa. A dica tardia expirou sem sair no canal,
  por isso o cartão mostra só a previsão em percentagem (sem odd, sem a palavra dica).
Cores: Barcelona grená e azul, Atlético vermelho e branco (ilustração, sem jogadas desenhadas).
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


GRENA = (150, 30, 70)
AZUL = (30, 60, 150)
VERM = (200, 40, 50)
BRANCO = (236, 234, 226)
CINZA = (90, 86, 80)

TIPO = "jogo"
TEMA = "Barcelona 2-1 Atlético: os dois golos nasceram do mesmo jogador"
MATCH_ID = "20261202-SP1-barcelona-athmadrid"
HORA = "19:30"
POSTS = {
    "tiktok": "Os dois golos do Barça ao Atlético nasceram do mesmo jogador 👀 E o Atlético quase empatou aos 88'. "
              "Adivinhas quem? #barcelona #laliga #futebol #agenteclaudio #futeboltiktok",
    "instagram": "Camp Nou, quarta-feira: o Yamal ganhou a grande penalidade que o Raphinha converteu (27') e marcou "
                 "o segundo (50'). O Jonathan David reduziu aos 88' e o Barça ainda aguentou seis minutos de "
                 "compensação. 6 pontos à frente do Madrid. A previsão do Agente Claudio, 70% para vitória do "
                 "Barcelona, saiu certa. Previsões no link da bio. #barcelona #laliga #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Barcelona 2-1 Atlético: 2 golos, 1 jogador decisivo #shorts",
                "descricao": "O Yamal ganhou a grande penalidade e marcou o segundo golo. O Atlético reduziu aos 88' "
                             "e o Barça aguentou seis minutos de compensação. O jogo no quadro tático.\n"
                             "#barcelona #laliga #futebol #agenteclaudio"},
    "x": "Barcelona 2-1 Atlético: a grande penalidade do 1-0 foi ganha pelo Yamal e o 2-0 foi marcado por ele. "
         "David reduziu aos 88' e sobraram seis minutos de sofrimento. #Barcelona #LaLiga",
}

VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Dois golos do Barcelona ao Atlético. E os dois nasceram do mesmo jogador.",
     "2 golos do Barcelona ao Atlético. E os 2 nasceram do mesmo jogador."),
    ("No Camp Nou, aos vinte e sete minutos, o Iamal arranca pela direita, passa por dois defesas e é derrubado. "
     "Grande penalidade. O Rafinha bate e é um a zero.",
     "No Camp Nou, aos 27', o Yamal arranca pela direita, passa por 2 defesas e é derrubado. "
     "Grande penalidade. O Raphinha bate e é 1-0."),
    ("Aos cinquenta, passe do Olmo para o Iamal. Ele corta para o pé esquerdo e enrola a bola no canto. "
     "Dois a zero. Dois golos, uma só origem.",
     "Aos 50', passe do Olmo para o Yamal. Ele corta para o pé esquerdo e enrola a bola no canto. "
     "2-0. 2 golos, uma só origem."),
    ("O Atlético só acordou aos oitenta e oito: passe do Júlian Álvarez e remate do Jonathan David. Dois a um. "
     "E ainda faltavam seis minutos de compensação.",
     "O Atlético só acordou aos 88': passe do Júlian Álvarez e remate do Jonathan David. 2-1. "
     "E ainda faltavam 6 minutos de compensação."),
    ("O Barça teve cinquenta e sete por cento da bola e treze remates, contra dez. Mas foi o Oblak quem fez "
     "cinco defesas. Seis pontos de avanço sobre o Real Madrid, oito sobre o Atlético.",
     "O Barça teve 57% da bola e 13 remates, contra 10. Mas foi o Oblak quem fez 5 defesas. "
     "6 pontos de avanço sobre o Real Madrid, 8 sobre o Atlético."),
    ("A previsão do Agente Claudio deu setenta por cento à vitória do Barcelona. Saiu. "
     "As previsões estão na rede vizinha, link na bio.",
     "A previsão do Agente Claudio deu 70% à vitória do Barcelona. Saiu. "
     "As previsões estão na rede vizinha, link na bio."),
    ("Quem foi o melhor do jogo? A: o Iamal. B: o Oblak. Comenta.",
     "Quem foi o melhor do jogo? A: o Yamal. B: o Oblak. Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que aguenta seis minutos de compensação... e diz que estava calmo.",
         ["Manda isto ao teu amigo", "que aguenta |6 minutos|", "e diz que estava calmo."])

REF_VOZ = [4.31, 8.83, 7.83, 8.55, 10.31, 7.39, 3.54]


def _painel(q, titulo):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 2 golos, 1 jogador."""
    ov, d = _painel(q, "BARCELONA · ATLÉTICO")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 230, CY0 + 290), "2", font=fonte(SERIFA_N, int(190 * pulso)), fill=CREME + (255,), anchor="mm")
    d.text((W / 2 - 230, CY0 + 410), "golos", font=fonte(SANS_SB, 40), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2 + 230, CY0 + 290), "1", font=fonte(SERIFA_N, int(190 * pulso)), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2 + 230, CY0 + 410), "jogador", font=fonte(SANS_SB, 40), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 590), "BARCELONA 2–1 ATLÉTICO", font=fonte(SERIFA_N, 56), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 700), "quem decidiu?", font=fonte(SANS_SB, 44), fill=CORAL + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _linhas(d, t, linhas, y0, passo, alt=62, tam=50):
    for i, (m, nome, ex, ti, cor) in enumerate(linhas):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = y0 + i * passo
        d.rounded_rectangle((90, y - alt, W - 90, y + alt), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((150, y), m, font=fonte(SANS_SB, tam), fill=cor + (al,), anchor="lm")
        d.text((300, y - 14), nome, font=fonte(SERIFA_N, 52), fill=CREME + (al,), anchor="lm")
        d.text((300, y + 36), ex, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")


def penalidade(v, q, t):
    ov, d = _painel(q, "1.ª PARTE · CAMP NOU")
    _linhas(d, t, [("27'", "Yamal ganha", "passa por 2 defesas e é derrubado", T(1.7), CREME),
                   ("27'", "Raphinha", "grande penalidade · 1–0", T(6.7), CORAL)], CY0 + 340, 200, 80)
    k = suave((t - T(8.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 780), "1–0 ao intervalo", font=fonte(SERIFA_N, 56), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def segundo(v, q, t):
    ov, d = _painel(q, "BARCELONA 2–0 ATLÉTICO")
    _linhas(d, t, [("50'", "Olmo", "o passe", T(1.1), CREME),
                   ("50'", "Yamal", "corta para o esquerdo · 2–0", T(1.8), CORAL)], CY0 + 340, 200, 80)
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 780), "2 golos, 1 origem: Yamal", font=fonte(SERIFA_N, 54),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def reducao(v, q, t):
    ov, d = _painel(q, "BARCELONA 2–1 ATLÉTICO")
    _linhas(d, t, [("88'", "J. David", "passe de Julián Álvarez · 2–1", T(3.8), CORAL)], CY0 + 330, 200, 80)
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 640), "+6 min", font=fonte(SERIFA_N, 150), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 780), "de compensação", font=fonte(SANS_SB, 44), fill=CORAL + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q, "OS NÚMEROS")
    for i, (num, txt, ti) in enumerate((("57%", "posse do Barça", T(0.8)), ("13–10", "remates", T(1.7)),
                                        ("5", "defesas de Oblak", T(4.1)), ("+6", "pontos sobre o Madrid", T(5.8)))):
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
        d.text((cx, cy + 62), txt, font=fonte(SANS_SB, 28), fill=CREME_70 + (al,), anchor="mm")
    k = suave((t - T(8.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 800), "oito sobre o Atlético", font=fonte(SERIFA_N, 42), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def cartao(v, q, t):
    ov, d = _painel(q, "PREVISÃO DO AGENTE CLAUDIO")
    k = suave((t - T(1.6)) / 0.25)
    if k > 0:
        d.rounded_rectangle((110, CY0 + 250, W - 110, CY0 + 600), radius=30, fill=(36, 34, 32, int(255 * k)),
                            outline=CORAL + (int(255 * k),), width=3)
        d.text((W / 2, CY0 + 320), "Barcelona x Atlético", font=fonte(SANS_SB, 34), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
        d.text((W / 2, CY0 + 430), "70%", font=fonte(SERIFA_N, 150), fill=CORAL + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 540), "vitória do Barcelona", font=fonte(SANS_SB, 40), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(3.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 700), "✓ saiu: 2–1", font=fonte(SERIFA_N, 64), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(5.5)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 830, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "Quem foi o melhor do jogo?", font=fonte(SERIFA_N, 54), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "O Yamal", "penalidade + golo", T(1.6), GRENA),
                                                  ("B", "O Oblak", "5 defesas", T(2.3), VERM))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 34), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 24), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Barcelona", "Atlético", abrev=("BAR", "ATM"),
              fonte_txt="Ilustração · dados ESPN, FC Barcelona e Sport News Africa")
    v.folga, v.bpm = 0.25, 120
    v.sp["slb"] = sprite(17, GRENA, AZUL, 3)
    v.sp["adv"] = sprite(17, VERM, BRANCO, 3)
    cenas = []

    def cena(dur, titulo, i, sobre):
        voz, leg = FALAS[i]
        c = Cena(dur, titulo, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=sobre, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("BAR", "ATM")
        c.t_capa = dur - 0.2
        cenas.append(c)
        return c

    cena(5.2, "LaLiga · Camp Nou", 0, gancho)
    cena(10.2, "Barcelona 1–0 Atlético", 1, penalidade)
    cena(9.2, "Barcelona 2–0 Atlético", 2, segundo)
    cena(9.8, "Barcelona 2–1 Atlético", 3, reducao)
    cena(11.8, "Os números", 4, numeros)
    cena(8.6, "Previsão do Agente", 5, cartao)
    cena(5.0, "", 6, pergunta)
    cenas.append(cena_fecho(vazio(), placar="2–1", minuto="FIM", frase=FECHO))
    return v, cenas


MEMES = [
    {"modelo": "expectativa", "esq": "O Barça aos 50 minutos", "dir": "O Barça aos 88 minutos",
     "desenho_esq": "placar:2–0", "desenho_dir": "placar:2–1", "baixo": "Seis minutos de compensação a seguir",
     "fala": "Eu dei 70% à vitória. Os nervos não entraram nas contas.",
     "legenda": "Dois a zero, e depois só contas e suspiros 😅 #barcelona #laliga #futebol #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "O Camp Nou quando o árbitro mostra 6 minutos:", "desenho": "relogio:88",
     "baixo": "Cada segundo demora um minuto",
     "fala": "Calma. A previsão estava certa. O coração é que não leu o modelo.",
     "legenda": "O relógio mais lento do mundo 🕐 #barcelona #laliga #futebol #agenteclaudio +18"},
]
