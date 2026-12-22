"""Holstein Kiel 5-2 FC Köln, oitavos da Taça da Alemanha (DFB-Pokal), Holstein-Stadion, terça 1 dez 2026.

Fontes (verificadas a 2 dez 2026; ESPN, Sportschau, DFB, Bundesliga.com e Bulinews estavam bloqueados na sessão,
por isso só os resumos da pesquisa web — Sportschau, Kicker (ticker), Sky Sport, Yahoo Sports/Bulinews, Wochenblatt
Reporter, Archyde — e a base de dados do projeto):
- Resultado e marcadores (concordam): De Regt 7', Therkelsen 9', El Mala 17' (grande penalidade, mão de Rosenboom),
  intervalo 2-1; Maina 50' (2-2), De Regt 63' (3-2) e 68' (4-2, hat-trick), Harres 87' (grande penalidade, VAR, 5-2).
- Divergências: de quem foi a mão do 5-2 (Thielmann segundo uma fonte; outra não diz): não menciono. A ordem
  exata dos 2 primeiros golos varia nos tickers: segui Sportschau (De Regt 7', Therkelsen 9'). Se o Schwäbe estava
  lesionado ou poupado: não menciono.
- "Primeiros golos de De Regt pelo Kiel" (holandês, veio do Excelsior no verão): Yahoo Sports/Bulinews (1 fonte,
  sem contradição). Treinador do Kiel, Kniat: "podia ter marcado vários golos e dado vários passes".
- Contexto: Kiel (2.ª Bundesliga) elimina o 2.º clube da Bundesliga na Taça, depois do Hoffenheim (Sky/DFB).
  Köln: diretor desportivo falou em "falha coletiva" e o treinador Wagner pediu desculpa aos adeptos (Bulinews).
  Público: 11 700, esgotado (site do Kiel).
- Base do projeto: Köln no Bundesliga, a seguir joga em Augsburg (5 dez). O modelo dava favorito ao Köln: previsão
  falhada, por isso NÃO aparece no vídeo (cartão do Agente omitido; o CTA vai na cena da pergunta).
Cores: Kiel azul, Köln vermelho (não confirmadas). Não mostro jogadas: só gráficos.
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
AZUL_K = (35, 70, 160)
VERMELHO = (200, 40, 50)

FALAS = [
    ("Até terça-feira, ainda não tinha marcado pelo Quíl. Depois fez três ao Colónia, da Bundesliga.",
     "Até terça-feira, ainda não tinha marcado pelo Kiel. Depois fez 3 ao Köln, da Bundesliga."),
    ("Aos sete minutos, o De Récht abre. Aos nove, o Térquelsen faz dois a zero. Fácil? Calma: aos dezassete, "
     "o Colónia reduz, de grande penalidade.",
     "Aos 7', o De Regt abre. Aos 9', o Therkelsen faz 2–0. Fácil? Calma: aos 17', o Köln reduz, de grande "
     "penalidade."),
    ("Na segunda parte, o Máina empata aos cinquenta. Dois a dois. A Bundesliga estava de volta ao jogo.",
     "Na 2.ª parte, o Maina empata aos 50'. 2–2. A Bundesliga estava de volta ao jogo."),
    ("E aí o De Récht acordou. Aos sessenta e três, três a dois. Aos sessenta e oito, quatro a dois. "
     "Hat-trick, os primeiros golos dele pelo Quíl.",
     "E aí o De Regt acordou. Aos 63', 3–2. Aos 68', 4–2. Hat-trick, os primeiros golos dele pelo Kiel."),
    ("Aos oitenta e sete, o Hárres fecha, de grande penalidade: cinco a dois. A segunda divisão eliminou o "
     "segundo clube da Bundesliga nesta Taça, depois do Hoffenheim.",
     "Aos 87', o Harres fecha, de grande penalidade: 5–2. A 2.ª divisão eliminou o 2.º clube da Bundesliga nesta "
     "Taça, depois do Hoffenheim."),
    ("No fim, o diretor desportivo do Colónia falou em falha coletiva, e o treinador pediu desculpa aos adeptos "
     "que viajaram.",
     "No fim, o diretor desportivo do Köln falou em «falha coletiva» e o treinador pediu desculpa aos adeptos que "
     "viajaram."),
    ("Foi mérito do Quíl, ou desastre do Colónia? Comenta. As previsões estão na rede vizinha, link na bio.",
     "Foi mérito do Kiel ou desastre do Köln? Comenta. As previsões estão na rede vizinha, link na bio."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que demora a aquecer... e quando aquece, faz um hat-trick.",
         ["Manda isto ao teu amigo", "que demora a |aquecer|", "e depois faz um |hat-trick|."])


def _fundo_escuro(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.92), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 2.ª divisão 5–2 Bundesliga. Sem fade-in."""
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "TAÇA DA ALEMANHA · OITAVOS", font=fonte(SANS_SB, 32), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2, CY0 + 250), "KIEL · 2.ª DIVISÃO", font=fonte(SANS_SB, 36), fill=CREME + (255,), anchor="mm")
    pulso = 1 + 0.05 * max(0, 1 - t / 0.4)
    d.text((W / 2, CY0 + 400), "5–2", font=fonte(SERIFA_N, int(220 * pulso)), fill=CORAL + (255,), anchor="mm")
    d.text((W / 2, CY0 + 550), "KÖLN · BUNDESLIGA", font=fonte(SANS_SB, 36), fill=CREME_70 + (255,), anchor="mm")
    k = suave((t - T(2.6)) / 0.3)  # "fez três"
    if k > 0:
        _chip(d, W / 2, CY0 + 720, "3 golos · os 1.ºs dele pelo Kiel", CREME, k, tam=36)
    q.im.paste(ov, (0, 0), ov)


