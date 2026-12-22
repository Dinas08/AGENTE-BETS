"""Bologna 1-0 Roma, Serie A (14.ª jornada), Dall'Ara, sexta 4 dez 2026, 19h45 (hora de Portugal).

Fontes (verificadas a 5 dez 2026; ESPN summary 401874984, Dawn, Legaseriea.it, Football Italia, Il Messaggero,
Forzaroma e BolognaToday via pesquisa web):
- Golo: Pobega 44' (ESPN; Legaseriea/Dawn "perto do intervalo"), remate de pé esquerdo à entrada da área após livre
  (bola mal afastada). Digo só "mesmo antes do intervalo".
- Grande penalidade: Malen (entrou ao intervalo) falhou, defendida por Skorupski, ~52'/53' (fontes divergem no
  minuto: digo "logo a seguir ao intervalo"). Falta de Casale (Forzaroma/Football Italia); Dawn não nomeia: NÃO nomeio.
- Il Messaggero: 1.ª grande penalidade falhada por Malen em 9 pela Roma (só uma fonte, não uso).
- 1.ª derrota da Roma na Serie A esta época (Dawn, Legaseriea, Football Italia). Série anterior diverge
  (5 vitórias seguidas vs 20 jogos úteis): NÃO uso. Bologna 7.º (Dawn, Football Italia).
- Estatísticas ESPN: posse Roma 65% / Bologna 35%; remates 21 / 13; à baliza 4 / 7; cantos 10 / 3.
- Skorupski MVP (1000 Cuori Rossoblu, Calcio Bologna, Il Messaggero 7,5).
- Agente Claudio: dava 17% ao Bologna (previsão falhada): NÃO aparece no vídeo.
Cores: Bologna azul/vermelho (rossoblù), Roma grená (não confirmado).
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



import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov, PFP, _visto = base._ov, base.PFP, base._visto
_fundo, _chip = bl._fundo, bl._chip
vazio = tg.vazio
AZUL_BOL = (30, 60, 130)
GRENA = (130, 25, 45)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Falhou uma grande penalidade, teve sessenta e cinco por cento da bola e vinte e um remates... e a Roma perdeu pela primeira vez.",
     "Falhou uma grande penalidade, teve 65% da bola e 21 remates… e a Roma perdeu pela 1.ª vez."),
    ("Foi o Bologna que marcou, mesmo antes do intervalo. Livre, a Roma afasta mal, e Pobega remata de pé esquerdo, à entrada da área, para o canto.",
     "O Bologna marcou mesmo antes do intervalo. Livre, a Roma afasta mal e Pobega remata de pé esquerdo, à entrada da área, para o canto."),
    ("Logo a seguir ao intervalo, grande penalidade para a Roma. Malen, que tinha acabado de entrar, bateu... e Skorupski defendeu. Ainda voltou a travar o mesmo Malen mais tarde.",
     "Logo a seguir ao intervalo, grande penalidade para a Roma. Malen, acabado de entrar, bateu… e Skorupski defendeu. E voltou a travá-lo mais tarde."),
    ("Os números são de loucos. A Roma teve sessenta e cinco por cento da bola, vinte e um remates e dez cantos. Mas só quatro foram à baliza. O Bologna fez treze remates, e sete foram à baliza.",
     "Os números são de loucos. A Roma teve 65% da bola, 21 remates e 10 cantos. Mas só 4 à baliza. O Bologna fez 13 remates e 7 foram à baliza."),
    ("Resultado: primeira derrota da Roma na Serie A esta época. O Bologna sobe ao sétimo lugar. Skorupski foi o melhor em campo.",
     "Resultado: 1.ª derrota da Roma na Serie A esta época. O Bologna sobe ao 7.º lugar. Skorupski foi o melhor em campo."),
    ("Mais bola, mais remates, mais cantos... e zero golos. Foi a Roma que desperdiçou, ou o Bologna que defendeu tudo? Comenta. As previsões estão na rede vizinha, link na bio.",
     "Mais bola, mais remates, mais cantos… e 0 golos. A Roma desperdiçou, ou o Bologna defendeu tudo? Comenta. As previsões estão na rede vizinha, link na bio."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que domina o jogo todo... e sai de lá sem uma única razão para festejar.",
         ["Manda isto ao teu amigo", "que |domina| o jogo todo", "e sai sem |razão| para festejar."])
REF_VOZ = [7.34, 8.11, 9.82, 10.64, 7.06, 9.71]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "SERIE A · BOLOGNA – ROMA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.rounded_rectangle((W / 2 - 380, CY0 + 220, W / 2 + 380, CY0 + 470), radius=28, fill=(60, 56, 52, 255))
    d.text((W / 2, CY0 + 320), "65%  ·  21", font=fonte(SERIFA_N, 130), fill=CREME + (255,), anchor="mm")
    d.text((W / 2, CY0 + 420), "de bola · remates da Roma", font=fonte(SANS_SB, 38), fill=CREME_70 + (255,),
           anchor="mm")
    k = suave((t - T(5.0)) / 0.3)
    if k > 0:
        d.rounded_rectangle((W / 2 - 380, CY0 + 520, W / 2 + 380, CY0 + 720), radius=28,
                            fill=AZUL_BOL + (int(255 * k),))
        d.text((W / 2, CY0 + 620), "1–0", font=fonte(SERIFA_N, 130), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 695), "para o Bologna", font=fonte(SANS_SB, 34), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golo(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "ANTES DO INTERVALO", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("Livre para o Bologna", (60, 56, 52), T(2.3)), ("Roma afasta mal", GRENA, T(3.2)),
           ("Pobega · pé esquerdo", AZUL_BOL, T(4.0))]
    for i, (txt, cor, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            _chip(d, W / 2, CY0 + 290 + i * 150, txt, cor, kk, tam=46)
    k = suave((t - T(7.0)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 780), "1–0", font=fonte(SERIFA_N, 150), fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def penalti(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "2.ª PARTE · GRANDE PENALIDADE", font=fonte(SANS_SB, 34), fill=CORAL + (255,),
           anchor="mm")
    lin = [("Grande penalidade para a Roma", GRENA, T(1.7), 44), ("Malen bate…", (60, 56, 52), T(3.6), 50),
           ("Skorupski defende!", AZUL_BOL, T(5.9), 50)]
    for i, (txt, cor, ti, tam) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            _chip(d, W / 2, CY0 + 290 + i * 150, txt, cor, kk, tam=tam)
    k = suave((t - T(7.5)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 780), "e mais tarde, outra vez", font=fonte(SERIFA_N, 56),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 110), "BOLOGNA – ROMA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.text((140, CY0 + 190), "BOL", font=fonte(SANS_SB, 34), fill=CREME_70 + (255,), anchor="lm")
    d.text((W - 140, CY0 + 190), "ROM", font=fonte(SANS_SB, 34), fill=CREME_70 + (255,), anchor="rm")
    lin = [("Bola", "35% – 65%", T(2.6)), ("Remates", "13 – 21", T(3.6)), ("Cantos", "3 – 10", T(4.5)),
           ("À baliza", "7 – 4", T(6.2))]
    for i, (a, b, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            y = CY0 + 310 + i * 140
            al = int(255 * kk)
            d.text((140, y), a, font=fonte(SANS_SB, 46), fill=CREME_70 + (al,), anchor="lm")
            d.text((W - 140, y), b, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="rm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "SERIE A · 14.ª JORNADA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("1.ª derrota da Roma", GRENA, T(1.4), 52), ("na Serie A esta época", (60, 56, 52), T(2.4), 46),
           ("Bologna sobe ao 7.º", AZUL_BOL, T(3.1), 52), ("Skorupski, o melhor em campo", (60, 56, 52), T(4.7), 42)]
    for i, (txt, cor, ti, tam) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            _chip(d, W / 2, CY0 + 300 + i * 150, txt, cor, kk, tam=tam)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "Roma: mais bola, 0 golos…", font=fonte(SERIFA_N, 56), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Roma", "desperdiçou", T(3.0), GRENA),
                                                  ("B", "Bologna", "defendeu tudo", T(4.1), AZUL_BOL))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 26), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(7.6)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 800, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


DURS = [7.9, 8.8, 10.5, 11.3, 7.8, 10.4]


def construir():
    v = Video("Bologna", "Roma", abrev=("BOL", "ROM"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa italiana e internacional")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, AZUL_BOL, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, GRENA, (236, 234, 226), 3)
    cenas = []
    for (dur, i, so, tit) in ((DURS[0], 0, gancho, "Bologna 1–0 Roma"), (DURS[1], 1, golo, "O golo"),
                              (DURS[2], 2, penalti, "A grande penalidade"), (DURS[3], 3, numeros, "Os números"),
                              (DURS[4], 4, tabela, "Resultado"), (DURS[5], 5, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        if i < len(REF_VOZ):
            c.voz_ref = REF_VOZ[i]
        c.abrev = ("BOL", "ROM")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="1–0", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Bologna 1-0 Roma: grande penalidade falhada, 65% da bola e a 1.ª derrota"
MATCH_ID = "20261204-I1-bologna-roma"
HORA = "12:30"
POSTS = {
    "tiktok": "Falhou uma grande penalidade, teve 65% da bola e 21 remates… e a Roma perdeu 👀 "
              "#futebol #agenteclaudio #serieA #roma #futeboltiktok",
    "instagram": "Bologna 1–0 Roma: Pobega marcou antes do intervalo e Skorupski defendeu a grande penalidade de "
                 "Malen. A Roma teve 65% da bola, 21 remates e 10 cantos, mas só 4 à baliza (o Bologna, 7). "
                 "1.ª derrota da Roma na Serie A. Roma desperdiçou ou Bologna defendeu tudo: A ou B? "
                 "#serieA #roma #bologna #agenteclaudio +18",
    "youtube": {"titulo": "Bologna 1-0 Roma: 65% da bola e a 1.ª derrota #shorts",
                "descricao": "A Roma falhou uma grande penalidade, teve 21 remates e perdeu pela primeira vez "
                             "na Serie A. Pobega marcou e Skorupski foi o herói do Bologna.\n"
                             "#serieA #roma #agenteclaudio"},
    "x": "Bologna 1–0 Roma: Pobega marcou e Skorupski defendeu a grande penalidade de Malen. A Roma teve 65% da "
         "bola, 21 remates e 10 cantos, e perdeu pela 1.ª vez na Serie A. #SerieA #Roma",
}


def _roma(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "21 → 0", font=fonte(SERIFA_N, 150), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "remates → golos", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "A Roma: 65% da bola, 21 remates, 10 cantos", "desenho": _roma,
     "baixo": "O Agente Claudio, a contar os golos", "fala": "Contei duas vezes. O placar insiste em 1–0.",
     "legenda": "Muita bola, pouca baliza 🤖⚽ #serieA #roma #bologna #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A Roma com a grande penalidade", "dir": "O resultado final",
     "desenho_esq": "bola", "desenho_dir": "placar:1–0", "baixo": "Hoje o guarda-redes é que ganhou o jogo.",
     "fala": "Eu só calculo. O guarda-redes defende.",
     "legenda": "Expectativa vs realidade em Bolonha 🧤 #serieA #roma #agenteclaudio +18"},
]
