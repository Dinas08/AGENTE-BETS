"""Benfica 6-1 OFI Crete (Liga Europa, fase de liga, jornada 6, Estádio da Luz, 10 dez 2026, 20h00). Formato V2.

Fontes (verificadas a 10 dez 2026; Maisfutebol e O Jogo deram 403 no artigo completo, só resumos de pesquisa):
- ESPN (summary 401915491): 6' Pavlidis; 12' Echeverri (assist. Schjelderup); 29' Bah (de fora da área, assist.
  Prestianni; Banjaqui rendeu-o aos 30'); 49' Aursnes (após canto); 52' Schjelderup (após canto); 66' Fountas
  (OFI, remate de fora; assist. Athanasiou); 82' Lukébakio (assist. Anísio Cabral, ambos suplentes). 3-0 ao
  intervalo. Remates 25-4, à baliza 14-2, posse 67-33. Onzes e números das camisolas do ESPN (Benfica 4-2-3-1,
  OFI 3-4-2-1).
- Portugoal, VAVEL, resumos de O Jogo/Maisfutebol: 6-1, seis marcadores diferentes, derrota anterior por 0-4 em
  Plzen (26 nov), 5 vitórias em 6 jogos. NÃO digo o treinador, nem a posição exata (fontes divergem), nem a lesão
  do Bah (só o ESPN a refere). Assistência do 5-0: ESPN diz Palhinha, VAVEL não diz; a voz não diz.
  Aursnes: ESPN "após canto"; VAVEL "cruzamento do Banjaqui": sigo a maioria (canto).
- Agente Claudio: o modelo dava 82% ao Benfica e acertou (sem dica publicada nesta peça): não mostro cartão.
Cores: Benfica vermelho; OFI a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (190, 25, 40)

TIPO = "jogo"
TEMA = "Benfica 6-1 OFI Crete: de 0-4 em Plzen a seis golos na Luz"
MATCH_ID = "20261210-UEL-benfica-oficrete"
HORA = "12:30"
POSTS = {
    "tiktok": "Perdeu 0-4 em Plzen e duas semanas depois marcou seis na Luz 🤯 Seis golos, seis marcadores "
              "diferentes. #benfica #ligaeuropa #futebol #agenteclaudio #futeboltiktok",
    "instagram": "De 0-4 em Plzen a 6-1 na Luz 🔴🤖 Seis golos, seis marcadores diferentes, 14 remates à baliza "
                 "contra 2. A análise no quadro tático. #benfica #ligaeuropa #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Benfica 6-1 OFI: de 0-4 em Plzen a seis golos #shorts",
                "descricao": "Seis golos, seis marcadores e dois golos em 3 minutos depois de cantos. O jogo "
                             "explicado no quadro tático.\n#benfica #ligaeuropa #futebol #agenteclaudio"},
    "x": "Perdeu 0-4 em Plzen. Duas semanas depois: 6-1 ao OFI, seis marcadores diferentes e 14 remates à baliza "
         "contra 2. #Benfica #LigaEuropa",
}

FALAS = [
    ("Perdeu quatro a zero em Plzen. Duas semanas depois, o Benfica marcou seis na Luz, com seis marcadores "
     "diferentes. Como?",
     "Perdeu 4-0 em Plzen. Duas semanas depois, o Benfica marcou 6 na Luz, com 6 marcadores diferentes. Como?"),
    ("Contra o OFI Creta, o Benfica jogou em quatro, dois, três, um. E aos seis minutos, o Pavlidis abre.",
     "Contra o OFI Creta, o Benfica joga em 4-2-3-1. E aos 6', o Pavlidis abre."),
    ("Aos doze, o Schjelderup serve, e o Echeverri faz o segundo.",
     "Aos 12', o Schjelderup serve e o Echeverri faz o 2-0."),
    ("Aos vinte e nove, o Bah recebe do Prestianni e remata de fora da área. Três a zero ao intervalo.",
     "Aos 29', o Bah recebe do Prestianni e remata de fora da área. 3-0 ao intervalo."),
    ("Na segunda parte, dois golos em três minutos, os dois depois de cantos. O Aursnes aos quarenta e nove, "
     "o Schjelderup aos cinquenta e dois. Cinco a zero.",
     "2.ª parte: 2 golos em 3 minutos, os dois depois de cantos. Aursnes aos 49', Schjelderup aos 52'. 5-0."),
    ("O OFI ainda reduz aos sessenta e seis, com um remate de longe. Mas aos oitenta e dois, o Lukébakio, "
     "que entrou do banco, fecha as contas, com passe do Anísio Cabral, também do banco.",
     "O OFI reduz aos 66', com um remate de longe. Aos 82', o Lukébakio, do banco, fecha as contas, com passe do "
     "Anísio Cabral, também do banco."),
    ("O Benfica fez vinte e cinco remates, catorze à baliza. O OFI, quatro, e só dois enquadrados.",
     "O Benfica fez 25 remates, 14 à baliza. O OFI, 4, e só 2 enquadrados."),
    ("Partilha com o teu amigo benfiquista que jurava que a Europa estava perdida depois de Plzen. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que jurava que a Europa estava perdida depois de Plzen. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [6.84, 5.75, 3.54, 5.58, 8.66, 10.31, 5.36, 9.04]

BEN = {"trubin": ("Trubin", 1, (0.50, 0.95)), "dahl": ("Dahl", 26, (0.15, 0.80)),
       "araujo": ("Tomás Araújo", 44, (0.38, 0.84)), "circati": ("Circati", 3, (0.62, 0.84)),
       "bah": ("Bah", 6, (0.85, 0.80)), "palhinha": ("Palhinha", 36, (0.38, 0.68)),
       "aursnes": ("Aursnes", 8, (0.62, 0.68)), "prestianni": ("Prestianni", 25, (0.20, 0.52)),
       "echeverri": ("Echeverri", 30, (0.50, 0.52)), "schjel": ("Schjelderup", 21, (0.80, 0.52)),
       "pavlidis": ("Pavlidis", 14, (0.50, 0.42))}
OFI = {"christo": ("Christogeorgos", 31, (0.50, 0.05)), "shelis": ("Shelis", 16, (0.50, 0.15)),
       "krizm": ("Krizmanic", 2, (0.28, 0.17)), "karach": ("Karachalios", 6, (0.72, 0.17)),
       "bouch": ("Bouchalakis", 41, (0.40, 0.28)), "andro": ("Androutsos", 14, (0.60, 0.28)),
       "athan": ("Athanasiou", 3, (0.15, 0.30)), "kost": ("Kostoulas", 5, (0.85, 0.30)),
       "nuss": ("Nuss", 18, (0.38, 0.38)), "cantal": ("Cantalapiedra", 10, (0.62, 0.38)),
       "fountas": ("Fountas", 11, (0.50, 0.45))}
SUBS = {"bah": ("Banjaqui", 58), "echeverri": ("Sudakov", 10), "pavlidis": ("Anísio Cabral", 72),
        "prestianni": ("Lukébakio", 11), "dahl": ("El Karouani", 34)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, b in (("a", BEN), ("b", OFI)):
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
    pilula(d, W / 2, 760, "PLZEN 4–0 BENFICA", f1, "escuro")
    k = suave((t - T(1.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2 SEMANAS DEPOIS", f1, "coral", int(255 * k))
    k = suave((t - T(3.5)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "6–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.8)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def corners(v, q, t):
    d = q.d
    k = suave((t - T(0.9)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1180, "2 GOLOS · 3 MINUTOS · 2 CANTOS", fonte(PRETO, 44), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Benfica", "OFI", 25, 4, VERM, suave((t - T(1.0)) / 0.3), rotulo="Remates")
    barra(q, 860, "Benfica", "OFI", 14, 2, VERM, suave((t - T(2.2)) / 0.3), rotulo="À baliza")
    barra(q, 1080, "Benfica", "OFI", 67, 33, VERM, suave((t - T(4.0)) / 0.3), suf="%", rotulo="Posse")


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
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "PLZEN · 0–4", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "LUZ · 6–1", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Benfica", "OFI Crete", abrev=("SLB", "OFI"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Portugoal e VAVEL")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        golos = kw.pop("golos", None)
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        if golos:
            c.golos = golos
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(7.0, "Como o Benfica|passou de 0-4 a 6-1?", 0, jogadores(), vista="cheio", placar="6–1",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 6.8

    cena(6.3, "6' · Pavlidis|abre", 1, jogadores(mostrar={"pavlidis"}), vista="cheio", placar="0–0", minuto="6'",
         golos=[(T(5.0), "1–0", "Pavlidis")],
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Benfica · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.3},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "OFI Crete · 3-4-2-1", "estilo": "escuro",
                  "t0": T(1.0), "t1": 6.3}],
         destaques=[("pavlidis", T(4.3), 6.3)])

    bola = [(0, 0.80, 0.50), (T(1.4), 0.80, 0.50), (T(2.2), 0.50, 0.12), (T(2.5), 0.50, 0.12), (T(2.95), 0.5, 0.0)]
    cena(4.3, "12' · Echeverri|faz o 2-0", 2, jogadores(mostrar={"schjel", "echeverri"}), vista="cheio_ataque",
         placar="1–0", minuto="12'", golos=[(T(3.0), "2–0", "Echeverri")], bola=bola,
         setas=[{"pts": [(0.80, 0.50), (0.50, 0.12)], "t0": T(1.4), "t1": T(2.2), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.12), (0.5, 0.0)], "t0": T(2.5), "t1": T(2.95), "tipo": "remate"}],
         destaques=[("schjel", T(0.8), T(2.0)), ("echeverri", T(2.0), 4.3)])

    bola = [(0, 0.20, 0.50), (T(1.5), 0.20, 0.50), (T(2.3), 0.78, 0.22), (T(2.8), 0.78, 0.22), (T(3.3), 0.55, 0.0)]
    cena(6.0, "29' · Bah|de fora da área", 3, jogadores(mostrar={"prestianni", "bah"}), vista="cheio_ataque",
         placar="2–0", minuto="29'", golos=[(T(3.4), "3–0", "Bah")], bola=bola,
         setas=[{"pts": [(0.20, 0.50), (0.78, 0.22)], "t0": T(1.5), "t1": T(2.3), "tipo": "passe", "n": 1},
                {"pts": [(0.78, 0.22), (0.55, 0.0)], "t0": T(2.8), "t1": T(3.3), "tipo": "remate"}],
         formas=[{"tipo": "rotulo", "x": 0.3, "y": 0.20, "texto": "3-0 ao intervalo", "estilo": "coral",
                  "t0": T(4.6), "t1": 6.0}],
         destaques=[("bah", T(2.3), 6.0)])

    cena(9.2, "49' e 52' · Dois golos|em três minutos", 4, jogadores(mostrar={"aursnes", "schjel"}),
         vista="cheio_ataque", placar="3–0", minuto="49'", sobreposicao=corners,
         golos=[(T(4.9), "4–0", "Aursnes"), (T(6.2), "5–0", "Schjelderup")],
         formas=[{"tipo": "rotulo", "x": 0.88, "y": 0.04, "texto": "canto", "estilo": "coral",
                  "t0": T(3.9), "t1": T(4.8)},
                 {"tipo": "rotulo", "x": 0.12, "y": 0.04, "texto": "outro canto", "estilo": "coral",
                  "t0": T(5.4), "t1": T(6.1)}],
         destaques=[("aursnes", T(4.6), T(5.8)), ("schjel", T(6.0), 9.2)])

    cena(10.8, "66' e 82' · O fecho|vem do banco", 5, jogadores(subs=True, mostrar={"prestianni", "pavlidis"}),
         vista="cheio", placar="5–0", minuto="66'",
         golos=[(T(2.4), "5–1", "Fountas"), (T(5.8), "6–1", "Lukébakio")],
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.56, "texto": "do banco: Cabral → Lukébakio", "estilo": "coral",
                  "t0": T(7.0), "t1": 10.8}],
         destaques=[("prestianni", T(4.4), 10.8), ("pavlidis", T(6.9), 10.8)])

    cena(6.0, "Os números que|ninguém te mostrou", 6, jogadores(), vista="cheio", placar="6–1",
         minuto="FIM", sobreposicao=numeros)
    c = cena(9.6, "Partilha com o teu|amigo benfiquista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 9.2
    return v, cenas


MEMES = [
    {"modelo": "expectativa", "esq": "O Benfica em Plzen", "dir": "O Benfica na Luz",
     "desenho_esq": "placar:0–4", "desenho_dir": "placar:6–1",
     "baixo": "Duas semanas dão para mudar muita coisa",
     "fala": "Foi só um mau dia. O resto da conta é aritmética.",
     "legenda": "De 0-4 a 6-1 em duas semanas 🔴🤖 Seis marcadores diferentes na Luz. "
                "#benfica #ligaeuropa #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "Dois golos em três minutos, ambos depois de cantos:", "desenho": "relogio:50",
     "baixo": "O OFI: «Alguém avisou que o canto era perigoso?»",
     "fala": "Três minutos. Dois cantos. Zero tempo para pensar.",
     "legenda": "Cantos bem batidos fazem estragos ⏱️🤖 Benfica 6-1 OFI. #benfica #ligaeuropa #agenteclaudio +18"},
]
