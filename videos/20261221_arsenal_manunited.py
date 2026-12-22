"""Arsenal 3-2 Man United (Premier League, 17.ª jornada, Emirates, 20 dez 2026). Formato v2.

Fontes (verificadas a 21 dez 2026):
- ESPN (summary 401879204): 7' Tzolis (pé direito, lado esquerdo da área, ângulo superior direito, assist.
  Gabriel); 32' Hincapié (cabeça, assist. White); 45+4' Bruno Fernandes (grande penalidade); 49' Havertz
  (assist. White); 52' Bruno Fernandes (cabeça, assist. Rashford). Remates 11-16, à baliza 6-6, cantos 4-6,
  posse 49-51. Onzes, números e 4-2-3-1 dos dois do ESPN. Mount sai ao intervalo (entra Dorgu).
  Classificação ESPN: Arsenal 37 pontos (1.º), Man United 11 (20.º).
- Sports Mole: penalidade por contacto do Gabriel em Maguire; United em último ao Natal; Arsenal 6 pontos
  à frente ao Natal; 2.º de Fernandes após passe falhado de Konsa e cruzamento de Rashford.
- Arsenal.com: penalidade "mantida após revisão do VAR" com pouco ou nenhum contacto nas repetições; Havertz
  (cabeceamento do White); 2.º golo do Fernandes depois de um passe do Konsa deixar o Gabriel em apuros.
- Divergência: Sofascore/Arsenal.com diferem no 2-3 (cruzamento do Rashford vs. confusão defensiva): segui a
  maioria (Rashford cruza, Konsa falha o passe). Minuto do 3-1: ESPN 49' (Al Jazeera idem).
- Agente Claudio: o modelo dava vitória ao Arsenal (76%) e acertou, mas essa dica não tem message_id no canal:
  só se diz a percentagem na voz, sem cartão de dica.
Cores: Arsenal a vermelho (não confirmado o equipamento); Man United a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (205, 45, 50)

TIPO = "jogo"
TEMA = "Arsenal 3-2 Man United: 3-1 aos 49' e 3-2 aos 52'"
MATCH_ID = "20261220-E0-arsenal-manunited"
HORA = "20:00"
POSTS = {
    "tiktok": "3-1 aos 49' e 3-2 aos 52'. O que aconteceu ao Arsenal em 3 minutos? 😳 #arsenal #manutd "
              "#premierleague #futebol #analisetatica",
    "instagram": "Arsenal 3-2 Man United: uma penalidade discutida nos descontos, um 3-1 aos 49' e um 3-2 aos 52'. "
                 "O líder aguentou, o United ficou em último ao Natal. O modelo do Agente Claudio dava 76% ao Arsenal "
                 "(dica 1 a 1.36 no canal). Link na bio. 🤖⚽ #arsenal #premierleague #manutd #futebol #agenteclaudio "
                 "+18 · joga com responsabilidade",
    "youtube": {"titulo": "Arsenal 3-2 Man United: 3 minutos de loucura #shorts",
                "descricao": "3-1 aos 49' e 3-2 aos 52': o jogo explicado no quadro tático.\n"
                             "Análise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #arsenal #premierleague"},
    "x": "Arsenal 3-2 Man United: 3-1 aos 49', 3-2 aos 52' e meia hora de sofrimento. O modelo dava 76% ao Arsenal "
         "(dica @1.36). +18 #Arsenal #PremierLeague",
}


def gunner_desenho(d, caixa):
    """Quatro relógios a contar: 49' e 52'."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 230, cy - 90, cx + 230, cy + 90), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx - 110, cy), "3–1", font=fonte(PRETO, 90), fill=CREME, anchor="mm")
    d.text((cx + 30, cy), "→", font=fonte(PRETO, 70), fill=CORAL, anchor="mm")
    d.text((cx + 140, cy), "3–2", font=fonte(PRETO, 90), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Arsenal ganha 3-1 aos 49 minutos:", "desenho": "relogio:52",
     "baixo": "Arsenal aos 52 minutos", "fala": "Eu só fechei os olhos um segundo… e já eram três minutos.",
     "legenda": "Três minutos chegam para um susto. Quem aguentou o coração até ao fim? 😅 "
                "#arsenal #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto aos 49'", "dir": "O adepto aos 52'",
     "desenho_esq": "placar:3–1", "desenho_dir": "placar:3–2",
     "baixo": "Ainda faltava meia hora…",
     "legenda": "Expectativa vs realidade no Emirates. #arsenal #manutd #premierleague #futebol +18"},
]

