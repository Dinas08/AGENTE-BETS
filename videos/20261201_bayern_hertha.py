"""Bayern 6-1 Hertha, oitavos da Taça da Alemanha (DFB-Pokal), Allianz Arena, terça 1 dez 2026.

Fontes (verificadas a 1 dez 2026; ESPN e os sites de artigos estavam bloqueados na sessão, por isso só resumos da
pesquisa web — Bundesliga.com, beIN Sports, Sky Sport, SRF, VOL.AT, France24/AFP, Bavarian Football Works — e a
base de dados do projeto):
- Resultado e marcadores (concordam): Olise 2', Kimmich 12', Pavlovic 22', Sessa 45' (Hertha), Bischof 67',
  Pavlovic 82' e 90+1' (hat-trick, o 1.º da carreira). Assistências (Bundesliga.com): Kimmich no 3-0, Olise no 5-1.
- Divergências: o 2-0 foi de canto do Kimmich (beIN, Sky, Bundesliga.com; o Tagesanzeiger fala em autogolo do
  guarda-redes: segui a maioria). O 4-1 aos 67': Bischof (Bundesliga.com, SRF, EFE) com desvio em Upamecano
  (beIN); alguns sites dão golo a Upamecano: segui Bischof.
- Estatísticas (beIN): 33 remates (20 à baliza) do Bayern contra 12 da Hertha; xG 3,4 contra 0,88.
- Contexto: Hertha lidera a 2.ª Bundesliga a 11 pontos e estava invicta (AFP): 1.ª derrota da época. Olise voltou
  ao onze depois de 2 jogos parado por contusão no pé (AFP). Bayern sem Neuer, com Urbig na baliza (saiu
  atordoado, Ulreich entrou aos 60'; relatos divergem sobre o lance: não menciono). Kompany: "fomos obrigados a
  encontrar outras soluções" (AFP).
- Base do projeto: Hamburgo 0-0 Bayern a 28 nov (Kimmich expulso, sem Kane/Neuer/Davies/Gnabry); Kane
  indisponível por meses (ficha da equipa). Previsão do modelo: vitória do Bayern (76%) certa; previsão do canal
  "Ambas marcam" (58%, mensagem 436) certa.
Cores: Bayern vermelho, Hertha azul (não confirmadas). Não mostro jogadas: só gráficos.
"""
from PIL import ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

PFP, _ov, _visto = base.PFP, base._ov, base._visto
_fundo, _chip = bl._fundo, bl._chip
vazio, T = tg.vazio, tg.T
VI = tg.VI
VERMELHO = (200, 40, 50)
AZUL_H = (35, 70, 160)

