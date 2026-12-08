"""Real Madrid 1-2 Alavés, LaLiga, Bernabéu, 28 nov 2026. Gancho: 10 vitórias seguidas e 74% da bola... e a derrota.

Fontes (verificadas a 28 nov 2026; o ESPN e os sites das crónicas estavam bloqueados na sessão, por isso só
resumos de pesquisa web — nada além do que as fontes concordam):
- Resultado e marcadores: Toni Martínez 22' (erro de Huijsen na saída de bola; Courtois batido), Ángel Pérez ~61'
  ("logo depois da hora"), Mbappé 69' (assistência de Bellingham, de canto) — ESPN (ficha), beIN Sports, Noticias
  de Álava, El Imparcial, VAVEL, Goal, France 24.
- Grande penalidade/vermelho: aos 86' o árbitro (Soto Grado) marcou grande penalidade a favor do Madrid por queda
  de Bellingham; o VAR chamou-o ao monitor, anulou e mostrou-lhe a 2.ª amarela por simulação (tinha uma por
  protestos). DIVERGÊNCIA: algumas fontes põem a expulsão aos 88'; digo "aos 86" para a marcação e não digo
  minuto para o vermelho. Não comento o lance além do que as fontes dizem.
- Números: 74% de posse, xG 2,01 (Madrid) vs 1,41 (Alavés) — ESPN via resumo de pesquisa; 10 vitórias seguidas
  em todas as provas (última: 5-1 ao PSV na Champions) — beIN/Vanguard; Madrid cai para 3.º e perde o
  invencível em casa — beIN, Noticias de Álava; 1.ª vitória fora do Alavés na época — VAVEL.
- Treinadores: as crónicas nomeiam Mourinho (Madrid) e Quique Sánchez Flores (Alavés); uma só fonte atribui uma
  declaração a Mourinho — NÃO usada (por confirmar). Sem declarações no vídeo.
- Agente Claudio: sem cartão (a dica do canal desse jogo era "Mais de 2,5 golos" e saiu certa, mas o vídeo não
  mostra dicas; a previsão do modelo falhou e não se mostra).
Cores: Real Madrid branco, Alavés azul (ilustração, sem jogadas desenhadas).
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
AZUL = (40, 80, 170)
CINZA = (90, 86, 80)

TIPO = "jogo"
TEMA = "Real Madrid 1-2 Alavés: 10 vitórias seguidas e 74% da bola"
MATCH_ID = "20261128-SP1-realmadrid-alaves"
HORA = "12:30"
POSTS = {
    "tiktok": "10 vitórias seguidas, 74% da bola… e o Madrid perdeu em casa 😳 E o fim foi uma grande penalidade "
              "que desapareceu. #realmadrid #laliga #futebol #agenteclaudio #futeboltiktok",
    "instagram": "O Real Madrid vinha de 10 vitórias seguidas, teve 74% da bola e perdeu 1-2 com o Alavés no "
                 "Bernabéu. Um erro na saída aos 22', o 2-0 depois da hora, o 1-2 de Mbappé… e uma grande "
                 "penalidade que o VAR tirou aos 86'. Previsões no link da bio. "
                 "#realmadrid #laliga #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Real Madrid 1-2 Alavés: 10 vitórias seguidas e a derrota #shorts",
                "descricao": "O Madrid teve 74% da bola, vinha de 10 vitórias e perdeu em casa com o Alavés. O "
                             "jogo explicado no quadro tático.\n#realmadrid #laliga #futebol #agenteclaudio"},
    "x": "10 vitórias seguidas. 74% de posse. Derrota em casa com o Alavés. E uma grande penalidade que o VAR "
         "anulou aos 86'. O Madrid, em 60 segundos. #RealMadrid #LaLiga",
}

VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Dez vitórias seguidas, setenta e quatro por cento da bola... e o Real Madrid perdeu em casa. "
     "E o fim foi uma grande penalidade que deixou de existir.",
     "10 vitórias seguidas, 74% da bola… e o Real Madrid perdeu em casa. "
     "E o fim foi uma grande penalidade que deixou de existir."),
    ("Aos vinte e dois minutos, o Alavês aproveita um erro na saída de bola do Madrid, e o Tóni Martínez "
     "marca. Depois da hora de jogo, o Ânjel Pérez faz o segundo. Mas o Madrid ainda ia responder.",
     "Aos 22', o Alavés aproveita um erro na saída de bola do Madrid, e o Toni Martínez marca. "
     "Depois da hora de jogo, o Ángel Pérez faz o 2-0. Mas o Madrid ainda ia responder."),
    ("Aos sessenta e nove, canto, o Belingam cruza e o Embapé encurta: um dois. E o Madrid carrega com tudo.",
     "Aos 69', canto, o Bellingham cruza e o Mbappé encurta: 1-2. E o Madrid carrega com tudo."),
    ("Aos oitenta e seis, o árbitro marca grande penalidade para o Madrid. O VAR chama-o ao monitor. Ele revê, "
     "anula, e mostra ao Belingam o segundo amarelo, por simulação. Com dez, o Madrid já não empatou.",
     "Aos 86', o árbitro marca grande penalidade para o Madrid. O VAR chama-o ao monitor. Ele revê, "
     "anula e mostra ao Bellingham o 2.º amarelo, por simulação. Com 10, o Madrid já não empatou."),
    ("Setenta e quatro por cento de posse, e golos esperados de dois vírgula zero um contra um vírgula quatro "
     "um, segundo o ESPN. O Madrid teve a bola e as ocasiões. O Alavês teve a eficácia.",
     "74% de posse e golos esperados de 2,01 contra 1,41, segundo o ESPN. "
     "O Madrid teve a bola e as ocasiões. O Alavés teve a eficácia."),
    ("O Madrid perde o invencível em casa, acaba com dez vitórias seguidas e cai para terceiro. O Alavês "
     "conquista a primeira vitória fora da época. As previsões do Agente Claudio estão na rede vizinha, "
     "link na bio.",
     "O Madrid perde o invencível em casa, termina com 10 vitórias seguidas e cai para 3.º. O Alavés "
     "conquista a 1.ª vitória fora da época. As previsões do Agente Claudio estão na rede vizinha, "
     "link na bio."),
    ("O que decidiu o jogo: o erro aos vinte e dois, ou o VAR aos oitenta e seis? Comenta.",
     "O que decidiu o jogo: o erro aos 22' ou o VAR aos 86'? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que tem a bola toda... e ainda perde a discussão no monitor.",
         ["Manda isto ao teu amigo", "que tem a bola toda", "e perde a discussão no |monitor|."])

REF_VOZ = [8.50, 10.81, 5.91, 11.30, 10.48, 11.79, 4.92]


def _painel(q, titulo):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 10 vitórias vs 1–2."""
    ov, d = _painel(q, "REAL MADRID · ALAVÉS")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 230, CY0 + 290), "10", font=fonte(SERIFA_N, int(150 * pulso)), fill=CREME + (255,),
           anchor="mm")
    d.text((W / 2 - 230, CY0 + 390), "vitórias seguidas", font=fonte(SANS_SB, 36), fill=CREME_70 + (255,),
           anchor="mm")
    d.text((W / 2 + 230, CY0 + 290), "1–2", font=fonte(SERIFA_N, int(150 * pulso)), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2 + 230, CY0 + 390), "em casa", font=fonte(SANS_SB, 38), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 540), "74% da bola", font=fonte(SERIFA_N, 64), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 660), "e a grande penalidade que sumiu", font=fonte(SANS_SB, 38),
               fill=CORAL + (int(255 * k),), anchor="mm")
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


