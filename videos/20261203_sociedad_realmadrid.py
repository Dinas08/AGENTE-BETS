"""Sociedad 0-4 Real Madrid, LaLiga, Reale Arena (San Sebastián), 2 dez 2026.
Gancho: 0-0 ao intervalo, 0-4 no fim, e 3 dos 4 golos passam pelo mesmo jogador (revelado só na 3.ª fala: Güler).

Fontes (verificadas a 3 dez 2026; o ESPN, a beIN e os sites das crónicas estavam bloqueados na sessão, por isso só
resumos de pesquisa web — nada além do que as fontes concordam):
- Resultado e marcadores: Camavinga 51' (cruzamento rasteiro de Yan Diomandé), Rüdiger 65' (cabeceamento num canto de
  Güler), Güler 71' (livre direto, pé esquerdo, de longe), Vinícius 76' (contra-ataque, assistência de Güler) —
  Sofascore, FotMob, 101greatgoals, crónica do realmadrid.com, beIN. DIVERGÊNCIA: o golo de Rüdiger é dado aos 64'
  (realmadrid.com), 65' (Sofascore/FotMob/101greatgoals) ou 66' (beIN); digo "aos 65" no vídeo.
- 0-0 ao intervalo e 4 golos na 2.ª parte: Yahoo/AP, 101greatgoals, TNT Sports, realmadrid.com.
- Güler: 1 golo + 2 assistências, "interveio nos 3 dos 4 golos" (EFE), homem do jogo (Yahoo, Sofascore).
- Bellingham fora por castigo (vermelho por simulação no jogo anterior com o Alavés) — TNT, resumos de pesquisa.
  Uma pesquisa atribuiu a suspensão a Vinícius: ignorada (contradita pelas outras). Não uso essa informação nos
  golos, só "sem o Bellingham, castigado".
- Derrota anterior: Alavés 2-1 no Bernabéu a 28 nov (vídeo 20261128_realmadrid_alaves), 4 dias antes.
- NÃO usado por ter uma só fonte/por confirmar: xG (1,61 vs 0,25), 129 jogos sem golo de livre direto, passes-chave,
  classificação. Sem declarações de treinadores.
- Agente Claudio: a dica do canal "Mais de 2,5 golos" (74%, msg 443) saiu certa → cartão com a previsão em
  percentagem (sem odd, sem a palavra dica no vídeo).
Cores: Real Madrid branco, Sociedad azul (ilustração, sem jogadas desenhadas).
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
TEMA = "Sociedad 0-4 Real Madrid: 0-0 ao intervalo e três golos do mesmo homem"
MATCH_ID = "20261202-SP1-sociedad-realmadrid"
HORA = "19:30"
POSTS = {
    "tiktok": "0-0 ao intervalo. 0-4 no fim. E 3 dos 4 golos do Madrid passam pelo mesmo jogador 👀 "
              "Adivinhas quem? #realmadrid #laliga #futebol #agenteclaudio #futeboltiktok",
    "instagram": "Quatro dias depois do Alavés, o Real Madrid foi a San Sebastián sem o Bellingham, empatou a zero "
                 "ao intervalo e marcou quatro em 25 minutos. Güler: um golo e duas assistências. A previsão do "
                 "Agente Claudio, 74% para mais de 2,5 golos, saiu certa (dica 1.30 no canal). "
                 "Previsões no link da bio. #realmadrid #laliga #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Sociedad 0-4 Real Madrid: 0-0 ao intervalo e 3 golos do mesmo homem #shorts",
                "descricao": "O Madrid marcou quatro golos em 25 minutos na 2.ª parte e três passaram por Güler. "
                             "O jogo explicado no quadro tático.\n#realmadrid #laliga #futebol #agenteclaudio"},
    "x": "Intervalo: 0-0. Final: Sociedad 0-4 Real Madrid. Quatro golos em 25 minutos e Güler em três deles "
         "(1 golo, 2 assistências). #RealMadrid #LaLiga",
}

VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Ao intervalo, zero a zero. No fim, quatro a zero. E três dos quatro golos do Madrid passam pelo mesmo jogador.",
     "Ao intervalo, 0-0. No fim, 4-0. E 3 dos 4 golos do Madrid passam pelo mesmo jogador."),
    ("Quatro dias depois da derrota com o Alavês, o Madrid foi a Sán Sebastián sem o Belingam, castigado. "
     "Na primeira parte, a Sociedad defendeu bem e o Madrid não passou. Zero a zero.",
     "Quatro dias depois da derrota com o Alavés, o Madrid foi a San Sebastián sem o Bellingham, castigado. "
     "Na 1.ª parte, a Sociedad defendeu bem e o Madrid não passou. 0-0."),
    ("Aos cinquenta e um, cruzamento rasteiro do Diomandé e o Camavinga abre o marcador. Aos sessenta e cinco, "
     "canto, e o Rúdiguer cabeceia: zero a dois. Quem bateu o canto? Já vais ver.",
     "Aos 51', cruzamento rasteiro do Diomandé e o Camavinga abre o marcador. Aos 65', "
     "canto, e o Rüdiger cabeceia: 0-2. Quem bateu o canto? Já vais ver."),
    ("Aos setenta e um, livre direto de longe, com o pé esquerdo: zero a três. Quem? O Guler. "
     "Cinco minutos depois, contra-ataque, passe dele, e o Vinicius fecha a conta: zero a quatro.",
     "Aos 71', livre direto de longe, com o pé esquerdo: 0-3. Quem? O Güler. "
     "5 minutos depois, contra-ataque, passe dele, e o Vinícius fecha a conta: 0-4."),
    ("Um golo e duas assistências para o Guler, que mexeu em três dos quatro golos. "
     "Quatro golos em vinte e cinco minutos. O Madrid não mudou de ideias ao intervalo: "
     "mudou a pontaria.",
     "1 golo e 2 assistências para o Güler, que mexeu em 3 dos 4 golos. "
     "4 golos em 25 minutos. O Madrid não mudou de ideias ao intervalo: mudou a pontaria."),
    ("A previsão do Agente Claudio deu setenta e quatro por cento para mais de dois golos e meio. Saiu. "
     "As previsões estão na rede vizinha, link na bio.",
     "A previsão do Agente Claudio deu 74% para mais de 2,5 golos. Saiu. "
     "As previsões estão na rede vizinha, link na bio."),
    ("O que mudou depois do intervalo? A: o Guler a mandar. B: a Sociedad a ceder. Comenta.",
     "O que mudou depois do intervalo? A: o Güler a mandar. B: a Sociedad a ceder. Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que passa a primeira parte a pensar... e na segunda faz quatro.",
         ["Manda isto ao teu amigo", "que passa a 1.ª parte a pensar", "e na 2.ª faz |quatro|."])

REF_VOZ = [6.35, 10.09, 10.20, 10.15, 10.04, 8.33, 4.97]


def _painel(q, titulo):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    return ov, d


def gancho(v, q, t):
    """Frame 0 já com o contraste: 0-0 ao intervalo, 0-4 no fim."""
    ov, d = _painel(q, "SOCIEDAD · REAL MADRID")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 230, CY0 + 290), "0–0", font=fonte(SERIFA_N, int(150 * pulso)), fill=CREME + (255,),
           anchor="mm")
    d.text((W / 2 - 230, CY0 + 390), "ao intervalo", font=fonte(SANS_SB, 36), fill=CREME_70 + (255,), anchor="mm")
    d.text((W / 2 + 230, CY0 + 290), "0–4", font=fonte(SERIFA_N, int(150 * pulso)), fill=CORAL + (255,),
           anchor="mm")
    d.text((W / 2 + 230, CY0 + 390), "no fim", font=fonte(SANS_SB, 38), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 560), "3 dos 4 golos", font=fonte(SERIFA_N, 70), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "passam pelo mesmo jogador", font=fonte(SANS_SB, 40),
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


def primeira(v, q, t):
    ov, d = _painel(q, "1.ª PARTE · REALE ARENA")
    k = suave((t - T(0.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 360), "0–0", font=fonte(SERIFA_N, 200), fill=CREME + (int(255 * k),), anchor="mm")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 560), "Madrid sem Bellingham", font=fonte(SANS_SB, 42), fill=CORAL + (int(255 * k),),
               anchor="mm")
        d.text((W / 2, CY0 + 630), "castigado", font=fonte(SANS, 32), fill=CREME_70 + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 790), "A Sociedad defendeu bem", font=fonte(SERIFA_N, 48),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def golos_a(v, q, t):
    ov, d = _painel(q, "SOCIEDAD 0–2 REAL MADRID")
    _linhas(d, t, [("51'", "Camavinga", "cruzamento rasteiro de Diomandé", T(2.2), CORAL),
                   ("65'", "Rüdiger", "cabeceamento num canto · 0–2", T(5.0), CORAL)], CY0 + 330, 190, 72)
    k = suave((t - T(7.3)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 760), "Quem bateu o canto?", font=fonte(SERIFA_N, 56),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def guler(v, q, t):
    ov, d = _painel(q, "OS 3 DO GÜLER")
    _linhas(d, t, [("65'", "Assistência", "o canto do 0–2 (Rüdiger)", T(0.3), CREME),
                   ("71'", "Golo", "livre direto, pé esquerdo · 0–3", T(1.0), CORAL),
                   ("76'", "Assistência", "contra-ataque, Vinícius · 0–4", T(6.0), CREME)], CY0 + 300, 180, 70)
    k = suave((t - T(8.6)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 840), "Güler: 1 golo + 2 assistências", font=fonte(SERIFA_N, 46),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q, "A 2.ª PARTE")
    for i, (num, txt, ti) in enumerate((("1+2", "golo + assistências", T(0.5)), ("3/4", "golos com o Güler", T(3.0)),
                                        ("25'", "do 1.º ao 4.º golo", T(5.2)), ("0–0", "ao intervalo", T(7.0)))):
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
        d.text((W / 2, CY0 + 800), "mudou a pontaria, não as ideias", font=fonte(SERIFA_N, 42),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def cartao(v, q, t):
    ov, d = _painel(q, "PREVISÃO DO AGENTE CLAUDIO")
    k = suave((t - T(1.8)) / 0.25)
    if k > 0:
        d.rounded_rectangle((110, CY0 + 250, W - 110, CY0 + 600), radius=30, fill=(36, 34, 32, int(255 * k)),
                            outline=CORAL + (int(255 * k),), width=3)
        d.text((W / 2, CY0 + 320), "Sociedad x Real Madrid", font=fonte(SANS_SB, 34), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
        d.text((W / 2, CY0 + 430), "74%", font=fonte(SERIFA_N, 150), fill=CORAL + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 540), "mais de 2,5 golos", font=fonte(SANS_SB, 40), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 700), "✓ saiu: 4 golos", font=fonte(SERIFA_N, 64), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 830, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)
    q.im.paste(ov, (0, 0), ov)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "O que mudou depois do intervalo?", font=fonte(SERIFA_N, 54), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "O Güler", "a mandar", T(1.7), AZUL),
                                                  ("B", "A Sociedad", "a ceder", T(2.8), CINZA))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 34), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 24), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Sociedad", "Real Madrid", abrev=("RSO", "RMA"),
              fonte_txt="Ilustração · dados ESPN, Sofascore, realmadrid.com e Yahoo Sports")
    v.folga, v.bpm = 0.25, 120
    v.sp["slb"] = sprite(17, AZUL, BRANCO, 3)
    v.sp["adv"] = sprite(17, BRANCO, AZUL, 3)
    cenas = []

    def cena(dur, titulo, i, sobre):
        voz, leg = FALAS[i]
        c = Cena(dur, titulo, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=sobre, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("RSO", "RMA")
        c.t_capa = dur - 0.2
        cenas.append(c)
        return c

    cena(6.9, "LaLiga · Reale Arena", 0, gancho)
    cena(10.7, "Sociedad 0–0 Real Madrid", 1, primeira)
    cena(10.8, "Sociedad 0–2 Real Madrid", 2, golos_a)
    cena(10.8, "Sociedad 0–4 Real Madrid", 3, guler)
    cena(11.0, "A 2.ª parte", 4, numeros)
    cena(8.9, "Previsão do Agente", 5, cartao)
    cena(5.5, "", 6, pergunta)
    cenas.append(cena_fecho(vazio(), frase=FECHO))
    return v, cenas


MEMES = [
    {"modelo": "expectativa", "esq": "A 1.ª parte do Madrid", "dir": "A 2.ª parte do Madrid",
     "desenho_esq": "zero", "desenho_dir": "fogo", "baixo": "0–0 ao intervalo, 0–4 no fim",
     "fala": "Eu só dei 74% a mais de 2,5 golos. Eles trataram do resto.",
     "legenda": "Intervalo e fim de jogo, dois Madrids diferentes 🔥 #realmadrid #laliga #futebol #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "O Madrid ao intervalo em San Sebastián:", "desenho": "relogio:45",
     "baixo": "Quatro golos em 25 minutos depois",
     "fala": "Calma, ainda falta a segunda parte. Estava nas contas.",
     "legenda": "Paciência, que a bola chega 🕐 #realmadrid #laliga #futebol #agenteclaudio +18"},
]