def _linha(d, y, minuto, nome, extra, al, destaque=False):
    d.rounded_rectangle((110, y - 38, W - 110, y + 38), radius=18, fill=(36, 34, 32, al))
    d.text((150, y), minuto, font=fonte(SANS_SB, 34), fill=CORAL + (al,), anchor="lm")
    d.text((290, y), nome, font=fonte(SERIFA_N, 44), fill=(CORAL if destaque else CREME) + (al,), anchor="lm")
    if extra:
        d.text((W - 140, y), extra, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="rm")


def inicio(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "17 MINUTOS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (m, nome, ex, ti, dest) in enumerate((("7'", "De Regt", "1–0", T(0.6), True),
                                                 ("9'", "Therkelsen", "2–0", T(3.3), False),
                                                 ("17'", "El Mala · Köln", "grande penalidade", T(6.3), False))):
        kk = suave((t - ti) / 0.3)
        if kk > 0:
            _linha(d, CY0 + 270 + i * 110, m, nome, ex, int(255 * kk), destaque=dest)
    k = suave((t - T(7.1)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 640), "2–1", font=fonte(SERIFA_N, int(220 * (1.06 - 0.06 * k))),
               fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 790), "INTERVALO", font=fonte(SANS_SB, 30), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def empate(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "2.ª PARTE", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(0.4)) / 0.3)
    if k > 0:
        _linha(d, CY0 + 270, "50'", "Maina · Köln", "empata", int(255 * k))
    k = suave((t - T(2.0)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.text((W / 2, CY0 + 560), "2–2", font=fonte(SERIFA_N, int(240 * (1.06 - 0.06 * k))),
               fill=CREME + (al,), anchor="mm")
    k = suave((t - T(4.0)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 790, "a Bundesliga estava de volta", VERMELHO, k, tam=38)
    q.im.paste(ov, (0, 0), ov)


def hattrick(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "5 MINUTOS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (m, nome, ex, ti, dest) in enumerate((("63'", "De Regt", "3–2", T(2.2), True),
                                                 ("68'", "De Regt", "4–2", T(4.0), True))):
        kk = suave((t - ti) / 0.3)
        if kk > 0:
            _linha(d, CY0 + 270 + i * 110, m, nome, ex, int(255 * kk), destaque=dest)
    k = suave((t - T(5.6)) / 0.3)
    if k > 0:
        al = int(255 * k)
        d.rounded_rectangle((150, CY0 + 520, W - 150, CY0 + 780), radius=34, fill=CORAL + (al,))
        d.text((W / 2, CY0 + 600), "HAT-TRICK", font=fonte(SERIFA_N, int(100 * (1.06 - 0.06 * k))),
               fill=(20, 20, 19, al), anchor="mm")
        d.text((W / 2, CY0 + 710), "os 1.ºs golos dele pelo Kiel", font=fonte(SANS_SB, 34), fill=(20, 20, 19, al),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def fecho_jogo(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "FIM", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(0.3)) / 0.3)
    if k > 0:
        _linha(d, CY0 + 270, "87'", "Harres", "grande penalidade", int(255 * k))
    d.text((W / 2, CY0 + 520), "5–2", font=fonte(SERIFA_N, 220), fill=CREME + (255,), anchor="mm")
    k = suave((t - T(4.5)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 720, "2.º clube da Bundesliga eliminado", CORAL, k, tam=36)
    k = suave((t - T(7.3)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 820, "depois do Hoffenheim", CREME, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def reacao(v, q, t):
    ov, d = _fundo_escuro(q)
    d.text((W / 2, CY0 + 120), "DEPOIS DO JOGO · KÖLN", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(0.9)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 360), "«falha coletiva»", font=fonte(SERIFA_N, int(96 * (1.06 - 0.06 * k))),
               fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 470), "o diretor desportivo", font=fonte(SANS, 34), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(3.4)) / 0.3)
    if k > 0:
        _chip(d, W / 2, CY0 + 640, "o treinador pediu desculpa", VERMELHO, k, tam=40)
        _chip(d, W / 2, CY0 + 740, "aos adeptos que viajaram", CREME, k, tam=36)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "De quem foi a noite?", font=fonte(SERIFA_N, 66), fill=CREME + (255,), anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Mérito", "do Kiel", T(1.3), AZUL_K),
                                                  ("B", "Desastre", "do Köln", T(2.4), (150, 30, 40)))):
        kk = suave((t - ti) / 0.3)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 38), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 26), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 640), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 780, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


