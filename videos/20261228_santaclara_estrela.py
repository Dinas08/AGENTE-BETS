"""Santa Clara 4-0 Estrela (Liga Portugal, 16.ª jornada, Estádio de São Miguel, 27 dez 2026). Formato v2.

Fontes (verificadas a 28 dez 2026):
- ESPN (summary 401885351): 43' Pedro Ferreira (pé direito, de muito perto, canto de baixo à direita, assist. Fernando
  de cabeça após canto); 58' Fernando (pé esquerdo, fora da área, ao meio da baliza, assist. Edgar Antunes); 68' Pedro
  Pacheco (cabeça, de muito perto, canto de baixo à esquerda, assist. Brenner com cruzamento após canto); 85' autogolo
  de Luan Patrick. Remates 13-6, à baliza 7-0, cantos 6-2, posse 53-47. Onzes e números das camisolas do ESPN.
- Futebol365 / Renascença-resultados (pesquisa): 16.ª jornada, 29 pontos e 4.º lugar do Santa Clara, Estrela 14.º com
  15; primeira vitória em casa desde 6 de setembro; Petit: resultado justo, dedicou a vitória às famílias de São
  Miguel afetadas pelo mau tempo; Pepa (Estrela): a equipa não competiu, "um dos piores jogos de que se lembra";
  os dois golos de canto vieram do pé do Brenner. Próximo jogo: Sporting vs Santa Clara, sáb. 2 jan 2027, 20h30.
- Não confirmado (não dito): o lance do 2-0 (um artigo diz que o guarda-redes deixou escapar); o resto das crónicas
  (rr.pt, maisfutebol) deu 403. As fontes não divergem nos golos.
- Agente Claudio: previsão não publicada como dica; sem cartão. Probabilidade do próximo jogo (Sporting 70%) do modelo.
Cores: Santa Clara a vermelho (equipamento não confirmado); Estrela a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 40, 50)

TIPO = "jogo"
TEMA = "Santa Clara 4-0 Estrela: zero remates à baliza e a primeira vitória em casa desde setembro"
MATCH_ID = "20261227-P1-santaclara-estrela"
HORA = "12:30"
POSTS = {
    "tiktok": "Zero remates à baliza. Foi o que o Estrela fez em São Miguel… e perdeu 4-0 😳 Como? "
              "#santaclara #ligaportugal #futebol #analisetatica #futeboltiktok",
    "instagram": "Santa Clara 4-0 Estrela: 7 remates à baliza contra 0, dois golos de canto do Brenner, um autogolo e "
                 "a primeira vitória em casa desde 6 de setembro. O Pepa disse que o Estrela não competiu. "
                 "Sábado há Sporting–Santa Clara e o modelo do Agente Claudio dá 70% aos leões. Link na bio. 🤖⚽ "
                 "#santaclara #estrela #ligaportugal #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Santa Clara 4-0 Estrela: zero remates à baliza #shorts",
                "descricao": "O Estrela não rematou à baliza uma única vez em São Miguel. O jogo explicado no quadro "
                             "tático.\nAnálise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #santaclara #ligaportugal"},
    "x": "Santa Clara 4-0 Estrela: 13 remates (7 à baliza) contra 6 (0), dois golos de canto do Brenner e a 1.ª vitória "
         "em casa desde setembro. Sábado: Sporting–Santa Clara. +18 #SantaClara #LigaPortugal",
}


def zero_desenho(d, caixa):
    """Remates à baliza do Estrela: 0."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 200, cy - 110, cx + 200, cy + 110), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx, cy - 8), "0", font=fonte(PRETO, 190), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O ataque do Estrela, remates à baliza:", "desenho": zero_desenho,
     "baixo": "Santa Clara: 7 à baliza. Estrela: este número aí em cima.", "fala": "Procurei o remate à baliza. Ainda estou a procurar.",
     "legenda": "Zero remates à baliza em 90 minutos. A baliza do Santa Clara fez férias em São Miguel 😅 "
                "#santaclara #estrela #ligaportugal #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Santa Clara, ao apito inicial", "dir": "O adepto ao apito final",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:4–0",
     "baixo": "Sem ganhar em casa desde 6 de setembro… até domingo",
     "legenda": "Expectativa vs realidade no Estádio de São Miguel. #santaclara #ligaportugal #futebol "
                "#agenteclaudio +18"},
]

