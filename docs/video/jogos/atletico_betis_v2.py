"""Atlético de Madrid 5-6 Betis (LaLiga, Metropolitano, 6 dez 2026). Formato v2.

Fontes (verificadas a 7 dez 2026):
- ESPN (summary 401882784 e crónica "Real Betis snatch last-gasp winner at Atlético in 11-goal epic"):
  6' Pubill (desvio após canto), 31' Giuliano Simeone (volei), 39' Isco (ângulo), Lee Kang-in marca de pontapé de
  bicicleta nos descontos da 1.ª parte, anulado por fora de jogo; 46' Abde, "less than 20 seconds" depois do
  intervalo, após bola por cima de Deossa; 51' Cucho; 55' Deossa de fora da área; 56' tripla substituição de Diego
  Simeone (Julián Álvarez, Koke, Mendoza); 64' Baena da entrada da área; 67' David, assistência de Julián Álvarez;
  81' Grimaldo de grande penalidade "at the second attempt following encroachment"; 86' Parrott (entrou aos 70'),
  passe de Ceballos; 90+9' Abde de fora da área após contra-ataque com Antony (entrou aos 70'). Posse 61-39 para o
  Atlético; remates à baliza 7 (Atlético) e 9 (Betis). Onzes e números das camisolas do ESPN.
- O guião da rotina (20261206_athmadrid_betis, com El Gol Digital, Infobae/EFE, Flashscore, Goal e VAVEL) confirma os
  marcadores; segui o ESPN nos minutos (81' e 90+9').
- Agente Claudio: o modelo dava 17% ao Betis e falhou: não há cartão de previsão.
Cores: Betis verde; Atlético a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE_BET = (30, 125, 75)

FALAS = [
    ("Cinco golos em casa... e perdeu. Onze golos, três reviravoltas, e o último aos noventa e nove minutos. Como?",
     "5 golos em casa… e perdeu. 11 golos, 3 reviravoltas, e o último aos 99 minutos. Como?"),
    ("O Atlético faz dois a zero, o Isco encurta, e o Lí ainda marca de pontapé de bicicleta... anulado por fora de "
     "jogo.",
     "O Atlético faz 2-0, o Isco encurta, e o Lee ainda marca de pontapé de bicicleta… anulado por fora de jogo."),
    ("Vinte segundos depois do intervalo, o Deóssa mete a bola por cima, e o Abdê empata.",
     "20 segundos depois do intervalo, o Deossa mete a bola por cima e o Abde empata."),
    ("E em dez minutos o Bétis marca três: o Abdê, o Cutcho, e um míssil do Deóssa de fora da área. Dois a quatro.",
     "E em 10 minutos o Betis marca 3: o Abde, o Cucho e um míssil do Deossa de fora da área. 2-4."),
    ("O Simeóne mete três de uma vez. O Baêna marca de fora da área, o Rulián Álvarez serve o Dêivid, e o Grimaldo "
     "marca a grande penalidade à segunda. Cinco a quatro.",
     "O Simeone mete três de uma vez. O Baena marca de fora da área, o Julián Álvarez serve o David, e o Grimaldo "
     "marca a grande penalidade à segunda. 5-4."),
    ("Mas aos oitenta e seis, o Cebáyos isola o Párrot, saído do banco. Cinco a cinco.",
     "Mas aos 86', o Ceballos isola o Parrott, saído do banco. 5-5."),
    ("E no último lance, aos noventa e nove, o Ántoni sai em contra-ataque, e o Abdê, de fora da área, faz o seis a "
     "cinco.",
     "E no último lance, aos 99', o Antony sai em contra-ataque e o Abde, de fora da área, faz o 6-5."),
    ("O Atlético teve sessenta e um por cento da bola. O Bétis acertou nove vezes na baliza... e marcou seis.",
     "O Atlético teve 61% da bola. O Betis acertou 9 vezes na baliza… e marcou 6."),
    ("Partilha com o teu amigo que desligou a televisão aos cinco a quatro. As previsões do Agente Claudio estão na "
     "rede vizinha, link na bio.",
     "Partilha com o teu amigo que desligou a televisão aos 5-4. As previsões do Agente Claudio estão na rede "
     "vizinha, link na bio."),
]
REF_VOZ = [7.18, 5.97, 4.15, 6.74, 8.45, 4.08, 5.37, 5.84, 6.17]

TIPO = "jogo"
TEMA = "Atlético 5-6 Betis: 11 golos, 3 reviravoltas e o último aos 99 minutos"
MATCH_ID = "20261206-SP1-athmadrid-betis"
HORA = "19:30"
POSTS = {
    "tiktok": "Marcou 5 em casa… e perdeu 🤯 Atlético 5-6 Betis #futebol #laliga #betis #atleticomadrid #agenteclaudio",
    "instagram": "11 golos, 3 reviravoltas e o último aos 99' ⏱️ Atlético 5-6 Betis explicado no quadro "
                 "#laliga #betis #atleticomadrid #futebol +18",
    "youtube": {"titulo": "Como se perde com 5 golos? Atlético 5-6 Betis #shorts",
                "descricao": "Os 11 golos do Metropolitano, a tripla substituição do Simeone e o contra-ataque do "
                             "último lance. #laliga #futebol"},
    "x": "Atlético marcou 5 em casa e perdeu. 2-0, 2-4, 5-4, 5-5… 5-6 aos 99'. 🤯 #LaLiga",
}

# ------------------------------------------------------------------ onzes (o Betis ataca para cima)
BET = {"valles": ("Valles", 1, (0.50, 0.95)), "fran": ("Fran García", 11, (0.15, 0.80)),
       "natan": ("Natan", 4, (0.38, 0.84)), "bartra": ("Bartra", 5, (0.62, 0.84)),
       "bellerin": ("Bellerín", 2, (0.85, 0.80)), "roca": ("Marc Roca", 21, (0.40, 0.70)),
       "deossa": ("Deossa", 18, (0.60, 0.70)), "abde": ("Abde", 10, (0.18, 0.55)), "isco": ("Isco", 22, (0.50, 0.56)),
       "fornals": ("Fornals", 8, (0.82, 0.55)), "cucho": ("Cucho", 9, (0.50, 0.45))}
ATM = {"oblak": ("Oblak", 13, (0.50, 0.05)), "llorente": ("Llorente", 14, (0.15, 0.18)),
       "pubill": ("Pubill", 18, (0.38, 0.15)), "hancko": ("Hancko", 17, (0.62, 0.15)),
       "martinez": ("D. Martínez", 30, (0.85, 0.18)), "simeone": ("G. Simeone", 20, (0.18, 0.32)),
       "barrios": ("Barrios", 8, (0.42, 0.30)), "cardoso": ("Cardoso", 5, (0.58, 0.30)),
       "baena": ("Baena", 10, (0.82, 0.32)), "david": ("David", 15, (0.42, 0.44)), "lee": ("Lee", 7, (0.58, 0.44))}
SUBS = {"isco": ("Ceballos", 25), "fornals": ("Antony", 7), "cucho": ("Parrott", 19), "bellerin": ("Á. Ortiz", 12),
        "lee": ("Julián Álvarez", 19), "barrios": ("Koke", 6), "cardoso": ("Mendoza", 4), "martinez": ("Grimaldo", 22)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False):
    out = {}
    for eq, base_ in (("a", BET), ("b", ATM)):
        for jid, (nome, num, xy) in base_.items():
            if subs and jid in SUBS:
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


# ------------------------------------------------------------------ sobreposições

def linha_tempo(itens, y0=600, passo=112):
    """Golos em lista: [(t, minuto, nome, placar, destaque)]. Cada linha aparece no seu tempo."""
    def sob(v, q, t):
        d = q.d
        f, fm = fonte(PRETO, 44), fonte(PRETO, 40)
        for i, (ti, minuto, nome, placar, dest) in enumerate(itens):
            k = suave((t - ti) / 0.2)
            if k <= 0:
                continue
            a = int(255 * k)
            y = y0 + i * passo
            d.rounded_rectangle((90, y - 46, W - 90, y + 46), radius=46, fill=FUNDO + (int(232 * k),))
            pilula(d, 104, y, minuto, fm, "coral", a, anchor="l", alt=72)
            d.text((300, y + 2), nome.upper(), font=f, fill=CREME + (a,), anchor="lm")
            pilula(d, W - 104, y, placar, fm, "coral" if dest else "creme", a, anchor="r", alt=72)
    return sob


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 100)
    pilula(d, W / 2 - 200, 760, "ATLÉTICO 5", f1, "creme")  # frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2 + 210, 760, "BETIS 6", f1, "coral", int(255 * k))
    k = suave((t - T(2.1)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 920, "11 GOLOS · 3 REVIRAVOLTAS", fonte(PRETO, 52), "escuro", int(255 * k))
    k = suave((t - T(4.9)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1080, "90+9'", f2, "creme", int(255 * k), pad=46)
    k = suave((t - T(6.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1250, "COMO?", f1, "coral", int(255 * k))


def primeira_parte(v, q, t):
    linha_tempo([(T(0.6), "6'", "Pubill", "1–0", False), (T(0.9), "31'", "G. Simeone", "2–0", False),
                 (T(1.4), "39'", "Isco", "2–1", True)])(v, q, t)
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        d = q.d
        for i in range(60, W - 60, 40):
            d.line((i, 1060, i + 24, 1060), fill=CORAL + (int(230 * k),), width=5)
        pilula(d, W / 2, 990, "45+' · LEE DE BICICLETA", fonte(PRETO, 46), "escuro", int(255 * k))
        pilula(d, W / 2, 1130, "ANULADO · FORA DE JOGO", fonte(PRETO, 46), "coral", int(255 * k))


def resposta_simeone(v, q, t):
    cartao(q, 210, 1180, "Diego Simeone", "Treinador · Atlético", "", CREME,
           suave((t - T(0.1)) / 0.25) * suave((T(1.9) - t) / 0.2))
    k = suave((t - T(0.6)) / 0.2) * suave((T(1.9) - t) / 0.2)
    if k > 0:
        pilula(q.d, W / 2 + 120, 760, "56' · 3 SUBSTITUIÇÕES", fonte(PRETO, 48), "coral", int(255 * k))
    linha_tempo([(T(1.9), "64'", "Baena", "3–4", False), (T(3.5), "67'", "David", "4–4", False),
                 (T(5.3), "81'", "Grimaldo (g.p.)", "5–4", True)])(v, q, t)


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Betis", "Atlético", 39, 61, VERDE_BET, suave((t - T(0.4)) / 0.3), suf="%", rotulo="Posse de bola")
    barra(q, 860, "Betis", "Atlético", 9, 7, VERDE_BET, suave((t - T(2.4)) / 0.3), rotulo="Remates à baliza")
    k = suave((t - T(4.4)) / 0.2)
    if k > 0:
        pilula(q.d, W / 2, 1080, "9 À BALIZA → 6 GOLOS", fonte(PRETO, 60), "coral", int(255 * k))


def partilha(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 300, W, 1500), fill=FUNDO + (150,))
    q.im.paste(ov, (0, 0), ov)
    d = q.d
    if PFP.exists():
        k = suave((t - 0.05) / 0.3)
        r = int(150 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGBA").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        im.putalpha(m)
        q.im.paste(im, (int(W / 2 - r), int(760 - r)), im)
    k = suave((t - T(1.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 180, 1010, "81' · 5–4 · TV OFF", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2 + 200, 1010, "99' · 5–6", fonte(PRETO, 46), "coral", int(255 * k))
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ memes (posts estáticos)

def tenis(d, caixa):
    """Placar de ténis: o jogo pareceu um set."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(205, 220, 70), outline=FUNDO, width=8)
    d.arc((cx - 260, cy - 150, cx - 40, cy + 150), 300, 60, fill=CREME, width=12)
    d.arc((cx + 40, cy - 150, cx + 260, cy + 150), 120, 240, fill=CREME, width=12)
    d.text((cx, cy + 230), "6–5", fill=CREME, font=fonte(PRETO, 110), anchor="mm")