def golos_a(v, q, t):
    ov, d = _painel(q, "REAL MADRID 0–2 ALAVÉS")
    _linhas(d, t, [("22'", "Toni Martínez", "erro na saída de bola do Madrid", T(2.6), CORAL),
                   ("61'", "Ángel Pérez", "logo depois da hora · 0–2", T(7.2), CORAL)], CY0 + 330, 190, 72)
    k = suave((t - T(10.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 760), "Mas o Madrid ainda ia responder", font=fonte(SERIFA_N, 48),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golo_b(v, q, t):
    ov, d = _painel(q, "A REAÇÃO DO MADRID")
    _linhas(d, t, [("69'", "Mbappé", "1–2 · canto cruzado por Bellingham", T(2.4), CORAL)], CY0 + 380, 0, 90)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 640), "1–2", font=fonte(SERIFA_N, 150), fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(4.1)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 790), "o Madrid carrega com tudo", font=fonte(SANS_SB, 40),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def var(v, q, t):
    ov, d = _painel(q, "86' · MONITOR DO VAR")
    passos = [("1", "Grande penalidade marcada", "a favor do Madrid", T(1.4), CREME),
              ("2", "O VAR chama o árbitro", "revisão no monitor", T(3.4), CREME),
              ("3", "Decisão anulada", "2.º amarelo por simulação", T(5.4), CORAL)]
    for i, (n, l1, l2, ti, cor) in enumerate(passos):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 310 + i * 175
        d.rounded_rectangle((90, y - 70, W - 90, y + 70), radius=22, fill=(36, 34, 32, al),
                            outline=(cor if i == 2 else (70, 66, 60)) + (al,), width=3)
        d.text((165, y), n, font=fonte(SERIFA_N, 70), fill=CORAL + (al,), anchor="mm")
        d.text((240, y - 16), l1, font=fonte(SERIFA_N, 46), fill=CREME + (al,), anchor="lm")
        d.text((240, y + 34), l2, font=fonte(SANS, 28), fill=CREME_70 + (al,), anchor="lm")
    k = suave((t - T(8.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 840), "Com 10, já não empatou", font=fonte(SERIFA_N, 54),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q, "MADRID · NÚMEROS")
    for i, (num, txt, ti) in enumerate((("74%", "posse de bola", T(0.3)), ("2,01", "golos esperados Madrid", T(2.4)),
                                        ("1,41", "golos esperados Alavés", T(3.2)), ("1–2", "marcador final", T(7.0)))):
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
    k = suave((t - T(9.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 800), "a bola foi do Madrid, a eficácia do Alavés", font=fonte(SERIFA_N, 42),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def tabela(v, q, t):
    ov, d = _painel(q, "LALIGA")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 300), "3.º", font=fonte(SERIFA_N, 190), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 440), "Madrid · fim de 10 vitórias seguidas", font=fonte(SANS_SB, 36),
               fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 580), "Alavés: 1.ª vitória fora da época", font=fonte(SERIFA_N, 50),
               fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(8.4)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 730, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "O que decidiu o jogo?", font=fonte(SERIFA_N, 62), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "O erro aos 22'", "saída de bola", T(1.7), AZUL),
                                                  ("B", "O VAR aos 86'", "grande penalidade anulada", T(2.5),
                                                   CINZA))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 34), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 24), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Real Madrid", "Alavés", abrev=("RMA", "ALA"),
              fonte_txt="Ilustração · dados ESPN, beIN Sports, Noticias de Álava e VAVEL")
    v.folga, v.bpm = 0.25, 120
    v.sp["slb"] = sprite(17, BRANCO, AZUL, 3)
    v.sp["adv"] = sprite(17, AZUL, BRANCO, 3)
    cenas = []

    def cena(dur, titulo, i, sobre):
        voz, leg = FALAS[i]
        c = Cena(dur, titulo, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=sobre, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("RMA", "ALA")
        c.t_capa = dur - 0.2
        cenas.append(c)
        return c

    cena(9.0, "LaLiga · Bernabéu", 0, gancho)
    cena(11.4, "Real Madrid 0–2 Alavés", 1, golos_a)
    cena(6.6, "Real Madrid 1–2 Alavés", 2, golo_b)
    cena(11.9, "O VAR aos 86 minutos", 3, var)
    cena(11.0, "Madrid · números", 4, numeros)
    cena(12.3, "LaLiga", 5, tabela)
    cena(5.4, "", 6, pergunta)
    cenas.append(cena_fecho(vazio(), frase=FECHO))
    return v, cenas


MEMES = [
    {"modelo": "reacao", "topo": "O Madrid, com 10 vitórias seguidas e 74% da bola:", "desenho": "placar:1–2",
     "baixo": "Em casa, com o Alavés", "fala": "Eu só medi a posse. Os pontos foram para o Alavés.",
     "legenda": "Muita bola, poucos pontos ⚽ #realmadrid #laliga #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que o estádio viu aos 86'", "dir": "O que o monitor mostrou",
     "desenho_esq": "bola", "desenho_dir": "relogio:86", "baixo": "O VAR a mudar o fim do jogo",
     "fala": "Eu também reviso. Mas as minhas contas dão sempre o mesmo.",
     "legenda": "O monitor do VAR no Bernabéu 📺 #realmadrid #laliga #futebol #agenteclaudio +18"},
]
