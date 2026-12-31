"""Newcastle 2-2 Nottingham Forest (Premier League, St James' Park, 30 dez 2026). Formato v2.

Fontes (verificadas a 31 dez 2026):
- ESPN (summary 401879187): 10' Barnes (pé esquerdo, canto inferior esquerdo); 20' Barnes (cabeça, canto inferior
  direito, assist. Thiaw após lance de bola parada); 49' Delap (pé direito, centro da área); 62' Gibbs-White (pé
  esquerdo, centro da área); 62' o Newcastle fez 3 substituições (Joelinton, Elanga, Bamba); 90+3' cartão vermelho
  a Dan Burn. Remates 12-22, à baliza 7-10, cantos 10-9, posse 50-50. Onzes e camisolas do ESPN.
- NUFC The Mag (crónica, 30/12): o Newcastle dominou a 1.ª parte e o Forest a 2.ª; o 2-2 nasce de um cabeceamento
  desviado do Burn que sobra para o Gibbs-White; Burn viu amarelo por falta sobre o Yates e o VAR/revisão passou-o a
  vermelho aos 90+3'; confusão com dois lançamentos laterais. Mesmos números de remates (12-22, 7-10).
- Yahoo Sports (31/12): Jaissle: "We played a fantastic first half", "we were not efficient enough with our
  chances", sobre o Burn "It is a big loss"; Glasner: "I told the players to keep believing at half-time";
  antes do jogo Newcastle 10.º com 25 pontos, Forest 13.º com 18; o Newcastle perdeu 35 pontos a partir de posições
  de vitória desde o início de 2025-26, mais do que qualquer equipa.
- Divergências: quem deu o passe do 2-2 (fontes divergem entre a bola do Williams e o cabeceamento do Burn): a voz diz
  só "um cabeceamento do Burn que sobra para o Gibbs-White" (maioria); a descrição do lance do Burn ("violent
  conduct" no ESPN, "reckless/studs-up" na imprensa): a voz diz só "vermelho depois de revisão".
- Agente Claudio: sem cartão (a previsão do modelo para este jogo não está confirmada como acertada).
Cores: Newcastle a cinzento-azulado (equipamento não confirmado); Forest a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
CINZA = (120, 150, 195)

TIPO = "jogo"
TEMA = "Newcastle 2-2 Forest: 2-0 ao intervalo, 22 remates sofridos e vermelho no fim"
MATCH_ID = "20261230-E0-newcastle-nottmforest"
HORA = "12:30"
POSTS = {
    "tiktok": "2-0 aos 20 minutos. 2-2 aos 62. E ainda houve vermelho no fim 😳 O Newcastle voltou a deixar fugir "
              "pontos. #newcastle #nottinghamforest #premierleague #futebol #analisetatica",
    "instagram": "Newcastle 2-2 Forest: 2-0 aos 20' (Barnes bis), mas o Forest teve 22 remates contra 12 e empatou "
                 "aos 62'. No fim, vermelho ao Burn. Segundo o Yahoo, o Newcastle é a equipa que mais pontos "
                 "perdeu a ganhar desde o início de 2025-26 (35). Previsões do Agente Claudio no link da bio. 🤖⚽ "
                 "#newcastle #premierleague #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Newcastle 2-2 Forest: de 2-0 a dez em campo #shorts",
                "descricao": "2-0 aos 20', 22 remates do Forest e um vermelho no fim. O jogo explicado no quadro "
                             "tático.\nAnálise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #newcastle #premierleague"},
    "x": "Newcastle 2-2 Forest: 2-0 aos 20', 12 remates contra 22 e vermelho ao Burn no fim. O Newcastle já "
         "perdeu 35 pontos a ganhar esta época. +18 #NUFC #PremierLeague",
}


def desenho_bolso(d, caixa):
    """Dois golos no bolso... e um buraco por baixo."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 190, cy - 130, cx + 190, cy + 110), radius=40, fill=(30, 29, 27), outline=CORAL, width=6)
    d.text((cx, cy - 10), "2–0", font=fonte(PRETO, 120), fill=CREME, anchor="mm")
    d.ellipse((cx + 60, cy + 70, cx + 150, cy + 150), fill=FUNDO, outline=CORAL, width=5)
    d.text((cx + 105, cy + 110), "?", font=fonte(PRETO, 54), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Newcastle ao intervalo:", "desenho": desenho_bolso,
     "baixo": "Newcastle aos 62'", "fala": "Eu tinha dois golos no bolso. Alguém tem um buraco?",
     "legenda": "2-0 ao intervalo e 2-2 aos 62'. Estás a ver o jogo ou a fazer as contas? Diz-nos nos comentários 👇 "
                "#newcastle #nottinghamforest #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Newcastle ao intervalo", "dir": "Newcastle no fim",
     "desenho_esq": "placar:2–0", "desenho_dir": "placar:2–2", "baixo": "Dois golos de avanço, dez em campo e 22 remates contra.",
     "legenda": "Expectativa vs realidade em St James' Park: 22 remates do Forest contra 12 do Newcastle. "
                "#newcastle #premierleague #futebol +18"},
]

