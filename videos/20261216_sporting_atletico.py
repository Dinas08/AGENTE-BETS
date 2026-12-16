"""Sporting 7-1 Atlético CP (Taça de Portugal, oitavos, Alvalade, quarta 16 dez 2026, 20h45). Formato v2.
Já existe a antevisão deste jogo; este é o vídeo do jogo (não havia).

Fontes (verificadas a 16 dez 2026, noite do jogo):
- ESPN (summary 401931839): 7-1; golos 4' Ioannidis, 22' Caio Santana (Atlético), 45' Zalazar, 54' Luis Guilherme,
  56' Irankunda, 66' Doumbia, 86' Pedro Lima, 88' Rafael Nel. O ESPN NÃO traz onzes, camisolas nem estatísticas
  deste jogo: por isso os jogadores no campo não têm número e não há barras de remates/posse.
- Observador (crónica): 4' Ioannidis assistido por Luis Guilherme (cruzamento da direita); 22' Caio Santana na
  recarga a remate de Gabriel Costa defendido por Callai; 45+1' Zalazar recebe ao centro, roda para a direita e
  remata cruzado; 54' Luis Guilherme à entrada da área; 56' Irankunda de fora da área; 66' Doumbia assistido por
  Nel; 87' Pedro Lima; 88' Nel assistido por Luis Guilherme (Luis Guilherme: 1 golo e 2 assistências); Fonseca
  mudou 3 jogadores aos 62'; sete marcadores diferentes; primeiro dérbi lisboeta entre os dois em 49 anos.
- Sábado: confirma golos e minutos (Pedro Lima 86'); Sporting nos quartos com Mafra e Marítimo.
- DIVERGÊNCIAS: Pedro Lima 86' (ESPN, Sábado) vs 87' (Observador): segui o ESPN; Nel 88' em todas.
  Maisfutebol e O Jogo deram 403: não abertos. Assistências dos golos de 45+1', 54', 56' e 86': não indicadas,
  por isso a voz não as diz. Sem cartão do Agente (o modelo tinha o jogo com o nome trocado: Athletico-PR).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
VERM = (20, 130, 75)

SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
ATL = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}
# no ataque (vista do ataque do Sporting) o bloco do Atlético recua
ATL_BAIXO = {"gr": (0.50, 0.03), "d1": (0.26, 0.10), "d2": (0.42, 0.09), "d3": (0.58, 0.09), "d4": (0.74, 0.10),
             "m1": (0.34, 0.20), "m2": (0.66, 0.20), "e1": (0.18, 0.28), "e2": (0.82, 0.28), "a1": (0.42, 0.30),
             "pl": (0.58, 0.32)}
VI = 0.15


def T(x):
    return x + VI


def jogadores(atl=None, mostrar=()):
    out = {}
    for eq, b_ in (("a", SCP), ("b", atl or ATL)):
        for jid, xy in b_.items():
            out[eq + jid] = jogador("", eq, "", xy)
    return out


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 120)
    pilula(d, W / 2, 760, "ALVALADE · 22'", f1, "escuro")  # já no frame 0
    pilula(d, W / 2, 900, "1–1 COM A LIGA 3", f1, "coral")
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1100, "FIM: 7–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1270, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    for i, (txt, est, f, y) in enumerate((("LIGA 3 EM ALVALADE", "coral", 60, 680),
                                          ("1.º DÉRBI EM 49 ANOS", "creme", 56, 840),
                                          ("TAÇA · OITAVOS", "escuro", 48, 1000))):
        k = suave((t - T(0.4 + 1.4 * i)) / 0.25)
        if k > 0:
            pilula(d, W / 2, y, txt, fonte(PRETO, f), est, int(255 * k), pad=44)


def etiqueta(texto, est="coral"):
    def f(v, q, t):
        k = suave((t - T(0.3)) / 0.25)
        if k > 0:
            pilula(q.d, W / 2, 1290, texto, fonte(PRETO, 48), est, int(255 * k), pad=44)
    return f


def avalanche(v, q, t):
    fundo(q, 560, 1330, 150)
    d = q.d
    for i, (txt, est, y) in enumerate((("54' · LUIS GUILHERME", "creme", 680), ("56' · IRANKUNDA", "creme", 820))):
        k = suave((t - T(0.5 + 1.9 * i)) / 0.25)
        if k > 0:
            pilula(d, W / 2, y, txt, fonte(PRETO, 52), est, int(255 * k), pad=40)
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "2–1 → 4–1", fonte(PRETO, 100), "coral", int(255 * k), pad=50)
        pilula(d, W / 2, 1170, "EM 2 MINUTOS", fonte(PRETO, 48), "escuro", int(255 * k), pad=40)


def fecho_golos(v, q, t):
    fundo(q, 560, 1330, 150)
    d = q.d
    for i, (txt, est, y) in enumerate((("66' · DOUMBIA", "creme", 680), ("86' · PEDRO LIMA", "creme", 810),
                                       ("88' · RAFAEL NEL", "creme", 940))):
        k = suave((t - T((0.2, 2.5, 3.7)[i])) / 0.25)
        if k > 0:
            pilula(d, W / 2, y, txt, fonte(PRETO, 52), est, int(255 * k), pad=40)
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1130, "7 GOLOS · 7 MARCADORES", fonte(PRETO, 54), "coral", int(255 * k), pad=44)


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Sporting", "Atlético", 2, 1, VERM, suave((t - T(0.4)) / 0.3), rotulo="Golos na 1.ª parte")
    barra(q, 860, "Sporting", "Atlético", 5, 0, VERM, suave((t - T(2.4)) / 0.3), rotulo="Golos na 2.ª parte")
    k = suave((t - T(5.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1090, "LUIS GUILHERME: 1 GOLO + 2 PASSES", fonte(PRETO, 42), "coral", int(255 * k), pad=40)


def partilha(v, q, t):
    fundo(q, 300, 1500, 150)
    d = q.d
    if PFP.exists():
        k = suave((t - 0.05) / 0.3)
        r = int(150 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        im.putalpha(m)
        q.im.paste(im, (int(W / 2 - r), int(760 - r)), im)
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 150, 1010, "INTERVALO · 2–1", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2 + 200, 1010, "FIM · 7–1", fonte(PRETO, 46), "coral", int(255 * k))
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Aos vinte e dois minutos, estava um a um em Alvalade, com a Liga 3. Acabou sete a um. Como?",
     "Aos 22 minutos, estava 1-1 em Alvalade, com a Liga 3. Acabou 7-1. Como?"),
    ("A Liga 3 foi a Alvalade no primeiro dérbi lisboeta em quarenta e nove anos. Aos quatro minutos, o Ioanídis "
     "abre, de cruzamento do Luís Guilherme.",
     "A Liga 3 foi a Alvalade no 1.º dérbi lisboeta em 49 anos. Aos 4 minutos, o Ioannidis abre, de "
     "cruzamento do Luis Guilherme."),
    ("Mas aos vinte e dois, o Callai defende e o Caio Santana, na recarga, empata. Um a um. A Taça deu um susto.",
     "Mas aos 22', o Callai defende e o Caio Santana, na recarga, empata. 1-1. A Taça deu um susto."),
    ("Já no fim da primeira parte, o Zalazar recebe ao centro, roda para a direita e remata cruzado. Dois a um.",
     "Já no fim da 1.ª parte, o Zalazar recebe ao centro, roda para a direita e remata cruzado. 2-1."),
    ("E na segunda parte, a avalancha. Aos cinquenta e quatro, o Luís Guilherme. Aos cinquenta e seis, o "
     "Irankunda, de fora da área. De dois a um para quatro a um, em dois minutos.",
     "E na 2.ª parte, a avalancha. Aos 54', o Luis Guilherme. Aos 56', o Irankunda, de fora da área. De 2-1 "
     "para 4-1, em 2 minutos."),
    ("Aos sessenta e seis, o Doumbia faz o cinco a um. O Pedro Lima e o Nel fecham a conta aos oitenta e seis e "
     "oitenta e oito.",
     "Aos 66', o Doumbia faz o 5-1. O Pedro Lima e o Nel fecham a conta aos 86' e 88'."),
    ("Sete golos, sete marcadores diferentes. Dois a um ao intervalo, cinco a zero na segunda parte. E o Luís "
     "Guilherme: um golo e duas assistências.",
     "7 golos, 7 marcadores diferentes. 2-1 ao intervalo, 5-0 na 2.ª parte. E o Luis Guilherme: 1 golo e 2 "
     "assistências."),
    ("Partilha com o teu amigo sportinguista que ao intervalo já roía as unhas… e acabou a contar golos pelos "
     "dedos. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que ao intervalo já roía as unhas… e acabou a contar golos pelos "
     "dedos. As previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.3, 8.3, 6.1, 6.1, 9.9, 7.0, 8.2, 9.0]


def construir():
    v = VideoV2("Sporting", "Atlético CP", abrev=("SCP", "ACP"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Observador e Sábado")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(REF_VOZ[i] + 0.3, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(0, "Como a Liga 3|levou sete?", jogadores(), vista="cheio", placar="1–1", minuto="22'",
             sobreposicao=gancho)
    c.t_capa = 4.8
    cena(1, "4' · Golo|de cruzamento", jogadores(ATL_BAIXO), vista="cheio_ataque", placar="0–0", minuto="4'",
         golo=(T(7.3), "1–0", "Ioannidis"),
         bola=[(0, 0.80, 0.30), (T(5.9), 0.80, 0.30), (T(6.8), 0.55, 0.12), (T(7.0), 0.55, 0.12), (T(7.3), 0.5, 0.0)],
         setas=[{"pts": [(0.80, 0.30), (0.55, 0.12)], "t0": T(5.9), "t1": T(6.8), "tipo": "passe", "n": 1},
                {"pts": [(0.55, 0.12), (0.5, 0.0)], "t0": T(7.0), "t1": T(7.3), "tipo": "remate"}],
         sobreposicao=contexto)
    cena(2, "22' · O susto|da Liga 3", jogadores(), vista="cheio_defesa", placar="1–0", minuto="22'",
         golo=(T(4.6), "1–1", "Caio Santana"),
         bola=[(0, 0.60, 0.78), (T(2.2), 0.60, 0.78), (T(3.4), 0.48, 0.92), (T(4.0), 0.48, 0.92), (T(4.6), 0.5, 1.0)],
         setas=[{"pts": [(0.60, 0.78), (0.48, 0.92)], "t0": T(2.2), "t1": T(3.4), "tipo": "remate"},
                {"pts": [(0.48, 0.92), (0.5, 1.0)], "t0": T(4.0), "t1": T(4.6), "tipo": "remate"}],
         sobreposicao=etiqueta("RECARGA APÓS DEFESA DE CALLAI"))
    cena(3, "45' · Zalazar|vira o jogo", jogadores(ATL_BAIXO), vista="cheio_ataque", placar="1–1", minuto="45'",
         golo=(T(4.9), "2–1", "Zalazar"),
         bola=[(0, 0.50, 0.30), (T(2.6), 0.50, 0.30), (T(3.4), 0.62, 0.20), (T(4.5), 0.62, 0.20), (T(4.9), 0.42, 0.0)],
         setas=[{"pts": [(0.50, 0.30), (0.62, 0.20)], "t0": T(2.6), "t1": T(3.4), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.20), (0.42, 0.0)], "t0": T(4.4), "t1": T(4.9), "tipo": "remate"}],
         sobreposicao=etiqueta("REMATE CRUZADO · 2–1"))
    cena(4, "54' · Dois minutos|e 4–1", jogadores(ATL_BAIXO), vista="cheio", placar="2–1", minuto="54'",
         sobreposicao=avalanche)
    cena(5, "66' · O 5–1|e a conta final", jogadores(ATL_BAIXO), vista="cheio", placar="4–1", minuto="66'",
         sobreposicao=fecho_golos)
    cena(6, "Os números que|ninguém te mostrou", jogadores(), vista="cheio", placar="7–1", minuto="FIM",
         sobreposicao=numeros)
    c = cena(7, "Partilha com o teu|amigo sportinguista", jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.5
    return v, cenas


TIPO = "jogo"
TEMA = "Sporting 7-1 Atlético: 1-1 aos 22 minutos e sete golos de sete marcadores diferentes"
MATCH_ID = "20261216-TP-splisbon-athleticopr"
HORA = "21:30"
POSTS = {
    "tiktok": "1-1 aos 22 minutos com a Liga 3… e acabou 7-1 😳 Sete golos, sete marcadores diferentes. "
              "#futebol #agenteclaudio #sporting #tacadeportugal #futeboltiktok",
    "instagram": "Sporting 7-1 Atlético (Taça de Portugal, oitavos): o Atlético, da Liga 3, empatou aos 22' e "
                 "ainda perdia só por 2-1 ao intervalo. Na 2.ª parte foram cinco golos sem resposta, com "
                 "Luis Guilherme a fazer 1 golo e 2 assistências. 7 golos, 7 marcadores diferentes. "
                 "#sporting #tacadeportugal #agenteclaudio +18",
    "youtube": {"titulo": "Sporting 7-1 Atlético: de 1-1 a sete golos #shorts",
                "descricao": "O Atlético empatou aos 22 minutos e o Sporting acabou com 7-1 em Alvalade: "
                             "sete golos, sete marcadores diferentes.\n#sporting #tacadeportugal #agenteclaudio"},
    "x": "Sporting 7-1 Atlético: 1-1 aos 22', 2-1 ao intervalo e cinco golos na 2.ª parte. Sete golos, sete "
         "marcadores diferentes. #sporting #tacadeportugal",
}


def _desenho_sete(d, caixa):
    """Sete bolas em fila (uma por marcador)."""
    x0, y0, x1, y1 = caixa
    cy = (y0 + y1) / 2
    r = 24
    passo = (x1 - x0 - 2 * r - 30) / 6
    for i in range(7):
        cx = x0 + 15 + r + i * passo
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(34, 33, 31), width=4)
        d.regular_polygon((cx, cy, 9), 5, fill=(34, 33, 31))
    d.text(((x0 + x1) / 2, cy + r + 40), "7 GOLOS", font=fonte(PRETO, 40), fill=CREME, anchor="mm")
    d.text(((x0 + x1) / 2, cy + r + 90), "7 MARCADORES", font=fonte(PRETO, 40), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "A Liga 3 aos 22 minutos, em Alvalade:", "desenho": "placar:1–1",
     "baixo": "A Liga 3 aos 90 minutos:", "fala": "Eu estava a gostar da conversa. Depois houve a segunda parte.",
     "legenda": "O sonho durou 22 minutos (e mais uns quantos de esperança) 😅🤖 #sporting #tacadeportugal "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Um golo para cada marcador", "dir": "Sete marcadores diferentes",
     "desenho_esq": _desenho_sete, "desenho_dir": "placar:7–1",
     "baixo": "Taça de Portugal: Sporting 7-1 Atlético",
     "legenda": "Ninguém ficou de fora da festa ⚽🤖 #sporting #tacadeportugal #agenteclaudio +18"},
]
