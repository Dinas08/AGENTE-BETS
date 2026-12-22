"""Porto 3-2 Estrela (Liga Portugal, 14.ª jornada, Dragão, domingo 13 dez 2026, 20h30). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py).

Fontes (verificadas a 13 dez 2026, à noite):
- ESPN (summary 401885369): 1-1 ao intervalo; 30' Kevin Höög Jansson (pé esquerdo, centro da área, canto inferior
  esquerdo, assist. Alisson Souza); 39' Froholdt (cabeça, centro da área); 48' Froholdt (pé direito, muito perto,
  assist. Pepê); 67' Stoica (pé direito, lado esquerdo da área, assist. Jansson); 85' Samu (pé esquerdo, centro da
  área, ao meio da baliza, assist. Borja Sainz). Substituições Porto: 63' Gomes (Pietuszewski) e Samu (André Silva),
  74' Fofana (Veiga) e Borja Sainz (Pepê), 80' Zaidu (Martim Fernandes). Estrela: 77' Beni Souza (Mincarelli) e
  Rafa Soares (Stoica), 87' Moustier (Zvonarek) e Doué (Alisson Souza), 90' Poniewas (Luan Patrick).
  Estatísticas: remates 20-9, à baliza 7-3, posse 64,8%-35,2%, cantos 7-2, defesas Costa 1 / Linck 4.
  Onzes e números das camisolas do ESPN (o número do Beni Souza não vem no ESPN: ilustração).
- diadejogo.pt (crónica): mesmos golos e minutos; Porto líder invicto com 40 pontos (13 vitórias, 1 empate em 14
  jogos), Estrela 14.º com 14 pontos; o Estrela aproveitou os dois lances em que chegou à área com perigo; Kevin
  Jansson o melhor do Estrela (golo, assistência e um bloqueio). DN: mesma sequência de golos e classificação
  (Benfica 2.º com 34 pontos). A pesquisa (zerozero, via resumo) dá Froholdt como melhor em campo.
- Divergência: a Gazeta Esportiva põe o golo de Stoica aos 22' da 2.ª parte e chama "Hoog" ao primeiro marcador;
  sigo a maioria (67' e Jansson).
- Polémica do VAR (Farioli: "é muito difícil competir assim"; lance revisto aos 53') só numa fonte: NÃO uso.
- Agente Claudio: o modelo dava vitória ao Porto (82%) e acertou. Sem dica no canal para este jogo.
Cores: Porto azul; Estrela a creme (equipamento não usado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (35, 85, 175)

FALAS = [
    ("Vinte remates contra nove, mas o Estrela marcou dois golos em três remates à baliza. Como?",
     "20 remates contra 9, mas o Estrela marcou 2 golos em 3 remates à baliza. Como?"),
    ("O Porto, líder invicto, com treze vitórias e um empate, contra o décimo quarto classificado. Tudo para "
     "correr bem.",
     "O Porto, líder invicto, com 13 vitórias e 1 empate, contra o 14.º classificado. Tudo para correr bem."),
    ("Aos trinta minutos, o Alisson Souza serve o Iânsson, que remata de pé esquerdo, de dentro da área. "
     "Zero a um.",
     "Aos 30', o Alisson Souza serve o Jansson, que remata de pé esquerdo, de dentro da área. 0-1."),
    ("Mas o Fróholt responde. Aos trinta e nove cabeceia e empata. Aos quarenta e oito, o Pepê serve e ele marca "
     "de muito perto. Dois a um.",
     "Mas o Froholdt responde. Aos 39' cabeceia e empata. Aos 48', o Pepê serve e ele marca de muito perto. 2-1."),
    ("Aos sessenta e sete, o Iânsson assiste e o Stóica, de pé direito, empata outra vez. Dois a dois.",
     "Aos 67', o Jansson assiste e o Stoica, de pé direito, empata outra vez. 2-2."),
    ("Do banco, entram o Samu e o Borja Sainz. Aos oitenta e cinco, o Sainz serve e o Samu remata de pé esquerdo, "
     "ao meio da baliza. Três a dois.",
     "Do banco, entram o Samu e o Borja Sainz. Aos 85', o Sainz serve e o Samu remata de pé esquerdo, ao meio da "
     "baliza. 3-2."),
    ("Vinte remates contra nove, sete à baliza contra três, e sessenta e cinco por cento da bola. O Agente "
     "Claudio dava ao Porto oitenta e dois por cento, e acertou.",
     "20 remates contra 9, 7 à baliza contra 3, e 65% da bola. O Agente Claudio dava ao Porto 82%, e acertou."),
    ("Partilha com o teu amigo portista que jurava que isto era um passeio no Dragão. As previsões do Agente "
     "Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo portista que jurava que isto era um passeio no Dragão. As previsões do Agente "
     "Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.25, 6.57, 6.29, 7.62, 5.58, 7.95, 9.04, 8.33]

# ------------------------------------------------------------------ onzes (Porto "a" ataca para cima)
POR = {"costa": ("Diogo Costa", 99, (0.50, 0.95)), "martim": ("Martim Fernandes", 52, (0.15, 0.80)),
       "kiwior": ("Kiwior", 4, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "acosta": ("Alberto Costa", 20, (0.85, 0.80)), "varela": ("Varela", 22, (0.50, 0.70)),
       "veiga": ("Gabri Veiga", 10, (0.34, 0.62)), "froholdt": ("Froholdt", 8, (0.66, 0.62)),
       "pietu": ("Pietuszewski", 77, (0.20, 0.47)), "silva": ("André Silva", 19, (0.50, 0.44)),
       "pepe": ("Pepê", 11, (0.80, 0.47))}
EST = {"linck": ("Linck", 24, (0.50, 0.05)), "mincarelli": ("Mincarelli", 3, (0.15, 0.18)),
       "schappo": ("Schappo", 4, (0.38, 0.15)), "lekovic": ("Lekovic", 5, (0.62, 0.15)),
       "luan": ("Luan Patrick", 30, (0.85, 0.18)), "jordan": ("Joan Jordán", 19, (0.40, 0.29)),
       "jansson": ("Jansson", 6, (0.60, 0.29)), "stoica": ("Stoica", 10, (0.22, 0.37)),
       "zvonarek": ("Zvonarek", 14, (0.50, 0.38)), "alisson": ("Alisson Souza", 80, (0.78, 0.37)),
       "antonetti": ("Antonetti", 37, (0.50, 0.48))}
# depois das substituições
SUBS = {"pietu": ("William Gomes", 7), "silva": ("Samu", 9), "pepe": ("Borja Sainz", 17), "veiga": ("Fofana", 42),
        "martim": ("Zaidu", 12), "stoica": ("Rafa Soares", 55), "mincarelli": ("Beni Souza", 93),
        "zvonarek": ("Moustier", 28), "alisson": ("Doué", 39), "luan": ("Poniewas", 72)}
SUBS_63 = ("pietu", "silva")
SUBS_74 = SUBS_63 + ("pepe", "veiga")
SUBS_85 = SUBS_74 + ("martim", "stoica", "mincarelli")


def jogadores(pos=None, mov=None, mostrar=(), subs=(), fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", EST)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if jid in subs and jid in SUBS:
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
    pilula(d, W / 2, 760, "20 REMATES · 9", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "ESTRELA: 3 À BALIZA", f1, "coral", int(255 * k))
    k = suave((t - T(3.7)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2 GOLOS", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.7)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_samu(v, q, t):
    cartao(q, 210, 1080, "Samu", "Entrou aos 63'", "9", AZUL_FCP, suave((t - T(0.3)) / 0.25) * suave((T(2.6) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Porto", "Estrela", 20, 9, AZUL_FCP, suave((t - T(0.3)) / 0.3), rotulo="Remates")
    barra(q, 860, "Porto", "Estrela", 7, 3, AZUL_FCP, suave((t - T(1.7)) / 0.3), rotulo="À baliza")
    barra(q, 1080, "Porto", "Estrela", 65, 35, AZUL_FCP, suave((t - T(3.5)) / 0.3), suf="%", rotulo="Posse")
    k = suave((t - T(6.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1290, "AGENTE: 82% PORTO · ACERTOU", fonte(PRETO, 40), "coral", int(255 * k))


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
    k = suave((t - T(3.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "PASSEIO · 0'", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "SUSTO · 67'", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(5.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Porto", "Estrela", abrev=("FCP", "EST"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Dia de Jogo, DN e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(6.0, "Vinte remates|e perdia?", 0, jogadores(), vista="cheio", placar="3–2", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.7

    # 1. contexto
    cena(7.0, "O contexto|do jogo", 1, jogadores(mostrar={"silva"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "1.º · invicto · 13V 1E", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Estrela · 14.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(1.0), "t1": 7.0},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Porto · 4-3-3 · Farioli", "estilo": "escuro",
                  "t0": T(0.3), "t1": 7.0},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Tudo para correr bem", "estilo": "coral",
                  "t0": T(4.6), "t1": 7.0}])

    # 2. 30': Estrela marca (vista da defesa do Porto; Estrela ataca para baixo)
    pos = {"costa": (0.5, 0.97), "martim": (0.18, 0.88), "kiwior": (0.40, 0.91), "bednarek": (0.60, 0.91),
           "acosta": (0.80, 0.88), "varela": (0.50, 0.78), "veiga": (0.36, 0.70), "froholdt": (0.64, 0.70),
           "pietu": (0.24, 0.56), "silva": (0.50, 0.52), "pepe": (0.76, 0.56),
           "linck": (0.5, 0.20), "mincarelli": (0.16, 0.46), "schappo": (0.40, 0.42), "lekovic": (0.60, 0.42),
           "luan": (0.84, 0.46), "jordan": (0.42, 0.58), "zvonarek": (0.54, 0.66), "stoica": (0.28, 0.66),
           "antonetti": (0.52, 0.76), "alisson": (0.80, 0.74), "jansson": (0.60, 0.74)}
    mov = {"alisson": vai((0.82, 0.70), (0.78, 0.77), T(0.8), T(1.6), 99),
           "jansson": vai((0.58, 0.68), (0.55, 0.80), T(1.6), T(2.6), 99),
           "costa": [(0, 0.5, 0.97), (T(4.4), 0.5, 0.97), (T(4.7), 0.45, 0.975), (99, 0.45, 0.975)]}
    bola = [(0, 0.82, 0.70), (T(0.8), 0.82, 0.70), (T(1.6), 0.78, 0.77), (T(1.8), 0.78, 0.77), (T(2.6), 0.55, 0.80),
            (T(3.6), 0.55, 0.80), (T(4.3), 0.455, 1.0)]
    cena(6.7, "30' · O Estrela|chega e marca", 2, jogadores(pos, mov, mostrar={"alisson", "jansson"}),
         vista="cheio_defesa", placar="0–0", minuto="30'", golo=(T(4.4), "0–1", "Jansson"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.55, 0.80), "t0": T(3.4), "t1": T(4.4)}],
         setas=[{"pts": [(0.78, 0.77), (0.55, 0.80)], "t0": T(1.8), "t1": T(2.6), "tipo": "passe", "n": 1},
                {"pts": [(0.55, 0.80), (0.455, 1.0)], "t0": T(3.7), "t1": T(4.3), "tipo": "remate"}],
         destaques=[("alisson", T(0.8), T(1.9)), ("jansson", T(1.9), 6.7)])

    # 3. 39' e 48': Froholdt duas vezes (vista do ataque do Porto)
    pos = {"costa": (0.5, 0.97), "martim": (0.18, 0.88), "kiwior": (0.40, 0.91), "bednarek": (0.60, 0.91),
           "acosta": (0.80, 0.88), "varela": (0.50, 0.70), "veiga": (0.34, 0.30), "froholdt": (0.62, 0.30),
           "pietu": (0.20, 0.16), "silva": (0.46, 0.14), "pepe": (0.80, 0.18),
           "linck": (0.5, 0.03), "mincarelli": (0.22, 0.12), "schappo": (0.42, 0.08), "lekovic": (0.58, 0.09),
           "luan": (0.78, 0.12), "jordan": (0.44, 0.22), "zvonarek": (0.54, 0.24), "stoica": (0.26, 0.26),
           "antonetti": (0.50, 0.40), "alisson": (0.74, 0.28), "jansson": (0.62, 0.38)}
    mov = {"froholdt": vai((0.62, 0.30), (0.52, 0.10), T(4.2), T(5.2), 99),
           "pepe": vai((0.82, 0.22), (0.78, 0.14), T(3.8), T(4.5), 99),
           "linck": [(0, 0.5, 0.03), (T(5.8), 0.5, 0.03), (T(6.1), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.80, 0.18), (T(3.8), 0.78, 0.14), (T(4.5), 0.78, 0.14), (T(5.2), 0.52, 0.10), (T(5.4), 0.52, 0.10),
            (T(5.85), 0.54, 0.0)]
    cena(8.1, "39' e 48' · Froholdt|duas vezes", 3, jogadores(pos, mov, mostrar={"froholdt", "pepe"}),
         vista="cheio_ataque", placar="0–1", minuto="48'", golo=(T(5.9), "2–1", "Froholdt"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "39' · de cabeça · 1-1", "estilo": "coral",
                  "t0": T(1.9), "t1": T(3.6)},
                 {"tipo": "cone", "de": (0.52, 0.10), "t0": T(5.2), "t1": T(5.9)}],
         setas=[{"pts": [(0.78, 0.14), (0.52, 0.10)], "t0": T(4.5), "t1": T(5.2), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.10), (0.54, 0.0)], "t0": T(5.4), "t1": T(5.85), "tipo": "remate"}],
         destaques=[("froholdt", T(0.4), T(3.4)), ("pepe", T(4.0), T(5.0)), ("froholdt", T(5.0), 8.1)])

    # 4. 67': Jansson assiste, Stoica empata (vista da defesa do Porto)
    pos = {"costa": (0.5, 0.97), "martim": (0.18, 0.88), "kiwior": (0.40, 0.91), "bednarek": (0.60, 0.91),
           "acosta": (0.80, 0.88), "varela": (0.50, 0.80), "veiga": (0.36, 0.66), "froholdt": (0.64, 0.66),
           "pietu": (0.24, 0.52), "silva": (0.50, 0.50), "pepe": (0.76, 0.52),
           "linck": (0.5, 0.20), "mincarelli": (0.16, 0.46), "schappo": (0.40, 0.42), "lekovic": (0.60, 0.42),
           "luan": (0.84, 0.46), "jordan": (0.44, 0.62), "zvonarek": (0.56, 0.66), "stoica": (0.22, 0.70),
           "antonetti": (0.50, 0.74), "alisson": (0.80, 0.68), "jansson": (0.50, 0.78)}
    mov = {"jansson": vai((0.50, 0.78), (0.46, 0.80), T(0.5), T(1.0), 99),
           "stoica": vai((0.22, 0.70), (0.28, 0.82), T(1.0), T(2.4), 99),
           "costa": [(0, 0.5, 0.97), (T(3.6), 0.5, 0.97), (T(3.9), 0.57, 0.975), (99, 0.57, 0.975)]}
    bola = [(0, 0.50, 0.78), (T(0.9), 0.46, 0.80), (T(1.2), 0.46, 0.80), (T(2.4), 0.28, 0.82), (T(3.0), 0.28, 0.82),
            (T(3.5), 0.545, 1.0)]
    cena(6.0, "67' · O Estrela|empata outra vez", 4,
         jogadores(pos, mov, mostrar={"jansson", "stoica"}, subs=SUBS_63), vista="cheio_defesa",
         placar="2–1", minuto="67'", golo=(T(3.55), "2–2", "Stoica"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.28, 0.82), "t0": T(2.8), "t1": T(3.6)}],
         setas=[{"pts": [(0.46, 0.80), (0.28, 0.82)], "t0": T(1.2), "t1": T(2.4), "tipo": "passe", "n": 1},
                {"pts": [(0.28, 0.82), (0.545, 1.0)], "t0": T(3.0), "t1": T(3.5), "tipo": "remate"}],
         destaques=[("jansson", T(0.5), T(1.8)), ("stoica", T(1.8), 6.0)])

    # 5. 85': Sainz serve, Samu marca (vista do ataque do Porto)
    pos = {"costa": (0.5, 0.97), "martim": (0.18, 0.88), "kiwior": (0.40, 0.91), "bednarek": (0.60, 0.91),
           "acosta": (0.80, 0.88), "varela": (0.50, 0.70), "veiga": (0.36, 0.32), "froholdt": (0.62, 0.32),
           "pietu": (0.22, 0.16), "silva": (0.48, 0.20), "pepe": (0.80, 0.20),
           "linck": (0.5, 0.03), "mincarelli": (0.22, 0.10), "schappo": (0.42, 0.07), "lekovic": (0.58, 0.07),
           "luan": (0.78, 0.10), "jordan": (0.44, 0.20), "zvonarek": (0.54, 0.22), "stoica": (0.28, 0.24),
           "antonetti": (0.50, 0.40), "alisson": (0.72, 0.26), "jansson": (0.62, 0.36)}
    mov = {"pepe": vai((0.80, 0.30), (0.76, 0.16), T(2.6), T(3.4), 99),
           "silva": vai((0.50, 0.30), (0.50, 0.11), T(3.2), T(4.3), 99),
           "linck": [(0, 0.5, 0.03), (T(5.2), 0.5, 0.03), (T(5.5), 0.45, 0.03), (99, 0.45, 0.03)]}
    bola = [(0, 0.80, 0.30), (T(2.6), 0.80, 0.30), (T(3.4), 0.76, 0.16), (T(3.8), 0.76, 0.16), (T(4.5), 0.50, 0.11),
            (T(4.8), 0.50, 0.11), (T(5.25), 0.50, 0.0)]
    cena(8.4, "85' · O banco|decide", 5,
         jogadores(pos, mov, mostrar={"silva", "pepe"}, subs=SUBS_85), vista="cheio_ataque", placar="2–2",
         minuto="85'", golo=(T(5.3), "3–2", "Samu"), bola=bola, sobreposicao=cartao_samu,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "ao meio da baliza", "estilo": "coral",
                  "t0": T(5.9), "t1": 8.4},
                 {"tipo": "cone", "de": (0.50, 0.11), "t0": T(4.6), "t1": T(5.3)}],
         setas=[{"pts": [(0.76, 0.16), (0.50, 0.11)], "t0": T(3.8), "t1": T(4.5), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.11), (0.50, 0.0)], "t0": T(4.8), "t1": T(5.25), "tipo": "remate"}],
         destaques=[("pepe", T(3.0), T(4.0)), ("silva", T(4.0), 8.4)])

    # 6. os números
    cena(9.4, "Os números que|ninguém te mostrou", 6, jogadores(subs=SUBS_85), vista="cheio", placar="3–2",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(8.6, "Partilha com o teu|amigo portista", 7, jogadores(subs=SUBS_85), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.2
    return v, cenas


TIPO = "jogo"
TEMA = "Porto 3-2 Estrela: 20 remates, 2-2 aos 67 minutos e o golo da vitória aos 85"
MATCH_ID = "20261213-P1-porto-estrela"
HORA = "12:30"
POSTS = {
    "tiktok": "20 remates contra 9… e o Estrela marcou 2 golos em 3 à baliza 👀 Como o Porto virou isto? "
              "#futebol #agenteclaudio #fcporto #ligaportugal #futeboltiktok",
    "instagram": "Porto 3-2 Estrela: Jansson abriu aos 30', o Froholdt virou com dois golos (39' e 48'), o Stoica "
                 "empatou aos 67' e o Samu, que entrou do banco, decidiu aos 85'. O Porto teve 20 remates, 7 à baliza "
                 "e 65% da bola. O Agente Claudio dava 82% ao Porto e acertou 🤖 #fcporto #ligaportugal "
                 "#agenteclaudio #futebol +18",
    "youtube": {"titulo": "Porto 3-2 Estrela: 20 remates e o golo aos 85' #shorts",
                "descricao": "O Porto esteve a perder e a empatar em casa antes do golo do Samu aos 85'. Os lances no "
                             "quadro tático e os números do jogo.\n#fcporto #ligaportugal #futebol #shorts"},
    "x": "Porto 3-2 Estrela: 20 remates contra 9, mas o Estrela marcou 2 em 3 à baliza. Froholdt bisou e o Samu "
         "decidiu aos 85'. #FCPorto #LigaPortugal",
}


def _bola_e_relogio(d, caixa):
    """Desenho: um relógio a marcar 67' com uma bola ao lado."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=CREME, outline=CORAL, width=10)
    d.line((cx, cy, cx, cy - 110), fill=FUNDO, width=12)
    d.line((cx, cy, cx + 80, cy + 30), fill=FUNDO, width=12)
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=CORAL)


MEMES = [
    {"modelo": "expectativa", "esq": "O Estrela a chegar ao Dragão", "dir": "O Estrela aos 67 minutos",
     "desenho_esq": "placar:0–3", "desenho_dir": "placar:2–2",
     "baixo": "Faltava só o Samu sair do banco",
     "fala": "Passeio? Só se for de montanha-russa.",
     "legenda": "Expectativa vs realidade no Dragão 😅🤖 Porto 3-2 Estrela explicado no vídeo. "
                "#fcporto #ligaportugal #agenteclaudio #futebol +18"},
    {"modelo": "reacao", "topo": "20 remates, 65% da bola e 2-2 aos 67':", "desenho": "relogio:67",
     "baixo": "O Porto: «Calma, ainda tenho o banco»",
     "fala": "Remata mais, ganha mais. Ou quase.",
     "legenda": "Ter mais remates também dá trabalho 🤖⚽ #fcporto #ligaportugal #agenteclaudio +18"},
]