FALAS = [
    ("Dois a zero ao intervalo. E o Newcastle acabou com dez, depois de ver o Forest rematar vinte e duas vezes. Como?",
     "2-0 ao intervalo. E o Newcastle acabou com 10, depois de ver o Forest rematar 22 vezes. Como?"),
    ("O Newcastle, décimo, recebia o Forest, décimo terceiro, e já tinha perdido trinta e cinco pontos esta época "
     "a ganhar. Mais do que qualquer equipa.",
     "O Newcastle, 10.º, recebia o Forest, 13.º, e já tinha perdido 35 pontos esta época a ganhar. Mais do que "
     "qualquer equipa."),
    ("Aos dez minutos, o Barnes remata de pé esquerdo. Aos vinte, cabeceia, a passe do Tiau. Dois a zero.",
     "Aos 10', o Barnes remata de pé esquerdo. Aos 20', cabeceia, a passe do Thiaw. 2-0."),
    ("O Jaissle disse que a primeira parte foi fantástica. Só que o Glásner pediu aos seus que continuassem a "
     "acreditar.",
     "O Jaissle disse que a 1.ª parte foi fantástica. Só que o Glasner pediu aos seus que continuassem a acreditar."),
    ("Aos quarenta e nove, o Délap reduz. E aos sessenta e dois, logo depois de três trocas, um cabeceamento do "
     "Bérn sobra para o Gibs-Uáite. Dois a dois.",
     "Aos 49', o Delap reduz. E aos 62', logo depois de 3 trocas, um cabeceamento do Burn sobra para o "
     "Gibbs-White. 2-2."),
    ("E ainda havia mais. Aos noventa mais três, o Bérn faz falta sobre o Yates, e depois da revisão o amarelo "
     "passa a vermelho. O Jaissle disse que é uma grande perda.",
     "E ainda havia mais. Aos 90+3', o Burn faz falta sobre o Yates e, depois da revisão, o amarelo passa a "
     "vermelho. O Jaissle disse que é uma grande perda."),
    ("O Forest rematou vinte e duas vezes, dez à baliza. O Newcastle, doze, sete à baliza. O Agente Claudio "
     "diz: isto já é um padrão.",
     "O Forest rematou 22 vezes, 10 à baliza. O Newcastle, 12, 7 à baliza. O Agente Claudio diz: isto já é um "
     "padrão."),
    ("Partilha com o teu amigo adepto do Newcastle que ao intervalo já estava a fazer contas à Europa. As "
     "previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo adepto do Newcastle que ao intervalo já estava a fazer contas à Europa. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.46, 8.33, 5.75, 6.57, 8.44, 9.21, 7.29, 8.28]

# ------------------------------------------------------------------ onzes (Newcastle ataca para cima)
NEW = {"hornicek": ("Horníček", 21, (0.50, 0.95)), "burn": ("Burn", 33, (0.36, 0.84)),
       "thiaw": ("Thiaw", 12, (0.64, 0.84)), "hall": ("Hall", 3, (0.14, 0.78)), "miley": ("Miley", 67, (0.86, 0.78)),
       "ramsey": ("Ramsey", 41, (0.38, 0.66)), "gonzalez": ("N. González", 6, (0.62, 0.66)),
       "barnes": ("Barnes", 11, (0.22, 0.50)), "willock": ("Willock", 28, (0.50, 0.50)),
       "murphy": ("Murphy", 23, (0.78, 0.50)), "pardo": ("Fernandez-Pardo", 20, (0.50, 0.40))}
FOR = {"sels": ("Sels", 26, (0.50, 0.05)), "milenkovic": ("Milenkovic", 31, (0.50, 0.14)),
       "murillo": ("Murillo", 5, (0.30, 0.15)), "cunha": ("Cunha", 23, (0.70, 0.15)),
       "netz": ("Netz", 25, (0.12, 0.28)), "williams": ("N. Williams", 3, (0.88, 0.28)),
       "sangare": ("Sangaré", 6, (0.40, 0.28)), "mcatee": ("McAtee", 24, (0.60, 0.28)),
       "gibbs": ("Gibbs-White", 10, (0.38, 0.38)), "ndoye": ("Ndoye", 14, (0.62, 0.38)),
       "delap": ("Delap", 19, (0.50, 0.46))}
# depois das substituições (17'-81')
SUBS = {"ndoye": ("Igor Jesus", 11), "sangare": ("Schlager", 21), "netz": ("Aina", 34), "mcatee": ("Yates", 22),
        "murphy": ("Elanga", 19), "willock": ("Joelinton", 7), "ramsey": ("Bamba", 8), "pardo": ("Osula", 10),
        "barnes": ("Botman", 4)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", NEW), ("b", FOR)):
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


def D(i):
    return REF_VOZ[i] + 0.4


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "2–0 AO INTERVALO", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.5)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "2–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1120, "E ACABOU COM DEZ", f1, "coral", int(255 * k))
    k = suave((t - T(4.7)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1270, "22 REMATES CONTRA", f1, "escuro", int(255 * k))
    k = suave((t - T(5.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1400, "COMO?", f1, "coral", int(255 * k))


def cartao_barnes(v, q, t):
    cartao(q, 210, 1080, "Harvey Barnes", "Dois golos aos 10' e 20'", "11", CINZA,
           suave((t - T(0.9)) / 0.25) * suave((T(5.4) - t) / 0.25))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Newcastle", "Forest", 12, 22, CINZA, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Newcastle", "Forest", 7, 10, CINZA, suave((t - T(2.4)) / 0.3), rotulo="À baliza")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "35 PONTOS PERDIDOS A GANHAR", fonte(PRETO, 42), "coral", int(255 * k))
        pilula(q.d, W / 2, 1180, "MAIS DO QUE QUALQUER EQUIPA", fonte(SANS_B, 36), "escuro", int(255 * k))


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
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 985, "45' · CONTAS À EUROPA", fonte(PRETO, 46), "creme", int(255 * k))
        pilula(d, W / 2, 1075, "62' · 2–2", fonte(PRETO, 40), "coral", int(255 * k))
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Newcastle", "Forest", abrev=("NEW", "NFO"), cor_a=CINZA, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, NUFC The Mag, Yahoo Sports e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(i, titulo, jog, **kw):
        voz, leg = FALAS[i]
        golos = kw.pop("golos", None)
        c = CenaV2(D(i), titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        if golos:
            c.golos = golos
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(0, "Dois golos de avanço|e acabou com dez", jogadores(subs=True), vista="cheio", placar="2–2",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    # 1. contexto
    cena(1, "O contexto|do jogo", jogadores(mostrar={"barnes", "delap"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Newcastle · 10.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(3.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Forest · 13.º · 3-4-2-1", "estilo": "escuro",
                  "t0": T(1.8), "t1": D(1)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "35 pontos perdidos a ganhar", "estilo": "coral",
                  "t0": T(3.6), "t1": D(1)}])

    # 2. 10' e 20': Barnes duas vezes (vista do ataque)
    pos = {"sels": (0.5, 0.03), "milenkovic": (0.50, 0.10), "murillo": (0.32, 0.12), "cunha": (0.68, 0.12),
           "netz": (0.14, 0.20), "williams": (0.86, 0.20), "sangare": (0.42, 0.22), "mcatee": (0.58, 0.22),
           "gibbs": (0.40, 0.30), "ndoye": (0.62, 0.30), "delap": (0.50, 0.36),
           "barnes": (0.30, 0.16), "willock": (0.52, 0.18), "murphy": (0.76, 0.22), "pardo": (0.58, 0.14),
           "ramsey": (0.36, 0.34), "gonzalez": (0.64, 0.34), "hall": (0.14, 0.46), "miley": (0.86, 0.46),
           "burn": (0.38, 0.54), "thiaw": (0.60, 0.20), "hornicek": (0.5, 0.74)}
    mov = {"barnes": vai((0.22, 0.28), (0.40, 0.14), T(0.3), T(1.2), 99),
           "thiaw": vai((0.62, 0.40), (0.60, 0.20), T(3.0), T(3.8), 99),
           "sels": [(0, 0.5, 0.03), (T(1.5), 0.5, 0.03), (T(1.8), 0.56, 0.03), (T(4.6), 0.56, 0.03),
                    (T(4.9), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.30, 0.30), (T(0.3), 0.30, 0.30), (T(1.2), 0.40, 0.14), (T(1.5), 0.40, 0.14), (T(1.8), 0.44, 0.0),
            (T(2.4), 0.88, 0.22), (T(3.0), 0.88, 0.22), (T(3.8), 0.60, 0.20), (T(4.2), 0.46, 0.10),
            (T(4.8), 0.55, 0.0)]
    cena(2, "10' e 20' · O Barnes|faz o bis", jogadores(pos, mov, mostrar={"barnes", "thiaw"}),
         vista="cheio_ataque", placar="0–0", minuto="10'",
         golos=[(T(1.9), "1–0", "Barnes"), (T(4.9), "2–0", "Barnes")], bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.74, "y": 0.10, "texto": "cabeça", "estilo": "coral", "t0": T(4.0),
                  "t1": D(2)}],
         setas=[{"pts": [(0.30, 0.30), (0.40, 0.14)], "t0": T(0.3), "t1": T(1.2), "tipo": "passe", "n": 1},
                {"pts": [(0.40, 0.14), (0.44, 0.0)], "t0": T(1.5), "t1": T(1.8), "tipo": "remate"},
                {"pts": [(0.60, 0.20), (0.46, 0.10)], "t0": T(3.8), "t1": T(4.3), "tipo": "passe", "n": 2},
                {"pts": [(0.46, 0.10), (0.55, 0.0)], "t0": T(4.4), "t1": T(4.8), "tipo": "remate"}],
         destaques=[("barnes", T(0.6), T(2.6)), ("thiaw", T(3.2), D(2))], sobreposicao=cartao_barnes)

    # 3. intervalo: os dois treinadores
    cena(3, "O intervalo|e o recado", jogadores(mostrar={"delap"}), vista="cheio", placar="2–0", minuto="45'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Jaissle: «primeira parte fantástica»",
                  "estilo": "escuro", "t0": T(0.3), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Glasner: «continuem a acreditar»",
                  "estilo": "coral", "t0": T(3.2), "t1": D(3)}])

    # 4. 49' e 62': Delap e Gibbs-White (vista da defesa do Newcastle)
    pos = {"hornicek": (0.5, 0.97), "burn": (0.40, 0.90), "thiaw": (0.60, 0.90), "hall": (0.18, 0.84),
           "miley": (0.82, 0.84), "ramsey": (0.40, 0.76), "gonzalez": (0.60, 0.76), "barnes": (0.26, 0.64),
           "willock": (0.50, 0.66), "murphy": (0.76, 0.64), "pardo": (0.50, 0.54),
           "sels": (0.5, 0.12), "milenkovic": (0.5, 0.50), "murillo": (0.32, 0.52), "cunha": (0.68, 0.52),
           "netz": (0.12, 0.66), "williams": (0.88, 0.66), "sangare": (0.42, 0.62), "mcatee": (0.58, 0.62),
           "gibbs": (0.42, 0.74), "ndoye": (0.64, 0.76), "delap": (0.50, 0.80)}
    mov = {"delap": vai((0.52, 0.84), (0.50, 0.915), T(0.5), T(1.2), 99),
           "gibbs": vai((0.44, 0.80), (0.46, 0.885), T(4.8), T(5.6), 99),
           "hornicek": [(0, 0.5, 0.97), (T(1.6), 0.5, 0.97), (T(1.9), 0.46, 0.97), (T(5.9), 0.46, 0.97),
                        (T(6.2), 0.54, 0.97), (99, 0.54, 0.97)]}
    bola = [(0, 0.52, 0.84), (T(0.5), 0.52, 0.84), (T(1.2), 0.50, 0.915), (T(1.5), 0.50, 0.915), (T(1.9), 0.46, 1.0),
            (T(3.0), 0.46, 0.80), (T(3.6), 0.40, 0.84), (T(4.6), 0.44, 0.80), (T(5.6), 0.46, 0.885),
            (T(5.9), 0.46, 0.885), (T(6.2), 0.55, 1.0)]
    cena(4, "49' e 62' · O Forest|vira o jogo", jogadores(pos, mov, mostrar={"delap", "gibbs", "burn"}, subs=True),
         vista="cheio_defesa", placar="2–0", minuto="49'",
         golos=[(T(1.95), "2–1", "Delap"), (T(6.25), "2–2", "Gibbs-White")], bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.60, "texto": "3 trocas · 62'", "estilo": "escuro",
                  "t0": T(2.6), "t1": T(4.6)},
                 {"tipo": "rotulo", "x": 0.30, "y": 0.80, "texto": "cabeça do Burn sobra", "estilo": "coral",
                  "t0": T(4.0), "t1": T(5.9)}],
         setas=[{"pts": [(0.52, 0.84), (0.50, 0.915)], "t0": T(0.5), "t1": T(1.2), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.885), (0.55, 1.0)], "t0": T(5.9), "t1": T(6.2), "tipo": "remate"}],
         destaques=[("delap", T(0.6), T(2.4)), ("gibbs", T(5.0), D(4))])

    # 5. 90+3': vermelho ao Burn (campo inteiro)
    mov = {"burn": [(0, 0.40, 0.84), (T(3.0), 0.40, 0.84), (T(4.6), 0.40, 0.84), (T(5.6), 1.08, 0.84), (99, 1.08, 0.84)]}
    cena(5, "90+3' · O amarelo|passa a vermelho", jogadores(None, mov, mostrar={"burn", "mcatee"}, subs=True),
         vista="cheio", placar="2–2", minuto="90+3'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "falta sobre o Yates", "estilo": "escuro",
                  "t0": T(0.5), "t1": T(3.2)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.62, "texto": "revisão · vermelho", "estilo": "coral",
                  "t0": T(3.4), "t1": D(5)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.70, "texto": "Jaissle: «uma grande perda»", "estilo": "escuro",
                  "t0": T(5.6), "t1": D(5)}],
         destaques=[("burn", T(2.0), D(5))])

    # 6. números
    cena(6, "Os números que|ninguém te mostrou", jogadores(subs=True), vista="cheio", placar="2–2", minuto="FIM",
         sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(7, "Partilha com o teu|amigo do Newcastle", jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = REF_VOZ[7]
    return v, cenas