FALAS = [
    ("Zero remates à baliza. Foi o que o Estrela fez em São Miguel... e perdeu quatro a zero. Como?",
     "Zero remates à baliza. Foi o que o Estrela fez em São Miguel… e perdeu 4-0. Como?"),
    ("O Santa Clara, quarto classificado, não ganhava em casa desde seis de setembro. O Estrela chegava em "
     "décimo quarto.",
     "O Santa Clara, 4.º classificado, não ganhava em casa desde 6 de setembro. O Estrela chegava em 14.º."),
    ("Aos quarenta e três, canto do Brenner, o Fernando desvia de cabeça e o Pedro Ferreira empurra mesmo à "
     "boca da baliza. Um a zero.",
     "Aos 43', canto do Brenner, o Fernando desvia de cabeça e o Pedro Ferreira empurra mesmo à boca da baliza. 1-0."),
    ("Aos cinquenta e oito, o Édgar Antunes serve o Fernando, que remata de fora da área ao meio da baliza. "
     "Dois a zero.",
     "Aos 58', o Edgar Antunes serve o Fernando, que remata de fora da área ao meio da baliza. 2-0."),
    ("Aos sessenta e oito, outro canto do Brenner, e o Pedro Pacheco cabeceia ao canto. Três a zero.",
     "Aos 68', outro canto do Brenner, e o Pedro Pacheco cabeceia ao canto. 3-0."),
    ("E aos oitenta e cinco, o Luan Patrick, do Estrela, desvia para a própria baliza. Quatro a zero.",
     "E aos 85', o Luan Patrick, do Estrela, desvia para a própria baliza. 4-0."),
    ("Treze remates contra seis. Sete à baliza contra zero. O Pêpa, treinador do Estrela, disse que a equipa não "
     "competiu e foi um dos piores jogos de que se lembra.",
     "13 remates contra 6. 7 à baliza contra 0. O Pepa, treinador do Estrela, disse que a equipa não competiu e foi "
     "um dos piores jogos de que se lembra."),
    ("Agora, sábado, o Santa Clara vai a Alvalade, e o Agente dá setenta por cento ao Sporting.",
     "Agora, sábado, o Santa Clara vai a Alvalade, e o Agente dá 70% ao Sporting."),
    ("Partilha com o teu amigo sportinguista que já leu quatro a zero duas vezes. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que já leu 4-0 duas vezes. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.42, 6.62, 7.34, 6.57, 5.47, 5.52, 9.04, 5.2, 8.11]

# ------------------------------------------------------------------ onzes (Santa Clara ataca para cima)
SCL = {"franca": ("Lucas França", 1, (0.50, 0.95)), "romao": ("Romão", 5, (0.15, 0.80)),
       "moreira": ("Moreira", 21, (0.38, 0.84)), "pacheco": ("Pacheco", 4, (0.62, 0.84)),
       "antunes": ("Edgar Antunes", 98, (0.85, 0.80)), "dje": ("Djé", 8, (0.40, 0.65)),
       "ferreira": ("Pedro Ferreira", 6, (0.60, 0.65)), "sorriso": ("Sorriso", 99, (0.20, 0.50)),
       "joao": ("João Gonçalves", 17, (0.50, 0.53)), "brenner": ("Brenner", 10, (0.80, 0.50)),
       "fernando": ("Fernando", 7, (0.50, 0.42))}
EST = {"linck": ("Linck", 24, (0.50, 0.05)), "schappo": ("Schappo", 4, (0.30, 0.15)),
       "lekovic": ("Lekovic", 5, (0.50, 0.14)), "luan": ("Luan Patrick", 30, (0.70, 0.15)),
       "soares": ("Rafa Soares", 55, (0.15, 0.28)), "jordan": ("Jordán", 19, (0.40, 0.29)),
       "hoog": ("Höög Jansson", 6, (0.60, 0.29)), "moustier": ("Moustier", 28, (0.85, 0.28)),
       "stoica": ("Stoica", 10, (0.30, 0.36)), "antonetti": ("Antonetti", 37, (0.50, 0.37)),
       "zvonarek": ("Zvonarek", 14, (0.70, 0.36))}


def jogadores(pos=None, mov=None, mostrar=(), fora=()):
    out = {}
    for eq, base_ in (("a", SCL), ("b", EST)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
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
    pilula(d, W / 2, 760, "REMATES À BALIZA DO ESTRELA: 0", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "4–0", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Santa Clara", "Estrela", 13, 6, VERM, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "Santa Clara", "Estrela", 7, 0, VERM, suave((t - T(1.6)) / 0.3), rotulo="À baliza")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        d = q.d
        for i in range(60, W - 60, 40):
            d.line((i, 1110, i + 24, 1110), fill=CORAL + (int(230 * k),), width=5)
        pilula(d, W / 2, 1040, "“NÃO COMPETIMOS”", fonte(PRETO, 50), "coral", int(255 * k))
        pilula(d, W / 2, 1190, "PEPA, TREINADOR DO ESTRELA", fonte(SANS_B, 34), "escuro", int(255 * k))


def proximo(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    d = q.d
    k = suave((t - T(0.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 620, "SÁBADO · 20H30 · ALVALADE", fonte(PRETO, 50), "escuro", int(255 * k))
    k = suave((t - T(1.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 780, "SPORTING – SANTA CLARA", fonte(PRETO, 58), "creme", int(255 * k))
    k = suave((t - T(2.6)) / 0.3)
    if k > 0:
        barra(q, 960, "Sporting", "Santa Clara", 70, 10, (30, 130, 60), k, suf="%", rotulo="Previsão do Agente")
        pilula(d, W / 2, 1090, "EMPATE: 20%", fonte(SANS_B, 34), "escuro", int(255 * k))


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
    k = suave((t - T(2.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 985, "4–0 · LIDO 2×", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2, 1085, "SÁBADO · 20H30", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

AT_SCL = {"franca": (0.5, 0.03), "romao": (0.14, 0.40), "moreira": (0.40, 0.46), "pacheco": (0.62, 0.20),
          "antunes": (0.86, 0.36), "dje": (0.40, 0.30), "ferreira": (0.58, 0.14), "sorriso": (0.22, 0.20),
          "joao": (0.50, 0.26), "brenner": (0.98, 0.03), "fernando": (0.46, 0.12)}
AT_EST = {"linck": (0.5, 0.03), "schappo": (0.40, 0.07), "lekovic": (0.50, 0.08), "luan": (0.60, 0.07),
          "soares": (0.28, 0.12), "jordan": (0.44, 0.15), "hoog": (0.56, 0.15), "moustier": (0.72, 0.12),
          "stoica": (0.34, 0.10), "antonetti": (0.52, 0.19), "zvonarek": (0.66, 0.10)}


def construir():
    v = VideoV2("Santa Clara", "Estrela", abrev=("SCL", "EST"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Futebol365 e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    pos_ataque = {**AT_SCL, **AT_EST}

    # 0. gancho
    c = cena(5.9, "Zero remates à baliza|e 4-0 contra", 0, jogadores(), vista="cheio", placar="4–0", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.6

    # 1. contexto
    cena(7.0, "O contexto|do jogo", 1, jogadores(mostrar={"brenner", "fernando"}), vista="cheio", placar="0–0",
         minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Santa Clara · 4.º · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(2.8)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Estrela · 14.º · 3-4-3", "estilo": "escuro",
                  "t0": T(1.8), "t1": 7.0},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Sem ganhar em casa desde 6 set", "estilo": "coral",
                  "t0": T(3.0), "t1": 7.0}])

    # 2. 43': canto do Brenner, Fernando de cabeça, Pedro Ferreira marca
    mov = {"brenner": [(0, 0.98, 0.03), (99, 0.98, 0.03)],
           "fernando": vai((0.46, 0.14), (0.46, 0.10), T(1.5), T(2.2), 99),
           "ferreira": vai((0.62, 0.20), (0.54, 0.075), T(1.7), T(2.6), 99),
           "linck": [(0, 0.5, 0.03), (T(3.2), 0.5, 0.03), (T(3.5), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.98, 0.03), (T(0.5), 0.98, 0.03), (T(1.5), 0.46, 0.10), (T(2.2), 0.46, 0.10),
            (T(2.6), 0.54, 0.075), (T(3.0), 0.54, 0.075), (T(3.4), 0.56, 0.0)]
    cena(7.8, "43' · Canto|e golo", 2, jogadores(pos_ataque, mov, mostrar={"brenner", "fernando", "ferreira"}),
         vista="cheio_ataque", placar="0–0", minuto="43'", golo=(T(3.45), "1–0", "Pedro Ferreira"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.80, "y": 0.10, "texto": "canto do Brenner", "estilo": "coral",
                  "t0": T(0.3), "t1": T(1.6)},
                 {"tipo": "cone", "de": (0.54, 0.075), "t0": T(2.9), "t1": T(3.5)}],
         setas=[{"pts": [(0.98, 0.03), (0.46, 0.10)], "t0": T(0.5), "t1": T(1.5), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.10), (0.54, 0.075)], "t0": T(2.2), "t1": T(2.6), "tipo": "passe", "n": 2},
                {"pts": [(0.54, 0.075), (0.56, 0.0)], "t0": T(3.0), "t1": T(3.4), "tipo": "remate"}],
         destaques=[("fernando", T(1.5), T(2.4)), ("ferreira", T(2.4), 7.8)])

    # 3. 58': Antunes serve Fernando, remate de fora da área
    pos = {**AT_SCL, "brenner": (0.80, 0.30), "fernando": (0.50, 0.24), "antunes": (0.86, 0.30)}
    mov = {"fernando": vai((0.50, 0.24), (0.50, 0.20), T(1.6), T(2.2), 99),
           "linck": [(0, 0.5, 0.03), (T(3.2), 0.5, 0.03), (T(3.5), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.86, 0.30), (T(0.8), 0.86, 0.30), (T(1.6), 0.50, 0.22), (T(2.4), 0.50, 0.20),
            (T(3.1), 0.50, 0.0)]
    cena(7.0, "58' · Remate|de fora da área", 3,
         jogadores({**pos, **AT_EST}, mov, mostrar={"antunes", "fernando"}),
         vista="cheio_ataque", placar="1–0", minuto="58'", golo=(T(3.15), "2–0", "Fernando"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.50, 0.20), "t0": T(2.5), "t1": T(3.2)}],
         setas=[{"pts": [(0.86, 0.30), (0.50, 0.22)], "t0": T(0.8), "t1": T(1.6), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.20), (0.50, 0.0)], "t0": T(2.4), "t1": T(3.1), "tipo": "remate"}],
         destaques=[("antunes", T(0.6), T(1.6)), ("fernando", T(1.6), 7.0)])

    # 4. 68': segundo canto do Brenner, Pacheco de cabeça
    mov = {"brenner": [(0, 0.98, 0.03), (99, 0.98, 0.03)],
           "pacheco": vai((0.66, 0.22), (0.44, 0.07), T(1.8), T(2.8), 99),
           "linck": [(0, 0.5, 0.03), (T(3.6), 0.5, 0.03), (T(3.9), 0.55, 0.03), (99, 0.55, 0.03)]}
    bola = [(0, 0.98, 0.03), (T(0.6), 0.98, 0.03), (T(2.6), 0.44, 0.07), (T(2.9), 0.44, 0.07), (T(3.7), 0.40, 0.0)]
    cena(6.2, "68' · Outro canto,|outra cabeça", 4,
         jogadores(pos_ataque, mov, mostrar={"brenner", "pacheco"}), vista="cheio_ataque", placar="2–0", minuto="68'",
         golo=(T(3.75), "3–0", "Pedro Pacheco"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.55, "y": 0.30, "texto": "2 golos de canto", "estilo": "coral",
                  "t0": T(3.9), "t1": 6.2},
                 {"tipo": "cone", "de": (0.44, 0.07), "t0": T(3.1), "t1": T(3.8)}],
         setas=[{"pts": [(0.98, 0.03), (0.44, 0.07)], "t0": T(0.6), "t1": T(2.6), "tipo": "passe", "n": 1},
                {"pts": [(0.44, 0.07), (0.40, 0.0)], "t0": T(2.9), "t1": T(3.7), "tipo": "remate"}],
         destaques=[("brenner", T(0.5), T(2.0)), ("pacheco", T(2.4), 6.2)])

    # 5. 85': autogolo de Luan Patrick
    pos = {**AT_SCL, "antunes": (0.86, 0.26), "brenner": (0.80, 0.28), "fernando": (0.46, 0.14)}
    bola = [(0, 0.86, 0.26), (T(0.8), 0.86, 0.26), (T(1.9), 0.62, 0.08), (T(2.4), 0.50, 0.0)]
    mov = {"luan": vai((0.62, 0.07), (0.60, 0.075), T(1.6), T(2.0), 99)}
    cena(6.0, "85' · Autogolo", 5,
         jogadores({**pos, **AT_EST}, mov, mostrar={"luan"}), vista="cheio_ataque", placar="3–0", minuto="85'",
         golo=(T(2.5), "4–0", "Luan Patrick (autogolo)"), bola=bola,
         setas=[{"pts": [(0.86, 0.26), (0.62, 0.08)], "t0": T(0.8), "t1": T(1.9), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.08), (0.50, 0.0)], "t0": T(1.9), "t1": T(2.4), "tipo": "remate"}],
         destaques=[("luan", T(1.6), 6.1)])

    # 6. números
    cena(9.4, "Os números que|ninguém te mostrou", 6, jogadores(), vista="cheio", placar="4–0", minuto="FIM",
         sobreposicao=numeros)

    # 7. próximo jogo
    cena(5.8, "Sábado|em Alvalade", 7, jogadores(), vista="cheio", placar="4–0", minuto="FIM",
         sobreposicao=proximo)


    # 8. partilha (fecho)
    c = cena(8.6, "Partilha com o teu|amigo sportinguista", 8, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.3
    return v, cenas
