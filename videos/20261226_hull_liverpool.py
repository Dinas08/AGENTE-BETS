"""Hull 1-1 Liverpool (Premier League, Boxing Day, MKM Stadium, 26 dez 2026). Formato v2.

Fontes (verificadas a 26 dez 2026, à noite):
- ESPN (summary 401878733): 45+1' Mac Allister (cabeça, perto da baliza, assist. Szoboszlai após canto);
  60' Egan (assist. Sorba Thomas, cruzamento); 54' Mendy sai lesionado (entra McNair); 71' Wirtz por Frimpong.
  Remates à baliza 7-3 (fonte única, ESPN), cantos 8-2, posse 68,5%-31,5%. Onzes e números do ESPN.
  Classificação antes do jogo (ESPN, 24/12): Liverpool 4.º com 29 pontos, Hull 9.º com 24.
- Sky Sports (Gomez e Iraola): Ilyas Ansah apanhou o Gomez na área do Liverpool; o árbitro Darren England parou o
  jogo SEM marcar falta e mandou o Gomez sair do campo cerca de 60 s, sem pedido de assistência; o Egan marcou 47 s
  depois, com o Liverpool a 10. Iraola: o árbitro "made a lot of mistakes in a row"; Gomez: "it's cost us because we're
  a man down"; Carragher: "absolutely ridiculous" que a equipa lesionada fique em desvantagem; Redknapp compreende a
  decisão mas admite que custou caro.
- Liverpoolfc.com (crónica): Isak, cara a cara, defendido por Tzolakis; Alisson defende remate do Belloumi.
- Divergências: minuto do 1-1 (ESPN 60', LFC 61': segui o ESPN); remates e posse (ESPN 21-11 e 68,5%; outra
  fonte 12 remates e 71%): na voz digo só "quase setenta por cento de posse" e uso os cantos e os remates à baliza
  do ESPN. O LFC não nomeia quem cruzou: segui o ESPN (Sorba Thomas).
- Agente Claudio: o modelo dava 47% ao Liverpool (Hull 27%, empate 26%); o empate falhou o resultado: sem cartão.
Cores: Liverpool a vermelho (equipamento não confirmado); Hull a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 40, 50)

TIPO = "jogo"
TEMA = "Hull 1-1 Liverpool: 47 segundos com dez em campo e o golo do empate"
MATCH_ID = "20261226-E0-hull-liverpool"
HORA = "12:30"
POSTS = {
    "tiktok": "47 segundos com dez em campo… e o Hull empatou 😳 O Gomez saiu sem ser falta. Justo? #liverpool "
              "#premierleague #hull #futebol #analisetatica",
    "instagram": "Hull 1-1 Liverpool: o Gomez foi mandado sair do campo sem falta marcada e o Egan marcou 47 segundos "
                 "depois. O Liverpool teve quase 70% de posse e 8 cantos contra 2. O modelo do Agente Claudio dava "
                 "47% ao Liverpool (Hull 27%, empate 26%). Justo ou não? Link na bio. 🤖⚽ #liverpool #premierleague "
                 "#hull #futebol #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Hull 1-1 Liverpool: 47 segundos com dez em campo #shorts",
                "descricao": "O Gomez saiu do campo sem falta marcada e o Hull empatou 47 segundos depois. "
                             "O jogo explicado no quadro tático.\nAnálise estatística, não é aconselhamento "
                             "financeiro. +18\n#shorts #liverpool #premierleague"},
    "x": "Hull 1-1 Liverpool: o Gomez saiu do campo sem falta marcada e o Egan empatou 47 segundos depois. O "
         "Liverpool teve quase 70% de posse e 8 cantos contra 2. Justo? +18 #Liverpool #PremierLeague",
}


def regra_desenho(d, caixa):
    """Relógio de 47 segundos com um jogador a menos."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 250, cy - 100, cx + 250, cy + 100), radius=24, fill=(30, 29, 27), outline=CORAL, width=5)
    d.text((cx - 105, cy), "10", font=fonte(PRETO, 110), fill=CREME, anchor="mm")
    d.text((cx + 5, cy), "vs", font=fonte(PRETO, 48), fill=CORAL, anchor="mm")
    d.text((cx + 115, cy), "11", font=fonte(PRETO, 110), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O Liverpool a sair do campo 47 segundos:", "desenho": regra_desenho,
     "baixo": "O Hull, 47 segundos depois", "fala": "Só fui buscar um café. Voltei e já estava 1-1.",
     "legenda": "47 segundos chegaram para mudar o jogo em Hull. Justo ou não? Diz-nos nos comentários 👇 "
                "#liverpool #hull #premierleague #futebol #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Liverpool ao intervalo", "dir": "O adepto no fim",
     "desenho_esq": "placar:0–1", "desenho_dir": "placar:1–1",
     "baixo": "Com quase 70% de posse e 8 cantos…",
     "legenda": "Expectativa vs realidade no MKM Stadium. #liverpool #hull #premierleague #futebol +18"},
]

