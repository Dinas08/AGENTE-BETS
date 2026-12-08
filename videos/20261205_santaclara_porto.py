"""Santa Clara 2-2 Porto, Liga Portugal (13.ª jornada), Estádio de São Miguel, sábado 5 dez 2026, 18h00.

Fontes (verificadas a 5 dez 2026; ESPN summary 401885377, O Jogo, Maisfutebol, Observador, Flashscore, fcporto.ws
via pesquisa web; os artigos completos deram 403, por isso uso só o que o ESPN e as manchetes/resumos da pesquisa
confirmam):
- Marcadores (ESPN, fcporto.ws e resumos da pesquisa): Gabri Veiga 47', Borja Sainz 78', Léo Jacó 85', Welinton
  Torrão 90+8' (cabeceamento, após canto; Maisfutebol escreve "Wellington", sigo a maioria). O Observador dá o
  empate aos 84': descarto (erro de uma só fonte). 0-0 ao intervalo.
- Estatísticas ESPN: posse 54,6% / 45,4%, remates 16 / 13, à baliza 4 / 3, cantos 12 / 5.
- Classificação: Porto líder isolado com 37 pontos; 1.º empate da Liga (série de vitórias a zero) — manchetes de
  O Jogo ("trava série perfeita"), Flashscore e fcporto.ws. Número exato da série: NÃO digo; digo "arranque perfeito".
- Agente Claudio: o modelo dava 66% ao Porto e falhou; NÃO mostro cartão de previsão (regra: só acertos).
Cores: Porto azul, Santa Clara vermelho (não confirmado).
"""
from PIL import ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov, PFP, _visto = base._ov, base.PFP, base._visto
_fundo, _chip = bl._fundo, bl._chip
vazio = tg.vazio
AZUL_FCP = (0, 80, 150)
VERM_SC = (165, 35, 45)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("O Porto ganhava dois a zero aos setenta e oito minutos. Oito minutos depois, já ia a caminho de um empate nos Açores.",
     "O Porto ganhava 2-0 aos 78 minutos. 8 minutos depois, já ia a caminho de um empate nos Açores."),
    ("Primeira parte sem golos. Aos quarenta e sete, Gabri Veiga abre o marcador. Aos setenta e oito, Borja Sainz faz o segundo, de fora da área, para o ângulo.",
     "1.ª parte sem golos. Aos 47', Gabri Veiga abre o marcador. Aos 78', Borja Sainz faz o 2.º, para o ângulo."),
    ("Mas o Santa Clara não desistiu. Aos oitenta e cinco, Léo Jacó reduz. E aos noventa mais oito, num canto, Torrão cabeceia sozinho e empata.",
     "Mas o Santa Clara não desistiu. Aos 85', Léo Jacó reduz. E aos 90+8', num canto, Torrão cabeceia sozinho e empata."),
    ("O Porto até teve mais bola, cinquenta e cinco por cento, e dezasseis remates contra treze. Ganhou doze cantos, contra cinco. Mas deixou fugir a vitória no último lance.",
     "O Porto teve mais bola, 55%, e 16 remates contra 13. Ganhou 12 cantos, contra 5. Mas deixou fugir a vitória no último lance."),
    ("O Porto fica com trinta e sete pontos e continua líder isolado. Mas é o primeiro empate de um arranque perfeito.",
     "O Porto fica com 37 pontos e continua líder isolado. Mas é o 1.º empate de um arranque perfeito."),
    ("O Agente Claudio já está a rever as contas. As previsões estão na rede vizinha, link na bio.",
     "O Agente Claudio já está a rever as contas. As previsões estão na rede vizinha, link na bio."),
    ("Dois a zero e empate nos descontos: foi azar do Porto, ou faltou fechar o jogo? Comenta.",
     "2-0 e empate nos descontos: azar do Porto, ou faltou fechar o jogo? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz que já ganhou... e depois ouve o último canto.",
         ["Manda isto ao teu amigo", "que diz que |já ganhou|", "e depois ouve o |último canto|."])