FALAS = [
    ("Três a um aos quarenta e nove minutos. Três a dois aos cinquenta e dois. O que aconteceu ao Arsenal em "
     "três minutos?",
     "3-1 aos 49 minutos. 3-2 aos 52. O que aconteceu ao Arsenal em 3 minutos?"),
    ("O líder, com trinta e sete pontos, contra o último, com onze.",
     "O líder, com 37 pontos, contra o último, com 11."),
    ("Aos sete minutos, o Tsólis, numa tabelinha com o Gabriel, remata do lado esquerdo da área para o ângulo. "
     "Um a zero.",
     "Aos 7', o Tzolis, numa tabelinha com o Gabriel, remata do lado esquerdo da área para o ângulo. 1-0."),
    ("Aos trinta e dois, o Uáite cruza e o Incapiê cabeceia. Dois a zero.",
     "Aos 32', o White cruza e o Hincapié cabeceia. 2-0."),
    ("Mas nos descontos, o Gabriel toca no Maguáire na área. Pouco contacto, o VAR mantém, e o Bruno Fernandes "
     "marca. Dois a um.",
     "Mas nos descontos, o Gabriel toca no Maguire na área. Pouco contacto, o VAR mantém, e o Bruno Fernandes "
     "marca. 2-1."),
    ("Na segunda parte, o Uáite cabeceia para a área e o Havérts empurra para a baliza. Três a um, logo aos "
     "quarenta e nove.",
     "Na 2.ª parte, o White cabeceia para a área e o Havertz empurra para a baliza. 3-1, logo aos 49'."),
    ("Três minutos depois, o Cónsa falha um passe, o Râshford cruza e o Bruno Fernandes cabeceia. Três a dois. "
     "Ainda faltava meia hora.",
     "3 minutos depois, o Konsa falha um passe, o Rashford cruza e o Bruno Fernandes cabeceia. 3-2. Ainda "
     "faltava meia hora."),
    ("O United rematou dezasseis vezes, o Arsenal onze. Mas o Arsenal aguentou: seis pontos à frente, com o "
     "United em último. O Agente dava setenta e seis por cento ao Arsenal.",
     "O United rematou 16 vezes, o Arsenal 11. Mas o Arsenal aguentou: 6 pontos à frente, com o United em "
     "último. O Agente dava 76% ao Arsenal."),
    ("Partilha com o teu amigo gunner que já pedia a ceia de Natal aos quarenta e nove minutos. As previsões "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo gunner que já pedia a ceia de Natal aos 49 minutos. As previsões estão na rede "
     "vizinha, link na bio."),
]
REF_VOZ = [6.7, 3.7, 6.6, 4.0, 7.0, 6.8, 7.4, 9.7, 7.9]

ARS = {"raya": ("Raya", 1, (0.50, 0.95)), "hinc": ("Hincapié", 5, (0.15, 0.80)),
       "gabriel": ("Gabriel", 6, (0.38, 0.84)), "konsa": ("Konsa", 15, (0.62, 0.84)),
       "white": ("White", 4, (0.85, 0.80)), "rice": ("Rice", 41, (0.38, 0.68)),
       "bruno": ("Bruno Guimarães", 39, (0.62, 0.68)), "tzolis": ("Tzolis", 17, (0.20, 0.50)),
       "odeg": ("Ødegaard", 8, (0.50, 0.55)), "madueke": ("Madueke", 20, (0.80, 0.50)),
       "havertz": ("Havertz", 29, (0.50, 0.42))}
