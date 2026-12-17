"""Benfica 3-1 Tondela (Taça de Portugal, oitavos de final, Luz, 17 dez 2026, 20h45). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo (só a antevisão da Taça).

Fontes (verificadas a 17 dez 2026):
- ESPN (summary 401931837): 10' Xabi Huarte (Tondela); 46' Prestianni entra por Kaminski; 52' Prestianni; 66' entram
  Pavlidis (por Durán) e Echeverri (por Rafa); 70' Pavlidis; 79' Aursnes (por Barrenechea); 81' Pavlidis; 85' Manu
  Silva (por Sudakov). Assistências (estatísticas ESPN): El Karouani, Prestianni e Echeverri, uma cada; o ESPN não diz
  a que golo pertence cada uma, por isso a voz não as atribui. Remates 23-3 (à baliza 10-2), cantos 9-1, posse 66-34%,
  faltas 3-22, amarelos 0-5. Onzes e camisolas do ESPN (a bandeira "starter" vem sempre falsa: o onze inicial foi
  deduzido de formationPlace 1-11; o Pavlidis, Trubin, Lenglet, Schjelderup, Aursnes, Prestianni e Echeverri
  ficaram no banco). Tondela 4-2-3-1.
- Bola na Rede (resumo): Huarte remata de fora da área aos 10'; Prestianni empata ao 52' de fora da área, "com um desvio";
  a grande penalidade falhada do Durán (Benfica) foi defendida por Raúl García. Sapo, O Jogo, Notícias ao Minuto, RTP, DN:
  mesma ordem e marcadores; Tondela da II Liga; Benfica nos quartos de final com Porto, Sporting, Marítimo e Mafra.
- DIVERGÊNCIAS: o 2-1 de Pavlidis é 70' no ESPN e 71' nos jornais (segui 71', a maioria); a grande penalidade é 32' (Sapo)
  ou 33' (Bola na Rede): a voz diz "perto da meia hora" e o ecrã não mostra o minuto; remates do Tondela: 3 (ESPN) ou 2
  (zerozero): segui o ESPN. O Jogo deu 403 no WebFetch (li o resumo da pesquisa). Sem declarações de Marco Silva nas
  fontes abertas: não as uso.
- Agente Claudio: o modelo dava vitória do Benfica (87%) e acertou. Não há dica publicada no canal para o resultado
  (só uma extra): o cartão mostra só a previsão do modelo.
Cores: Benfica vermelho; Tondela a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 35, 45)

FALAS = [
    ("Zero a um ao intervalo, uma grande penalidade falhada e vinte e três remates. E o Benfica ganhou três a um. "
     "Como?",
     "0-1 ao intervalo, uma grande penalidade falhada e 23 remates. E o Benfica ganhou 3-1. Como?"),
    ("Oitavos de final da Taça, na Luz, contra o Tondela, da segunda divisão. O Benfica começou com o onze "
     "alterado, e o Pavlidis ficou no banco.",
     "Oitavos de final da Taça, na Luz, contra o Tondela, da 2.ª divisão. O Benfica começou com o onze alterado, "
     "e o Pavlidis ficou no banco."),
    ("Aos dez minutos, o Chábi Huarte remata de fora da área e o Tondela vai para a frente. Zero a um.",
     "Aos 10', o Xabi Huarte remata de fora da área e o Tondela vai para a frente. 0-1."),
    ("Perto da meia hora, o Durán tem a grande penalidade para empatar... e falha. E o Benfica vai para o "
     "intervalo a perder.",
     "Perto da meia hora, o Durán tem a grande penalidade para empatar… e falha. E o Benfica vai para o "
     "intervalo a perder."),
    ("Ao intervalo entra o Prestiani, e aos cinquenta e dois é ele que empata: remate de fora da área, com um "
     "desvio pelo caminho. Um a um.",
     "Ao intervalo entra o Prestianni, e aos 52' é ele que empata: remate de fora da área, com um desvio pelo "
     "caminho. 1-1."),
    ("Aos sessenta e seis entra o Pavlidis. Aos setenta e um, faz o dois a um. Aos oitenta e um, faz o três a um. "
     "Os três golos do Benfica vieram do banco.",
     "Aos 66' entra o Pavlidis. Aos 71', faz o 2-1. Aos 81', faz o 3-1. Os 3 golos do Benfica vieram do banco."),
    ("Vinte e três remates contra três, dez à baliza contra dois, e nove cantos contra um. O Agente Claudio dava "
     "oitenta e sete por cento ao Benfica.",
     "23 remates contra 3, 10 à baliza contra 2, e 9 cantos contra 1. O Agente Claudio dava 87% ao Benfica."),
    ("Partilha com o teu amigo benfiquista que desligou a televisão ao intervalo… e perdeu três golos. As "
     "previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que desligou a televisão ao intervalo… e perdeu 3 golos. As previsões "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.51, 7.95, 5.58, 6.84, 7.62, 8.50, 8.17, 8.28]

# ------------------------------------------------------------------ onzes (Benfica ataca para cima)
SLB = {"soares": ("Samuel Soares", 24, (0.50, 0.95)), "elk": ("El Karouani", 34, (0.15, 0.80)),
       "araujo": ("Tomás Araújo", 44, (0.38, 0.84)), "circati": ("Circati", 3, (0.62, 0.84)),
       "banj": ("Banjaqui", 58, (0.85, 0.80)),
       "barre": ("Barrenechea", 5, (0.40, 0.68)), "sudakov": ("Sudakov", 10, (0.62, 0.68)),
       "kamin": ("Kaminski", 13, (0.20, 0.50)), "rafa": ("Rafa", 27, (0.50, 0.52)),
       "luke": ("Lukébakio", 11, (0.80, 0.50)), "duran": ("Durán", 22, (0.50, 0.44))}
TON = {"garcia": ("Raúl García", 25, (0.50, 0.05)), "farru": ("Farru", 6, (0.15, 0.18)),
       "ferreira": ("Mateus Ferreira", 37, (0.38, 0.15)), "marques": ("Christian Marques", 4, (0.62, 0.15)),
       "carraca": ("Carraça", 15, (0.85, 0.18)), "medina": ("Medina", 23, (0.40, 0.29)),
       "huarte": ("Xabi Huarte", 14, (0.60, 0.29)), "cascavel": ("Cascavel", 7, (0.20, 0.37)),
       "felix": ("Hugo Félix", 20, (0.50, 0.37)), "helder": ("Hélder", 8, (0.80, 0.37)),
       "tomane": ("Tómané", 19, (0.50, 0.47))}
# Benfica depois das substituições (46'-66'); o Tondela só mexe a partir dos 46' (Cascavel) e 77'
SUBS = {"kamin": ("Prestianni", 25), "duran": ("Pavlidis", 14), "rafa": ("Echeverri", 30)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SLB), ("b", TON)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if subs and eq == "a" and jid in SUBS:
                nome, num = SUBS[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(nome if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "INTERVALO 0–1", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "GRANDE PENALIDADE FALHADA", fonte(PRETO, 50), "coral", int(255 * k), pad=40)
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "FIM 3–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "TAÇA · OITAVOS", fonte(PRETO, 64), "creme", int(255 * k), pad=46)
    k = suave((t - T(1.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "BENFICA vs TONDELA (II LIGA)", fonte(PRETO, 46), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "PAVLIDIS NO BANCO", fonte(SANS_B, 44), "escuro", int(255 * k))


def penalti(v, q, t):
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1180, "GRANDE PENALIDADE FALHADA", fonte(PRETO, 48), "coral", int(255 * k), pad=40)


def golos_lista(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("66'", "ENTRA PAVLIDIS", "1–1", "escuro", 0.4), ("71'", "PAVLIDIS", "2–1", "coral", 2.2),
             ("81'", "PAVLIDIS", "3–1", "creme", 4.6)]
    for i, (m, n, p, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 680 + i * 190
        txt = f"{m} · {p}"
        pilula(d, W / 2, y, txt, fonte(PRETO, 76), est, int(255 * k), pad=46)
        d.text((W / 2, y + 80), n, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1290, "OS 3 GOLOS VIERAM DO BANCO", fonte(SANS_B, 38), "escuro", int(255 * k))


def cartao_presta(v, q, t):
    cartao(q, 210, 1080, "Prestianni", "Entrou ao intervalo", "25", VERM,
           suave((t - T(0.2)) / 0.25) * suave((T(2.6) - t) / 0.25))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 620, "Benfica", "Tondela", 23, 3, VERM, suave((t - T(0.5)) / 0.3), rotulo="Remates")
    barra(q, 820, "Benfica", "Tondela", 10, 2, VERM, suave((t - T(2.4)) / 0.3), rotulo="À baliza")
    barra(q, 1020, "Benfica", "Tondela", 9, 1, VERM, suave((t - T(4.0)) / 0.3), rotulo="Cantos")
    k = suave((t - T(5.8)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1230, "AGENTE CLAUDIO: BENFICA 87% ✓", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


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
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 200, 1010, "INTERVALO · TV OFF", fonte(PRETO, 32), "creme", int(255 * k))
        pilula(d, W / 2 + 205, 1010, "2.ª PARTE · 3 GOLOS", fonte(PRETO, 32), "coral", int(255 * k))
    k = suave((t - T(5.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Benfica", "Tondela", abrev=("SLB", "TON"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Bola na Rede, Sapo, O Jogo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(7.0, "Como o Benfica virou|o 0-1 do intervalo?", 0, jogadores(), vista="cheio", placar="3–1",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 6.7

    # 1. contexto
    cena(7.6, "O Tondela|na Luz", 1, jogadores(mostrar={"duran"}), vista="cheio", placar="0–0", minuto="0'",
         sobreposicao=contexto)

    # 2. 10': Huarte remata de fora da área (vista da defesa do Benfica)
    pos = {"soares": (0.5, 0.97), "elk": (0.18, 0.88), "araujo": (0.40, 0.90), "circati": (0.60, 0.90),
           "banj": (0.82, 0.88), "barre": (0.42, 0.78), "sudakov": (0.62, 0.78), "kamin": (0.20, 0.66),
           "rafa": (0.50, 0.70), "luke": (0.80, 0.66), "duran": (0.50, 0.58),
           "huarte": (0.56, 0.68), "tomane": (0.50, 0.60), "felix": (0.46, 0.66), "cascavel": (0.24, 0.64),
           "helder": (0.76, 0.64), "medina": (0.50, 0.54), "carraca": (0.84, 0.50), "farru": (0.14, 0.50),
           "ferreira": (0.40, 0.44), "marques": (0.60, 0.44), "garcia": (0.5, 0.12)}
    mov = {"huarte": vai((0.62, 0.70), (0.56, 0.745), T(0.4), T(1.4), 99),
           "soares": [(0, 0.5, 0.97), (T(2.5), 0.5, 0.97), (T(2.9), 0.40, 0.975), (99, 0.40, 0.975)]}
    bola = [(0, 0.62, 0.70), (T(0.4), 0.62, 0.70), (T(1.4), 0.56, 0.745), (T(1.8), 0.56, 0.745), (T(2.7), 0.455, 1.0)]
    cena(5.4, "10' · De fora|da área", 2, jogadores(pos, mov, mostrar={"huarte"}), vista="cheio_defesa",
         placar="0–0", minuto="10'", golo=(T(2.75), "0–1", "Xabi Huarte"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.47, "texto": "remate de fora da área", "estilo": "coral",
                  "t0": T(2.9), "t1": 5.4},
                 {"tipo": "cone", "de": (0.56, 0.745), "t0": T(1.8), "t1": T(2.8)}],
         setas=[{"pts": [(0.56, 0.745), (0.455, 1.0)], "t0": T(1.8), "t1": T(2.7), "tipo": "remate"}],
         destaques=[("huarte", T(0.4), 5.4)])

    # 3. ~32': grande penalidade do Durán, falhada (vista do ataque)
    pos = {"garcia": (0.5, 0.03), "farru": (0.20, 0.10), "ferreira": (0.40, 0.09), "marques": (0.60, 0.09),
           "carraca": (0.80, 0.10), "medina": (0.42, 0.24), "huarte": (0.60, 0.24), "cascavel": (0.24, 0.20),
           "felix": (0.50, 0.28), "helder": (0.78, 0.20), "tomane": (0.50, 0.40),
           "soares": (0.5, 0.80), "elk": (0.15, 0.50), "araujo": (0.40, 0.52), "circati": (0.60, 0.52),
           "banj": (0.85, 0.50), "barre": (0.36, 0.22), "sudakov": (0.64, 0.22), "kamin": (0.22, 0.26),
           "rafa": (0.40, 0.18), "luke": (0.74, 0.28), "duran": (0.50, 0.16)}
    mov = {"duran": vai((0.50, 0.19), (0.50, 0.135), T(0.5), T(1.2), 99),
           "garcia": [(0, 0.5, 0.03), (T(2.3), 0.5, 0.03), (T(2.7), 0.57, 0.03), (99, 0.57, 0.03)]}
    bola = [(0, 0.50, 0.14), (T(1.9), 0.50, 0.14), (T(2.5), 0.57, 0.02), (99, 0.57, 0.02)]
    cena(5.9, "~32' · A grande|penalidade", 3, jogadores(pos, mov, mostrar={"duran", "garcia"}),
         vista="cheio_ataque", placar="0–1", minuto="32'", bola=bola, sobreposicao=penalti,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.07, "texto": "defendida", "estilo": "escuro",
                  "t0": T(2.9), "t1": 5.9},
                 {"tipo": "cone", "de": (0.50, 0.135), "t0": T(1.7), "t1": T(2.5)}],
         setas=[{"pts": [(0.50, 0.135), (0.57, 0.02)], "t0": T(1.9), "t1": T(2.5), "tipo": "remate"}],
         destaques=[("duran", T(0.4), 5.9)])

    # 4. 46'-52': entra Prestianni; remate de fora da área com desvio (vista do ataque)
    pos = {"garcia": (0.5, 0.03), "farru": (0.20, 0.10), "ferreira": (0.40, 0.09), "marques": (0.60, 0.09),
           "carraca": (0.80, 0.10), "medina": (0.42, 0.22), "huarte": (0.60, 0.22), "cascavel": (0.24, 0.18),
           "felix": (0.50, 0.26), "helder": (0.78, 0.18), "tomane": (0.50, 0.40),
           "soares": (0.5, 0.80), "elk": (0.15, 0.50), "araujo": (0.40, 0.52), "circati": (0.60, 0.52),
           "banj": (0.85, 0.50), "barre": (0.42, 0.30), "sudakov": (0.60, 0.30), "kamin": (0.26, 0.38),
           "rafa": (0.46, 0.34), "luke": (0.76, 0.30), "duran": (0.52, 0.18)}
    mov = {"kamin": vai((0.20, 0.42), (0.40, 0.255), T(1.6), T(3.2), 99),
           "garcia": [(0, 0.5, 0.03), (T(4.2), 0.5, 0.03), (T(4.6), 0.44, 0.03), (99, 0.44, 0.03)]}
    bola = [(0, 0.20, 0.42), (T(1.6), 0.20, 0.42), (T(3.2), 0.40, 0.255), (T(3.6), 0.40, 0.255),
            (T(4.3), 0.50, 0.12), (T(4.7), 0.545, 0.0)]
    cena(7.0, "52' · Prestianni|empata", 4, jogadores(pos, mov, mostrar={"kamin"}, subs=True),
         vista="cheio_ataque", placar="0–1", minuto="52'", golo=(T(4.75), "1–1", "Prestianni"), bola=bola,
         sobreposicao=cartao_presta,
         formas=[{"tipo": "rotulo", "x": 0.72, "y": 0.06, "texto": "com um desvio", "estilo": "coral",
                  "t0": T(4.5), "t1": 7.0},
                 {"tipo": "cone", "de": (0.40, 0.255), "t0": T(3.6), "t1": T(4.7)}],
         setas=[{"pts": [(0.40, 0.255), (0.545, 0.0)], "t0": T(3.6), "t1": T(4.7), "tipo": "remate"}],
         destaques=[("kamin", T(3.0), 7.0)])

    # 5. 66'-81': Pavlidis entra e marca duas vezes
    cena(8.6, "66'–81' · Pavlidis|vira o jogo", 5, jogadores(subs=True), vista="cheio", placar="1–1", minuto="66'",
         sobreposicao=golos_lista)

    # 6. os números
    cena(8.0, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="3–1",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(8.6, "Partilha com o teu|amigo benfiquista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.2
    return v, cenas


TIPO = "jogo"
TEMA = "Benfica 3-1 Tondela: 0-1 ao intervalo, uma grande penalidade falhada e três golos do banco"
MATCH_ID = "20261217-TP-benfica-tondela"
HORA = "12:30"
POSTS = {
    "tiktok": "0-1 ao intervalo, grande penalidade falhada… e o Benfica ganhou 3-1 com três golos do banco 😮 Como? "
              "#futebol #benfica #tacadeportugal #agenteclaudio #pavlidis",
    "instagram": "Benfica 3-1 Tondela (Taça de Portugal): o Tondela da II Liga fez o 0-1 aos 10', o Durán falhou a "
                 "grande penalidade e o Benfica só virou na 2.ª parte: Prestianni (52') e dois do Pavlidis (71' e "
                 "81'), todos saídos do banco. 23 remates contra 3 e a equipa nos quartos de final. O Agente "
                 "Claudio dava 87% ao Benfica ✅ #benfica #tacadeportugal #pavlidis #agenteclaudio +18 · joga "
                 "com responsabilidade",
    "youtube": {"titulo": "Benfica 3-1 Tondela: 0-1 ao intervalo e a virada #shorts",
                "descricao": "O Tondela marcou aos 10', o Durán falhou a grande penalidade e o Benfica virou com "
                             "três golos de suplentes. Os golos no quadro tático e os números do jogo.\n"
                             "#benfica #tacadeportugal #agenteclaudio"},
    "x": "Benfica 3-1 Tondela: 0-1 ao intervalo, grande penalidade falhada e três golos do banco (Prestianni e "
         "Pavlidis ×2). 23 remates contra 3. Agente Claudio: 87% Benfica ✅ #benfica #tacadeportugal",
}


def _desenho_tv(d, caixa):
    """Televisão: desligada ao intervalo, 3 golos depois."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 190, cy - 130, cx + 190, cy + 90), 26, fill=(34, 33, 31), outline=CREME, width=10)
    d.rounded_rectangle((cx - 160, cy - 102, cx + 160, cy + 62), 14, fill=(60, 58, 55))
    d.line((cx - 60, cy + 90, cx - 90, cy + 130), fill=CREME, width=10)
    d.line((cx + 60, cy + 90, cx + 90, cy + 130), fill=CREME, width=10)
    d.text((cx, cy - 20), "OFF", font=fonte(PRETO, 90), fill=CORAL, anchor="mm")
    d.text((cx, cy + 190), "0–1 · intervalo", font=fonte(PRETO, 54), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto que desligou a TV ao intervalo:", "desenho": _desenho_tv,
     "baixo": "Perdeu 3 golos do banco", "fala": "Eu dei 87% ao Benfica. Esperei foi pela 2.ª parte.",
     "legenda": "Quem desliga ao intervalo perde o melhor 📺🤖 #benfica #tacadeportugal #pavlidis "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Ao intervalo", "dir": "No fim",
     "desenho_esq": "placar:0–1", "desenho_dir": "placar:3–1",
     "baixo": "Benfica 3-1 Tondela: os três golos vieram do banco",
     "legenda": "A 2.ª parte foi outro jogo ⚽🤖 #benfica #tacadeportugal #tondela #agenteclaudio +18"},
]
