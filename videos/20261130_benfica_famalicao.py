"""Benfica 4-0 Famalicão, Liga Portugal (12.ª jornada), Luz, segunda 30 nov 2026, 20h15.

Fontes (verificadas a 30 nov 2026; ESPN, Maisfutebol e outros sites bloqueados na sessão, por isso só resumos de
pesquisa web — O Jogo, DN, RTP, Observador, Diário Distrito, VAVEL, Pressnet — e a base de dados do projeto):
- Resultado e marcadores (todas concordam): Echeverri cedo na 1.ª parte (7' ou 9% conforme a fonte: digo só "cedo"),
  Pavlidis 71' e grande penalidade ~74'/75', Rafa Silva ~78'/79' (tempos divergem 1 min: digo "três golos em sete
  minutos", que cabe nas duas versões). Assistência do 4-0: várias fontes dão-na a Pavlidis (Observador: "bis e uma
  assistência"); a assistência do 2.º golo diverge (Aursnes?): NÃO a uso.
- Contexto: depois do 0-4 em Plzen (26/11); Benfica sobe ao 2.º lugar, 5 pontos do Porto e 7 acima do Sporting;
  Famalicão em 11.º com 13 pontos. Posse e remates: sem fonte, NÃO uso. Nomes de treinadores: fontes divergem, NÃO uso.
- Agente Claudio (base de dados): Benfica 72%, empate 19%, Famalicão 9%; previsão do vencedor certa.
Cores: Benfica vermelho, Famalicão azul-escuro (não confirmado).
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
VERMELHO = (200, 35, 45)
AZUL_FAM = (40, 70, 140)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Levou quatro em Plzen... e quatro dias depois devolveu quatro. Três deles em sete minutos.",
     "Levou 4 em Plzen… e 4 dias depois devolveu 4. Três deles em 7 minutos."),
    ("O Benfica não esperou: o Echeverri abriu o marcador cedo, e o Famalicão passou mais de uma hora a defender.",
     "O Benfica não esperou: o Echeverri abriu o marcador cedo e o Famalicão passou mais de 1 hora a defender."),
    ("Até que, depois dos setenta minutos, a Luz explodiu. O Pavlidis marca, o Pavlidis marca de grande penalidade, "
     "e o Rafa fecha a conta com assistência do próprio Pavlidis. Quatro a zero.",
     "Até que, depois dos 70 minutos, a Luz explodiu. Pavlidis marca, Pavlidis marca de grande penalidade e o Rafa "
     "fecha a conta, com assistência do próprio Pavlidis. 4–0."),
    ("Resultado: o Benfica sobe ao segundo lugar, a cinco pontos do Porto e sete à frente do Sporting. O Famalicão fica em décimo primeiro, com treze pontos.",
     "Resultado: o Benfica sobe ao 2.º lugar, a 5 pontos do Porto e 7 à frente do Sporting. O Famalicão fica em 11.º, com 13 pontos."),
    ("E o Agente Claudio? Tinha setenta e dois por cento no Benfica. Acertou na vitória. As previsões estão na rede "
     "vizinha, link na bio.",
     "E o Agente Claudio? Tinha 72% no Benfica. Acertou na vitória. As previsões estão na rede vizinha, link na bio."),
    ("Depois do zero a quatro, e do quatro a zero: o Benfica está de volta, ou foi só o Famalicão? Comenta.",
     "Depois do 0–4 e do 4–0: o Benfica está de volta, ou foi só o Famalicão? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que leva quatro na quinta... e devolve quatro na segunda.",
         ["Manda isto ao teu amigo", "que leva |quatro| na quinta", "e devolve quatro na |segunda|."])
REF_VOZ = [5.25, 6.18, 10.42, 8.61, 7.5, 5.85]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "BENFICA · EM 4 DIAS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    for cx, a, b, sub in ((W / 2 - 250, "0–4", "Plzen", T(1.0)), (W / 2 + 250, "4–0", "Famalicão", T(3.0))):
        d.rounded_rectangle((cx - 210, CY0 + 230, cx + 210, CY0 + 470), radius=28,
                            fill=(VERMELHO if a == "4–0" else (60, 56, 52)) + (255,))
        d.text((cx, CY0 + 340), a, font=fonte(SERIFA_N, int(120 * pulso)), fill=CREME + (255,), anchor="mm")
        d.text((cx, CY0 + 430), b, font=fonte(SANS_SB, 36), fill=CREME_70 + (255,), anchor="mm")
    k = suave((t - T(4.2)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 600), "3 golos em 7 minutos", font=fonte(SERIFA_N, 70), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def cedo(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "1.ª PARTE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(1.0)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 300, "Echeverri abre cedo", VERMELHO, k, tam=52)
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 450, "+1 hora a defender", AZUL_FAM, k, tam=52)
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 620), "1–0", font=fonte(SERIFA_N, 130), fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def explosao(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "DEPOIS DOS 70 MINUTOS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("Pavlidis", "", "2–0", T(1.5)), ("Pavlidis", "grande penalidade", "3–0", T(4.0)),
           ("Rafa", "assist. Pavlidis", "4–0", T(8.0))]
    for i, (nome, ex, pl, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 270 + i * 150
        d.rounded_rectangle((90, y - 58, W - 90, y + 58), radius=20, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((140, y - (14 if ex else 0)), nome, font=fonte(SERIFA_N, 52), fill=CREME + (al,), anchor="lm")
        if ex:
            d.text((140, y + 30), ex, font=fonte(SANS, 26), fill=CREME_70 + (al,), anchor="lm")
        d.text((W - 140, y), pl, font=fonte(SERIFA_N, 66), fill=CORAL + (al,), anchor="rm")
    k = suave((t - T(9.0)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 780), "3 golos em 7 minutos", font=fonte(SERIFA_N, 56), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "LIGA PORTUGAL · 12.ª JORNADA", font=fonte(SANS_SB, 34), fill=CORAL + (255,),
           anchor="mm")
    lin = [("Benfica sobe ao 2.º lugar", VERMELHO, T(1.0), 54), ("a 5 pontos do Porto", (60, 56, 52), T(2.5), 50),
           ("7 à frente do Sporting", (60, 56, 52), T(3.8), 50), ("Famalicão: 11.º, 13 pts", AZUL_FAM, T(5.8), 48)]
    for i, (txt, cor, ti, tam) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            _chip(d, W / 2, CY0 + 300 + i * 150, txt, cor, kk, tam=tam)
    q.im.paste(ov, (0, 0), ov)


def previsao(v, q, t):
    _fundo(q, t)
    d = q.d
    if PFP.exists():
        from PIL import Image
        k = suave((t - 0.05) / 0.3)
        r = int(90 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        q.im.paste(im, (int(W / 2 - r), int(CY0 + 100 - r)), m)
    kk = suave((t - T(1.5)) / 0.25)
    if kk > 0:
        al = int(255 * kk)
        y = CY0 + 400
        d.rounded_rectangle((80, y - 70, W - 80, y + 70), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((190, y - 24), "Previsão · 72%", font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")
        d.text((190, y + 22), "Vitória do Benfica", font=fonte(SERIFA_N, 48), fill=CREME + (al,), anchor="lm")
        kv = suave((t - T(3.2)) / 0.2)
        if kv > 0:
            _visto(d, 135, y, kv, r=30)
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 640, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "O Benfica está de volta?", font=fonte(SERIFA_N, 62), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Benfica", "está de volta", T(1.0), VERMELHO),
                                                  ("B", "Famalicão", "foi só fraco", T(1.6), AZUL_FAM))):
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
    v = Video("Benfica", "Famalicão", abrev=("SLB", "FAM"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, VERMELHO, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, AZUL_FAM, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((6.0, 0, gancho, "Benfica 4–0 Famalicão"), (7.0, 1, cedo, "1.ª parte"),
                            (11.6, 2, explosao, "Os 3 golos"), (9.2, 3, tabela, "Classificação"),
                            (8.6, 4, previsao, "Previsão do Agente"), (6.8, 5, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("SLB", "FAM")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="4–0", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Benfica 4-0 Famalicão: levou 4 em Plzen e devolveu 4, com 3 golos em 7 minutos"
MATCH_ID = "20261130-P1-benfica-famalicao"
HORA = "12:30"
POSTS = {
    "tiktok": "Levou 4 em Plzen… e 4 dias depois devolveu 4. Três deles em 7 minutos 👀 "
              "#futebol #agenteclaudio #benfica #ligaportugal #futeboltiktok",
    "instagram": "Benfica 4–0 Famalicão: Echeverri abriu cedo e, depois dos 70', Pavlidis (bis, um de grande "
                 "penalidade) e Rafa fecharam a conta em 7 minutos. Segundo lugar, a 5 pontos do Porto. O Agente "
                 "Claudio tinha 72% no Benfica e acertou. O Benfica está de volta: A ou B? "
                 "#benfica #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Benfica 4-0 Famalicão: 3 golos em 7 minutos #shorts",
                "descricao": "Depois do 0-4 em Plzen, o Benfica responde na Luz com 4-0 ao Famalicão e sobe ao "
                             "2.º lugar. Com a previsão do Agente Claudio.\n#benfica #ligaportugal #agenteclaudio"},
    "x": "Benfica 4–0 Famalicão: Echeverri cedo, e Pavlidis (2) e Rafa em 7 minutos. Do 0–4 em Plzen ao 4–0 na "
         "Luz, e 2.º lugar. Agente Claudio acertou (72%). #Benfica #LigaPortugal",
}


def _plzen_luz(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "0–4  →  4–0", font=fonte(SERIFA_N, 130), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "quatro dias", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Benfica, quatro dias depois do 0–4:", "desenho": _plzen_luz,
     "baixo": "O Agente Claudio, a rever os números", "fala": "72%. Eu avisei: as contas não têm memória curta.",
     "legenda": "Do 0–4 ao 4–0 em quatro dias. Os números tinham razão 🤖⚽ #benfica #ligaportugal "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto na quinta à noite", "dir": "O adepto na segunda à noite",
     "desenho_esq": "placar:0–4", "desenho_dir": "placar:4–0", "baixo": "Montanha-russa com cachecol.",
     "fala": "Eu só calculo. Vocês é que sofrem… e depois festejam.",
     "legenda": "Expectativa vs realidade numa semana de Benfica 🎢 #benfica #futebol #agenteclaudio +18"},
]
