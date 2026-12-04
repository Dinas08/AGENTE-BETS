"""Sporting 3-2 Marítimo, Liga Portugal (13.ª jornada), Alvalade, sexta 4 dez 2026, 20h15.

Fontes (verificadas a 4 dez 2026; ESPN summary 401885376, Observador (crónica), Renascença, Record, ZeroZero e
Flashscore via pesquisa web):
- Marcadores (todas concordam): Luís Guilherme 21', autogolo de Fresneda 35', Danilovic (grande penalidade) 45',
  Luís Guilherme 54', Maxi Araújo 60'. Intervalo 1-2.
- Expulsão de Quaresma no tempo de compensação da 1.ª parte (45+5' ESPN/Renascença/Record; Flashscore 45+6'): digo
  só "em cima do intervalo". Foi segundo amarelo (Observador) vs vermelho direto (outras): digo só "expulso".
- Grande penalidade: Observador e ZeroZero dão-na a falta de Inácio; NÃO nomeio o jogador.
- Estatísticas ESPN: posse 67% / 33%, remates 23 / 12, à baliza 7 / 2.
- Suárez tocou para o 3-2 (Observador), estreia como capitão: NÃO uso (só uma fonte).
- Classificação: 3.º lugar, a 9 pontos do Porto (ZeroZero; Observador: 12 pontos antes do jogo). Marítimo 16.º.
- Agente Claudio (base de dados): Sporting 87%, previsão do vencedor certa.
Cores: Sporting verde, Marítimo vermelho-escuro (não confirmado).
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
VERDE_SCP = (0, 120, 70)
VERM_MAR = (150, 30, 40)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Perdia ao intervalo, ficou com dez... e ainda ganhou. O Sporting virou o jogo em seis minutos.",
     "Perdia ao intervalo, ficou com 10… e ainda ganhou. O Sporting virou o jogo em 6 minutos."),
    ("A primeira parte foi uma montanha-russa. Luís Guilherme abriu, um autogolo empatou, e uma grande penalidade deu a vantagem ao Marítimo. "
     "Em cima do intervalo, Quaresma foi expulso.",
     "A 1.ª parte foi uma montanha-russa. Luís Guilherme abriu, um autogolo empatou e uma grande penalidade deu "
     "a vantagem ao Marítimo. Em cima do intervalo, Quaresma foi expulso."),
    ("Mas o Sporting voltou com fome. Aos cinquenta e quatro, Luís Guilherme marca outra vez. Aos sessenta, Maxi Araújo faz o terceiro. Dois golos em seis minutos, com dez.",
     "Mas o Sporting voltou com fome. Aos 54', Luís Guilherme marca outra vez. Aos 60', Maxi Araújo faz o 3.º. "
     "2 golos em 6 minutos, com 10."),
    ("Mesmo com dez, teve sessenta e sete por cento da bola e vinte e três remates, contra doze. O Marítimo só rematou duas vezes à baliza.",
     "Mesmo com 10, teve 67% da bola e 23 remates, contra 12. O Marítimo só rematou 2 vezes à baliza."),
    ("Resultado: o Sporting volta às vitórias e fica no terceiro lugar, a nove pontos do Porto. O Marítimo continua em décimo sexto.",
     "Resultado: o Sporting volta às vitórias e fica em 3.º, a 9 pontos do Porto. O Marítimo continua em 16.º."),
    ("E o Agente Claudio? Tinha oitenta e sete por cento no Sporting. Acertou na vitória. As previsões estão na rede vizinha, link na bio.",
     "E o Agente Claudio? Tinha 87% no Sporting. Acertou na vitória. As previsões estão na rede vizinha, link na bio."),
    ("Dez contra onze e a perder: o Sporting mostrou caráter, ou o Marítimo é que foi frágil? Comenta.",
     "10 contra 11 e a perder: o Sporting mostrou caráter, ou o Marítimo foi frágil? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz que está tudo perdido... e vira o jogo com dez.",
         ["Manda isto ao teu amigo", "que diz que está |tudo perdido|", "e vira o jogo |com dez|."])
REF_VOZ = [5.47, 10.15, 9.43, 7.62, 7.23, 7.56, 5.58]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "SPORTING · ALVALADE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.rounded_rectangle((W / 2 - 380, CY0 + 220, W / 2 + 380, CY0 + 470), radius=28, fill=(60, 56, 52, 255))
    d.text((W / 2, CY0 + 330), "1–2", font=fonte(SERIFA_N, 150), fill=CREME + (255,), anchor="mm")
    d.text((W / 2, CY0 + 430), "ao intervalo · com 10", font=fonte(SANS_SB, 38), fill=CREME_70 + (255,), anchor="mm")
    k = suave((t - T(2.0)) / 0.3)
    if k > 0:
        d.rounded_rectangle((W / 2 - 380, CY0 + 520, W / 2 + 380, CY0 + 720), radius=28,
                            fill=VERDE_SCP + (int(255 * k),))
        d.text((W / 2, CY0 + 620), "3–2", font=fonte(SERIFA_N, 130), fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def parte1(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "1.ª PARTE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("21'  Luís Guilherme", "1–0", VERDE_SCP, T(2.1)), ("35'  autogolo", "1–1", (60, 56, 52), T(3.4)),
           ("45'  grande penalidade", "1–2", VERM_MAR, T(4.9)), ("45+  Quaresma expulso", "10", (200, 35, 45), T(8.3))]
    for i, (txt, pl, cor, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 270 + i * 150
        d.rounded_rectangle((90, y - 58, W - 90, y + 58), radius=20, fill=cor + (al,))
        d.text((130, y), txt, font=fonte(SANS_SB, 42), fill=CREME + (al,), anchor="lm")
        d.text((W - 130, y), pl, font=fonte(SERIFA_N, 60), fill=CREME + (al,), anchor="rm")
    q.im.paste(ov, (0, 0), ov)


def virada(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "2.ª PARTE · COM 10", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("54'  Luís Guilherme", "2–2", T(2.7)), ("60'  Maxi Araújo", "3–2", T(5.2))]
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
    k = suave((t - T(6.8)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 700), "2 golos em 6 minutos", font=fonte(SERIFA_N, 62), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "A JOGAR COM 10", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("Bola", "67% – 33%", T(1.4)), ("Remates", "23 – 12", T(2.4)), ("À baliza", "7 – 2", T(5.6))]
    for i, (a, b, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            y = CY0 + 300 + i * 160
            al = int(255 * kk)
            d.text((140, y), a, font=fonte(SANS_SB, 46), fill=CREME_70 + (al,), anchor="lm")
            d.text((W - 140, y), b, font=fonte(SERIFA_N, 70), fill=CREME + (al,), anchor="rm")
    d.text((W / 2, CY0 + 800), "Sporting – Marítimo", font=fonte(SANS, 30), fill=CREME_70 + (255,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "LIGA PORTUGAL · 13.ª JORNADA", font=fonte(SANS_SB, 34), fill=CORAL + (255,),
           anchor="mm")
    lin = [("Sporting volta às vitórias", VERDE_SCP, T(0.9), 54), ("3.º lugar", (60, 56, 52), T(2.6), 50),
           ("a 9 pontos do Porto", (60, 56, 52), T(3.6), 50), ("Marítimo: 16.º", VERM_MAR, T(5.1), 48)]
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
        d.text((190, y - 24), "Previsão · 87%", font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")
        d.text((190, y + 22), "Vitória do Sporting", font=fonte(SERIFA_N, 48), fill=CREME + (al,), anchor="lm")
        kv = suave((t - T(3.4)) / 0.2)
        if kv > 0:
            _visto(d, 135, y, kv, r=30)
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 640, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "Com 10 e a perder, o Sporting…", font=fonte(SERIFA_N, 56), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Mostrou", "caráter", T(1.0), VERDE_SCP),
                                                  ("B", "Marítimo", "foi frágil", T(1.6), VERM_MAR))):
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
    v = Video("Sporting", "Marítimo", abrev=("SCP", "MAR"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, VERDE_SCP, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, VERM_MAR, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((6.0, 0, gancho, "Sporting 3–2 Marítimo"), (11.0, 1, parte1, "1.ª parte"),
                            (10.2, 2, virada, "A reviravolta"), (8.6, 3, numeros, "Com 10"),
                            (8.0, 4, tabela, "Classificação"), (8.4, 5, previsao, "Previsão do Agente"),
                            (6.4, 6, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("SCP", "MAR")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="3–2", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Sporting 3-2 Marítimo: perdia ao intervalo, ficou com 10 e virou em 6 minutos"
MATCH_ID = "20261204-P1-splisbon-maritimo"
HORA = "23:30"
POSTS = {
    "tiktok": "Perdia ao intervalo, ficou com 10… e ainda ganhou 👀 O Sporting virou o jogo em 6 minutos "
              "#futebol #agenteclaudio #sporting #ligaportugal #futeboltiktok",
    "instagram": "Sporting 3–2 Marítimo: 1–2 ao intervalo e Quaresma expulso em cima do apito. Na 2.ª parte, "
                 "Luís Guilherme (bis) e Maxi Araújo viraram em 6 minutos, com 67% da bola e 23 remates. O Agente "
                 "Claudio tinha 87% no Sporting e acertou. Caráter ou Marítimo frágil: A ou B? "
                 "#sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Sporting 3-2 Marítimo: virou com 10 em 6 minutos #shorts",
                "descricao": "O Sporting perdia 1-2 ao intervalo e ficou com dez, mas virou o jogo na 2.ª parte "
                             "com Luís Guilherme e Maxi Araújo. Com a previsão do Agente Claudio.\n"
                             "#sporting #ligaportugal #agenteclaudio"},
    "x": "Sporting 3–2 Marítimo: a perder ao intervalo e com 10, virou em 6 minutos (Luís Guilherme 2, Maxi "
         "Araújo). 67% de bola, 23 remates. Agente Claudio acertou (87%). #Sporting #LigaPortugal",
}


def _dez(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "10 > 11", font=fonte(SERIFA_N, 150), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "1–2  →  3–2", font=fonte(SANS_SB, 48), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Sporting, a perder 1–2 e com dez:", "desenho": _dez,
     "baixo": "O Agente Claudio, a fazer as contas", "fala": "Matematicamente impossível. Pelos vistos, só no papel.",
     "legenda": "Com dez, a perder ao intervalo… e 3–2 no fim 🤖🦁 #sporting #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto ao intervalo", "dir": "O adepto aos 60 minutos",
     "desenho_esq": "placar:1–2", "desenho_dir": "placar:3–2", "baixo": "Seis minutos que valeram o jogo.",
     "fala": "Eu só calculo. Vocês é que sofrem… e depois festejam.",
     "legenda": "Expectativa vs realidade em Alvalade 🎢 #sporting #futebol #agenteclaudio +18"},
]