REF_VOZ = [5.47, 8.11, 5.69, 8.0, 9.21, 6.84, 5.85]


def construir():
    v = Video("Holstein Kiel", "FC Köln", abrev=("KIE", "KOE"),
              fonte_txt="Ilustração · dados Sportschau, Kicker, Sky Sport e Yahoo Sports")
    v.folga, v.bpm = 0.25, 118
    v.sp["fcp"] = sprite(17, AZUL_K, (236, 234, 226), 3)
    v.sp["adv"] = sprite(17, VERMELHO, (236, 234, 226), 3)
    cenas = []
    durs = [5.8, 8.5, 6.1, 8.4, 9.6, 7.3, 8.0]
    plac = ["5–2", "2–1", "2–2", "4–2", "5–2", "5–2", ""]
    mins = ["FIM", "17'", "50'", "68'", "FIM", "FIM", ""]
    sobs = [gancho, inicio, empate, hattrick, fecho_jogo, reacao, pergunta]
    for i, (dur, s) in enumerate(zip(durs, sobs)):
        voz, leg = FALAS[i]
        c = Cena(dur, "", "", vazio(), voz=voz, legenda=leg, voz_ini=VI, placar=plac[i], minuto=mins[i],
                 sobreposicao=s, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.t_capa = dur - 0.3
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="5–2", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Kiel 5-2 Köln: a 2.ª divisão eliminou a Bundesliga (hat-trick de quem ainda não marcava)"
MATCH_ID = "20261201-DFB-holsteinkiel-fckoln"
HORA = "12:30"
POSTS = {
    "tiktok": "Ainda não tinha marcado pelo Kiel… e fez 3 ao Köln 👀 A 2.ª divisão eliminou a Bundesliga por 5–2. "
              "#futebol #agenteclaudio #dfbpokal #bundesliga #futeboltiktok",
    "instagram": "Holstein Kiel 5–2 Köln nos oitavos da Taça da Alemanha: o De Regt abriu aos 7', fez o 3–2 aos 63' e "
                 "o 4–2 aos 68' (hat-trick, os primeiros golos dele pelo Kiel) e o Harres fechou de grande "
                 "penalidade aos 87'. A 2.ª divisão eliminou o 2.º clube da Bundesliga, depois do Hoffenheim. "
                 "Foi mérito do Kiel ou desastre do Köln: A ou B? #dfbpokal #bundesliga #agenteclaudio +18",
    "youtube": {"titulo": "Kiel 5-2 Köln: hat-trick e 2.ª divisão a vencer a Bundesliga #shorts",
                "descricao": "O Kiel, da 2.ª divisão, eliminou o Köln por 5-2 na Taça da Alemanha, com hat-trick "
                             "de De Regt (os primeiros golos dele pelo clube). Do 2-0 ao 2-2 e à reviravolta, "
                             "explicado.\n#dfbpokal #bundesliga #agenteclaudio"},
    "x": "Kiel (2.ª divisão) 5–2 Köln (Bundesliga): De Regt faz hat-trick, os primeiros golos dele pelo clube, e "
         "o Kiel elimina o 2.º clube da Bundesliga na Taça. Mérito do Kiel ou desastre do Köln? "
         "#DFBPokal #Bundesliga",
}


def _do22ao42(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "2–2  →  4–2", font=fonte(SERIFA_N, 130), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "18 minutos", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "A 2.ª divisão a visitar a Bundesliga:", "desenho": "placar:5–2",
     "baixo": "O Agente Claudio, a ver o resultado", "fala": "Isto não estava no guião. Nem no meu.",
     "legenda": "Quando a 2.ª divisão resolve dar uma lição 🤖⚽ #dfbpokal #bundesliga #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "O Köln aos 50' e aos 68':", "desenho": _do22ao42,
     "baixo": "Empatar é fácil. Manter o empate é que é a parte difícil.",
     "fala": "Dezoito minutos. Deu para ir ao café e voltar a perder.",
     "legenda": "Do 2–2 ao 4–2 em 18 minutos 🎢 #dfbpokal #bundesliga #agenteclaudio +18"},
]
