"""Santa Clara 2-2 Porto (Liga Portugal, 13.ª jornada, Ponta Delgada, 5 dez 2026). EXEMPLO DO FORMATO V2
(quadro de ecrã inteiro, títulos grandes, números nas camisolas, legenda em pílula), com a paleta do Agente Claudio.

Fontes (verificadas a 7 dez 2026):
- ESPN (summary 401885377): 0-0 ao intervalo; 47' Gabri Veiga (pé esquerdo, centro da área, assist. Samu);
  61' entram Hwang, Borja Sainz e Giménez (Porto) e Léo Jacó (Santa Clara); 70' entram Sorriso e Welinton Torrão;
  76' Alberto Costa (5.ª substituição do Porto); 78' Borja Sainz (pé direito, "difficult angle and long range on
  the right", ângulo superior esquerdo, assist. Froholdt); 85' Léo Jacó (pé esquerdo, centro da área, assist.
  Djé); 90+8' Welinton Torrão (cabeça, centro da área, ao meio da baliza, após canto). Cantos 12-5 para o Porto,
  remates 16-13, posse 55-45. Onzes e números das camisolas do ESPN. Classificação: Porto 37 pontos (1.º),
  Santa Clara 25 (4.º).
- CA Notícias: "primeira perda de pontos" do Porto na Liga (com 37 pontos em 13 jogos: 12 vitórias e 1 empate);
  calcanhar de Samu no 1.º golo; "remate cruzado" de Sainz; mau tempo e relvado; treinador do Santa Clara: Petit.
- A Bola e Portal dos Dragões (Farioli): relvado "muito mole e era difícil de ficar em pé"; golo sofrido "com 10
  jogadores em campo, porque o Santi estava fora"; "cinco ou seis situações" anuladas por fora de jogo "por poucos
  centímetros".
- Quem marcou o canto do 2-2: o ESPN e a imprensa dão nomes diferentes; a voz não diz.
- Agente Claudio: o modelo dava vitória ao Porto (66%) e falhou: não há cartão de previsão.
Cores: Porto azul; Santa Clara a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (35, 85, 175)

FALAS = [
    ("Doze jogos, doze vitórias. O Porto ganhava dois a zero aos setenta e oito minutos nos Açores... e não "
     "ganhou. Como?",
     "12 jogos, 12 vitórias. O Porto ganhava 2-0 aos 78 minutos nos Açores… e não ganhou. Como?"),
    ("O líder perfeito contra o quarto classificado, num relvado tão mole que, segundo o Fariôli, era difícil "
     "ficar de pé.",
     "O líder perfeito contra o 4.º classificado, num relvado tão mole que, segundo o Farioli, era difícil ficar "
     "de pé."),
    ("Logo a abrir a segunda parte, o Sá-mu deixa de calcanhar, e o Gabri Veiga remata de pé esquerdo. Zero a um.",
     "Logo a abrir a 2.ª parte, o Samu deixa de calcanhar e o Gabri Veiga remata de pé esquerdo. 0-1."),
    ("Aos setenta e oito, o Borja Sainz, saído do banco, recebe do Fróholt e remata cruzado. Zero a dois.",
     "Aos 78', o Borja Sainz, saído do banco, recebe do Froholdt e remata cruzado. 0-2."),
    ("Mas o Petí também mexe: o Jacó e o Torrão entram do banco. Guarda estes dois nomes.",
     "Mas o Petit também mexe: o Jacó e o Torrão entram do banco. Guarda estes dois nomes."),
    ("Aos oitenta e cinco, o Porto já tinha feito as cinco substituições e jogava com dez, com o Riménez fora do "
     "campo. O Djé serve, e o Jacó reduz.",
     "Aos 85', o Porto já tinha feito as 5 substituições e jogava com 10, com o Giménez fora do campo. O Djé serve "
     "e o Jacó reduz."),
    ("E aos noventa mais oito, no último canto, o Torrão cabeceia ao meio da baliza. Os dois golos vieram do banco.",
     "E aos 90+8', no último canto, o Torrão cabeceia ao meio da baliza. Os dois golos vieram do banco."),
    ("O Porto teve doze cantos, contra cinco, e mais remates. E o Fariôli queixou-se de cinco ou seis lances "
     "anulados por centímetros.",
     "O Porto teve 12 cantos, contra 5, e mais remates. E o Farioli queixou-se de 5 ou 6 lances anulados por "
     "centímetros."),
    ("Partilha com o teu amigo portista que já estava a festejar aos oitenta minutos. As previsões do Agente "
     "Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo portista que já estava a festejar aos 80 minutos. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.05, 6.02, 4.78, 5.50, 4.93, 6.90, 6.63, 6.41, 7.00]

# ------------------------------------------------------------------ onzes (Porto ataca para cima)
POR = {"costa": ("Diogo Costa", 99, (0.50, 0.95)), "zaidu": ("Zaidu", 12, (0.15, 0.80)),
       "kiwior": ("Kiwior", 4, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "martim": ("Martim Fernandes", 52, (0.85, 0.80)), "rosario": ("Rosario", 13, (0.50, 0.70)),
       "veiga": ("Gabri Veiga", 10, (0.34, 0.62)), "froholdt": ("Froholdt", 8, (0.66, 0.62)),
       "pepe": ("Pepê", 11, (0.20, 0.47)), "samu": ("Samu", 9, (0.50, 0.44)), "gomes": ("William Gomes", 7, (0.80, 0.47))}
SCL = {"franca": ("Lucas França", 1, (0.50, 0.05)), "soares": ("Lucas Soares", 42, (0.15, 0.18)),
       "pacheco": ("Pacheco", 4, (0.38, 0.15)), "moreira": ("Moreira", 21, (0.62, 0.15)),
       "romao": ("Romão", 5, (0.85, 0.18)), "ferreira": ("Pedro Ferreira", 6, (0.40, 0.29)),
       "borges": ("Daniel Borges", 41, (0.60, 0.29)), "vinicius": ("Vinícius Lopes", 70, (0.20, 0.37)),
       "dje": ("Djé", 8, (0.50, 0.38)), "brenner": ("Brenner", 10, (0.80, 0.37)),
       "paciencia": ("Paciência", 9, (0.50, 0.48))}
# depois das substituições (61'-76')
SUBS = {"pepe": ("Borja Sainz", 17), "samu": ("Giménez", 29), "veiga": ("Hwang", 16), "gomes": ("Pietuszewski", 77),
        "martim": ("Alberto Costa", 20), "paciencia": ("Léo Jacó", 73), "brenner": ("Welinton Torrão", 11),
        "vinicius": ("Sorriso", 99), "soares": ("Tiago Duarte", 80), "borges": ("Suplente", 17)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", SCL)):
        for jid, (nome, num, xy) in base_.items():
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


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "12 JOGOS · 12 VITÓRIAS", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "0–2 AOS 78'", f1, "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.1)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_sainz(v, q, t):
    cartao(q, 210, 1080, "Borja Sainz", "Entrou aos 61'", "17", AZUL_FCP,
           suave((t - T(0.8)) / 0.25) * suave((T(3.4) - t) / 0.25))


def cartao_petit(v, q, t):
    cartao(q, 210, 1080, "Petit", "Treinador · Santa Clara", "", CREME, suave((t - T(0.1)) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Porto", "Santa Clara", 12, 5, AZUL_FCP, suave((t - T(0.6)) / 0.3), rotulo="Cantos")
    barra(q, 860, "Porto", "Santa Clara", 16, 13, AZUL_FCP, suave((t - T(1.9)) / 0.3), rotulo="Remates")
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        d = q.d
        for i in range(60, W - 60, 40):
            d.line((i, 1110, i + 24, 1110), fill=CORAL + (int(230 * k),), width=5)
        pilula(d, W / 2, 1040, "5 OU 6 LANCES ANULADOS", fonte(PRETO, 44), "coral", int(255 * k))
        pilula(d, W / 2, 1190, "POR CENTÍMETROS (FARIOLI)", fonte(SANS_B, 34), "escuro", int(255 * k))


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
    # o relógio do festejo antecipado
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "80' · FESTA", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "90+8' · 2–2", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Santa Clara", "Porto", abrev=("SCL", "FCP"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, CA Notícias, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho: os onzes no campo e o contraste já no frame 0
    c = cena(6.5, "Como o Porto deixou|fugir o 2-0?", 0, jogadores(), vista="cheio", placar="2–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 6.2

    # 1. o contexto e os onzes
    cena(6.4, "O contexto|do jogo", 1, jogadores(mostrar={"samu", "dje"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "1.º · líder perfeito", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(2.2)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Santa Clara · 4.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(1.0), "t1": 6.4},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Relvado pesado", "estilo": "coral",
                  "t0": T(2.4), "t1": 6.4},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Porto · 4-3-3 · Farioli", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.4}])

    # 2. 47': Rosario -> Samu, calcanhar, Gabri Veiga de pé esquerdo (vista do ataque)
    pos = {"franca": (0.5, 0.03), "soares": (0.26, 0.11), "pacheco": (0.42, 0.09), "moreira": (0.58, 0.09),
           "romao": (0.74, 0.11), "ferreira": (0.42, 0.22), "borges": (0.58, 0.22), "vinicius": (0.24, 0.30),
           "dje": (0.50, 0.30), "brenner": (0.76, 0.30), "paciencia": (0.52, 0.42),
           "rosario": (0.52, 0.34), "pepe": (0.22, 0.14), "gomes": (0.80, 0.15), "froholdt": (0.66, 0.24),
           "zaidu": (0.12, 0.30), "martim": (0.88, 0.32), "kiwior": (0.40, 0.48), "bednarek": (0.60, 0.48)}
    mov = {"samu": vai((0.50, 0.20), (0.48, 0.15), T(0.4), T(1.2), 99),
           "veiga": vai((0.36, 0.30), (0.40, 0.165), T(1.4), T(2.5), 99),
           "franca": [(0, 0.5, 0.03), (T(3.1), 0.5, 0.03), (T(3.5), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.52, 0.34), (T(0.6), 0.52, 0.34), (T(1.2), 0.48, 0.15), (T(1.9), 0.48, 0.15), (T(2.4), 0.40, 0.17),
            (T(3.0), 0.40, 0.17), (T(3.4), 0.545, 0.0)]
    cena(5.2, "47' · Calcanhar|e golo", 2, jogadores(pos, mov, mostrar={"samu", "veiga"}), vista="cheio_ataque",
         placar="0–0", minuto="47'", golo=(T(3.45), "0–1", "Gabri Veiga"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.13, "texto": "calcanhar", "estilo": "coral", "t0": T(2.1),
                  "t1": T(3.2)},
                 {"tipo": "cone", "de": (0.40, 0.17), "t0": T(2.9), "t1": T(3.6)}],
         setas=[{"pts": [(0.52, 0.34), (0.48, 0.15)], "t0": T(0.6), "t1": T(1.2), "tipo": "passe", "n": 1},
                {"pts": [(0.48, 0.15), (0.40, 0.17)], "t0": T(1.9), "t1": T(2.4), "tipo": "passe", "n": 2},
                {"pts": [(0.40, 0.17), (0.545, 0.0)], "t0": T(3.0), "t1": T(3.4), "tipo": "remate"}],
         destaques=[("samu", T(1.2), T(2.4)), ("veiga", T(2.4), 5.2)])

    # 3. 78': Froholdt -> Borja Sainz (suplente), remate cruzado do lado direito (vista do ataque)
    pos = {"franca": (0.5, 0.03), "soares": (0.26, 0.11), "pacheco": (0.42, 0.09), "moreira": (0.58, 0.10),
           "romao": (0.72, 0.13), "ferreira": (0.44, 0.22), "borges": (0.60, 0.21), "vinicius": (0.26, 0.30),
           "dje": (0.50, 0.30), "brenner": (0.74, 0.28), "paciencia": (0.50, 0.44), "samu": (0.48, 0.13),
           "veiga": (0.36, 0.22), "gomes": (0.20, 0.15), "rosario": (0.50, 0.38), "zaidu": (0.12, 0.32),
           "martim": (0.88, 0.34), "kiwior": (0.40, 0.50), "bednarek": (0.60, 0.50)}
    mov = {"froholdt": vai((0.64, 0.30), (0.64, 0.26), T(1.8), T(2.5), 99),
           "pepe": vai((0.86, 0.26), (0.82, 0.17), T(2.4), T(3.3), 99),
           "franca": [(0, 0.5, 0.03), (T(3.8), 0.52, 0.03), (T(4.1), 0.47, 0.03), (99, 0.47, 0.03)]}
    bola = [(0, 0.64, 0.30), (T(2.6), 0.64, 0.26), (T(3.3), 0.82, 0.17), (T(3.6), 0.82, 0.17), (T(4.05), 0.455, 0.0)]
    cena(5.9, "78' · O suplente|faz o 2-0", 3, jogadores(pos, mov, mostrar={"pepe", "froholdt"}, subs=True),
         vista="cheio_ataque", placar="0–1", minuto="78'", golo=(T(4.1), "0–2", "Borja Sainz"), bola=bola,
         sobreposicao=cartao_sainz,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "remate cruzado", "estilo": "coral",
                  "t0": T(4.0), "t1": 5.9},
                 {"tipo": "cone", "de": (0.82, 0.17), "t0": T(3.4), "t1": T(4.2)}],
         setas=[{"pts": [(0.64, 0.26), (0.82, 0.17)], "t0": T(2.6), "t1": T(3.3), "tipo": "passe", "n": 1},
                {"pts": [(0.82, 0.17), (0.455, 0.0)], "t0": T(3.6), "t1": T(4.05), "tipo": "remate"}],
         destaques=[("pepe", T(3.2), 5.9)])

    # 4. a resposta do Petit: Jacó e Torrão entram (campo inteiro)
    mov = {"paciencia": [(0, 1.08, 0.48), (T(1.4), 1.08, 0.48), (T(2.6), 0.50, 0.48), (99, 0.50, 0.48)],
           "brenner": [(0, 1.08, 0.37), (T(1.8), 1.08, 0.37), (T(2.9), 0.80, 0.37), (99, 0.80, 0.37)]}
    cena(5.4, "A resposta|do Petit", 4, jogadores(None, mov, mostrar={"paciencia", "brenner"}, subs=True),
         vista="cheio", placar="0–2", minuto="78'", sobreposicao=cartao_petit,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Guarda estes dois nomes", "estilo": "coral",
                  "t0": T(3.3), "t1": 5.4}],
         destaques=[("paciencia", T(2.6), 5.4), ("brenner", T(2.9), 5.4)])

    # 5. 85': Porto com 10 (Giménez fora do campo); Djé serve, Jacó reduz (vista da defesa do Porto)
    pos = {"costa": (0.5, 0.97), "zaidu": (0.20, 0.86), "kiwior": (0.40, 0.90), "bednarek": (0.58, 0.90),
           "martim": (0.78, 0.86), "rosario": (0.50, 0.80), "veiga": (0.34, 0.76), "froholdt": (0.66, 0.76),
           "pepe": (0.24, 0.62), "gomes": (0.80, 0.64), "romao": (0.82, 0.70), "soares": (0.16, 0.66),
           "ferreira": (0.44, 0.66), "borges": (0.60, 0.70), "vinicius": (0.26, 0.82), "brenner": (0.72, 0.84),
           "pacheco": (0.40, 0.50), "moreira": (0.60, 0.50), "franca": (0.5, 0.10)}
    mov = {"dje": vai((0.60, 0.74), (0.62, 0.80), T(4.6), T(5.3), 99),
           "paciencia": vai((0.52, 0.80), (0.47, 0.885), T(5.0), T(5.9), 99),
           "costa": [(0, 0.5, 0.97), (T(6.0), 0.5, 0.97), (T(6.3), 0.56, 0.975), (99, 0.56, 0.975)]}
    bola = [(0, 0.60, 0.74), (T(4.6), 0.60, 0.74), (T(5.3), 0.62, 0.80), (T(5.5), 0.62, 0.80), (T(5.95), 0.47, 0.885),
            (T(6.0), 0.47, 0.885), (T(6.3), 0.455, 1.0)]
    cena(7.4, "85' · Com dez|em campo", 5,
         jogadores(pos, mov, mostrar={"dje", "paciencia"}, subs=True, fora={"samu"}), vista="cheio_defesa",
         placar="0–2", minuto="85'", golo=(T(6.35), "1–2", "Léo Jacó"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "5/5 substituições feitas", "estilo": "escuro",
                  "t0": T(1.7), "t1": T(4.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Giménez fora do campo · 10 vs 11", "estilo": "coral",
                  "t0": T(3.5), "t1": T(5.6)},
                 {"tipo": "cone", "de": (0.47, 0.885), "t0": T(5.9), "t1": T(6.4)}],
         setas=[{"pts": [(0.62, 0.80), (0.47, 0.885)], "t0": T(5.5), "t1": T(5.95), "tipo": "passe", "n": 1},
                {"pts": [(0.47, 0.885), (0.455, 1.0)], "t0": T(6.0), "t1": T(6.3), "tipo": "remate"}],
         destaques=[("dje", T(4.8), T(5.6)), ("paciencia", T(5.7), 7.4)])

    # 6. 90+8': último canto, cabeça de Torrão ao meio da baliza (vista da defesa do Porto)
    pos = {"costa": (0.5, 0.97), "zaidu": (0.34, 0.92), "kiwior": (0.44, 0.90), "bednarek": (0.56, 0.91),
           "martim": (0.64, 0.93), "rosario": (0.50, 0.86), "veiga": (0.38, 0.84), "froholdt": (0.62, 0.85),
           "pepe": (0.40, 0.70), "gomes": (0.70, 0.78), "pacheco": (0.42, 0.88), "moreira": (0.58, 0.87),
           "dje": (0.66, 0.89), "ferreira": (0.36, 0.89), "vinicius": (0.30, 0.82), "paciencia": (0.46, 0.84),
           "romao": (0.60, 0.70), "soares": (0.20, 0.72), "franca": (0.5, 0.40)}
    mov = {"borges": [(0, 0.99, 0.995), (99, 0.99, 0.995)],
           "brenner": vai((0.56, 0.84), (0.50, 0.93), T(1.6), T(2.4), 99),
           "costa": [(0, 0.5, 0.97), (T(2.5), 0.5, 0.97), (T(2.8), 0.46, 0.975), (99, 0.46, 0.975)]}
    bola = [(0, 0.98, 0.99), (T(1.5), 0.98, 0.99), (T(2.35), 0.50, 0.93), (T(2.5), 0.50, 0.93), (T(2.8), 0.50, 1.0)]
    cena(7.1, "90+8' · O último|canto", 6,
         jogadores(pos, mov, mostrar={"brenner"}, subs=True, fora={"samu"}), vista="cheio_defesa",
         placar="1–2", minuto="90+8'", golo=(T(2.85), "2–2", "Welinton Torrão"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "2 golos · 2 suplentes", "estilo": "coral",
                  "t0": T(4.3), "t1": 7.1}],
         setas=[{"pts": [(0.98, 0.99), (0.50, 0.93)], "t0": T(1.5), "t1": T(2.35), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.93), (0.50, 1.0)], "t0": T(2.5), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("brenner", T(2.2), 7.1)])

    # 7. os números
    cena(6.9, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="2–2",
         minuto="FIM", sobreposicao=numeros)

    # 8. partilha (fecho)
    c = cena(7.4, "Partilha com o teu|amigo portista", 8, jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = 7.0
    return v, cenas