MUN = {"lammens": ("Lammens", 1, (0.50, 0.05)), "shaw": ("Shaw", 23, (0.15, 0.20)),
       "maguire": ("Maguire", 5, (0.38, 0.16)), "dalot": ("Dalot", 2, (0.62, 0.16)),
       "mazraoui": ("Mazraoui", 3, (0.85, 0.20)), "santos": ("Andrey Santos", 17, (0.40, 0.30)),
       "mainoo": ("Mainoo", 37, (0.60, 0.30)), "mbeumo": ("Mbeumo", 19, (0.20, 0.38)),
       "fernandes": ("Bruno Fernandes", 8, (0.50, 0.38)), "mount": ("Mount", 7, (0.80, 0.38)),
       "rashford": ("Rashford", 9, (0.50, 0.47))}
SUBS = {"mount": ("Dorgu", 13)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", ARS), ("b", MUN)):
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


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "3–1 AOS 49'", f2, "creme", pad=50)  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "3–2 AOS 52'", f2, "coral", int(255 * k), pad=50)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1120, "3 MINUTOS · O QUÊ?", f1, "escuro", int(255 * k))


def contexto(v, q, t):
    pass


def penalti_obs(v, q, t):
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1350, "VAR MANTÉM · POUCO CONTACTO", fonte(PRETO, 42), "escuro", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 440, W, 1480), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Arsenal", "Man United", 11, 16, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 840, "Arsenal", "Man United", 4, 6, VERM, suave((t - T(1.9)) / 0.3), rotulo="Cantos")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "ARSENAL +6 PONTOS AO NATAL", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "O AGENTE DAVA 76% AO ARSENAL", fonte(SANS_B, 38), "escuro", int(255 * k))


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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "49' · CEIA", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "52' · SUSTO", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Arsenal", "Man United", abrev=("ARS", "MUN"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sports Mole, Arsenal.com e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.0, "O Arsenal ganhava 3-1|e quase deixou fugir?", 0, jogadores(), vista="cheio", placar="3–2",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 6.7

    cena(4.4, "O contexto|do jogo", 1, jogadores(mostrar={"havertz", "rashford"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Arsenal · 1.º · 37 pontos", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Man United · 20.º · 11 pontos", "estilo": "coral",
                  "t0": T(1.9), "t1": 4.4}])

    # 7': Gabriel -> Tzolis (tabelinha), remate do lado esquerdo
    pos = {"lammens": (0.5, 0.03), "shaw": (0.22, 0.11), "maguire": (0.42, 0.09), "dalot": (0.58, 0.09),
           "mazraoui": (0.78, 0.11), "santos": (0.42, 0.20), "mainoo": (0.58, 0.20), "mbeumo": (0.24, 0.28),
           "fernandes": (0.50, 0.28), "mount": (0.76, 0.28), "rashford": (0.52, 0.40),
           "gabriel": (0.40, 0.48), "konsa": (0.60, 0.48), "hinc": (0.16, 0.36), "white": (0.86, 0.38),
           "rice": (0.42, 0.34), "bruno": (0.60, 0.34), "odeg": (0.50, 0.26), "madueke": (0.78, 0.22),
           "havertz": (0.52, 0.14), "raya": (0.5, 0.60)}
    mov = {"tzolis": vai((0.22, 0.26), (0.28, 0.14), T(1.6), T(2.4), 99),
           "lammens": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.6), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.40, 0.48), (T(0.6), 0.40, 0.48), (T(1.1), 0.22, 0.26), (T(1.6), 0.22, 0.26), (T(2.4), 0.28, 0.14),
            (T(2.8), 0.28, 0.14), (T(3.2), 0.545, 0.0)]
    cena(6.8, "7' · Tabelinha|e golo", 2, jogadores(pos, mov, mostrar={"tzolis", "gabriel"}), vista="cheio_ataque",
         placar="0–0", minuto="7'", golo=(T(3.25), "1–0", "Tzolis"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.70, "y": 0.08, "texto": "ângulo", "estilo": "coral", "t0": T(3.2),
                  "t1": 6.8},
                 {"tipo": "cone", "de": (0.28, 0.14), "t0": T(2.9), "t1": T(3.4)}],
         setas=[{"pts": [(0.40, 0.48), (0.22, 0.26)], "t0": T(0.6), "t1": T(1.1), "tipo": "passe", "n": 1},
                {"pts": [(0.22, 0.26), (0.28, 0.14)], "t0": T(1.7), "t1": T(2.4), "tipo": "passe", "n": 2},
                {"pts": [(0.28, 0.14), (0.545, 0.0)], "t0": T(2.8), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("gabriel", T(0.5), T(1.3)), ("tzolis", T(1.6), 6.8)])

    # 32': White cruza, Hincapié cabeceia
    pos2 = dict(pos)
    pos2.update({"white": (0.86, 0.30), "hinc": (0.34, 0.26), "havertz": (0.52, 0.12), "tzolis": (0.30, 0.18)})
    mov = {"hinc": vai((0.34, 0.26), (0.56, 0.10), T(0.6), T(1.4), 99),
           "lammens": [(0, 0.5, 0.03), (T(2.6), 0.5, 0.03), (T(2.9), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.86, 0.30), (T(0.4), 0.86, 0.30), (T(1.4), 0.56, 0.10), (T(1.7), 0.56, 0.10), (T(2.4), 0.54, 0.0)]
    cena(4.2, "32' · Cruzamento|e cabeça", 3, jogadores(pos2, mov, mostrar={"white", "hinc"}), vista="cheio_ataque",
         placar="1–0", minuto="32'", golo=(T(2.45), "2–0", "Hincapié"), bola=bola,
         setas=[{"pts": [(0.86, 0.30), (0.56, 0.10)], "t0": T(0.4), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.56, 0.10), (0.54, 0.0)], "t0": T(1.7), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("white", T(0.3), T(1.2)), ("hinc", T(1.2), 4.2)])

    # 45+4': grande penalidade (vista da defesa do Arsenal)
    pos3 = {"raya": (0.5, 0.97), "hinc": (0.22, 0.88), "gabriel": (0.42, 0.86), "konsa": (0.62, 0.88),
            "white": (0.80, 0.88), "rice": (0.40, 0.76), "bruno": (0.60, 0.76), "odeg": (0.50, 0.70),
            "tzolis": (0.24, 0.64), "madueke": (0.78, 0.64), "havertz": (0.50, 0.60),
            "maguire": (0.44, 0.84), "shaw": (0.20, 0.70), "dalot": (0.62, 0.74), "mazraoui": (0.82, 0.70),
            "santos": (0.38, 0.66), "mainoo": (0.62, 0.68), "mbeumo": (0.26, 0.58), "mount": (0.76, 0.58),
            "rashford": (0.56, 0.80), "fernandes": (0.50, 0.72), "lammens": (0.5, 0.40)}
    mov = {"fernandes": vai((0.50, 0.72), (0.50, 0.80), T(2.0), T(2.9), 99),
           "raya": [(0, 0.5, 0.97), (T(3.6), 0.5, 0.97), (T(3.9), 0.55, 0.975), (99, 0.55, 0.975)]}
    bola = [(0, 0.5, 0.86), (T(3.3), 0.5, 0.86), (T(3.75), 0.455, 1.0)]
    cena(7.5, "45+4' · A grande|penalidade", 4, jogadores(pos3, mov, mostrar={"gabriel", "maguire", "fernandes"}),
         vista="cheio_defesa", placar="2–0", minuto="45+4'", golo=(T(3.8), "2–1", "Bruno Fernandes"), bola=bola,
         sobreposicao=penalti_obs,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "Gabriel · Maguire", "estilo": "coral",
                  "t0": T(0.3), "t1": T(2.2)},
                 {"tipo": "cone", "de": (0.5, 0.86), "t0": T(3.4), "t1": T(3.9)}],
         setas=[{"pts": [(0.5, 0.86), (0.455, 1.0)], "t0": T(3.3), "t1": T(3.75), "tipo": "remate"}],
         destaques=[("gabriel", T(0.4), T(2.2)), ("fernandes", T(2.4), 7.4)])

    # 49': Havertz empurra
    pos4 = {"lammens": (0.5, 0.03), "shaw": (0.22, 0.11), "maguire": (0.42, 0.09), "dalot": (0.58, 0.09),
            "mazraoui": (0.78, 0.12), "santos": (0.42, 0.22), "mainoo": (0.58, 0.22), "mbeumo": (0.24, 0.30),
            "fernandes": (0.50, 0.30), "mount": (0.76, 0.30), "rashford": (0.52, 0.42), "gabriel": (0.40, 0.50),
            "konsa": (0.60, 0.50), "hinc": (0.18, 0.40), "white": (0.84, 0.28), "rice": (0.42, 0.36),
            "bruno": (0.60, 0.36), "odeg": (0.50, 0.26), "madueke": (0.72, 0.16), "tzolis": (0.28, 0.18),
            "havertz": (0.50, 0.10), "raya": (0.5, 0.62)}
    mov = {"lammens": [(0, 0.5, 0.03), (T(2.6), 0.5, 0.03), (T(2.9), 0.52, 0.03), (99, 0.52, 0.03)]}
    bola = [(0, 0.84, 0.28), (T(0.4), 0.84, 0.28), (T(1.2), 0.64, 0.12), (T(1.5), 0.55, 0.07), (T(1.9), 0.5, 0.07),
            (T(2.4), 0.5, 0.0)]
    cena(7.0, "49' · Havertz|empurra", 5, jogadores(pos4, mov, mostrar={"white", "havertz"}, subs=True),
         vista="cheio_ataque", placar="2–1", minuto="49'", golo=(T(2.45), "3–1", "Havertz"), bola=bola,
         setas=[{"pts": [(0.84, 0.28), (0.55, 0.07)], "t0": T(0.4), "t1": T(1.5), "tipo": "passe", "n": 1},
                {"pts": [(0.5, 0.07), (0.5, 0.0)], "t0": T(1.9), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("white", T(0.3), T(1.3)), ("havertz", T(1.4), 7.0)])

    # 52': passe falhado do Konsa, cruzamento do Rashford, cabeça do Fernandes (defesa)
    pos5 = {"raya": (0.5, 0.97), "hinc": (0.20, 0.88), "gabriel": (0.40, 0.88), "konsa": (0.62, 0.86),
            "white": (0.80, 0.88), "rice": (0.40, 0.74), "bruno": (0.62, 0.74), "odeg": (0.52, 0.66),
            "tzolis": (0.26, 0.60), "madueke": (0.76, 0.60), "havertz": (0.50, 0.56),
            "maguire": (0.44, 0.58), "shaw": (0.14, 0.62), "dalot": (0.60, 0.60), "mazraoui": (0.86, 0.60),
            "santos": (0.38, 0.62), "mainoo": (0.62, 0.64), "mbeumo": (0.30, 0.66), "mount": (0.74, 0.66),
            "rashford": (0.20, 0.72), "fernandes": (0.52, 0.76), "lammens": (0.5, 0.30)}
    mov = {"fernandes": vai((0.52, 0.76), (0.50, 0.90), T(2.4), T(3.2), 99),
           "raya": [(0, 0.5, 0.97), (T(3.6), 0.5, 0.97), (T(3.9), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.62, 0.86), (T(0.4), 0.62, 0.86), (T(1.0), 0.20, 0.72), (T(1.8), 0.20, 0.72), (T(3.2), 0.50, 0.90),
            (T(3.4), 0.50, 0.90), (T(3.8), 0.5, 1.0)]
    cena(7.8, "52' · O passe|que custou caro", 6, jogadores(pos5, mov, mostrar={"konsa", "rashford", "fernandes"},
                                                          subs=True),
         vista="cheio_defesa", placar="3–1", minuto="52'", golo=(T(3.85), "3–2", "Bruno Fernandes"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.52, "texto": "ainda faltava meia hora", "estilo": "coral",
                  "t0": T(5.0), "t1": 7.8}],
         setas=[{"pts": [(0.62, 0.86), (0.20, 0.72)], "t0": T(0.5), "t1": T(1.0), "tipo": "passe", "n": 1},
                {"pts": [(0.20, 0.72), (0.50, 0.90)], "t0": T(1.8), "t1": T(3.2), "tipo": "passe", "n": 2},
                {"pts": [(0.50, 0.90), (0.5, 1.0)], "t0": T(3.4), "t1": T(3.8), "tipo": "remate"}],
         destaques=[("konsa", T(0.4), T(1.2)), ("fernandes", T(2.6), 7.8)])

    cena(9.9, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio", placar="3–2",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8.2, "Partilha com o teu|amigo gunner", 8, jogadores(subs=True), vista="cheio", sobreposicao=partilha)
    c.t_capa = 7.8
    return v, cenas
