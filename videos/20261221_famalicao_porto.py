"""Famalicão 3-4 Porto (Liga Portugal, 15.ª jornada, Estádio Municipal 22 de Junho, 21 dez 2026). Formato v2.

Fontes (verificadas a 21 dez 2026):
- ESPN (summary 401885362): 15' Samu (assist. Gabri Veiga); 26' Aranda (assist. De Amorim); 30' Samu (assist.
  Alberto Costa, cruzamento); 45+2' Borja Sainz (muito perto da baliza); 50' Aranda (livre direto); 60' Aranda
  (assist. Rodrigo Pinheiro, cruzamento); 66' Rosario (de fora da área, ângulo superior direito, assist. Pepê).
  Substituições do Porto: 62' Moura por Zaidu; 69' Gomes por Pepê e Pietuszewski por Sainz; 85' Varela e André
  Silva por Veiga e Samu. Remates 15-7, à baliza 9-4, posse 56-44. Onzes e números das camisolas do ESPN.
- A Bola (crónica): Samu de bicicleta ao 1-2, após cruzamento de Alberto; Sainz na recarga a um cruzamento de
  Gabri Veiga, depois de um erro de Rodrigo Pinheiro; Aranda de livre direto (2-3) e depois após cruzamento de
  Pinheiro (3-3); Rosario de fora da área, ao ângulo; Aranda falhou um possível quarto golo aos 78'.
- SAPO/Zerozero: 3-1 ao intervalo, Porto 43 pontos (14 vitórias, 1 empate, ainda sem derrotas), Benfica 40,
  Famalicão 17; Aranda hat-trick (aos 26', 50' e 60').
- Bola na Rede: Farioli, "Este jogo foi parecido com o Squid Game" (fonte única; dita como citação do treinador).
- Divergências: a BragaTV descreve a sequência dos golos de forma diferente das outras; segui ESPN, A Bola,
  SAPO e TSF (a maioria). O 2-3: ESPN e A Bola dizem livre direto aos 50'; algumas fontes dizem 51'.
- Agente Claudio: o modelo dava vitória ao Porto (68%) e acertou, mas não há message_id no canal: só se diz a
  percentagem na voz, sem cartão de dica.
Cores: Porto azul; Famalicão a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (35, 85, 175)

TIPO = "jogo"
TEMA = "Famalicão 3-4 Porto: 3-1 ao intervalo, 3-3 aos 60 minutos e o Rosario aos 66"
MATCH_ID = "20261221-P1-famalicao-porto"
HORA = "12:30"
POSTS = {
    "tiktok": "3-1 ao intervalo e 3-3 aos 60'. Como é que o Porto quase deixou fugir tudo em Famalicão? 😳 "
              "#fcporto #ligaportugal #futebol #analisetatica #futeboltiktok",
    "instagram": "Famalicão 3-4 Porto: bicicleta do Samu, hat-trick do Aranda e o Rosario a decidir aos 66'. O líder "
                 "ganhou um jogo de loucos e fecha o ano com 43 pontos. O modelo do Agente Claudio dava 68% ao Porto. "
                 "Link na bio. 🤖⚽ #fcporto #ligaportugal #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Famalicão 3-4 Porto: 3-1 virou 3-3 em 15 minutos #shorts",
                "descricao": "3-1 ao intervalo, 3-3 aos 60' e o golo do Rosario aos 66': o jogo no quadro tático.\n"
                             "Análise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #fcporto #ligaportugal"},
    "x": "Famalicão 3-4 Porto: 3-1 ao intervalo, hat-trick do Aranda (3-3 aos 60') e o Rosario a decidir aos 66'. "
         "O modelo dava 68% ao Porto. +18 #FCPorto #LigaPortugal",
}


def meme_placar(d, caixa):
    """3-1 → 3-3."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 260, cy - 90, cx + 260, cy + 90), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx - 130, cy), "3–1", font=fonte(PRETO, 90), fill=CREME, anchor="mm")
    d.text((cx, cy), "→", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")
    d.text((cx + 130, cy), "3–3", font=fonte(PRETO, 90), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Porto ganha 3-1 ao intervalo:", "desenho": meme_placar,
     "baixo": "O adepto aos 60 minutos", "fala": "Alguém avisa o 3-1 de que era para ficar?",
     "legenda": "Quinze minutos chegam para pôr qualquer coração à prova. Quem aguentou até ao Rosario? 😅 "
                "#fcporto #ligaportugal #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto ao intervalo", "dir": "O adepto aos 60'",
     "desenho_esq": "placar:3–1", "desenho_dir": "placar:3–3",
     "baixo": "Ainda faltava o Rosario…",
     "legenda": "Expectativa vs realidade em Famalicão. #fcporto #ligaportugal #futebol +18"},
]

