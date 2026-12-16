"""Antevisão dos 3 grandes na 13.ª jornada: Sporting–Marítimo (sex 4 dez 20h15), Nacional–Benfica (sáb 5 dez
15h30), Santa Clara–Porto (sáb 5 dez 18h00). Formato novo: um vídeo, três jogos (marcador 1/3, 2/3, 3/3).

Fontes (verificadas a 4 dez 2026):
- Nacional–Benfica: Dia de Jogo (antevisão de 30/11, atualizada a 4/12): Nacional não vence o Benfica desde
  21/08/2010 (24 jogos sem ganhar); Benfica ganhou 4-0 ao Famalicão (30/11). Fonte única para os 24 jogos: no
  vídeo digo "desde 2010", que é o que o artigo e o histórico do projeto confirmam.
- Santa Clara–Porto: Sport TV (3/12): Smalling e Vasco Sousa continuam fora. Resto: base de dados do projeto.
- Sporting–Marítimo: fichas do projeto (ajustes de 2/12 e 3/12): Marítimo sem Correia e Guzzo (castigo) e sem
  Santiago, Alani e R. Fernandes (lesão). Baixas do Sporting divergem entre fontes: NÃO as uso. A pesquisa web
  só devolveu artigos de outubro (Taça da Liga): descartados.
- Agente Claudio: Sporting 88/9/3, Benfica 72, Porto 67 (golos esperados do Santa Clara 0,6). Antevisão: sem
  "acertou". Sem odds.
"""

from PIL import ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov, PFP = base._ov, base.PFP
_fundo, _chip = bl._fundo, bl._chip
vazio = tg.vazio
VI = 0.15
VERDE = (20, 120, 70)
VERM = (200, 35, 45)
AZUL = (30, 70, 150)
CINZA = (110, 106, 100)


def T(x):
    return x + VI


FALAS = [
    ("Três grandes a jogar em vinte e quatro horas… e um deles enfrenta uma maldição de dezasseis anos.",
     "3 grandes a jogar em 24 horas… e um deles enfrenta uma maldição de 16 anos."),
    ("Um de três, sexta à noite: o Sporting recebe o Marítimo. Os madeirenses chegam com cinco baixas: dois "
     "castigados e três lesionados. Oitenta e oito por cento Sporting.",
     "1/3, sexta à noite: Sporting–Marítimo. Os madeirenses têm 5 baixas: 2 castigados e 3 lesionados. "
     "88% Sporting."),
    ("Dois de três, sábado: Nacional contra Benfica. A maldição é esta: o Nacional não ganha ao Benfica desde "
     "dois mil e dez. E o Benfica vem de um quatro a zero. Setenta e dois por cento Benfica.",
     "2/3, sábado: Nacional–Benfica. A maldição: o Nacional não ganha ao Benfica desde 2010. E o Benfica vem "
     "de um 4–0. 72% Benfica."),
    ("Três de três: Santa Clara contra Porto, nos Açores. O Porto vai sem Smalling e sem Vasco Sousa, mas o "
     "Agente espera menos de um golo do Santa Clara. Sessenta e sete por cento Porto.",
     "3/3: Santa Clara–Porto, nos Açores. O Porto vai sem Smalling e Vasco Sousa, mas o Agente espera menos de "
     "1 golo do Santa Clara. 67% Porto."),
    ("Oitenta e oito, setenta e dois, sessenta e sete. As previsões estão na rede vizinha, link na bio.",
     "88%, 72%, 67%. As previsões estão na rede vizinha, link na bio."),
    ("Qual é o jogo mais perigoso para o favorito? A, Nacional–Benfica. B, Santa Clara–Porto. Comenta.",
     "Qual é o jogo mais perigoso para o favorito? A, Nacional–Benfica. B, Santa Clara–Porto. Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz que é favorito… e depois chega atrasado ao próprio jogo.",
         ["Manda isto ao teu amigo", "que diz que é |favorito|", "e chega |atrasado| ao próprio jogo."])
REF_VOZ = [5.63, 9.43, 10.75, 10.26, 5.63, 5.58]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "3 GRANDES · 24 HORAS", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    for i, (nome, pc, cor) in enumerate((("Sporting", 88, VERDE), ("Benfica", 72, VERM), ("Porto", 67, AZUL))):
        y = CY0 + 280 + i * 150
        d.rounded_rectangle((90, y - 55, 90 + 330, y + 55), radius=22, fill=cor + (255,))
        d.text((255, y), nome.upper(), font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")
        d.text((W - 110, y), f"{pc}%", font=fonte(SERIFA_N, 110), fill=CREME + (255,), anchor="rm")
    k = suave((t - T(3.7)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 780), "maldição de 16 anos", font=fonte(SERIFA_N, 70),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _jogo(marc, casa, fora, cc, cf, pc, itens, final, tf):
    def f(v, q, t):
        ov, d = _painel(q)
        d.text((W / 2, CY0 + 120), marc, font=fonte(SANS_SB, 40), fill=CORAL + (255,), anchor="mm")
        for cx, txt, cor in ((W / 2 - 270, casa, cc), (W / 2 + 270, fora, cf)):
            d.rounded_rectangle((cx - 200, CY0 + 200, cx + 200, CY0 + 310), radius=24, fill=cor + (255,))
            d.text((cx, CY0 + 255), txt, font=fonte(SANS_SB, 40), fill=CREME + (255,), anchor="mm")
        d.text((W / 2, CY0 + 255), "–", font=fonte(SERIFA_N, 60), fill=CREME + (255,), anchor="mm")
        d.text((W / 2, CY0 + 430), f"{pc}", font=fonte(SERIFA_N, 150), fill=CORAL + (255,), anchor="mm")
        for i, (txt, ti) in enumerate(itens):
            kk = suave((t - T(ti)) / 0.25)
            if kk > 0:
                _chip(d, W / 2, CY0 + 600 + i * 110, txt, CINZA, kk, tam=40)
        k = suave((t - T(tf)) / 0.3)
        if k > 0:
            d.text((W / 2, CY0 + 600 + len(itens) * 110 + 50), final, font=fonte(SERIFA_N, 56),
                   fill=CREME + (int(255 * k),), anchor="mm")
        q.im.paste(ov, (0, 0), ov)
    return f


j1 = _jogo("1/3 · SEXTA 20h15", "SPORTING", "MARÍTIMO", VERDE, (60, 90, 60), "88%",
           [("2 castigados", 5.4), ("3 lesionados", 6.5)], "5 baixas", 4.5)
j2 = _jogo("2/3 · SÁBADO 15h30", "NACIONAL", "BENFICA", (110, 30, 40), VERM, "72%",
           [("sem vencer desde 2010", 5.7), ("vem de um 4–0", 7.9)], "maldição de 16 anos", 2.8)
j3 = _jogo("3/3 · SÁBADO 18h00", "SANTA CLARA", "PORTO", (150, 30, 40), AZUL, "67%",
           [("Smalling fora", 3.7), ("Vasco Sousa fora", 4.4)], "Santa Clara: < 1 golo", 6.8)


def resumo(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "PREVISÃO DO AGENTE", font=fonte(SANS_SB, 36), fill=CORAL + (255,), anchor="mm")
    for i, (lab, pc, cor, ti) in enumerate((("Sporting", 88, VERDE, 0.4), ("Benfica", 72, VERM, 1.5),
                                            ("Porto", 67, AZUL, 2.6))):
        kk = suave((t - T(ti)) / 0.3)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 340 + i * 140
        d.text((110, y), lab, font=fonte(SANS_SB, 40), fill=CREME + (al,), anchor="lm")
        larg = (W - 560) * pc / 88 * kk
        d.rounded_rectangle((330, y - 32, 330 + max(10, larg), y + 32), radius=14, fill=cor + (al,))
        d.text((W - 90, y), f"{pc}%", font=fonte(SERIFA_N, 52), fill=CREME + (al,), anchor="rm")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 860, "Previsões na rede vizinha · link na bio", CORAL, k, tam=32)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 150), "Jogo mais perigoso?", font=fonte(SERIFA_N, 62), fill=CREME + (255,), anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Nacional", "Benfica", T(1.0), VERM),
                                                  ("B", "Santa Clara", "Porto", T(1.6), AZUL))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Benfica", "Porto", abrev=("3G", "24H"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, VERM, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, AZUL, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((6.5, 0, gancho, "3 grandes · 24 h"), (10.5, 1, j1, "1/3 Sporting–Marítimo"),
                            (11.5, 2, j2, "2/3 Nacional–Benfica"), (11.2, 3, j3, "3/3 Santa Clara–Porto"),
                            (6.8, 4, resumo, "Previsão do Agente"), (6.8, 5, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("3G", "24H")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="–", minuto="13.ª J", frase=FECHO))
    return v, cenas