MEMES = [
    {"modelo": "expectativa", "esq": "Adepto do Atlético aos 81'", "dir": "Adepto do Atlético aos 99'",
     "desenho_esq": "placar:5–4", "desenho_dir": "placar:5–6", "baixo": "Marcar 5 em casa e perder: desbloqueado.",
     "fala": "Ainda bem que desliguei a televisão. Ou não.",
     "legenda": "Expectativa vs realidade no Metropolitano 📺 Atlético 5-6 Betis #laliga #atleticomadrid #betis "
                "#futebol #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "Atlético 5-6 Betis parecia:", "desenho": tenis,
     "baixo": "Mais ténis do que futebol", "fala": "Alguém viu os defesas? Pergunto por um amigo.",
     "legenda": "11 golos… isto foi futebol ou ténis? 🎾 #laliga #betis #atleticomadrid #futebol +18"},
]


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Atlético", "Betis", abrev=("ATM", "BET"), cor_a=VERDE_BET, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, golos=None, sem_faixa=False, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        if golos:
            c.golos, c.golo = golos, golos[0]
        c.sem_faixa = sem_faixa
        cenas.append(c)
        return c

    c = cena(7.6, "Como se perde|com 5 golos?", 0, jogadores(), vista="cheio", placar="5–6", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 7.3

    c = cena(6.4, "2-0 e uma|bicicleta anulada", 1, jogadores(), vista="cheio", placar="2–1", minuto="INT",
             sobreposicao=primeira_parte)
    c.t_capa = 6.0

    # 46': Deossa mete por cima, Abde conduz e marca (vista do ataque do Betis)
    pos = {"oblak": (0.5, 0.03), "llorente": (0.22, 0.24), "pubill": (0.40, 0.21), "hancko": (0.58, 0.22),
           "martinez": (0.78, 0.25), "simeone": (0.20, 0.42), "barrios": (0.42, 0.40), "cardoso": (0.58, 0.40),
           "baena": (0.80, 0.42), "david": (0.44, 0.56), "lee": (0.60, 0.56), "isco": (0.50, 0.40),
           "fornals": (0.80, 0.33), "cucho": (0.56, 0.28), "roca": (0.42, 0.56), "fran": (0.14, 0.60),
           "bellerin": (0.86, 0.60), "natan": (0.40, 0.72), "bartra": (0.60, 0.72), "valles": (0.5, 0.94)}
    mov = {"abde": [(0, 0.22, 0.36), (T(1.6), 0.22, 0.34), (T(2.5), 0.30, 0.17), (T(3.1), 0.40, 0.10),
                    (99, 0.41, 0.09)],
           "deossa": vai((0.58, 0.50), (0.56, 0.46), T(1.0), T(1.7), 99),
           "llorente": vai((0.22, 0.24), (0.32, 0.14), T(2.2), T(3.2), 99),
           "oblak": [(0, 0.5, 0.03), (T(3.2), 0.48, 0.035), (T(3.5), 0.44, 0.04), (99, 0.44, 0.04)]}
    bola = [(0, 0.56, 0.46), (T(1.8), 0.56, 0.46), (T(2.5), 0.30, 0.17), (T(3.1), 0.40, 0.10), (T(3.2), 0.40, 0.10),
            (T(3.5), 0.545, 0.0)]
    cena(4.6, "46' · 20 segundos|depois do intervalo", 2, jogadores(pos, mov, mostrar={"abde", "deossa"}),
         vista="cheio_ataque", placar="2–1", minuto="46'", golo=(T(3.55), "2–2", "Abde"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.30, "texto": "bola por cima", "estilo": "coral", "t0": T(2.0),
                  "t1": T(3.2)},
                 {"tipo": "cone", "de": (0.40, 0.10), "t0": T(3.0), "t1": T(3.6)}],
         setas=[{"pts": [(0.56, 0.46), (0.30, 0.17)], "t0": T(1.8), "t1": T(2.5), "tipo": "passe", "n": 1},
                {"pts": [(0.30, 0.17), (0.40, 0.10)], "t0": T(2.5), "t1": T(3.1), "tipo": "conducao"},
                {"pts": [(0.40, 0.10), (0.545, 0.0)], "t0": T(3.2), "t1": T(3.5), "tipo": "remate"}],
         destaques=[("deossa", T(1.0), T(2.4)), ("abde", T(2.4), 4.6)])

    c = cena(7.2, "3 golos em|10 minutos", 3, jogadores(), vista="cheio", placar="2–1", minuto="55'",
             golos=[(T(2.3), "2–2", "Abde"), (T(3.0), "2–3", "Cucho"), (T(4.2), "2–4", "Deossa")], sem_faixa=True,
             sobreposicao=linha_tempo([(T(2.3), "46'", "Abde", "2–2", False), (T(3.0), "51'", "Cucho", "2–3", False),
                                       (T(4.2), "55'", "Deossa · míssil", "2–4", True)]))
    c.t_capa = 6.8

    c = cena(8.9, "A resposta|do Simeone", 4, jogadores(subs=True), vista="cheio", placar="2–4", minuto="81'",
             golos=[(T(1.9), "3–4", "Baena"), (T(3.5), "4–4", "David"), (T(5.3), "5–4", "Grimaldo")], sem_faixa=True,
             sobreposicao=resposta_simeone)
    c.t_capa = 8.5

    # 86': Ceballos isola Parrott (vista do ataque do Betis)
    pos = {"oblak": (0.5, 0.03), "llorente": (0.24, 0.16), "pubill": (0.42, 0.15), "hancko": (0.62, 0.17),
           "martinez": (0.78, 0.20), "simeone": (0.22, 0.40), "barrios": (0.42, 0.42), "cardoso": (0.60, 0.42),
           "baena": (0.80, 0.40), "david": (0.46, 0.60), "lee": (0.62, 0.58), "abde": (0.22, 0.24),
           "fornals": (0.80, 0.28), "roca": (0.42, 0.50), "deossa": (0.62, 0.50), "fran": (0.14, 0.56),
           "bellerin": (0.86, 0.58), "natan": (0.40, 0.72), "bartra": (0.60, 0.72), "valles": (0.5, 0.94)}
    mov = {"isco": vai((0.50, 0.36), (0.50, 0.33), T(0.4), T(1.0), 99),
           "cucho": [(0, 0.58, 0.27), (T(0.8), 0.58, 0.26), (T(1.7), 0.53, 0.12), (99, 0.52, 0.11)],
           "oblak": [(0, 0.5, 0.03), (T(2.2), 0.52, 0.04), (T(2.7), 0.56, 0.05), (99, 0.56, 0.05)]}
    bola = [(0, 0.50, 0.33), (T(1.0), 0.50, 0.33), (T(1.6), 0.53, 0.12), (T(2.4), 0.52, 0.11), (T(2.8), 0.455, 0.0)]
    cena(4.6, "86' · O suplente|empata", 5, jogadores(pos, mov, mostrar={"isco", "cucho"}, subs=True),
         vista="cheio_ataque", placar="5–4", minuto="86'", golo=(T(2.85), "5–5", "Troy Parrott"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.52, 0.11), "t0": T(2.3), "t1": T(2.9)}],
         setas=[{"pts": [(0.50, 0.33), (0.53, 0.12)], "t0": T(1.0), "t1": T(1.6), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.11), (0.455, 0.0)], "t0": T(2.4), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("isco", T(0.8), T(1.6)), ("cucho", T(1.6), 4.6)])

    # 90+9': contra-ataque de Antony, Abde de fora da área (campo inteiro)
    pos = {"oblak": (0.5, 0.05), "llorente": (0.30, 0.30), "pubill": (0.50, 0.34), "hancko": (0.64, 0.36),
           "martinez": (0.70, 0.62), "simeone": (0.24, 0.72), "barrios": (0.42, 0.66), "cardoso": (0.56, 0.68),
           "baena": (0.80, 0.74), "david": (0.46, 0.82), "lee": (0.60, 0.80), "isco": (0.50, 0.70),
           "cucho": (0.52, 0.52), "roca": (0.42, 0.80), "deossa": (0.66, 0.84), "fran": (0.16, 0.84),
           "bellerin": (0.84, 0.86), "natan": (0.40, 0.88), "bartra": (0.56, 0.90), "valles": (0.5, 0.95)}
    mov = {"fornals": [(0, 0.62, 0.64), (T(1.6), 0.62, 0.62), (T(2.8), 0.60, 0.32), (99, 0.60, 0.31)],
           "abde": [(0, 0.24, 0.50), (T(1.8), 0.24, 0.46), (T(3.1), 0.36, 0.21), (99, 0.36, 0.20)],
           "pubill": vai((0.50, 0.34), (0.54, 0.26), T(2.0), T(3.0), 99),
           "oblak": [(0, 0.5, 0.05), (T(3.7), 0.5, 0.05), (T(4.1), 0.56, 0.04), (99, 0.56, 0.04)]}
    bola = [(0, 0.62, 0.64), (T(1.6), 0.62, 0.62), (T(2.8), 0.60, 0.32), (T(2.9), 0.60, 0.32), (T(3.2), 0.36, 0.21),
            (T(3.7), 0.36, 0.20), (T(4.1), 0.545, 0.0)]
    cena(5.9, "90+9' · O último|contra-ataque", 6, jogadores(pos, mov, mostrar={"fornals", "abde"}, subs=True),
         vista="cheio", placar="5–5", minuto="90+9'", golo=(T(4.15), "5–6", "Abde"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.47, "texto": "contra-ataque", "estilo": "coral", "t0": T(2.0),
                  "t1": T(3.4)},
                 {"tipo": "cone", "de": (0.36, 0.20), "t0": T(3.6), "t1": T(4.2)}],
         setas=[{"pts": [(0.62, 0.62), (0.60, 0.32)], "t0": T(1.6), "t1": T(2.8), "tipo": "conducao"},
                {"pts": [(0.60, 0.32), (0.36, 0.21)], "t0": T(2.9), "t1": T(3.2), "tipo": "passe", "n": 1},
                {"pts": [(0.36, 0.20), (0.545, 0.0)], "t0": T(3.7), "t1": T(4.1), "tipo": "remate"}],
         destaques=[("fornals", T(1.6), T(3.0)), ("abde", T(3.0), 5.9)])

    cena(6.4, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="5–6",
         minuto="FIM", sobreposicao=numeros)

    c = cena(6.6, "Partilha com o teu|amigo que saiu aos 5-4", 8, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.3
    return v, cenas