REF_VOZ = [6.73, 8.77, 7.89, 9.54, 6.46, 5.36, 5.14]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "SANTA CLARA · PORTO", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.rounded_rectangle((W / 2 - 380, CY0 + 220, W / 2 + 380, CY0 + 470), radius=28, fill=AZUL_FCP + (255,))
    d.text((W / 2, CY0 + 330), "0–2", font=fonte(SERIFA_N, 150), fill=CREME + (255,), anchor="mm")
    d.text((W / 2, CY0 + 430), "aos 78 minutos", font=fonte(SANS_SB, 38), fill=CREME_70 + (255,), anchor="mm")
    k = suave((t - T(2.2)) / 0.3)
    if k > 0:
        d.rounded_rectangle((W / 2 - 380, CY0 + 520, W / 2 + 380, CY0 + 720), radius=28,
                            fill=VERM_SC + (int(255 * k),))
        d.text((W / 2, CY0 + 620), "2–2", font=fonte(SERIFA_N, 130), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 770), "90+8'", font=fonte(SANS_SB, 44), fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golos(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "O PORTO ABRE E ALARGA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("0–0 ao intervalo", "", (60, 56, 52), T(0.9)), ("47'  Gabri Veiga", "0–1", AZUL_FCP, T(2.0)),
           ("78'  Borja Sainz", "0–2", AZUL_FCP, T(5.0))]
    for i, (txt, pl, cor, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 300 + i * 170
        d.rounded_rectangle((90, y - 66, W - 90, y + 66), radius=20, fill=cor + (al,))
        d.text((130, y), txt, font=fonte(SANS_SB, 44), fill=CREME + (al,), anchor="lm")
        d.text((W - 130, y), pl, font=fonte(SERIFA_N, 64), fill=CREME + (al,), anchor="rm")
    q.im.paste(ov, (0, 0), ov)


def virada(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "OS ÚLTIMOS 8 MINUTOS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("85'  Léo Jacó", "1–2", T(2.0)), ("90+8'  Torrão", "2–2", T(4.6))]
    for i, (nome, pl, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 300 + i * 170
        d.rounded_rectangle((90, y - 66, W - 90, y + 66), radius=20, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((140, y), nome, font=fonte(SERIFA_N, 52), fill=CREME + (al,), anchor="lm")
        d.text((W - 140, y), pl, font=fonte(SERIFA_N, 70), fill=CORAL + (al,), anchor="rm")
    k = suave((t - T(6.2)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 700), "cabeceamento, após canto", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "OS NÚMEROS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("Bola", "55% – 45%", T(1.2)), ("Remates", "16 – 13", T(2.4)), ("Cantos", "12 – 5", T(4.4))]
    for i, (a, b, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            y = CY0 + 300 + i * 160
            al = int(255 * kk)
            d.text((140, y), a, font=fonte(SANS_SB, 46), fill=CREME_70 + (al,), anchor="lm")
            d.text((W - 140, y), b, font=fonte(SERIFA_N, 70), fill=CREME + (al,), anchor="rm")
    d.text((W / 2, CY0 + 800), "Santa Clara – Porto", font=fonte(SANS, 30), fill=CREME_70 + (255,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "LIGA PORTUGAL · 13.ª JORNADA", font=fonte(SANS_SB, 34), fill=CORAL + (255,),
           anchor="mm")
    lin = [("Porto: 37 pontos", AZUL_FCP, T(0.9), 54), ("líder isolado", (60, 56, 52), T(2.6), 50),
           ("1.º empate da época", (60, 56, 52), T(3.8), 50)]
    for i, (txt, cor, ti, tam) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            _chip(d, W / 2, CY0 + 300 + i * 150, txt, cor, kk, tam=tam)
    q.im.paste(ov, (0, 0), ov)


def agente(v, q, t):
    _fundo(q, t)
    d = q.d
    if PFP.exists():
        from PIL import Image
        k = suave((t - 0.05) / 0.3)
        r = int(110 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        q.im.paste(im, (int(W / 2 - r), int(CY0 + 220 - r)), m)
    k = suave((t - T(1.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 470), "A rever as contas…", font=fonte(SERIFA_N, 58), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 640, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "2–0 e empate nos descontos:", font=fonte(SERIFA_N, 56), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Azar", "do Porto", T(1.0), AZUL_FCP),
                                                  ("B", "Faltou fechar", "o jogo", T(1.6), VERM_SC))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 26), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Santa Clara", "Porto", abrev=("SCL", "FCP"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, VERM_SC, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, AZUL_FCP, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((7.4, 0, gancho, "Santa Clara 2–2 Porto"), (9.8, 1, golos, "O Porto na frente"),
                            (9.6, 2, virada, "Os últimos 8 minutos"), (10.6, 3, numeros, "Os números"),
                            (7.8, 4, tabela, "Classificação"), (6.4, 5, agente, "Agente Claudio"),
                            (6.4, 6, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("SCL", "FCP")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="2–2", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Santa Clara 2-2 Porto: 2-0 aos 78 minutos e um empate aos 90+8"
MATCH_ID = "20261205-P1-santaclara-porto"
HORA = "23:30"
POSTS = {
    "tiktok": "O Porto ganhava 2-0 aos 78'… e saiu dos Açores com um empate 👀 2 golos em 8 minutos, o último aos "
              "90+8' #futebol #agenteclaudio #fcporto #ligaportugal #futeboltiktok",
    "instagram": "Santa Clara 2–2 Porto: Gabri Veiga (47') e Borja Sainz (78') davam o 2–0, mas Léo Jacó (85') e "
                 "Torrão, de cabeça aos 90+8', roubaram a vitória. O Porto teve 55% da bola, 16 remates e 12 cantos "
                 "e continua líder com 37 pontos. Azar ou faltou fechar o jogo: A ou B? "
                 "#fcporto #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Santa Clara 2-2 Porto: 2-0 aos 78' e empate aos 90+8' #shorts",
                "descricao": "O Porto ganhava 2-0 com golos de Gabri Veiga e Borja Sainz, mas o Santa Clara empatou "
                             "com dois golos nos últimos 8 minutos. Análise com os números do jogo.\n"
                             "#fcporto #ligaportugal #agenteclaudio"},
    "x": "Santa Clara 2–2 Porto: 2–0 aos 78', empate aos 90+8' (Léo Jacó, Torrão de cabeça). O Porto teve 55% de "
         "bola, 16 remates, 12 cantos… e continua líder com 37 pontos. #FCPorto #LigaPortugal",
}


def _relogio_cant(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "90+8'", font=fonte(SERIFA_N, 150), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "2–0  →  2–2", font=fonte(SANS_SB, 48), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Porto, a ganhar 2–0 aos 78':", "desenho": _relogio_cant,
     "baixo": "O Agente Claudio, a ver o canto dos 90+8'",
     "fala": "Faltavam só 12 minutos. Pelos vistos, deu para tudo.",
     "legenda": "2–0 aos 78' e 2–2 no fim 🤖⏱️ #fcporto #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto aos 78 minutos", "dir": "O adepto aos 90+8",
     "desenho_esq": "placar:0–2", "desenho_dir": "placar:2–2", "baixo": "Oito minutos é muito tempo.",
     "fala": "Eu só calculo. Vocês é que sofrem… até ao último canto.",
     "legenda": "Expectativa vs realidade nos Açores 🎢 #fcporto #futebol #agenteclaudio +18"},
]
