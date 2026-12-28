"""Porto 3-1 Nacional (Liga Portugal, 16.ª jornada, Dragão, 28 dez 2026). Formato v2.

Fontes (verificadas a 28 dez 2026):
- ESPN (summary 401885352): 12' Samu (pé direito, assist. Gabri Veiga); 20' Njoya (cabeça, de muito perto, após
  canto); 33' Borja Sainz (pé direito, lado esquerdo da pequena área); 49' Bednarek (cabeça, canto superior direito,
  assist. Gabri Veiga). Posse 71-29, remates 13-7, à baliza 4-2, cantos 8-2, amarelos 0-1. Onzes e camisolas do ESPN.
- A Bola (Farioli, 28 dez): "sofremos oito golos em quatro jogos, metade em bola parada"; "O que tinha sido um dos
  nossos pontos fortes, neste momento, já não está lá"; 15.ª vitória na Liga; Nacional chegou 3 vezes à área e acertou
  no poste. Observador (liveblog): 33' Sainz aproveita erro na saída do Nacional; 49' livre do Veiga para Bednarek;
  Porto 6 pontos à frente do Benfica e 13 do Sporting. Agência de resultados: 46 pontos, invicto.
- Divergências: minuto do 1-1 (20' ESPN e tweet; 22' no texto do liveblog; segui o ESPN); número da jornada (16.ª na
  maioria; segui a maioria). Não dito na voz: quem marcou o canto, quem tocou primeiro na bola.
- Agente Claudio: previsão de vitória do Porto (82%) acertou; dérbi da Luz (29 dez, 20h45): Benfica 51%, empate 23%,
  Sporting 26% (run.py lista).
Cores: Porto azul; Nacional a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (35, 85, 175)
ENC = (200, 40, 50)

TIPO = "jogo"
TEMA = "Porto 3-1 Nacional: 15 vitórias em 16 jogos e a bola parada que preocupa o Farioli"
MATCH_ID = "20261228-P1-porto-nacional"
HORA = "12:30"
POSTS = {
    "tiktok": "O Porto ganhou 3-1… e o Farioli diz que uma das forças da equipa já não está lá. Qual? 👀 "
              "#fcporto #ligaportugal #futebol #analisetatica #futeboltiktok",
    "instagram": "Porto 3-1 Nacional: 15 vitórias em 16 jogos, líder e sem perder, mas o Farioli avisou: 8 golos "
                 "sofridos em 4 jogos, metade de bola parada. O golo do Nacional veio de um dos 2 cantos que teve. "
                 "O modelo do Agente Claudio dava 82% ao Porto e acertou. Amanhã há dérbi na Luz: Benfica 51%. "
                 "Link na bio. 🤖⚽ #fcporto #nacional #ligaportugal #futebol #agenteclaudio +18 · joga com "
                 "responsabilidade",
    "youtube": {"titulo": "Porto 3-1 Nacional: a força que já não está lá #shorts",
                "descricao": "O Porto fecha 2026 sem perder, mas o Farioli está preocupado com a bola parada. O jogo "
                             "explicado no quadro tático.\nAnálise estatística, não é aconselhamento financeiro. +18\n"
                             "#shorts #fcporto #ligaportugal"},
    "x": "Porto 3-1 Nacional: 71% de posse, 13 remates, 15 vitórias em 16 jogos. Mas 8 golos sofridos em 4 jogos, "
         "metade de bola parada (Farioli). Amanhã, dérbi da Luz: Benfica 51% no modelo. +18 #FCPorto #LigaPortugal",
}


def parede_desenho(d, caixa):
    """Porta entreaberta: a bola parada que o Porto deixou de defender."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 140, cy - 150, cx + 140, cy + 150), radius=14, fill=(30, 29, 27), outline=CREME, width=6)
    d.polygon([(cx - 140, cy - 150), (cx - 40, cy - 120), (cx - 40, cy + 170), (cx - 140, cy + 150)], fill=AZUL_FCP,
              outline=CREME)
    d.ellipse((cx - 70, cy + 10, cx - 50, cy + 30), fill=CREME)