FALAS = [
    ("Quarenta e sete segundos com dez em campo. E foi nesses segundos que o Hull empatou ao Liverpool. "
     "Como?",
     "47 segundos com 10 em campo. E foi nesses segundos que o Hull empatou ao Liverpool. Como?"),
    ("O Liverpool, quarto da tabela, visitava o Hull, nono. Sem o Araújo, castigado, e um Hull cheio de baixas.",
     "O Liverpool, 4.º da tabela, visitava o Hull, 9.º. Sem o Araújo, castigado, e um Hull cheio de baixas."),
    ("Aos quarenta e cinco mais um, canto do Szoboslai e o Mac Alister cabeceia. Zero a um ao intervalo.",
     "Aos 45+1', canto do Szoboszlai e o Mac Allister cabeceia. 0-1 ao intervalo."),
    ("O Liverpool mandava no jogo, e o Isak ainda teve um cara a cara, mas o Tzolákis defendeu.",
     "O Liverpool mandava no jogo, e o Isak ainda teve um cara a cara, mas o Tzolakis defendeu."),
    ("Aos cinquenta e nove, o Ansa cai em cima do Gomez, na área. O árbitro pára o jogo, não marca falta e manda o "
     "Gomez sair do campo.",
     "Aos 59', o Ansah apanha o Gomez, na área. O árbitro pára o jogo, não marca falta e manda o Gomez sair do "
     "campo."),
    ("Quarenta e sete segundos depois, o Sorba Tomás cruza e o Ígan marca, contra dez. Um a um.",
     "47 segundos depois, o Sorba Thomas cruza e o Egan marca, contra 10. 1-1."),
    ("O Irauóla disse que o árbitro cometeu muitos erros seguidos. O Carrégar chamou-lhe ridículo. O Gomez "
     "resumiu: custou-nos, porque ficámos com menos um.",
     "O Iraola disse que o árbitro cometeu muitos erros seguidos. O Carragher chamou-lhe ridículo. O Gomez "
     "resumiu: custou-nos, porque ficámos com menos um."),
    ("O Liverpool teve quase setenta por cento de posse e oito cantos, contra dois. Mas só um ponto. O Agente "
     "dava quarenta e sete por cento ao Liverpool.",
     "O Liverpool teve quase 70% de posse e 8 cantos, contra 2. Mas só 1 ponto. O Agente dava 47% ao Liverpool."),
    ("Partilha com o teu amigo do Liverpool que foi buscar um café aos oitenta e nove e perdeu tudo. As previsões "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo do Liverpool que foi buscar um café e perdeu os 47 segundos. As previsões estão na "
     "rede vizinha, link na bio."),
]
REF_VOZ = [5.96, 6.08, 5.69, 5.20, 7.39, 5.20, 8.55, 8.44, 8.17]

LIV = {"alisson": ("Alisson", 1, (0.50, 0.95)), "jacquet": ("Jacquet", 5, (0.38, 0.84)),
       "gomez": ("Gomez", 2, (0.62, 0.84)), "kerkez": ("Kerkez", 6, (0.15, 0.80)),
       "frimpong": ("Frimpong", 30, (0.85, 0.80)), "nyoni": ("Nyoni", 42, (0.50, 0.70)),
       "mac": ("Mac Allister", 10, (0.34, 0.62)), "szobo": ("Szoboszlai", 8, (0.66, 0.62)),
       "ngumoha": ("Ngumoha", 73, (0.80, 0.47)), "isak": ("Isak", 9, (0.50, 0.44)),
       "munoz": ("Víctor Muñoz", 23, (0.20, 0.47))}
