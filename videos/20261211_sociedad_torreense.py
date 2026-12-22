"""Real Sociedad 3-2 Torreense (Liga Europa, fase de liga, jornada 6, Anoeta, 10 dez 2026, 20h00). Formato V2.

Fontes (verificadas a 11 dez 2026):
- ESPN (summary 401915490): 43' Jorge Aguirre (pé esquerdo, centro da área, ângulo superior esquerdo, assist. Dany
  Jean em contra-ataque); 67' Malik Abubakari (pé direito, de fora da área, assist. Alejandro Alfaro); 73' autogolo
  de Lucas Paes; 75' Kubo de cabeça (assist. Oyarzabal); 86' Orri Óskarsson de muito perto (assist. Kubo). Intervalo
  0-1; ao intervalo Sucic e Óskarsson entram. Remates 27-9, à baliza 7-4, cantos 11-2, posse 67,2%-32,8%. Onzes e
  números das camisolas do ESPN (Sociedad 4-2-3-1, Torreense 4-2-3-1).
- A Bola (liveblog): mesmos golos e minutos; golos anulados a Kubo (23') e Oyarzabal (27'); Torreense com 6 pontos
  antes da jornada, "aventura internacional inédita", Sociedad com cinco derrotas seguidas (pior período da época).
  Treinador do Torreense: João Nuno; da Sociedad: Matarazzo.
- Football España e portugoal: reviravolta de 0-2 para 3-2; série de cinco derrotas cortada; Sociedad subiu ao 20.º
  lugar (play-off) com 8 pontos; o 73' é autogolo oficial do guarda-redes (um jornal local fala de remate de Kubo).
- Divergências: um relato dá o 2.º do Torreense a Aguirre e A Bola, num ponto, a Volnei: sigo ESPN + A Bola +
  Football España (Abubakari 67'). NÃO digo xG nem o VAR nos descontos (só uma fonte). Torreense: "Segunda Liga" (2
  fontes).
- Agente Claudio: não mostro cartão (a dica do canal acertou, mas fica fora do vídeo por regra de CTA).
Cores: Torreense vermelho (cor não confirmada); Sociedad a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 55, 60)

TIPO = "jogo"
TEMA = "Sociedad 3-2 Torreense: 0-2 aos 67 minutos e três golos em 19"
MATCH_ID = "20261210-UEL-sociedad-torreense"
HORA = "12:30"
POSTS = {
    "tiktok": "Um clube da Segunda Liga ganhava 2-0 em Anoeta aos 67 minutos… e saiu de lá a perder 3-2 😳 "
              "Três golos em 19 minutos. #ligaeuropa #torreense #futebol #agenteclaudio #futeboltiktok",
    "instagram": "Real Sociedad 3-2 Torreense 🤖⚽ O Torreense vencia por 0-2 em San Sebastián e a Sociedad, com cinco "
                 "derrotas seguidas, virou em 19 minutos. A análise no quadro tático. "
                 "#ligaeuropa #torreense #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Sociedad 3-2 Torreense: 0-2 aos 67' e três golos em 19 min #shorts",
                "descricao": "O Torreense, da Segunda Liga, ganhava 2-0 em Anoeta e perdeu 3-2. Explicado no quadro "
                             "tático.\n#ligaeuropa #torreense #futebol #agenteclaudio"},
    "x": "Torreense a ganhar 0-2 em Anoeta aos 67'. Sociedad: 27 remates, 11 cantos, três golos em 19 minutos. "
         "Final: 3-2. A estreia europeia do Torreense quase deu sonho. #LigaEuropa #Torreense",
}

FALAS = [
    ("Um clube da segunda divisão portuguesa ganhava dois a zero no Anoeta aos sessenta e sete minutos... e acabou "
     "a perder. Como?",
     "Um clube da 2.ª divisão portuguesa ganhava 2-0 no Anoeta aos 67 minutos… e acabou a perder. Como?"),
    ("A Sociedad chegava com cinco derrotas seguidas. O Torreense, na estreia europeia, vinha de duas vitórias.",
     "A Sociedad chegava com 5 derrotas seguidas. O Torreense, na estreia europeia, vinha de 2 vitórias."),
    ("Aos quarenta e três, contra-ataque: o Dâni Jean serve em profundidade e o Aguirre remata de pé esquerdo. "
     "Zero a um.",
     "Aos 43', contra-ataque: o Dany Jean serve em profundidade e o Aguirre remata de pé esquerdo. 0-1."),
    ("Aos sessenta e sete, o Alfaro toca e o Abubacári, saído do banco, remata de fora da área. Zero a dois.",
     "Aos 67', o Alfaro toca e o Abubakari, saído do banco, remata de fora da área. 0-2."),
    ("E em dois minutos, tudo muda. Aos setenta e três, o Kubo remata e a bola entra, autogolo do guarda-redes. "
     "Aos setenta e cinco, cruzamento do Oiarçabal e cabeceamento do Kubo. Dois a dois.",
     "E em 2 minutos, tudo muda. Aos 73', o Kubo remata e a bola entra: autogolo do guarda-redes. Aos 75', "
     "cruzamento do Oyarzabal e cabeceamento do Kubo. 2-2."),
    ("Aos oitenta e seis, o Kubo serve e o Órskarsson, que entrou ao intervalo, empurra para a baliza. "
     "Três a dois.",
     "Aos 86', o Kubo serve e o Óskarsson, que entrou ao intervalo, empurra para a baliza. 3-2."),
    ("A Sociedad fez vinte e sete remates e onze cantos, contra nove remates e dois cantos. Foi preciso estar a "
     "perder por dois para a bola entrar.",
     "A Sociedad fez 27 remates e 11 cantos, contra 9 e 2. Foi preciso estar a perder por 2 para a bola entrar."),
    ("Partilha com o teu amigo que acha que dois a zero fora de casa já é vitória. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo que acha que 2-0 fora de casa já é vitória. As previsões do Agente Claudio estão "
     "na rede vizinha, link na bio."),
]
REF_VOZ = [7.12, 6.08, 6.62, 5.91, 10.59, 6.29, 8.05, 8.17]

# Torreense (a) ataca para cima; Sociedad (b) defende em cima
TOR = {"paes": ("Lucas Paes", 1, (0.50, 0.95)), "vazquez": ("Vázquez", 23, (0.15, 0.82)),
       "diadie": ("Diadié", 5, (0.38, 0.85)), "feltes": ("Volnei", 4, (0.62, 0.85)),
       "bruno": ("David Bruno", 22, (0.85, 0.82)), "amine": ("Amine", 6, (0.38, 0.68)),
       "alfaro": ("Alfaro", 8, (0.62, 0.68)), "pozo": ("Manu Pozo", 11, (0.80, 0.50)),
       "marques": ("João Marques", 33, (0.50, 0.52)), "jean": ("Dany Jean", 7, (0.20, 0.50)),
       "aguirre": ("Aguirre", 14, (0.50, 0.42))}
RSO = {"marrero": ("Marrero", 13, (0.50, 0.05)), "gomez": ("Sergio Gómez", 17, (0.15, 0.18)),
       "sarr": ("Sarr", 19, (0.38, 0.15)), "zubeldia": ("Zubeldia", 5, (0.62, 0.15)),
       "fort": ("Fort", 22, (0.85, 0.18)), "gorro": ("Gorrotxategi", 4, (0.40, 0.29)),
       "turri": ("Turrientes", 8, (0.60, 0.29)), "guedes": ("Guedes", 11, (0.20, 0.37)),
       "zakh": ("Zakharyan", 23, (0.50, 0.38)), "kubo": ("Kubo", 14, (0.80, 0.37)),
       "oyar": ("Oyarzabal", 10, (0.50, 0.48))}
# depois das substituições
SUBS = {"aguirre": ("Abubakari", 27), "pozo": ("Mutombo", 45), "zakh": ("Óskarsson", 9), "turri": ("Sucic", 24),
        "guedes": ("Dani Díaz", 30), "fort": ("Pablo Marín", 15)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, b in (("a", TOR), ("b", RSO)):
        for jid, (nome, num, xy) in b.items():
            if jid in fora:
                continue
            if subs and jid in SUBS:
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "TORREENSE · 0–2 AOS 67'", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "SEGUNDA LIGA", f1, "coral", int(255 * k))
    k = suave((t - T(5.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(6.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Sociedad", "Torreense", 27, 9, (70, 120, 200), suave((t - T(1.0)) / 0.3), rotulo="Remates")
    barra(q, 820, "Sociedad", "Torreense", 11, 2, (70, 120, 200), suave((t - T(2.0)) / 0.3), rotulo="Cantos")
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "3 GOLOS EM 19 MINUTOS", fonte(PRETO, 50), "coral", int(255 * k))
        pilula(q.d, W / 2, 1190, "DEPOIS DE ESTAR A PERDER 0–2", fonte(SANS_B, 34), "escuro", int(255 * k))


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
    k = suave((t - T(2.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "67' · 0–2", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "86' · 3–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Real Sociedad", "Torreense", abrev=("RSO", "TOR"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, Football España e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.4, "Como o Torreense deixou|fugir o 0-2?", 0, jogadores(), vista="cheio", placar="3–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 7.0

    cena(6.4, "O contexto|do jogo", 1, jogadores(mostrar={"kubo", "aguirre"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Sociedad · 5 derrotas seguidas",
                  "estilo": "escuro", "t0": T(0.2), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Torreense · Segunda Liga · 4-2-3-1",
                  "estilo": "escuro", "t0": T(3.0), "t1": 6.4},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Estreia europeia", "estilo": "coral",
                  "t0": T(3.4), "t1": 6.4}])

    # 43': Dany Jean -> Aguirre, contra-ataque
    pos = {"marrero": (0.5, 0.03), "gomez": (0.22, 0.10), "sarr": (0.42, 0.09), "zubeldia": (0.58, 0.09),
           "fort": (0.78, 0.12), "gorro": (0.42, 0.24), "turri": (0.58, 0.24), "guedes": (0.24, 0.32),
           "zakh": (0.50, 0.32), "kubo": (0.76, 0.32), "oyar": (0.5, 0.44),
           "diadie": (0.40, 0.58), "feltes": (0.60, 0.58), "vazquez": (0.14, 0.58), "bruno": (0.86, 0.58),
           "amine": (0.40, 0.50), "alfaro": (0.60, 0.50), "pozo": (0.78, 0.38), "marques": (0.54, 0.34)}
    mov = {"jean": vai((0.20, 0.50), (0.24, 0.30), T(0.5), T(1.6), 99),
           "aguirre": vai((0.52, 0.34), (0.48, 0.14), T(2.0), T(3.0), 99),
           "marrero": [(0, 0.5, 0.03), (T(4.6), 0.5, 0.03), (T(4.9), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.20, 0.50), (T(0.5), 0.20, 0.50), (T(1.6), 0.24, 0.30), (T(1.8), 0.24, 0.30), (T(3.0), 0.48, 0.14),
            (T(4.2), 0.48, 0.14), (T(4.6), 0.455, 0.0)]
    cena(6.9, "43' · Contra-ataque|e golo", 2, jogadores(pos, mov, mostrar={"jean", "aguirre"}),
         vista="cheio_ataque", placar="0–0", minuto="43'", golo=(T(4.65), "0–1", "Jorge Aguirre"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.74, "y": 0.18, "texto": "contra-ataque", "estilo": "coral",
                  "t0": T(0.3), "t1": T(2.0)},
                 {"tipo": "cone", "de": (0.48, 0.14), "t0": T(4.0), "t1": T(4.7)}],
         setas=[{"pts": [(0.24, 0.30), (0.48, 0.14)], "t0": T(1.8), "t1": T(3.0), "tipo": "passe", "n": 1},
                {"pts": [(0.48, 0.14), (0.455, 0.0)], "t0": T(4.2), "t1": T(4.6), "tipo": "remate"}],
         destaques=[("jean", T(1.6), T(3.0)), ("aguirre", T(3.0), 6.9)])

    # 67': Alfaro -> Abubakari (suplente), remate de fora da área
    pos = dict(pos, alfaro=(0.60, 0.40))
    mov = {"alfaro": vai((0.60, 0.46), (0.62, 0.30), T(0.4), T(1.3), 99),
           "aguirre": vai((0.52, 0.34), (0.50, 0.22), T(1.8), T(2.8), 99),
           "marrero": [(0, 0.5, 0.03), (T(3.9), 0.5, 0.03), (T(4.2), 0.45, 0.035), (99, 0.45, 0.035)]}
    bola = [(0, 0.60, 0.46), (T(0.4), 0.60, 0.46), (T(1.3), 0.62, 0.30), (T(1.5), 0.62, 0.30), (T(2.2), 0.50, 0.22),
            (T(3.4), 0.50, 0.22), (T(3.95), 0.455, 0.0)]
    cena(6.2, "67' · O suplente|faz o 0-2", 3, jogadores(pos, mov, mostrar={"alfaro", "aguirre"}, subs=True),
         vista="cheio_ataque", placar="0–1", minuto="67'", golo=(T(4.0), "0–2", "Malik Abubakari"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "de fora da área", "estilo": "coral",
                  "t0": T(4.0), "t1": 6.2},
                 {"tipo": "cone", "de": (0.50, 0.22), "t0": T(3.4), "t1": T(4.0)}],
         setas=[{"pts": [(0.62, 0.30), (0.50, 0.22)], "t0": T(1.5), "t1": T(2.2), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.22), (0.455, 0.0)], "t0": T(3.5), "t1": T(3.95), "tipo": "remate"}],
         destaques=[("alfaro", T(1.3), T(2.4)), ("aguirre", T(2.8), 6.2)])

    # 73' e 75': a Sociedad ataca (vista da defesa do Torreense)
    pos = {"paes": (0.5, 0.97), "vazquez": (0.20, 0.88), "diadie": (0.40, 0.90), "feltes": (0.60, 0.90),
           "bruno": (0.80, 0.88), "amine": (0.42, 0.80), "alfaro": (0.60, 0.80), "pozo": (0.50, 0.64),
           "marques": (0.34, 0.66), "jean": (0.70, 0.66), "aguirre": (0.50, 0.60),
           "marrero": (0.5, 0.15), "gomez": (0.20, 0.55), "sarr": (0.42, 0.45), "zubeldia": (0.58, 0.45),
           "fort": (0.82, 0.55), "gorro": (0.44, 0.58), "turri": (0.58, 0.58), "guedes": (0.24, 0.66),
           "zakh": (0.50, 0.68), "kubo": (0.72, 0.74), "oyar": (0.30, 0.76)}
    mov = {"kubo": [(0, 0.72, 0.74), (T(1.5), 0.72, 0.74), (T(2.8), 0.62, 0.80), (T(5.0), 0.62, 0.80),
                    (T(7.8), 0.54, 0.915), (99, 0.54, 0.915)],
           "oyar": vai((0.30, 0.76), (0.22, 0.84), T(5.6), T(6.4), 99)}
    bola = [(0, 0.72, 0.74), (T(1.5), 0.72, 0.74), (T(2.8), 0.62, 0.80), (T(3.0), 0.62, 0.80), (T(3.5), 0.50, 1.0),
            (T(5.8), 0.50, 1.0), (T(6.4), 0.22, 0.84), (T(6.7), 0.22, 0.84), (T(7.9), 0.54, 0.95),
            (T(8.9), 0.50, 1.0)]
    c = cena(10.8, "73' e 75' · Dois golos|em dois minutos", 4,
         jogadores(pos, mov, mostrar={"kubo", "oyar"}, subs=True, fora={"zakh", "turri"}),
         vista="cheio_defesa", placar="0–2", minuto="73'",
         bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.52, "texto": "73' · autogolo oficial", "estilo": "coral",
                  "t0": T(4.3), "t1": T(6.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.52, "texto": "75' · cabeceamento de Kubo", "estilo": "coral",
                  "t0": T(9.0), "t1": 10.8}],
         setas=[{"pts": [(0.62, 0.80), (0.50, 1.0)], "t0": T(3.0), "t1": T(3.5), "tipo": "remate"},
                {"pts": [(0.22, 0.84), (0.54, 0.95)], "t0": T(6.7), "t1": T(7.9), "tipo": "passe", "n": 1}],
         destaques=[("kubo", T(2.6), 10.8)])
    c.golos = [(T(4.2), "1–2", "Autogolo (Lucas Paes)"), (T(8.9), "2–2", "Takefusa Kubo")]

    # 86': Kubo -> Óskarsson
    pos = dict(pos, kubo=(0.78, 0.76), marques=(0.34, 0.70), oyar=(0.26, 0.74))
    mov = {"zakh": vai((0.50, 0.50), (0.50, 0.90), T(2.4), T(3.9), 99),
           "kubo": vai((0.78, 0.76), (0.76, 0.86), T(0.6), T(1.4), 99)}
    bola = [(0, 0.78, 0.76), (T(0.6), 0.78, 0.76), (T(1.4), 0.76, 0.86), (T(2.0), 0.76, 0.86), (T(3.6), 0.50, 0.90),
            (T(4.3), 0.50, 0.90), (T(4.7), 0.50, 1.0)]
    cena(6.5, "86' · A reviravolta|completa-se", 5,
         jogadores(pos, mov, mostrar={"zakh", "kubo"}, subs=True, fora={"turri"}), vista="cheio_defesa",
         placar="2–2", minuto="86'", golo=(T(4.8), "3–2", "Orri Óskarsson"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.55, "texto": "entrou ao intervalo", "estilo": "escuro",
                  "t0": T(2.4), "t1": T(4.7)},
                 {"tipo": "cone", "de": (0.50, 0.90), "t0": T(4.3), "t1": T(4.8)}],
         setas=[{"pts": [(0.76, 0.86), (0.50, 0.90)], "t0": T(2.0), "t1": T(3.6), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.90), (0.50, 1.0)], "t0": T(4.3), "t1": T(4.7), "tipo": "remate"}],
         destaques=[("zakh", T(3.6), 6.5)])

    cena(8.5, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="3–2",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8.5, "Partilha com o teu|amigo otimista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.0
    return v, cenas




MEMES = [
    {"modelo": "expectativa", "esq": "O Torreense aos 67'", "dir": "O Torreense aos 86'",
     "desenho_esq": "placar:0–2", "desenho_dir": "placar:3–2",
     "baixo": "Dezanove minutos dão para tudo",
     "fala": "Dezanove minutos. Três golos. Zero tempo para festejar.",
     "legenda": "De 0-2 a 3-2 em 19 minutos 🤖⚽ A Sociedad virou em Anoeta. "
                "#ligaeuropa #torreense #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "27 remates, 11 cantos e o primeiro golo só aos 73':", "desenho": "relogio:73",
     "baixo": "A bola entrou quando o jogo já estava a acabar",
     "fala": "Paciência também se mede em minutos.",
     "legenda": "A Sociedad precisou de estar a perder 0-2 para a bola entrar ⏱️🤖 "
                "#ligaeuropa #futebol #agenteclaudio +18"},
]
