"""Roma 0-0 Sporting (Liga dos Campeões, 6.ª jornada da fase de liga, Olímpico, 8 dez 2026). Formato v2.

Fontes (verificadas a 8 dez 2026, à noite):
- ESPN (summary 401915288): 0-0 final; onzes e números das camisolas (Roma 3-4-2-1, Sporting 3-4-2-1);
  amarelos Felicíssimo 16', Hermoso 19', Araújo 41', Balerdi 46', Ba 57', Malen 73', Lulli 85', Simões 89', Altimira
  90+2' (9: 5 Sporting, 4 Roma); 45' Dybala por Mora; 56' De Roon e Pisilli; 75' Catamo e Debast; 83' Ghilardi;
  85' Zalazar e Simões; 88' Mancini. Posse 57-43, remates 13-13, à baliza 3 (Roma) e 4 (Sporting).
- Observador (crónica): árbitro István Kovács; Paulo Fonseca (Sporting) voltava ao Olímpico (orientou a Roma);
  ~35' contacto de Hermoso em Suárez na área, o árbitro deixou seguir e, depois do VAR, manteve (sem grande
  penalidade; Fonseca "muito irritado"); 44' golo de Malen anulado por fora de jogo; 59' Doumbia isolado após passe
  de Suárez, sem marcar; 65' golo de Suárez anulado por fora de jogo do Fresneda; 90' Catamo contorna Svilar e
  remata por cima. Sporting 8.º com 11 pontos "à condição" (jogos de quarta); faltam Barcelona e Man City.
- A Bola (liveblog): 36' Suárez cai na área após contacto com Hermoso, VAR manda rever, Kovács mantém (40');
  45' golo de Malen anulado; 65' golo de Suárez anulado, VAR confirma; 90' Catamo isolado após passe de Inácio,
  remata para fora; Fonseca mudou a baliza e o sistema para três centrais.
- 365Scores / Yahoo / ANSA: Roma 25.ª com 6 pontos, a 1 do 24.º (Bodo/Glimt, 7); Svilar o melhor em campo.
- Divergências: minuto da grande penalidade pedida (35'/36': segui o A Bola, 36'), do golo da Roma (44'/45': segui o
  Observador, 44') e quem passou a Catamo aos 90' (não nomeado na voz). A voz não diz quem foi o melhor em campo
  (Observador: Suárez; notas: Svilar). Fonseca "muito irritado" só no Observador: não vai na voz.
- Agente Claudio: o modelo dava 66% à Roma e o empate a 19%: acertou só no "Roma não ganha"; sem cartão de previsão.
Cores: Sporting verde; Roma a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE_SCP = (20, 130, 75)

TIPO = "jogo"
TEMA = "Roma 0-0 Sporting: 2 golos anulados e uma grande penalidade que o VAR mandou rever"
MATCH_ID = "20261208-UCL-roma-splisbon"
HORA = "12:30"
POSTS = {
    "tiktok": "0-0 em Roma… com 2 golos anulados e uma grande penalidade que o VAR mandou rever 👀 Era? "
              "#futebol #agenteclaudio #championsleague #sporting #futeboltiktok",
    "instagram": "Roma 0-0 Sporting: o Suárez caiu na área aos 36' (o VAR reviu e manteve), o Malen e o Suárez viram "
                 "golos anulados por fora de jogo e o Catamo atirou por cima aos 90'. O Sporting sobe ao 8.º lugar "
                 "com 11 pontos. Era grande penalidade? A (sim) ou B (não)? O Agente Claudio desenhou tudo no "
                 "quadro tático 🤖 #championsleague #sporting #roma #agenteclaudio +18",
    "youtube": {"titulo": "Roma 0-0 Sporting: 2 golos anulados e um VAR #shorts",
                "descricao": "Roma 0-0 Sporting na Liga dos Campeões explicado no quadro tático: a grande penalidade "
                             "que o VAR mandou rever, dois golos anulados e o 8.º lugar.\n"
                             "#championsleague #sporting #agenteclaudio"},
    "x": "Roma 0-0 Sporting: grande penalidade revista pelo VAR (36'), golo do Malen anulado (44'), golo do Suárez "
         "anulado (65'). Sporting em 8.º com 11 pontos. Era grande penalidade? 🤖 #championsleague #sporting",
}

FALAS = [
    ("Zero a zero... mas com dois golos anulados e uma grande penalidade que o VAR mandou rever. "
     "O que aconteceu em Roma?",
     "0-0… mas com 2 golos anulados e uma grande penalidade que o VAR mandou rever. O que aconteceu em Roma?"),
    ("A Roma, vigésima quinta, precisava de ganhar. O Sporting do Paulo Fonseca, que já treinou a Roma, "
     "entrou com três centrais.",
     "A Roma, 25.ª, precisava de ganhar. O Sporting do Paulo Fonseca, que já treinou a Roma, entrou com "
     "3 centrais."),
    ("Aos trinta e seis, o Suárez cai na área, num contacto do Ermôso. O árbitro manda seguir. "
     "O VAR manda rever... e ele mantém.",
     "Aos 36', o Suárez cai na área, num contacto do Hermoso. O árbitro manda seguir. O VAR manda rever… e ele "
     "mantém."),
    ("E aos quarenta e quatro, o Málen marca para a Roma. Fora de jogo. Zero a zero.",
     "E aos 44', o Malen marca para a Roma. Fora de jogo. 0-0."),
    ("Na segunda parte, o Suárez isola o Dúmbia, que não marca. Aos sessenta e cinco, o golo é do Suárez... "
     "mas o Fresneda estava fora de jogo.",
     "Na 2.ª parte, o Suárez isola o Doumbia, que não marca. Aos 65', o golo é do Suárez… mas o Fresneda estava "
     "fora de jogo."),
    ("No fim, o Catamo, que entrou aos setenta e cinco, passa pelo Svílar e remata por cima. Zero a zero até ao "
     "apito.",
     "No fim, o Catamo, que entrou aos 75', passa pelo Svilar e remata por cima. 0-0 até ao apito."),
    ("E os números? A Roma teve cinquenta e sete por cento da bola, mas cada equipa fez treze remates. "
     "E houve nove amarelos.",
     "E os números? A Roma teve 57% da bola, mas cada equipa fez 13 remates. E houve 9 amarelos."),
    ("O Sporting fica em oitavo, com onze pontos. Era grande penalidade no Suárez? A, sim. B, não. Comenta.",
     "O Sporting fica em 8.º, com 11 pontos. Era grande penalidade no Suárez? A, sim. B, não. Comenta."),
    ("Partilha com o teu amigo sportinguista que festejou o golo do Suárez e teve de se sentar. "
     "As previsões do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que festejou o golo do Suárez e teve de se sentar. As previsões do "
     "Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.62, 7.06, 7.06, 4.59, 7.83, 6.46, 6.84, 5.85, 8.88]

# ------------------------------------------------------------------ onzes (Sporting "a" ataca para cima)
SCP = {"silva": ("Rui Silva", 1, (0.50, 0.95)), "inacio": ("Inácio", 25, (0.28, 0.84)),
       "ba": ("Ba", 55, (0.50, 0.86)), "felicissimo": ("Felicíssimo", 73, (0.72, 0.84)),
       "araujo": ("Maxi Araújo", 20, (0.12, 0.68)), "altimira": ("Altimira", 5, (0.38, 0.70)),
       "andersen": ("Andersen", 4, (0.62, 0.70)), "fresneda": ("Fresneda", 22, (0.88, 0.68)),
       "doumbia": ("Doumbia", 77, (0.34, 0.52)), "guilherme": ("Luis Guilherme", 31, (0.66, 0.52)),
       "suarez": ("Suárez", 97, (0.50, 0.44))}
ROM = {"svilar": ("Svilar", 99, (0.50, 0.05)), "balerdi": ("Balerdi", 26, (0.28, 0.16)),
       "hermoso": ("Hermoso", 22, (0.50, 0.14)), "ndicka": ("Ndicka", 5, (0.72, 0.16)),
       "molina": ("Molina", 20, (0.12, 0.31)), "cristante": ("Cristante", 4, (0.38, 0.30)),
       "kone": ("Koné", 17, (0.62, 0.30)), "lulli": ("Lulli", 77, (0.88, 0.31)),
       "soule": ("Soulé", 18, (0.36, 0.42)), "mora": ("Mora", 86, (0.64, 0.42)),
       "malen": ("Malen", 14, (0.50, 0.50))}
# substituições por minuto (jid: (nome, número))
SUBS = {
    45: {"mora": ("Dybala", 21)},
    56: {"kone": ("De Roon", 15), "cristante": ("Pisilli", 61)},
    75: {"guilherme": ("Catamo", 10), "felicissimo": ("Debast", 6)},
    83: {"molina": ("Ghilardi", 87)},
}


def jogadores(pos=None, mov=None, mostrar=(), minuto=0, fora=()):
    out = {}
    trocas = {}
    for m, d_ in SUBS.items():
        if m <= minuto:
            trocas.update(d_)
    for eq, base_ in (("a", SCP), ("b", ROM)):
        for jid, (nome, num, xy) in base_.items():
            if jid in fora:
                continue
            if jid in trocas:
                nome, num = trocas[jid]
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
    pilula(d, W / 2, 760, "ROMA 0–0 SPORTING", f1, "escuro")  # já no frame 0
    k = suave((t - T(1.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2 GOLOS ANULADOS", f1, "coral", int(255 * k))
    k = suave((t - T(2.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1050, "1 GRANDE PENALIDADE", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
        pilula(d, W / 2, 1140, "REVISTA PELO VAR", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1290, "O QUE ACONTECEU?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    d = q.d
    k = suave((t - T(0.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 560, "ROMA · 25.ª · 5 PONTOS", fonte(SANS_B, 38), "escuro", int(255 * k))
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1420, "SPORTING · 3-4-2-1 · PAULO FONSECA", fonte(SANS_B, 34), "coral", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Roma", "Sporting", 57, 43, CORAL, suave((t - T(1.4)) / 0.3), suf="%", rotulo="Posse")
    barra(q, 860, "Roma", "Sporting", 13, 13, CORAL, suave((t - T(3.4)) / 0.3), rotulo="Remates")
    barra(q, 1080, "Roma", "Sporting", 4, 5, CORAL, suave((t - T(4.9)) / 0.3), rotulo="Cartões amarelos")


def pergunta(v, q, t):
    fundo(q, 470, 1450, 150)
    d = q.d
    k = suave((t - T(0.7)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 230, 620, "8.º", fonte(PRETO, 90), "coral", int(255 * k), pad=50)
        d.text((W / 2 - 60, 620), "SPORTING · 11 PTS", font=fonte(SANS_B, 40), fill=CREME + (int(255 * k),),
               anchor="lm")
    k = suave((t - T(1.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 230, 760, "25.º", fonte(PRETO, 90), "creme", int(255 * k), pad=40)
        d.text((W / 2 - 60, 760), "ROMA · 6 PTS", font=fonte(SANS_B, 40), fill=CREME + (int(255 * k),), anchor="lm")
    k = suave((t - T(1.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 920, "FALTAM: BARCELONA E MAN CITY", fonte(SANS_B, 36), "escuro", int(255 * k))
    k = suave((t - T(2.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1050, "GRANDE PENALIDADE?", fonte(PRETO, 60), "escuro", int(255 * k), pad=40)
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 200, 1210, "A · SIM", fonte(PRETO, 76), "creme", int(255 * k), pad=50)
    k = suave((t - T(4.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2 + 200, 1210, "B · NÃO", fonte(PRETO, 76), "coral", int(255 * k), pad=50)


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
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "65' · FESTA", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "FORA DE JOGO", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(5.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Roma", "Sporting", abrev=("ROM", "SCP"), cor_a=VERDE_SCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Observador, A Bola e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(REF_VOZ[0] + 0.3, "Zero a zero?|Dois golos anulados", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 6.2

    # 1. contexto e onzes
    cena(REF_VOZ[1] + 0.3, "O contexto|do jogo", 1, jogadores(mostrar={"suarez", "malen"}), vista="cheio",
         placar="0–0", minuto="0'", sobreposicao=contexto)

    # 2. 36': Luis Guilherme -> Suárez, contacto com Hermoso, VAR (vista do ataque do Sporting)
    pos = {"svilar": (0.50, 0.03), "balerdi": (0.30, 0.09), "hermoso": (0.46, 0.10), "ndicka": (0.66, 0.09),
           "molina": (0.14, 0.18), "cristante": (0.40, 0.20), "kone": (0.60, 0.20), "lulli": (0.86, 0.18),
           "soule": (0.34, 0.27), "mora": (0.66, 0.27), "malen": (0.50, 0.34), "silva": (0.50, 0.93),
           "inacio": (0.30, 0.50), "ba": (0.50, 0.54), "felicissimo": (0.70, 0.50), "araujo": (0.14, 0.34),
           "altimira": (0.38, 0.38), "andersen": (0.60, 0.38), "fresneda": (0.86, 0.32), "doumbia": (0.30, 0.22),
           "guilherme": (0.72, 0.30), "suarez": (0.52, 0.30)}
    mov = {"suarez": vai((0.52, 0.30), (0.50, 0.14), T(1.0), T(2.0), 99),
           "hermoso": vai((0.46, 0.10), (0.49, 0.12), T(1.2), T(2.0), 99)}
    bola = [(0, 0.72, 0.30), (T(0.4), 0.72, 0.30), (T(1.0), 0.52, 0.30), (T(1.2), 0.52, 0.30), (T(2.0), 0.50, 0.14),
            (99, 0.50, 0.14)]
    cena(REF_VOZ[2] + 0.3, "36' · Caiu na área|e o VAR?", 2, jogadores(pos, mov, mostrar={"suarez", "hermoso"}),
         vista="cheio_ataque", placar="0–0", minuto="36'", bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.80, "y": 0.10, "texto": "contacto", "estilo": "coral", "t0": T(2.5),
                  "t1": T(4.4)},
                 {"tipo": "rotulo", "x": 0.50, "y": 0.445, "texto": "VAR manda rever", "estilo": "escuro",
                  "t0": T(4.8), "t1": T(6.0)},
                 {"tipo": "rotulo", "x": 0.50, "y": 0.445, "texto": "decisão mantida", "estilo": "coral",
                  "t0": T(6.0), "t1": 7.3}],
         setas=[{"pts": [(0.72, 0.30), (0.52, 0.30)], "t0": T(0.4), "t1": T(1.0), "tipo": "passe", "n": 1}],
         destaques=[("suarez", T(1.8), 7.3), ("hermoso", T(2.2), 7.3)])

    # 3. 44': golo de Malen anulado (vista da defesa do Sporting)
    pos = {"silva": (0.50, 0.97), "inacio": (0.32, 0.90), "ba": (0.50, 0.92), "felicissimo": (0.68, 0.90),
           "araujo": (0.14, 0.80), "altimira": (0.40, 0.80), "andersen": (0.60, 0.80), "fresneda": (0.86, 0.80),
           "doumbia": (0.34, 0.66), "guilherme": (0.66, 0.66), "suarez": (0.50, 0.58),
           "svilar": (0.50, 0.40), "balerdi": (0.30, 0.52), "hermoso": (0.50, 0.50), "ndicka": (0.70, 0.52),
           "molina": (0.14, 0.60), "cristante": (0.40, 0.68), "kone": (0.60, 0.68), "lulli": (0.88, 0.60),
           "soule": (0.36, 0.78), "mora": (0.64, 0.76), "malen": (0.50, 0.86)}
    mov = {"malen": vai((0.46, 0.84), (0.50, 0.89), T(0.4), T(1.2), 99)}
    bola = [(0, 0.46, 0.84), (T(0.4), 0.46, 0.84), (T(1.0), 0.50, 0.89), (T(1.5), 0.50, 0.89), (T(2.0), 0.49, 1.0)]
    cena(REF_VOZ[3] + 0.3, "44' · Golo da Roma|anulado", 3, jogadores(pos, mov, mostrar={"malen"}),
         vista="cheio_defesa", placar="0–0", minuto="44'", bola=bola,
         formas=[{"tipo": "fora_jogo", "y": 0.84, "t0": T(2.4), "t1": 4.9},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "fora de jogo", "estilo": "coral", "t0": T(2.6),
                  "t1": 4.9}],
         setas=[{"pts": [(0.50, 0.89), (0.49, 1.0)], "t0": T(1.5), "t1": T(2.0), "tipo": "remate"}],
         destaques=[("malen", T(1.0), 4.9)])

    # 4. 59' Doumbia isolado; 65' golo de Suárez anulado por fora de jogo de Fresneda (vista do ataque)
    pos = {"svilar": (0.50, 0.03), "balerdi": (0.30, 0.10), "hermoso": (0.50, 0.10), "ndicka": (0.70, 0.10),
           "molina": (0.14, 0.20), "cristante": (0.40, 0.24), "kone": (0.60, 0.24), "lulli": (0.88, 0.20),
           "soule": (0.36, 0.32), "mora": (0.64, 0.32), "malen": (0.50, 0.40), "silva": (0.50, 0.93),
           "inacio": (0.30, 0.52), "ba": (0.50, 0.56), "felicissimo": (0.70, 0.52), "araujo": (0.12, 0.36),
           "altimira": (0.38, 0.40), "andersen": (0.60, 0.40), "fresneda": (0.78, 0.10), "doumbia": (0.34, 0.26),
           "guilherme": (0.66, 0.30), "suarez": (0.50, 0.30)}
    mov = {"doumbia": vai((0.34, 0.26), (0.40, 0.10), T(0.8), T(1.8), 99),
           "suarez": [(0, 0.50, 0.30), (T(0.4), 0.50, 0.30), (T(1.0), 0.52, 0.28), (T(3.8), 0.52, 0.28),
                      (T(4.4), 0.56, 0.12), (99, 0.56, 0.12)]}
    bola = [(0, 0.50, 0.30), (T(0.4), 0.50, 0.30), (T(1.8), 0.40, 0.10), (T(2.6), 0.40, 0.10), (T(3.0), 0.40, 0.16),
            (T(3.8), 0.52, 0.28), (T(4.4), 0.56, 0.12), (T(5.0), 0.50, 0.0)]
    cena(REF_VOZ[4] + 0.3, "65' · Golo do Suárez|anulado", 4,
         jogadores(pos, mov, mostrar={"doumbia", "suarez", "fresneda"}, minuto=56), vista="cheio_ataque",
         placar="0–0", minuto="65'", bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.50, "texto": "59' · isolado, sem golo", "estilo": "escuro",
                  "t0": T(2.0), "t1": T(3.6)},
                 {"tipo": "fora_jogo", "y": 0.095, "t0": T(5.6), "t1": 8.1},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.455, "texto": "Fresneda · fora de jogo", "estilo": "coral",
                  "t0": T(5.8), "t1": 8.1}],
         setas=[{"pts": [(0.52, 0.28), (0.40, 0.10)], "t0": T(0.8), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.56, 0.12), (0.50, 0.0)], "t0": T(4.4), "t1": T(5.0), "tipo": "remate"}],
         destaques=[("doumbia", T(1.8), T(3.6)), ("fresneda", T(5.8), 8.1)])

    # 5. 90': Catamo contorna Svilar e remata por cima (vista do ataque)
    pos = {"svilar": (0.50, 0.03), "balerdi": (0.30, 0.10), "hermoso": (0.46, 0.09), "ndicka": (0.68, 0.10),
           "molina": (0.16, 0.18), "cristante": (0.40, 0.18), "kone": (0.62, 0.18), "lulli": (0.86, 0.18),
           "soule": (0.36, 0.34), "mora": (0.78, 0.38), "malen": (0.50, 0.42), "silva": (0.50, 0.93),
           "inacio": (0.30, 0.50), "ba": (0.50, 0.54), "felicissimo": (0.70, 0.50), "araujo": (0.14, 0.34),
           "altimira": (0.38, 0.40), "andersen": (0.60, 0.40), "fresneda": (0.86, 0.30), "doumbia": (0.30, 0.28),
           "guilherme": (0.64, 0.32), "suarez": (0.50, 0.30)}
    mov = {"guilherme": [(0, 0.64, 0.32), (T(0.8), 0.64, 0.32), (T(2.0), 0.58, 0.16), (T(3.0), 0.52, 0.07),
                         (99, 0.52, 0.07)],
           "svilar": vai((0.50, 0.03), (0.44, 0.10), T(2.0), T(2.9), 99)}
    bola = [(0, 0.64, 0.32), (T(0.8), 0.64, 0.32), (T(2.0), 0.58, 0.16), (T(3.0), 0.52, 0.07), (T(3.5), 0.52, 0.0)]
    cena(REF_VOZ[5] + 0.3, "90' · O Catamo|e o Svilar", 5,
         jogadores(pos, mov, mostrar={"guilherme", "svilar"}, minuto=83, fora={"suarez", "doumbia"}),
         vista="cheio_ataque", placar="0–0", minuto="90'", bola=bola,
         formas=[{"tipo": "cone", "de": (0.52, 0.07), "t0": T(3.0), "t1": T(3.7)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.50, "texto": "remate por cima", "estilo": "coral",
                  "t0": T(3.6), "t1": 6.7}],
         setas=[{"pts": [(0.64, 0.32), (0.58, 0.16), (0.52, 0.07)], "t0": T(0.8), "t1": T(3.0), "tipo": "conducao"},
                {"pts": [(0.52, 0.07), (0.52, 0.0)], "t0": T(3.0), "t1": T(3.5), "tipo": "remate"}],
         destaques=[("guilherme", T(2.0), 6.7), ("svilar", T(2.3), 6.7)])

    # 6. números
    cena(REF_VOZ[6] + 0.3, "Os números que|ninguém te mostrou", 6, jogadores(minuto=90), vista="cheio",
         placar="0–0", minuto="FIM", sobreposicao=numeros)

    # 7. classificação e pergunta A/B
    cena(REF_VOZ[7] + 0.3, "Era grande|penalidade?", 7, jogadores(minuto=90), vista="cheio", placar="0–0",
         minuto="FIM", sobreposicao=pergunta)

    # 8. partilha (fecho)
    c = cena(REF_VOZ[8] + 0.3, "Partilha com o teu|amigo sportinguista", 8, jogadores(minuto=90), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 7.0
    return v, cenas


def _desenho_var(d, caixa):
    """Monitor do VAR: ecrã com um 'V' e uma lupa."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 190, cy - 130, cx + 190, cy + 100), radius=24, fill=(34, 33, 31), outline=CORAL,
                        width=12)
    d.rectangle((cx - 40, cy + 100, cx + 40, cy + 140), fill=CORAL)
    d.rectangle((cx - 110, cy + 140, cx + 110, cy + 160), fill=CORAL)
    d.line((cx - 90, cy - 70, cx - 20, cy + 40), fill=CREME, width=24)
    d.line((cx - 20, cy + 40, cx + 90, cy - 80), fill=CREME, width=24)
    d.ellipse((cx + 60, cy - 120, cx + 160, cy - 20), outline=CORAL, width=10)
    d.line((cx + 150, cy - 30, cx + 190, cy + 20), fill=CORAL, width=14)


MEMES = [
    {"modelo": "reacao", "topo": "O Sporting em Roma:", "desenho": _desenho_var,
     "baixo": "2 golos anulados, 1 grande penalidade revista e o placar na mesma",
     "fala": "Zero a zero. Mas foi um zero com muito trabalho.",
     "legenda": "O VAR trabalhou mais do que o relvado 😅🤖 Roma 0-0 Sporting explicado no vídeo. "
                "#championsleague #sporting #roma #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O que o adepto festejou", "dir": "O que ficou no placar",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:0–0",
     "baixo": "Fora de jogo aos 65': o golo que durou o tempo de um abraço",
     "legenda": "Festejar cedo demais é um desporto 😅 #championsleague #sporting #roma #agenteclaudio +18"},
]