HUL = {"tzolakis": ("Tzolakis", 19, (0.50, 0.05)), "egan": ("Egan", 15, (0.38, 0.16)),
       "ajayi": ("Ajayi", 6, (0.62, 0.16)), "mendy": ("Mendy", 32, (0.15, 0.20)),
       "norton": ("Norton-Cuffy", 18, (0.85, 0.20)), "gourna": ("Gourna-Douath", 29, (0.50, 0.30)),
       "slater": ("Slater", 27, (0.34, 0.33)), "crooks": ("Crooks", 25, (0.66, 0.33)),
       "thomas": ("Sorba Thomas", 7, (0.22, 0.40)), "ansah": ("Ansah", 28, (0.50, 0.46)),
       "belloumi": ("Belloumi", 10, (0.78, 0.40))}
SUBS = {"mendy": ("McNair", 17)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", LIV), ("b", HUL)):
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
    pilula(d, W / 2, 760, "47 SEGUNDOS", f2, "creme", pad=50)  # já no frame 0
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 940, "COM 10 EM CAMPO", f1, "coral", int(255 * k))
    k = suave((t - T(3.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1110, "HULL 1–1 LIVERPOOL", f1, "escuro", int(255 * k))
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1270, "COMO?", f1, "coral", int(255 * k))


def sem_falta(v, q, t):
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1350, "SEM FALTA MARCADA", fonte(PRETO, 44), "escuro", int(255 * k))