FALAS = [
    ("Três a um ao intervalo. Três a três aos sessenta minutos. Como é que o Porto quase deixou fugir tudo em "
     "Famalicão?",
     "3-1 ao intervalo. 3-3 aos 60 minutos. Como é que o Porto quase deixou fugir tudo em Famalicão?"),
    ("O Porto, ainda sem derrotas, com catorze vitórias em quinze jogos, contra o Famalicão, com dezassete pontos.",
     "O Porto, ainda sem derrotas, com 14 vitórias em 15 jogos, contra o Famalicão, com 17 pontos."),
    ("O Samu abre aos quinze. O Aranda empata aos vinte e seis, mas aos trinta o Samu responde de bicicleta, num "
     "cruzamento do Alberto Costa.",
     "O Samu abre aos 15'. O Aranda empata aos 26', mas aos 30' o Samu responde de bicicleta, num cruzamento do "
     "Alberto Costa."),
    ("E ainda antes do intervalo, o Gabri Veiga cruza e o Borja Sainz, na recarga, faz o três a um.",
     "E ainda antes do intervalo, o Gabri Veiga cruza e o Borja Sainz, na recarga, faz o 3-1."),
    ("Mas aos cinquenta, o Aranda marca de livre direto. Três a dois.",
     "Mas aos 50', o Aranda marca de livre direto. 3-2."),
    ("Aos sessenta, o Pinheiro cruza e o Aranda faz o hat-trick. Três a três.",
     "Aos 60', o Pinheiro cruza e o Aranda faz o hat-trick. 3-3."),
    ("Seis minutos depois, o Pepê serve o Rosário, que remata de fora da área para o ângulo. Quatro a três.",
     "6 minutos depois, o Pepê serve o Rosario, que remata de fora da área para o ângulo. 4-3."),
    ("O Porto rematou quinze vezes, contra sete, mas sofreu três golos em quatro remates à baliza. O Fariôli "
     "disse que foi parecido com o Esquid Gueim. O Agente dava sessenta e oito por cento ao Porto.",
     "O Porto rematou 15 vezes, contra 7, mas sofreu 3 golos em 4 remates à baliza. O Farioli disse que foi "
     "parecido com o Squid Game. O Agente dava 68% ao Porto."),
    ("Partilha com o teu amigo portista que jurou que o três a um estava seguro... e roeu as unhas até aos "
     "sessenta e seis. As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo portista que jurou que o 3-1 estava seguro… e roeu as unhas até aos 66'. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.6, 6.3, 7.7, 5.4, 3.8, 4.2, 5.9, 11.0, 9.4]

POR = {"costa": ("Diogo Costa", 99, (0.50, 0.95)), "zaidu": ("Zaidu", 12, (0.15, 0.80)),
       "kiwior": ("Kiwior", 4, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "acosta": ("Alberto Costa", 20, (0.85, 0.80)), "rosario": ("Rosario", 13, (0.50, 0.70)),
       "veiga": ("Gabri Veiga", 10, (0.30, 0.62)), "froholdt": ("Froholdt", 8, (0.70, 0.62)),
       "sainz": ("Borja Sainz", 17, (0.20, 0.47)), "samu": ("Samu", 9, (0.50, 0.44)),
       "pepe": ("Pepê", 11, (0.80, 0.47))}
FAM = {"carevic": ("Carevic", 25, (0.50, 0.05)), "bondo": ("Bondo", 28, (0.15, 0.18)),
       "realpe": ("Realpe", 3, (0.38, 0.15)), "rofino": ("Rofino", 15, (0.62, 0.15)),
       "pinheiro": ("Pinheiro", 17, (0.85, 0.18)), "looi": ("Van de Looi", 6, (0.40, 0.28)),
       "santos": ("Pedro Santos", 10, (0.60, 0.28)), "amorim": ("De Amorim", 14, (0.20, 0.37)),
       "aranda": ("Aranda", 11, (0.50, 0.38)), "dias": ("Gil Dias", 23, (0.80, 0.37)),
       "koutsias": ("Koutsias", 70, (0.50, 0.48))}
SUBS = {"zaidu": ("Moura", 74), "pepe": ("William Gomes", 7), "sainz": ("Pietuszewski", 77),
        "veiga": ("Varela", 22), "samu": ("André Silva", 19), "dias": ("Beney", 18)}


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", FAM)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if subs and jid in SUBS and (subs is True or jid in subs):
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


OFF = [0.0]


def T(x):
    return x + VI + OFF[0]


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "3–1 AO INTERVALO", f2, "creme", pad=50)  # já no frame 0
    k = suave((t - T(2.5)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "3–3 AOS 60'", f2, "coral", int(255 * k), pad=50)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1120, "COMO?", f1, "escuro", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 440, W, 1480), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Porto", "Famalicão", 15, 7, AZUL_FCP, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 840, "Porto", "Famalicão", 9, 4, AZUL_FCP, suave((t - T(1.8)) / 0.3), rotulo="À baliza")
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1050, "FAMALICÃO: 3 GOLOS EM 4 REMATES", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(6.7)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1170, "«PARECIDO COM O SQUID GAME» · FARIOLI", fonte(SANS_B, 32), "escuro", int(255 * k))
    k = suave((t - T(9.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1290, "O AGENTE DAVA 68% AO PORTO", fonte(SANS_B, 38), "escuro", int(255 * k))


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
    k = suave((t - T(2.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "3–1 · SEGURO", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "66' · UNHAS", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# posições base (vista do ataque do Porto: ataca para cima)
ATK = {"carevic": (0.5, 0.03), "bondo": (0.20, 0.12), "realpe": (0.42, 0.09), "rofino": (0.58, 0.09),
       "pinheiro": (0.80, 0.12), "looi": (0.42, 0.22), "santos": (0.58, 0.22), "amorim": (0.24, 0.30),
       "aranda": (0.50, 0.32), "dias": (0.76, 0.30), "koutsias": (0.52, 0.42),
       "costa": (0.5, 0.62), "zaidu": (0.12, 0.34), "kiwior": (0.40, 0.50), "bednarek": (0.60, 0.50),
       "acosta": (0.88, 0.34), "rosario": (0.50, 0.38), "veiga": (0.34, 0.30), "froholdt": (0.66, 0.30),
       "sainz": (0.24, 0.16), "samu": (0.50, 0.14), "pepe": (0.78, 0.18)}
# vista da defesa do Porto (Porto defende em baixo)
DEF = {"costa": (0.5, 0.97), "zaidu": (0.20, 0.88), "kiwior": (0.42, 0.88), "bednarek": (0.60, 0.88),
       "acosta": (0.80, 0.88), "rosario": (0.50, 0.78), "veiga": (0.36, 0.72), "froholdt": (0.64, 0.72),
       "sainz": (0.26, 0.60), "samu": (0.50, 0.56), "pepe": (0.76, 0.60),
       "carevic": (0.5, 0.40), "bondo": (0.18, 0.62), "realpe": (0.42, 0.52), "rofino": (0.58, 0.52),
       "pinheiro": (0.82, 0.62), "looi": (0.44, 0.66), "santos": (0.58, 0.66), "amorim": (0.26, 0.74),
       "aranda": (0.50, 0.77), "dias": (0.76, 0.74), "koutsias": (0.52, 0.84)}


def construir():
    v = VideoV2("Famalicão", "Porto", abrev=("FAM", "FCP"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, SAPO e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.0, "O Porto ganhava 3-1|e quase deixou fugir?", 0, jogadores(), vista="cheio", placar="3–3",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 6.7

    cena(6.8, "O contexto|do jogo", 1, jogadores(mostrar={"samu", "aranda"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Porto · 1.º · sem derrotas", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Famalicão · 17 pontos", "estilo": "coral",
                  "t0": T(3.0), "t1": 6.8}])

    OFF[0] = 0.6
    # 30': Alberto Costa cruza, Samu de bicicleta (vista do ataque)
    pos = dict(ATK)
    pos.update({"acosta": (0.80, 0.30), "samu": (0.52, 0.14)})
    mov = {"carevic": [(0, 0.5, 0.03), (T(4.0), 0.5, 0.03), (T(4.3), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.80, 0.30), (T(2.6), 0.80, 0.30), (T(3.5), 0.52, 0.12), (T(3.7), 0.52, 0.12), (T(4.2), 0.545, 0.0)]
    cena(8.2, "30' · O golo|de bicicleta", 2, jogadores(pos, mov, mostrar={"acosta", "samu"}), vista="cheio_ataque",
         placar="1–1", minuto="30'", golo=(T(4.25), "1–2", "Samu"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.08, "texto": "bicicleta", "estilo": "coral",
                  "t0": T(3.6), "t1": 8.2},
                 {"tipo": "cone", "de": (0.52, 0.12), "t0": T(3.8), "t1": T(4.3)}],
         setas=[{"pts": [(0.80, 0.30), (0.52, 0.12)], "t0": T(2.6), "t1": T(3.5), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.12), (0.545, 0.0)], "t0": T(3.8), "t1": T(4.2), "tipo": "remate"}],
         destaques=[("acosta", T(2.5), T(3.4)), ("samu", T(3.4), 8.2)])

    OFF[0] = 1.2
    # 45+2': Gabri Veiga cruza, Sainz na recarga
    pos = dict(ATK)
    pos.update({"veiga": (0.30, 0.28), "sainz": (0.40, 0.12), "samu": (0.56, 0.12)})
    mov = {"carevic": [(0, 0.5, 0.03), (T(2.9), 0.5, 0.03), (T(3.2), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.30, 0.28), (T(0.5), 0.30, 0.28), (T(1.4), 0.48, 0.07), (T(1.8), 0.46, 0.08), (T(2.6), 0.46, 0.07),
            (T(3.1), 0.455, 0.0)]
    cena(5.8, "45+2' · A recarga|do Sainz", 3, jogadores(pos, mov, mostrar={"veiga", "sainz"}, fora=()),
         vista="cheio_ataque", placar="1–2", minuto="45+2'", golo=(T(3.15), "1–3", "Borja Sainz"), bola=bola,
         setas=[{"pts": [(0.30, 0.28), (0.48, 0.07)], "t0": T(0.5), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.07), (0.455, 0.0)], "t0": T(2.6), "t1": T(3.1), "tipo": "remate"}],
         destaques=[("veiga", T(0.4), T(1.4)), ("sainz", T(1.6), 5.8)])

    OFF[0] = 0.0
    # 50': livre direto do Aranda (vista da defesa do Porto)
    pos = dict(DEF)
    pos.update({"kiwior": (0.45, 0.84), "bednarek": (0.52, 0.84), "froholdt": (0.58, 0.84), "rosario": (0.40, 0.84),
                "samu": (0.50, 0.60), "aranda": (0.50, 0.70)})
    mov = {"costa": [(0, 0.5, 0.97), (T(2.4), 0.5, 0.97), (T(2.7), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.5, 0.71), (T(1.6), 0.5, 0.71), (T(2.5), 0.545, 1.0)]
    cena(4.5, "50' · Livre direto|do Aranda", 4, jogadores(pos, mov, mostrar={"aranda"}), vista="cheio_defesa",
         placar="1–3", minuto="50'", golo=(T(2.55), "2–3", "Aranda"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "livre direto", "estilo": "coral",
                  "t0": T(0.4), "t1": T(2.2)},
                 {"tipo": "cone", "de": (0.5, 0.71), "t0": T(1.9), "t1": T(2.6)}],
         setas=[{"pts": [(0.5, 0.71), (0.545, 1.0)], "t0": T(1.6), "t1": T(2.5), "tipo": "remate"}],
         destaques=[("aranda", T(0.3), 4.5)])

    OFF[0] = 0.0
    # 60': Pinheiro cruza, Aranda hat-trick (vista da defesa)
    pos = dict(DEF)
    pos.update({"pinheiro": (0.84, 0.66), "aranda": (0.50, 0.86), "koutsias": (0.40, 0.84), "dias": (0.72, 0.80)})
    mov = {"costa": [(0, 0.5, 0.97), (T(3.2), 0.5, 0.97), (T(3.5), 0.55, 0.975), (99, 0.55, 0.975)]}
    bola = [(0, 0.84, 0.66), (T(0.4), 0.84, 0.66), (T(1.4), 0.52, 0.86), (T(1.9), 0.52, 0.86), (T(2.4), 0.46, 1.0)]
    cena(5.0, "60' · O hat-trick|do Aranda", 5, jogadores(pos, mov, mostrar={"pinheiro", "aranda"}),
         vista="cheio_defesa", placar="2–3", minuto="60'", golo=(T(2.5), "3–3", "Aranda"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.58, "texto": "hat-trick", "estilo": "coral",
                  "t0": T(2.6), "t1": 5.0}],
         setas=[{"pts": [(0.84, 0.66), (0.52, 0.86)], "t0": T(0.4), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.86), (0.46, 1.0)], "t0": T(1.9), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("pinheiro", T(0.3), T(1.2)), ("aranda", T(1.3), 5.0)])

    OFF[0] = 1.6
    # 66': Pepê serve Rosario, remate de fora da área ao ângulo (vista do ataque)
    pos = dict(ATK)
    pos.update({"pepe": (0.82, 0.24), "rosario": (0.50, 0.28), "samu": (0.50, 0.12), "sainz": (0.24, 0.18)})
    mov = {"carevic": [(0, 0.5, 0.03), (T(3.2), 0.5, 0.03), (T(3.5), 0.42, 0.03), (99, 0.42, 0.03)]}
    bola = [(0, 0.82, 0.24), (T(0.6), 0.82, 0.24), (T(1.6), 0.52, 0.28), (T(2.3), 0.52, 0.28), (T(3.0), 0.545, 0.0)]
    cena(6.6, "66' · O remate|do Rosario", 6, jogadores(pos, mov, mostrar={"pepe", "rosario"}, subs={"zaidu"}),
         vista="cheio_ataque", placar="3–3", minuto="66'", golo=(T(3.05), "3–4", "Rosario"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.28, "y": 0.06, "texto": "de fora da área", "estilo": "coral",
                  "t0": T(2.4), "t1": 6.6},
                 {"tipo": "cone", "de": (0.52, 0.28), "t0": T(2.5), "t1": T(3.1)}],
         setas=[{"pts": [(0.82, 0.24), (0.52, 0.28)], "t0": T(0.6), "t1": T(1.6), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.28), (0.545, 0.0)], "t0": T(2.3), "t1": T(3.0), "tipo": "remate"}],
         destaques=[("pepe", T(0.5), T(1.6)), ("rosario", T(1.6), 6.6)])

    OFF[0] = 0.0
    cena(11.6, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="3–4",
         minuto="FIM", sobreposicao=numeros)

    c = cena(9.8, "Partilha com o teu|amigo portista", 8, jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = 9.4
    return v, cenas