FALAS = [
    ("Sem o Kane, e sem marcar em Hamburgo, o Báiern fez seis à Hérta. E três foram de um médio.",
     "Sem o Kane, e sem marcar em Hamburgo, o Bayern fez 6 à Hertha. E 3 foram de um médio."),
    ("Aos dois minutos, o Olís, de regresso de lesão, abre. Aos doze, o Kímiche, de canto. Aos vinte e dois, "
     "o Pávlovitch. Três a zero.",
     "Aos 2', o Olise, de regresso de lesão, abre. Aos 12', o Kimmich, de canto. Aos 22', o Pavlovic. 3–0."),
    ("A Hérta, líder da segunda divisão e ainda sem perder, reduz aos quarenta e cinco, com o Sésa. "
     "Mas a segunda parte é toda do Báiern.",
     "A Hertha, líder da 2.ª divisão e ainda sem perder, reduz aos 45', com o Sessa. Mas a 2.ª parte é toda do "
     "Bayern."),
    ("Aos sessenta e sete, o Bíchof faz o quatro a um. E o Pávlovitch fecha: aos oitenta e dois, e aos noventa "
     "e mais um. Hat-trick, o primeiro da carreira.",
     "Aos 67', o Bischof faz o 4–1. E o Pavlovic fecha: aos 82' e aos 90+1'. Hat-trick, o 1.º da carreira."),
    ("Trinta e três remates contra doze, e um xG de três vírgula quatro contra zero vírgula nove. Nunca esteve "
     "em jogo.",
     "33 remates contra 12, e um xG de 3,4 contra 0,9. Nunca esteve em jogo."),
    ("E o Agente Claudio? A previsão dava vitória do Báiern com setenta e seis por cento, e ambas marcam, com "
     "cinquenta e oito: as duas entraram. As previsões estão na rede vizinha, link na bio.",
     "E o Agente Claudio? A previsão dava vitória do Bayern com 76%, e ambas marcam, com 58%: as duas entraram. "
     "As previsões estão na rede vizinha, link na bio."),
    ("Quem foi o melhor? O Pávlovitch, com três golos, ou o Olís, com um golo e uma assistência? Comenta.",
     "Quem foi o melhor? O Pavlovic, com 3 golos, ou o Olise, com 1 golo e 1 assistência? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que jura que o Báiern está em crise... e depois faz seis.",
         ["Manda isto ao teu amigo", "que jura que há |crise|", "e depois faz |seis|."])


def _fundo_escuro(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.92), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 0–0 em Hamburgo e 6–1 à Hertha. Sem fade-in."""
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "TAÇA DA ALEMANHA · OITAVOS", font=fonte(SANS_SB, 32), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2, CY0 + 250), "HAMBURGO", font=fonte(SANS_SB, 34), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2, CY0 + 340), "0–0", font=fonte(SERIFA_N, 120), fill=(120, 116, 110, 255), anchor="mm")
    d.text((W / 2, CY0 + 450), "3 dias depois", font=fonte(SANS, 34), fill=CREME_70 + (255,), anchor="mm")
    pulso = 1 + 0.05 * max(0, 1 - t / 0.4)
    d.text((W / 2, CY0 + 540), "HERTHA", font=fonte(SANS_SB, 34), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2, CY0 + 650), "6–1", font=fonte(SERIFA_N, int(150 * pulso)), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(3.6)) / 0.3)  # "três foram de um médio"
    if k > 0:
        _chip(d, W / 2, CY0 + 790, "3 dos 6 golos: de um médio", CREME, k, tam=36)
    q.im.paste(ov, (0, 0), ov)


def _linha(d, y, minuto, nome, extra, al, destaque=False):
    d.rounded_rectangle((110, y - 38, W - 110, y + 38), radius=18, fill=(36, 34, 32, al))
    d.text((150, y), minuto, font=fonte(SANS_SB, 34), fill=CORAL + (al,), anchor="lm")
    d.text((290, y), nome, font=fonte(SERIFA_N, 44), fill=(CORAL if destaque else CREME) + (al,), anchor="lm")
    if extra:
        d.text((W - 140, y), extra, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="rm")


def inicio(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "22 MINUTOS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (m, nome, ex, ti) in enumerate((("2'", "Olise", "regresso da lesão", T(0.6)),
                                           ("12'", "Kimmich", "de canto", T(3.8)),
                                           ("22'", "Pavlovic", "assist. Kimmich", T(5.7)))):
        kk = suave((t - ti) / 0.3)
        if kk > 0:
            _linha(d, CY0 + 270 + i * 110, m, nome, ex, int(255 * kk), destaque=(i == 2))
    k = suave((t - T(6.5)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 640), "3–0", font=fonte(SERIFA_N, int(220 * (1.06 - 0.06 * k))),
               fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 790), "BAYERN", font=fonte(SANS_SB, 30), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def hertha(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "HERTHA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2, CY0 + 200), "2.ª Bundesliga", font=fonte(SANS, 32), fill=CREME_70 + (255,), anchor="mm")
    for i, (txt, ti) in enumerate((("1.º lugar", T(0.7)), ("11 pontos de avanço", T(1.4)),
                                   ("invicta até hoje", T(2.3)))):
        kk = suave((t - ti) / 0.3)
        if kk > 0:
            _chip(d, W / 2, CY0 + 330 + i * 100, txt, AZUL_H, kk, tam=40)
    k = suave((t - T(4.3)) / 0.3)
    if k > 0:
        _linha(d, CY0 + 700, "45'", "Sessa", "reduz", int(255 * k))
        d.text((W / 2, CY0 + 830), "3–1", font=fonte(SERIFA_N, 130), fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def segunda(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "2.ª PARTE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (m, nome, ex, ti, dest) in enumerate((("67'", "Bischof", "4–1", T(0.9), False),
                                                 ("82'", "Pavlovic", "5–1 · assist. Olise", T(4.3), True),
                                                 ("90+1'", "Pavlovic", "6–1", T(5.0), True))):
        kk = suave((t - ti) / 0.3)
        if kk > 0:
            _linha(d, CY0 + 270 + i * 110, m, nome, ex, int(255 * kk), destaque=dest)
    k = suave((t - T(5.8)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.rounded_rectangle((150, CY0 + 520, W - 150, CY0 + 780), radius=34, fill=CORAL + (al,))
        d.text((W / 2, CY0 + 600), "HAT-TRICK", font=fonte(SERIFA_N, int(100 * (1.06 - 0.06 * k))),
               fill=(20, 20, 19, al), anchor="mm")
        d.text((W / 2, CY0 + 710), "o 1.º da carreira do Pavlovic", font=fonte(SANS_SB, 34), fill=(20, 20, 19, al),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "OS NÚMEROS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2 - 330, CY0 + 200), "BAYERN", font=fonte(SANS_SB, 26), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2 + 330, CY0 + 200), "HERTHA", font=fonte(SANS_SB, 26), fill=CREME_70 + (255,), anchor="mm")
    for i, (nome, a, b, fa, fb, ti) in enumerate((("Remates", 33, 12, "33", "12", T(0.2)),
                                                  ("xG", 3.4, 0.88, "3,4", "0,9", T(2.3)))):
        kk = suave((t - ti) / 0.35)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 400 + i * 230
        d.text((W / 2, y - 60), nome, font=fonte(SANS, 34), fill=CREME_70 + (al,), anchor="mm")
        x0, x1 = 270, W - 270
        xm = x0 + (x1 - x0) * a / (a + b)
        d.rounded_rectangle((x0, y - 14, x1, y + 14), radius=14, fill=(50, 48, 45, al))
        d.rounded_rectangle((x0, y - 14, x0 + (xm - x0) * kk, y + 14), radius=14, fill=VERMELHO + (al,))
        d.rounded_rectangle((x1 - (x1 - xm) * kk, y - 14, x1, y + 14), radius=14, fill=AZUL_H + (al,))
        d.text((x0 - 30, y), fa, font=fonte(SERIFA_N, 64), fill=CREME + (al,), anchor="rm")
        d.text((x1 + 30, y), fb, font=fonte(SERIFA_N, 64), fill=CREME + (al,), anchor="lm")
    k = suave((t - T(4.2)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 830, "20 remates à baliza", CORAL, k, tam=38)
    q.im.paste(ov, (0, 0), ov)


def cartao_agente(v, q, t):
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
    linhas = [("Previsão · 76%", "Vitória do Bayern", T(2.9), T(3.7)),
              ("Previsão · 58%", "Ambas marcam", T(4.0), T(5.9))]
    for i, (cab, txt, ti, tv) in enumerate(linhas):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 300 + i * 150
        d.rounded_rectangle((80, y - 60, W - 80, y + 60), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((190, y - 24), cab, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")
        d.text((190, y + 20), txt, font=fonte(SERIFA_N, 46), fill=CREME + (al,), anchor="lm")
        kv = suave((t - tv) / 0.2)
        if kv > 0:
            _visto(d, 135, y, kv, r=28)
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 690, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "Quem foi o melhor?", font=fonte(SERIFA_N, 66), fill=CREME + (255,), anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Pavlovic", "3 golos", T(1.3), VERMELHO),
                                                  ("B", "Olise", "golo + assistência", T(2.9), (150, 30, 40)))):
        kk = suave((t - ti) / 0.3)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 38), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 26), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(4.9)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


REF_VOZ = [5.25, 7.39, 7.5, 8.55, 6.51, 10.64, 5.75]


def construir():
    v = Video("Bayern", "Hertha", abrev=("BAY", "HER"),
              fonte_txt="Ilustração · dados Bundesliga.com, beIN Sports, Sky e Agente Claudio")
    v.folga, v.bpm = 0.25, 118
    v.sp["fcp"] = sprite(17, VERMELHO, (236, 234, 226), 3)
    v.sp["adv"] = sprite(17, AZUL_H, (236, 234, 226), 3)
    cenas = []
    durs = [5.6, 7.7, 7.8, 8.9, 6.9, 11.0, 6.1]
    plac = ["6–1", "0–0", "3–0", "4–1", "6–1", "6–1", ""]
    mins = ["FIM", "2'", "45'", "67'", "FIM", "FIM", ""]
    sobs = [gancho, inicio, hertha, segunda, numeros, cartao_agente, pergunta]
    for i, (dur, s) in enumerate(zip(durs, sobs)):
        voz, leg = FALAS[i]
        c = Cena(dur, "", "", vazio(), voz=voz, legenda=leg, voz_ini=VI, placar=plac[i], minuto=mins[i],
                 sobreposicao=s, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.t_capa = dur - 0.3
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="6–1", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Bayern 6-1 Hertha: sem golos em Hamburgo, seis em Munique (3 de um médio)"
MATCH_ID = "20261201-DFB-bayernmunich-hertha"
HORA = "12:30"
POSTS = {
    "tiktok": "Sem o Kane e sem marcar em Hamburgo… o Bayern fez 6. Três foram de um médio 👀 "
              "#futebol #agenteclaudio #bayern #dfbpokal #futeboltiktok",
    "instagram": "Bayern 6–1 Hertha nos oitavos da Taça da Alemanha: Olise, Kimmich e Pavlovic em 22 minutos, "
                 "e o Pavlovic fechou o hat-trick (o primeiro da carreira) aos 90+1'. 33 remates, xG 3,4. "
                 "O Agente Claudio tinha vitória do Bayern a 76% e a dica 'Ambas marcam' (58%) entrou. "
                 "Pavlovic ou Olise: A ou B? #bayern #dfbpokal #agenteclaudio +18",
    "youtube": {"titulo": "Bayern 6-1 Hertha: hat-trick de um médio #shorts",
                "descricao": "Três dias depois de não marcar em Hamburgo, o Bayern despacha a Hertha (líder da "
                             "2.ª Bundesliga) com 6-1 e hat-trick de Pavlovic. Com a previsão do Agente "
                             "Claudio.\n#bayern #dfbpokal #agenteclaudio"},
    "x": "Bayern 6–1 Hertha: Olise, Kimmich e Pavlovic em 22', e o Pavlovic fecha o hat-trick. Do 0–0 em Hamburgo "
         "a seis em Munique. Agente Claudio: 76% no Bayern e Ambas marcam (58%), as duas entraram. "
         "#Bayern #DFBPokal",
}


def _hamburgo_munique(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "0–0  →  6–1", font=fonte(SERIFA_N, 130), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "três dias", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Bayern em Hamburgo, e três dias depois em Munique:", "desenho": _hamburgo_munique,
     "baixo": "O Agente Claudio, a ver o placar", "fala": "76%. Sem ponta de lança, o médio fez de ponta de lança.",
     "legenda": "Do 0–0 ao 6–1 em três dias 🤖⚽ #bayern #dfbpokal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Bayern no sábado", "dir": "O adepto do Bayern na terça",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:6–1", "baixo": "Terapia de choque, versão alemã.",
     "fala": "Eu só disse 76%. Não prometi hat-trick.",
     "legenda": "Expectativa vs realidade numa semana de Bayern 🎢 #bayern #futebol #agenteclaudio +18"},
]