def relogio47(v, q, t):
    k = suave((t - T(0.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1350, "47 SEGUNDOS DEPOIS", fonte(PRETO, 44), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 440, W, 1480), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 620, "Hull", "Liverpool", 2, 8, VERM, suave((t - T(2.3)) / 0.3), rotulo="Cantos")
    barra(q, 840, "Hull", "Liverpool", 3, 7, VERM, suave((t - T(3.6)) / 0.3), rotulo="Remates à baliza")
    k = suave((t - T(1.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "QUASE 70% DE POSSE · 1 PONTO", fonte(PRETO, 44), "coral", int(255 * k))
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1200, "O AGENTE DAVA 47% AO LIVERPOOL", fonte(SANS_B, 38), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "CAFÉ ☕", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "47 S · 1–1", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Hull", "Liverpool", abrev=("HUL", "LIV"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, Liverpoolfc.com e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.5, "47 segundos com dez|e o Hull empatou?", 0, jogadores(), vista="cheio",
             placar="1–1", minuto="FIM", sobreposicao=gancho)
    c.t_capa = REF_VOZ[0]

    cena(REF_VOZ[1] + 0.4, "O contexto|do jogo", 1, jogadores(mostrar={"isak", "ansah"}), vista="cheio",
         placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Liverpool · 4.º · 29 pontos", "estilo": "escuro",
                  "t0": T(0.3), "t1": T(2.6)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.245, "texto": "Hull · 9.º · 24 pontos", "estilo": "coral",
                  "t0": T(2.7), "t1": REF_VOZ[1] + 0.4}])

    # 45+1': canto do Szoboszlai, Mac Allister cabeceia (vista do ataque do Liverpool)
    pos = {"tzolakis": (0.5, 0.03), "egan": (0.40, 0.07), "ajayi": (0.58, 0.07), "mendy": (0.28, 0.09),
           "norton": (0.72, 0.09), "gourna": (0.50, 0.13), "slater": (0.38, 0.12), "crooks": (0.62, 0.12),
           "thomas": (0.30, 0.20), "ansah": (0.52, 0.28), "belloumi": (0.70, 0.22),
           "isak": (0.46, 0.10), "ngumoha": (0.66, 0.11), "munoz": (0.34, 0.11), "jacquet": (0.40, 0.46),
           "gomez": (0.60, 0.46), "kerkez": (0.16, 0.44), "frimpong": (0.86, 0.44), "nyoni": (0.50, 0.38),
           "szobo": (0.97, 0.01), "alisson": (0.5, 0.62), "mac": (0.52, 0.22)}
    mov = {"mac": vai((0.52, 0.22), (0.52, 0.07), T(1.6), T(2.3), 99),
           "tzolakis": [(0, 0.5, 0.03), (T(3.3), 0.5, 0.03), (T(3.6), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.97, 0.01), (T(1.2), 0.97, 0.01), (T(2.3), 0.52, 0.07), (T(2.8), 0.52, 0.07), (T(3.3), 0.545, 0.0)]
    cena(REF_VOZ[2] + 0.4, "45+1' · O canto|e a cabeça", 2, jogadores(pos, mov, mostrar={"szobo", "mac"}),
         vista="cheio_ataque", placar="0–0", minuto="45+1'", golo=(T(3.35), "0–1", "Mac Allister"), bola=bola,
         setas=[{"pts": [(0.97, 0.01), (0.52, 0.07)], "t0": T(1.2), "t1": T(2.3), "tipo": "passe", "n": 1},
                {"pts": [(0.52, 0.07), (0.545, 0.0)], "t0": T(2.8), "t1": T(3.3), "tipo": "remate"}],
         destaques=[("szobo", T(1.0), T(2.0)), ("mac", T(2.0), REF_VOZ[2] + 0.4)])

    # Isak, cara a cara defendido
    pos = {"tzolakis": (0.5, 0.04), "egan": (0.40, 0.14), "ajayi": (0.60, 0.14), "mendy": (0.22, 0.12),
           "norton": (0.80, 0.12), "gourna": (0.50, 0.24), "slater": (0.36, 0.22), "crooks": (0.64, 0.22),
           "thomas": (0.26, 0.30), "ansah": (0.52, 0.40), "belloumi": (0.74, 0.30),
           "isak": (0.50, 0.30), "ngumoha": (0.72, 0.26), "munoz": (0.30, 0.26), "jacquet": (0.40, 0.50),
           "gomez": (0.60, 0.50), "kerkez": (0.16, 0.44), "frimpong": (0.86, 0.44), "nyoni": (0.50, 0.42),
           "szobo": (0.66, 0.38), "alisson": (0.5, 0.64), "mac": (0.36, 0.38)}
    mov = {"isak": vai((0.50, 0.30), (0.50, 0.12), T(2.2), T(3.2), 99)}
    bola = [(0, 0.50, 0.30), (T(2.2), 0.50, 0.30), (T(3.2), 0.50, 0.12), (T(3.7), 0.50, 0.12), (T(4.1), 0.5, 0.0),
            (T(4.6), 0.5, 0.05)]
    cena(REF_VOZ[3] + 0.4, "O cara a cara|do Isak", 3, jogadores(pos, mov, mostrar={"isak", "tzolakis"}),
         vista="cheio_ataque", placar="0–1", minuto="1.ª parte", bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "defesa do Tzolakis", "estilo": "coral",
                  "t0": T(4.1), "t1": REF_VOZ[3] + 0.4}],
         setas=[{"pts": [(0.50, 0.12), (0.5, 0.0)], "t0": T(3.7), "t1": T(4.1), "tipo": "remate"}],
         destaques=[("isak", T(1.8), REF_VOZ[3] + 0.4)])

    # 59': Gomez apanhado na área e mandado sair do campo (vista da defesa do Liverpool)
    pos = {"alisson": (0.5, 0.97), "jacquet": (0.40, 0.89), "kerkez": (0.20, 0.86), "frimpong": (0.82, 0.86),
           "nyoni": (0.50, 0.76), "mac": (0.36, 0.72), "szobo": (0.64, 0.72), "isak": (0.46, 0.60),
           "ngumoha": (0.72, 0.60), "munoz": (0.28, 0.60), "tzolakis": (0.5, 0.40), "egan": (0.44, 0.74),
           "ajayi": (0.56, 0.74), "mendy": (0.18, 0.68), "norton": (0.84, 0.68), "gourna": (0.50, 0.68),
           "slater": (0.38, 0.66), "crooks": (0.62, 0.66), "thomas": (0.22, 0.76), "belloumi": (0.76, 0.76)}
    mov = {"gomez": [(0, 0.60, 0.88), (T(5.6), 0.60, 0.88), (T(6.7), 1.08, 0.88), (99, 1.08, 0.88)],
           "ansah": vai((0.40, 0.80), (0.58, 0.89), T(0.8), T(1.8), 99)}
    cena(REF_VOZ[4] + 0.4, "59' · Gomez|fora do campo", 4,
         jogadores(pos, mov, mostrar={"gomez"}, subs=True), vista="cheio_defesa", placar="0–1",
         minuto="59'", sobreposicao=sem_falta,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.52, "texto": "o árbitro pára o jogo", "estilo": "escuro",
                  "t0": T(3.4), "t1": T(5.4)}],
         destaques=[("gomez", T(1.4), REF_VOZ[4] + 0.4), ("ansah", T(0.8), T(2.2))])

    # 60': Thomas cruza, Egan marca (vista da defesa do Liverpool, sem Gomez)
    pos = {"alisson": (0.5, 0.97), "jacquet": (0.42, 0.90), "kerkez": (0.24, 0.88), "frimpong": (0.78, 0.88),
           "nyoni": (0.52, 0.80), "mac": (0.36, 0.76), "szobo": (0.66, 0.76), "isak": (0.48, 0.58),
           "ngumoha": (0.74, 0.60), "munoz": (0.30, 0.60), "tzolakis": (0.5, 0.40), "ajayi": (0.54, 0.74),
           "mendy": (0.18, 0.68), "norton": (0.84, 0.68), "gourna": (0.50, 0.70), "slater": (0.40, 0.70),
           "crooks": (0.62, 0.72), "belloumi": (0.74, 0.74), "ansah": (0.40, 0.80), "thomas": (0.22, 0.72)}
    mov = {"egan": vai((0.40, 0.76), (0.62, 0.91), T(1.6), T(2.6), 99),
           "gomez": [(0, 1.08, 0.88), (99, 1.08, 0.88)],
           "alisson": [(0, 0.5, 0.97), (T(3.6), 0.5, 0.97), (T(3.9), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.22, 0.72), (T(1.6), 0.22, 0.72), (T(2.6), 0.62, 0.91), (T(3.0), 0.62, 0.91), (T(3.6), 0.56, 1.0)]
    cena(REF_VOZ[5] + 0.4, "60' · Cruzamento|e golo", 5,
         jogadores(pos, mov, mostrar={"thomas", "egan"}, subs=True, fora={"gomez"}), vista="cheio_defesa",
         placar="0–1", minuto="60'", golo=(T(3.65), "1–1", "Egan"), bola=bola, sobreposicao=relogio47,
         setas=[{"pts": [(0.22, 0.72), (0.62, 0.91)], "t0": T(1.6), "t1": T(2.6), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.91), (0.56, 1.0)], "t0": T(3.0), "t1": T(3.6), "tipo": "remate"}],
         destaques=[("thomas", T(1.2), T(2.2)), ("egan", T(2.4), REF_VOZ[5] + 0.4)])

    # reações
    cena(REF_VOZ[6] + 0.4, "As reações|a quente", 6, jogadores(subs=True, fora={"gomez"}), vista="cheio",
         placar="1–1", minuto="FIM",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Iraola: «muitos erros seguidos»",
                  "estilo": "escuro", "t0": T(0.3), "t1": T(3.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Carragher: «ridículo»", "estilo": "coral",
                  "t0": T(3.4), "t1": T(5.4)},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Gomez: «custou-nos»", "estilo": "escuro",
                  "t0": T(5.4), "t1": REF_VOZ[6] + 0.4}])

    cena(REF_VOZ[7] + 0.4, "Os números que|ninguém te mostrou", 7, jogadores(subs=True), vista="cheio",
         placar="1–1", minuto="FIM", sobreposicao=numeros)

    c = cena(REF_VOZ[8] + 0.4, "Partilha com o teu|amigo do Liverpool", 8, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = REF_VOZ[8]
    return v, cenas