TIPO = "antevisao"
TEMA = "3 grandes em 24 horas: 88%, 72% e 67% (e uma maldição de 16 anos)"
MATCH_ID = ""
HORA = "12:30"
POSTS = {
    "tiktok": "3 grandes a jogar em 24 horas… e um deles enfrenta uma maldição de 16 anos 👀 Sporting 88%, "
              "Benfica 72%, Porto 67%. #futebol #agenteclaudio #benfica #fcporto #futeboltiktok",
    "instagram": "13.ª jornada: Sporting–Marítimo (sex 20h15), Nacional–Benfica (sáb 15h30), Santa Clara–Porto "
                 "(sáb 18h). O Agente Claudio dá 88% ao Sporting, 72% ao Benfica e 67% ao Porto. O Nacional não "
                 "ganha ao Benfica desde 2010. Qual é o jogo mais perigoso: A ou B? #ligaportugal #benfica "
                 "#fcporto #agenteclaudio +18",
    "youtube": {"titulo": "3 grandes em 24 h: 88%, 72% e 67% #shorts",
                "descricao": "Antevisão dos 3 grandes na 13.ª jornada com a previsão do Agente Claudio.\n"
                             "#ligaportugal #benfica #fcporto #agenteclaudio"},
    "x": "3 grandes em 24 h. Agente Claudio: Sporting 88%, Benfica 72%, Porto 67%. O Nacional não ganha ao "
         "Benfica desde 2010. #LigaPortugal #Benfica #FCPorto",
}


def _maldicao(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 20), "2010", font=fonte(SERIFA_N, 230), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 130), "última vitória", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Nacional, antes de jogar com o Benfica:", "desenho": _maldicao,
     "baixo": "O Agente Claudio, a ver o histórico", "fala": "Dezasseis anos. Eu não digo nada. Os números dizem tudo.",
     "legenda": "Há dezasseis anos que o Nacional espera por esta vitória 😅🤖 #benfica #ligaportugal "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que o modelo calcula", "dir": "O que os adeptos sentem",
     "desenho_esq": "placar:3–0", "desenho_dir": "relogio:20h15", "baixo": "Favorito é só um número… até o apito.",
     "fala": "Eu calculo. Vocês é que roem as unhas.",
     "legenda": "Expectativa vs realidade antes de um jogo de favorito ⏱️ #futebol #agenteclaudio +18"},
]