MEMES = [
    {"modelo": "reacao", "topo": "O Porto a defender um canto, esta semana:", "desenho": parede_desenho,
     "baixo": "8 golos sofridos em 4 jogos, metade de bola parada",
     "fala": "Disse 'fechar a porta'. Alguém percebeu 'deixar encostada'.",
     "legenda": "Quinze vitórias em 16 jogos e uma porta que anda encostada nos cantos 😅 O Farioli já avisou: a "
                "bola parada defensiva tem de voltar a ser força. #fcporto #ligaportugal #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Cantos do Nacional em 90 minutos", "dir": "Golos do Nacional de canto",
     "desenho_esq": "placar:2", "desenho_dir": "placar:1",
     "baixo": "Porto: 71% de posse, 13 remates e 8 cantos",
     "legenda": "Expectativa vs realidade no Dragão: o Porto mandou no jogo e ganhou 3-1, mas dois cantos deram um "
                "golo ao Nacional. #fcporto #nacional #ligaportugal #futebol #agenteclaudio +18"},
]

FALAS = [
    ("O Porto ganhou três a um... e o Fariôli diz que uma das forças da equipa já não está lá. Qual?",
     "O Porto ganhou 3-1… e o Farioli diz que uma das forças da equipa já não está lá. Qual?"),
    ("Último jogo do ano: o líder, com quinze vitórias em dezasseis jogos, contra o Nacional.",
     "Último jogo do ano: o líder, com 15 vitórias em 16 jogos, contra o Nacional."),
    ("Aos doze minutos, o Gabri Veiga serve o Sá-mu, que remata e abre o marcador. Um a zero.",
     "Aos 12', o Gabri Veiga serve o Samu, que remata e abre o marcador. 1-0."),
    ("Aos vinte, canto do Nacional, e o Njóia cabeceia de muito perto. Um a um. Guarda este canto.",
     "Aos 20', canto do Nacional, e o Njoya cabeceia de muito perto. 1-1. Guarda este canto."),
    ("Aos trinta e três, o Borja Sainz aproveita um erro na saída do Nacional e marca da pequena área. Dois a um.",
     "Aos 33', o Borja Sainz aproveita um erro na saída do Nacional e marca da pequena área. 2-1."),
    ("Aos quarenta e nove, livre do Gabri Veiga, e o Bednarek cabeceia ao canto. Três a um.",
     "Aos 49', livre do Gabri Veiga, e o Bednarek cabeceia ao canto. 3-1."),
    ("O Fariôli não gostou. Oito golos sofridos em quatro jogos, metade de bola parada. O que era um ponto forte "
     "já não está lá.",
     "O Farioli não gostou. 8 golos sofridos em 4 jogos, metade de bola parada. O que era um ponto "
     "forte já não está lá."),
    ("O Porto teve setenta e um por cento de posse e treze remates contra sete. O Nacional teve dois cantos... "
     "e marcou num.",
     "O Porto teve 71% de posse e 13 remates contra 7. O Nacional teve 2 cantos… e marcou num."),
    ("O Agente deu oitenta e dois por cento ao Porto e acertou. Amanhã, dérbi da Luz: "
     "cinquenta e um por cento para o Benfica.",
     "O Agente deu 82% ao Porto e acertou. Amanhã, dérbi da Luz: 51% para o Benfica."),
    ("Partilha com o teu amigo portista que fecha o ano sem perder... mas não fecha a porta nos cantos. "
     "As previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo portista que fecha o ano sem perder… mas não fecha a porta nos cantos. As "
     "previsões estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.47, 5.08, 5.08, 5.36, 6.18, 4.97, 7.01, 6.79, 6.90, 8.33]

# ------------------------------------------------------------------ onzes (Porto ataca para cima)
POR = {"costa": ("Diogo Costa", 99, (0.50, 0.95)), "zaidu": ("Zaidu", 12, (0.15, 0.80)),
       "kiwior": ("Kiwior", 4, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "acosta": ("Alberto Costa", 20, (0.85, 0.80)), "rosario": ("Rosario", 13, (0.50, 0.70)),
       "veiga": ("Gabri Veiga", 10, (0.34, 0.62)), "froholdt": ("Froholdt", 8, (0.66, 0.62)),
       "sainz": ("Borja Sainz", 17, (0.20, 0.47)), "samu": ("Samu", 9, (0.50, 0.44)),
       "pepe": ("Pepê", 11, (0.80, 0.47))}
NAC = {"marin": ("Renato Marin", 1, (0.50, 0.05)), "zevitor": ("Zé Vitor", 38, (0.40, 0.15)),
       "goncalves": ("Francisco Gonçalves", 33, (0.60, 0.15)), "gomes": ("José Gomes", 5, (0.85, 0.18)),
       "deivison": ("Deivison", 88, (0.15, 0.18)), "dias": ("Matheus Dias", 6, (0.50, 0.27)),
       "labidi": ("Labidi", 15, (0.38, 0.36)), "baeza": ("Baeza", 8, (0.62, 0.36)),
       "song": ("Song Min-Kyu", 12, (0.80, 0.37)), "jensen": ("Jensen", 7, (0.20, 0.37)),
       "njoya": ("Njoya", 29, (0.50, 0.48))}


def jogadores(pos=None, mov=None, mostrar=(), fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", NAC)):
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
    pilula(d, W / 2, 760, "15 VITÓRIAS EM 16 JOGOS", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(2.8)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 920, "UMA FORÇA JÁ NÃO ESTÁ LÁ", fonte(PRETO, 52), "coral", int(255 * k))
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUAL?", f1, "coral", int(255 * k))


def cartao_farioli(v, q, t):
    cartao(q, 210, 1080, "Farioli", "Treinador · Porto", "", AZUL_FCP, suave((t - T(0.1)) / 0.25))


def bola_parada(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    d = q.d
    k = suave((t - T(1.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 640, "8 GOLOS EM 4 JOGOS", fonte(PRETO, 60), "creme", int(255 * k))
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 790, "METADE DE BOLA PARADA", fonte(PRETO, 52), "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1340, "“JÁ NÃO ESTÁ LÁ”", fonte(PRETO, 56), "escuro", int(255 * k))
        pilula(d, W / 2, 1440, "FARIOLI, SOBRE A BOLA PARADA DEFENSIVA", fonte(SANS_B, 30), "escuro", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Porto", "Nacional", 71, 29, AZUL_FCP, suave((t - T(0.6)) / 0.3), suf="%", rotulo="Posse")
    barra(q, 860, "Porto", "Nacional", 13, 7, AZUL_FCP, suave((t - T(2.0)) / 0.3), rotulo="Remates")
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        d = q.d
        for i in range(60, W - 60, 40):
            d.line((i, 1110, i + 24, 1110), fill=CORAL + (int(230 * k),), width=5)
        pilula(d, W / 2, 1040, "NACIONAL: 2 CANTOS", fonte(PRETO, 50), "coral", int(255 * k))
        pilula(d, W / 2, 1190, "1 GOLO", fonte(PRETO, 56), "creme", int(255 * k))


def amanha(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    d = q.d
    k = suave((t - T(0.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 620, "PREVISÃO: PORTO 82% · ACERTOU", fonte(PRETO, 46), "coral", int(255 * k))
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 790, "AMANHÃ · 20H45 · LUZ", fonte(PRETO, 50), "escuro", int(255 * k))
        pilula(d, W / 2, 900, "BENFICA – SPORTING", fonte(PRETO, 58), "creme", int(255 * k))
    k = suave((t - T(3.4)) / 0.3)
    if k > 0:
        barra(q, 1090, "Benfica", "Sporting", 51, 26, ENC, k, suf="%", rotulo="Previsão do Agente")
        pilula(d, W / 2, 1220, "EMPATE: 23%", fonte(SANS_B, 34), "escuro", int(255 * k))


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
    k = suave((t - T(1.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 985, "15 V · 1 E · 0 D", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2, 1085, "PORTA ENCOSTADA NOS CANTOS", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

# posições dos dois lados (vista do ataque: golo do Nacional em cima)
AT_NAC = {"marin": (0.5, 0.03), "zevitor": (0.40, 0.09), "goncalves": (0.60, 0.09), "gomes": (0.78, 0.12),
          "deivison": (0.22, 0.12), "dias": (0.50, 0.19), "labidi": (0.36, 0.21), "baeza": (0.64, 0.21),
          "song": (0.82, 0.26), "jensen": (0.18, 0.26), "njoya": (0.50, 0.40)}
AT_POR = {"costa": (0.5, 0.64), "zaidu": (0.12, 0.36), "kiwior": (0.40, 0.52), "bednarek": (0.60, 0.52),
          "acosta": (0.88, 0.36), "rosario": (0.50, 0.42), "veiga": (0.36, 0.32), "froholdt": (0.66, 0.30),
          "sainz": (0.24, 0.17), "samu": (0.50, 0.22), "pepe": (0.78, 0.17)}
# vista da defesa (golo do Porto em baixo)
DF_POR = {"costa": (0.5, 0.97), "zaidu": (0.34, 0.92), "kiwior": (0.44, 0.90), "bednarek": (0.58, 0.91),
          "acosta": (0.68, 0.93), "rosario": (0.50, 0.84), "veiga": (0.38, 0.80), "froholdt": (0.62, 0.81),
          "sainz": (0.28, 0.66), "samu": (0.46, 0.64), "pepe": (0.72, 0.68)}
DF_NAC = {"marin": (0.5, 0.40), "zevitor": (0.40, 0.76), "goncalves": (0.62, 0.76), "gomes": (0.80, 0.74),
          "deivison": (0.18, 0.74), "dias": (0.54, 0.88), "labidi": (0.36, 0.86), "baeza": (0.66, 0.84),
          "song": (0.74, 0.72), "jensen": (0.26, 0.72), "njoya": (0.48, 0.90)}


def construir():
    v = VideoV2("Porto", "Nacional", abrev=("FCP", "NAC"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, A Bola, Observador e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(5.9, "O que deixou|de funcionar no Porto?", 0, jogadores(), vista="cheio", placar="3–1", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 5.6

    # 1. contexto
    cena(5.6, "O contexto|do jogo", 1, jogadores(), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Porto · líder · 4-3-3", "estilo": "escuro",
                  "t0": T(0.2), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Nacional · 4-1-4-1", "estilo": "escuro",
                  "t0": T(1.2), "t1": 5.6},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "15 V · 1 E · 0 D", "estilo": "coral",
                  "t0": T(3.2), "t1": 5.6}])

    # 2. 12': Veiga -> Samu, remate
    pos = {**AT_POR, **AT_NAC}
    mov = {"samu": vai((0.50, 0.28), (0.50, 0.20), T(0.3), T(1.2), 99),
           "marin": [(0, 0.5, 0.03), (T(3.0), 0.5, 0.03), (T(3.3), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.36, 0.32), (T(0.3), 0.36, 0.32), (T(1.2), 0.50, 0.20), (T(1.9), 0.50, 0.20), (T(2.6), 0.56, 0.0)]
    cena(5.6, "12' · Veiga serve,|Samu abre", 2, jogadores(pos, mov, mostrar={"veiga", "samu"}),
         vista="cheio_ataque", placar="0–0", minuto="12'", golo=(T(2.7), "1–0", "Samu"), bola=bola,
         formas=[{"tipo": "cone", "de": (0.50, 0.20), "t0": T(1.9), "t1": T(2.8)}],
         setas=[{"pts": [(0.36, 0.32), (0.50, 0.20)], "t0": T(0.3), "t1": T(1.2), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.20), (0.56, 0.0)], "t0": T(1.9), "t1": T(2.6), "tipo": "remate"}],
         destaques=[("veiga", T(0.2), T(1.2)), ("samu", T(1.2), 5.4)])

    # 3. 20': canto do Nacional, Njoya cabeceia (vista da defesa do Porto)
    pos = {**DF_POR, **DF_NAC}
    mov = {"njoya": vai((0.40, 0.84), (0.50, 0.925), T(1.3), T(2.1), 99),
           "costa": [(0, 0.5, 0.97), (T(2.7), 0.5, 0.97), (T(3.0), 0.56, 0.975), (99, 0.56, 0.975)]}
    bola = [(0, 0.98, 0.99), (T(1.2), 0.98, 0.99), (T(2.1), 0.50, 0.925), (T(2.3), 0.50, 0.925), (T(2.8), 0.52, 1.0)]
    cena(5.9, "20' · O canto|do Nacional", 3, jogadores(pos, mov, mostrar={"njoya"}), vista="cheio_defesa",
         placar="1–0", minuto="20'", golo=(T(2.85), "1–1", "Njoya"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.58, "texto": "guarda este canto", "estilo": "coral",
                  "t0": T(3.6), "t1": 5.8}],
         setas=[{"pts": [(0.98, 0.99), (0.50, 0.925)], "t0": T(1.2), "t1": T(2.1), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.925), (0.52, 1.0)], "t0": T(2.3), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("njoya", T(1.8), 5.8)])

    # 4. 33': Sainz aproveita erro na saída do Nacional
    pos = {**AT_POR, **AT_NAC, "sainz": (0.30, 0.20), "zevitor": (0.46, 0.12)}
    mov = {"sainz": vai((0.30, 0.20), (0.40, 0.05), T(1.0), T(2.2), 99),
           "marin": [(0, 0.5, 0.03), (T(3.0), 0.5, 0.03), (T(3.3), 0.56, 0.03), (99, 0.56, 0.03)]}
    bola = [(0, 0.46, 0.14), (T(0.9), 0.46, 0.14), (T(1.4), 0.40, 0.09), (T(2.2), 0.40, 0.05), (T(2.8), 0.52, 0.0)]
    cena(6.7, "33' · O erro|na saída", 4, jogadores(pos, mov, mostrar={"sainz"}), vista="cheio_ataque",
         placar="1–1", minuto="33'", golo=(T(2.9), "2–1", "Borja Sainz"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.62, "y": 0.30, "texto": "erro na saída", "estilo": "coral",
                  "t0": T(0.6), "t1": T(2.2)},
                 {"tipo": "cone", "de": (0.40, 0.05), "t0": T(2.2), "t1": T(3.0)}],
         setas=[{"pts": [(0.46, 0.14), (0.40, 0.09)], "t0": T(0.9), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.40, 0.05), (0.52, 0.0)], "t0": T(2.2), "t1": T(2.8), "tipo": "remate"}],
         destaques=[("sainz", T(1.0), 5.8)])

    # 5. 49': livre do Veiga, cabeça do Bednarek
    pos = {**AT_POR, **AT_NAC, "veiga": (0.30, 0.34), "kiwior": (0.40, 0.30), "froholdt": (0.70, 0.30)}
    mov = {"bednarek": vai((0.60, 0.40), (0.58, 0.08), T(1.2), T(2.2), 99),
           "marin": [(0, 0.5, 0.03), (T(3.2), 0.5, 0.03), (T(3.5), 0.45, 0.03), (99, 0.45, 0.03)]}
    bola = [(0, 0.30, 0.34), (T(0.8), 0.30, 0.34), (T(2.2), 0.58, 0.08), (T(2.6), 0.58, 0.08), (T(3.2), 0.56, 0.0)]
    cena(5.8, "49' · Livre do Veiga,|golo do Bednarek", 5, jogadores(pos, mov, mostrar={"veiga", "bednarek"}),
         vista="cheio_ataque", placar="2–1", minuto="49'", golo=(T(3.3), "3–1", "Bednarek"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.43, "texto": "livre", "estilo": "coral", "t0": T(0.3),
                  "t1": T(1.4)},
                 {"tipo": "rotulo", "x": 0.72, "y": 0.45, "texto": "Veiga: 2 assistências", "estilo": "escuro",
                  "t0": T(3.6), "t1": 6.0},
                 {"tipo": "cone", "de": (0.58, 0.08), "t0": T(2.6), "t1": T(3.3)}],
         setas=[{"pts": [(0.30, 0.34), (0.58, 0.08)], "t0": T(0.8), "t1": T(2.2), "tipo": "passe", "n": 1},
                {"pts": [(0.58, 0.08), (0.56, 0.0)], "t0": T(2.6), "t1": T(3.2), "tipo": "remate"}],
         destaques=[("veiga", T(0.2), T(1.4)), ("bednarek", T(2.0), 6.0)])

    # 6. a preocupação do treinador
    cena(7.5, "O que o Farioli|não gostou", 6, jogadores(), vista="cheio", placar="3–1", minuto="FIM",
         sobreposicao=lambda v_, q, t: (bola_parada(v_, q, t), cartao_farioli(v_, q, t)))

    # 7. os números
    cena(7.3, "Os números que|ninguém te mostrou", 7, jogadores(), vista="cheio", placar="3–1", minuto="FIM",
         sobreposicao=numeros)

    # 8. previsão do Agente e dérbi
    cena(7.4, "Amanhã|na Luz", 8, jogadores(), vista="cheio", placar="3–1", minuto="FIM", sobreposicao=amanha)

    # 9. partilha (fecho)
    c = cena(8.8, "Partilha com o teu|amigo portista", 9, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 8.5
    return v, cenas
