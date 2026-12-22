"""Rio Ave 2-5 Benfica (Liga Portugal, 15.ª jornada, Estádio dos Arcos, 21 dez 2026, 18h45). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Havia só a antevisão; não havia vídeo do jogo.

Fontes (verificadas a 22 dez 2026):
- ESPN (summary 401885360): 11' Tamble Monteiro (pé direito, de fora da área, canto inferior direito); 19' Alexander
  Bah (pé direito, muito perto da baliza, na sequência de um canto); 32' Pavlidis, grande penalidade (falta de Nelson
  Abbey sobre Palhinha); 58' Pavlidis, grande penalidade (mão de Gustavo Mancha, decisão do VAR); 65' Echeverri
  (assist. Pavlidis); 68' Sudakov entra por Echeverri; 84' Malik Sellouki (pé esquerdo, de fora da área, assist. Spikic,
  contra-ataque); 86' Sudakov (pé esquerdo, à esquerda da pequena área). Remates 15-8 (à baliza 9-3), cantos 4-4,
  posse 56-44, amarelos 0-0. Onzes e camisolas do ESPN (a bandeira "starter" vem sempre falsa: onze deduzido das
  posições). Rio Ave 4-1-4-1, Benfica 4-2-3-1. Classificação: Benfica 13V-1E-1D, 40 pontos; Rio Ave 12 pontos.
- Notícias ao Minuto / Shango (resumo): 11' Tamble depois de um escorregão do Lenglet; Bah de canto; segunda grande
  penalidade após revisão do VAR, com protestos do Rio Ave; Echeverri; erro do Trubin no golo do Sellouki; Sudakov;
  Rio Ave em 15.º com 12 pontos. O artigo dá 1-5 no título (gralha): segui 2-5 (ESPN, O Jogo, zerozero, A Bola).
- O Jogo e zerozero (crónica): 403 no WebFetch; li só o resumo da pesquisa (vitória pragmática, dois erros
  individuais do Rio Ave deram esperança; dúvidas no desvio antes da mão do defesa). A voz não entra em polémicas.
- DIVERGÊNCIAS: as grandes penalidades são 32'/58' (ESPN, tufutbolero) ou 31'/55' (Notícias ao Minuto): segui o ESPN.
  O ESPN regista um atraso (delay) entre os 54' e os 57': o ecrã não mostra minutos aí. Sem declarações do treinador
  nas fontes abertas: não as uso.
- Agente Claudio: o modelo dava vitória do Benfica (83%) e acertou. Não há dica publicada no canal para este jogo: o
  cartão mostra só a previsão do modelo.
Cores: Benfica vermelho; Rio Ave a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERM = (200, 35, 45)

FALAS = [
    ("O Benfica perdia aos onze minutos em Vila do Conde... e acabou a marcar cinco. Dois golos foram de grande "
     "penalidade. Como?",
     "O Benfica perdia aos 11 minutos em Vila do Conde… e acabou a marcar 5. Dois golos foram de grande "
     "penalidade. Como?"),
    ("Rio Ave contra Benfica, décima quinta jornada. O Rio Ave tinha doze pontos. O Benfica chegava com treze "
     "vitórias em quinze jogos.",
     "Rio Ave contra Benfica, 15.ª jornada. O Rio Ave tinha 12 pontos. O Benfica chegava com 13 vitórias em 15 "
     "jogos."),
    ("Aos onze minutos, o Tâmbole remata de fora da área, ao canto inferior direito. Um a zero para o Rio Ave.",
     "Aos 11', o Tamble remata de fora da área, ao canto inferior direito. 1-0 para o Rio Ave."),
    ("Mas aos dezanove o Benfica responde. Canto, e o Bá finaliza à boca da baliza. Um a um.",
     "Mas aos 19' o Benfica responde. Canto, e o Bah finaliza à boca da baliza. 1-1."),
    ("Aos trinta e dois, o Palhinha cai na área e é grande penalidade: Pavlidis, dois a um. Aos cinquenta e oito, "
     "o VAR vê uma mão do Mâncha. O Rio Ave protesta, e o Pavlidis volta a marcar. Um a três.",
     "Aos 32', o Palhinha cai na área e é grande penalidade: Pavlidis, 1-2. Aos 58', o VAR vê uma mão do Mancha. "
     "O Rio Ave protesta, e o Pavlidis volta a marcar. 1-3."),
    ("Aos sessenta e cinco, o Echeverri faz o quatro a um, com assistência do Pavlidis. O Selúqui ainda reduz "
     "aos oitenta e quatro, mas o Sudákov fecha aos oitenta e seis: dois a cinco.",
     "Aos 65', o Echeverri faz o 4-1, com assistência do Pavlidis. O Sellouki ainda reduz aos 84', mas o Sudakov "
     "fecha aos 86': 2-5."),
    ("Quinze remates contra oito, nove à baliza contra três. O Agente Claudio dava oitenta e três por cento ao "
     "Benfica.",
     "15 remates contra 8, 9 à baliza contra 3. O Agente Claudio dava 83% ao Benfica."),
    ("Partilha com o teu amigo benfiquista que aos onze minutos já queria devolver a prenda de Natal. As "
     "previsões estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo benfiquista que aos 11 minutos já queria devolver a prenda de Natal. As previsões "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [7.06, 7.39, 6.02, 5.03, 11.03, 10.15, 6.51, 8.22]

# ------------------------------------------------------------------ onzes (Benfica ataca para cima)
SLB = {"trubin": ("Trubin", 1, (0.50, 0.95)), "dahl": ("Dahl", 26, (0.15, 0.80)),
       "lenglet": ("Lenglet", 2, (0.38, 0.84)), "araujo": ("Tomás Araújo", 44, (0.62, 0.84)),
       "bah": ("Bah", 6, (0.85, 0.80)),
       "palhinha": ("Palhinha", 36, (0.40, 0.68)), "aursnes": ("Aursnes", 8, (0.62, 0.68)),
       "presta": ("Prestianni", 25, (0.20, 0.50)), "echev": ("Echeverri", 30, (0.50, 0.52)),
       "schj": ("Schjelderup", 21, (0.80, 0.50)), "pavlidis": ("Pavlidis", 14, (0.50, 0.44))}
RIO = {"gouw": ("Van der Gouw", 99, (0.50, 0.05)), "abbey": ("Abbey", 6, (0.15, 0.18)),
       "mancha": ("Mancha", 39, (0.38, 0.15)), "ntoi": ("Ntoi", 5, (0.62, 0.15)),
       "tome": ("João Tomé", 20, (0.85, 0.18)), "liavas": ("Liavas", 54, (0.50, 0.28)),
       "bezerra": ("Bezerra", 7, (0.20, 0.37)), "nasc": ("Diogo Nascimento", 90, (0.40, 0.37)),
       "aguilera": ("Aguilera", 10, (0.60, 0.37)), "clem": ("Clemmensen", 80, (0.80, 0.37)),
       "tamble": ("Tamble", 9, (0.50, 0.47))}
# depois das substituições (68'-85')
SUBS = {"echev": ("Sudakov", 10), "presta": ("Kaminski", 13), "schj": ("Lukébakio", 11), "pavlidis": ("Anísio Cabral", 72),
        "aursnes": ("Barrenechea", 5), "clem": ("Sellouki", 19), "bezerra": ("Spikic", 77), "tamble": ("Blesa", 11),
        "abbey": ("Patrício", 79), "tome": ("Simón García", 3)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SLB), ("b", RIO)):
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


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


# ------------------------------------------------------------------ sobreposições

def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 110)
    pilula(d, W / 2, 760, "11' · RIO AVE 1–0", f1, "escuro")  # já no frame 0
    k = suave((t - T(3.9)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2 GRANDES PENALIDADES", fonte(PRETO, 50), "coral", int(255 * k), pad=40)
    k = suave((t - T(3.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "FIM 2–5", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.4)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "LIGA · 15.ª JORNADA", fonte(PRETO, 60), "creme", int(255 * k), pad=46)
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "RIO AVE · 12 PONTOS", fonte(PRETO, 46), "escuro", int(255 * k), pad=40)
    k = suave((t - T(4.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "BENFICA · 13 VITÓRIAS EM 15", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


def penaltis(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("32'", "PALHINHA CAI NA ÁREA", "1–2", "coral", 0.9), ("58'", "MÃO · VAR · PROTESTOS", "1–3", "creme", 4.7)]
    for i, (m, n, p, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 760 + i * 250
        pilula(d, W / 2, y, f"{m} · {p}", fonte(PRETO, 84), est, int(255 * k), pad=50)
        d.text((W / 2, y + 90), n, font=fonte(SANS_SB, 34), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(9.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1290, "PAVLIDIS · 2 GRANDES PENALIDADES", fonte(SANS_B, 36), "escuro", int(255 * k))


def golos_lista(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("65'", "ECHEVERRI", "1–4", "escuro", 0.9), ("84'", "SELLOUKI", "2–4", "creme", 4.9),
             ("86'", "SUDAKOV", "2–5", "coral", 7.4)]
    for i, (m, n, p, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 680 + i * 190
        pilula(d, W / 2, y, f"{m} · {p}", fonte(PRETO, 76), est, int(255 * k), pad=46)
        d.text((W / 2, y + 80), n, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Rio Ave", "Benfica", 8, 15, VERM, suave((t - T(0.5)) / 0.3), rotulo="Remates")
    barra(q, 860, "Rio Ave", "Benfica", 3, 9, VERM, suave((t - T(1.6)) / 0.3), rotulo="À baliza")
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1100, "AGENTE CLAUDIO: BENFICA 83% ✓", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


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
    k = suave((t - T(2.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "11' · 1–0", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "FIM · 2–5", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Rio Ave", "Benfica", abrev=("RIO", "SLB"), cor_a=VERM, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Notícias ao Minuto, O Jogo, zerozero e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(7.5, "Como o Benfica virou|o 1-0 aos 11 minutos?", 0, jogadores(), vista="cheio", placar="2–5",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 7.2

    # 1. contexto
    cena(7.8, "O Rio Ave|contra o Benfica", 1, jogadores(mostrar={"pavlidis", "tamble"}), vista="cheio",
         placar="0–0", minuto="0'", sobreposicao=contexto)

    # 2. 11': Tamble remata de fora da área (vista da defesa do Benfica)
    pos = {"trubin": (0.5, 0.97), "dahl": (0.18, 0.88), "lenglet": (0.40, 0.90), "araujo": (0.60, 0.90),
           "bah": (0.82, 0.88), "palhinha": (0.42, 0.78), "aursnes": (0.62, 0.78), "presta": (0.20, 0.66),
           "echev": (0.50, 0.70), "schj": (0.80, 0.66), "pavlidis": (0.50, 0.58),
           "tamble": (0.56, 0.68), "aguilera": (0.50, 0.62), "liavas": (0.46, 0.66), "bezerra": (0.24, 0.64),
           "clem": (0.76, 0.64), "nasc": (0.40, 0.56), "tome": (0.84, 0.50), "abbey": (0.14, 0.50),
           "mancha": (0.40, 0.44), "ntoi": (0.60, 0.44), "gouw": (0.5, 0.12)}
    mov = {"tamble": vai((0.62, 0.70), (0.56, 0.745), T(0.8), T(2.0), 99),
           "trubin": [(0, 0.5, 0.97), (T(3.1), 0.5, 0.97), (T(3.5), 0.40, 0.975), (99, 0.40, 0.975)]}
    bola = [(0, 0.62, 0.70), (T(0.8), 0.62, 0.70), (T(2.0), 0.56, 0.745), (T(2.5), 0.56, 0.745), (T(3.3), 0.545, 1.0)]
    cena(6.4, "11' · De fora|da área", 2, jogadores(pos, mov, mostrar={"tamble"}), vista="cheio_defesa",
         placar="0–0", minuto="11'", golo=(T(3.35), "1–0", "Tamble"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.47, "texto": "canto inferior direito", "estilo": "coral",
                  "t0": T(3.5), "t1": 6.4},
                 {"tipo": "cone", "de": (0.56, 0.745), "t0": T(2.5), "t1": T(3.4)}],
         setas=[{"pts": [(0.56, 0.745), (0.545, 1.0)], "t0": T(2.5), "t1": T(3.3), "tipo": "remate"}],
         destaques=[("tamble", T(0.8), 6.4)])

    # 3. 19': canto, Bah finaliza (vista do ataque)
    pos = {"gouw": (0.5, 0.03), "abbey": (0.22, 0.09), "mancha": (0.40, 0.08), "ntoi": (0.60, 0.08),
           "tome": (0.80, 0.09), "liavas": (0.50, 0.17), "bezerra": (0.28, 0.14), "nasc": (0.42, 0.20),
           "aguilera": (0.58, 0.20), "clem": (0.72, 0.14), "tamble": (0.50, 0.40),
           "trubin": (0.5, 0.80), "dahl": (0.15, 0.50), "lenglet": (0.40, 0.14), "araujo": (0.58, 0.13),
           "bah": (0.76, 0.22), "palhinha": (0.44, 0.24), "aursnes": (0.64, 0.24), "presta": (0.34, 0.20),
           "echev": (0.50, 0.30), "schj": (0.70, 0.30), "pavlidis": (0.50, 0.12)}
    mov = {"bah": vai((0.76, 0.22), (0.53, 0.10), T(0.9), T(2.2), 99),
           "gouw": [(0, 0.5, 0.03), (T(3.0), 0.5, 0.03), (T(3.3), 0.46, 0.03), (99, 0.46, 0.03)]}
    bola = [(0, 0.98, 0.01), (T(0.5), 0.98, 0.01), (T(2.0), 0.55, 0.10), (T(2.3), 0.53, 0.10), (T(2.9), 0.55, 0.0)]
    cena(5.4, "19' · O canto|e o golo", 3, jogadores(pos, mov, mostrar={"bah"}), vista="cheio_ataque",
         placar="1–0", minuto="19'", golo=(T(2.95), "1–1", "Bah"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "à boca da baliza", "estilo": "coral",
                  "t0": T(3.0), "t1": 5.0},
                 {"tipo": "cone", "de": (0.53, 0.10), "t0": T(2.3), "t1": T(3.0)}],
         setas=[{"pts": [(0.98, 0.01), (0.55, 0.10)], "t0": T(0.5), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.53, 0.10), (0.55, 0.0)], "t0": T(2.3), "t1": T(2.9), "tipo": "remate"}],
         destaques=[("bah", T(1.5), 5.0)])

    # 4. as duas grandes penalidades
    cena(11.4, "32' e 58' · Duas grandes|penalidades", 4, jogadores(mostrar={"pavlidis"}), vista="cheio",
         placar="1–1", minuto="32'", sobreposicao=penaltis)

    # 5. 65'-86'
    cena(10.5, "65'–86' · O Benfica|fecha o jogo", 5, jogadores(subs=True), vista="cheio", placar="1–3", minuto="65'",
         sobreposicao=golos_lista)

    # 6. os números
    cena(6.9, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="2–5",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(8.6, "Partilha com o teu|amigo benfiquista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.2
    return v, cenas


TIPO = "jogo"
TEMA = "Rio Ave 2-5 Benfica: 1-0 aos 11 minutos, duas grandes penalidades e cinco golos"
MATCH_ID = "20261221-P1-rioave-benfica"
HORA = "12:30"
POSTS = {
    "tiktok": "O Benfica perdia aos 11 minutos… e acabou a marcar 5 😮 Duas grandes penalidades do Pavlidis pelo "
              "meio. Como? #futebol #benfica #ligaportugal #agenteclaudio #pavlidis",
    "instagram": "Rio Ave 2-5 Benfica (15.ª jornada): Tamble fez o 1-0 aos 11', o Bah empatou de canto aos 19', "
                 "o Pavlidis marcou duas grandes penalidades (32' e 58', a segunda após o VAR e com protestos), "
                 "o Echeverri fez o 4-1 e o Sudakov fechou aos 86'. 15 remates contra 8 e 40 pontos. O Agente "
                 "Claudio dava 83% ao Benfica ✅ #benfica #ligaportugal #pavlidis #agenteclaudio +18 · joga com "
                 "responsabilidade",
    "youtube": {"titulo": "Rio Ave 2-5 Benfica: do 1-0 aos 11' aos 5 golos #shorts",
                "descricao": "O Benfica perdia aos 11 minutos em Vila do Conde, empatou de canto e virou com duas "
                             "grandes penalidades do Pavlidis. Os golos no quadro tático e os números do jogo.\n"
                             "#benfica #ligaportugal #agenteclaudio"},
    "x": "Rio Ave 2-5 Benfica: 1-0 aos 11', Bah empata de canto, Pavlidis ×2 de grande penalidade, Echeverri e "
         "Sudakov. 15 remates contra 8. Agente Claudio: 83% Benfica ✅ #benfica #ligaportugal",
}


def _desenho_prenda(d, caixa):
    """Prenda de Natal com laço e o placar do 1-0."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rectangle((cx - 150, cy - 70, cx + 150, cy + 110), fill=VERM, outline=CREME, width=8)
    d.rectangle((cx - 165, cy - 110, cx + 165, cy - 70), fill=(150, 25, 33), outline=CREME, width=8)
    d.rectangle((cx - 18, cy - 110, cx + 18, cy + 110), fill=CREME)
    d.ellipse((cx - 90, cy - 190, cx - 6, cy - 100), outline=CREME, width=12)
    d.ellipse((cx + 6, cy - 190, cx + 90, cy - 100), outline=CREME, width=12)
    d.text((cx, cy + 190), "11' · 1–0", font=fonte(PRETO, 54), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O benfiquista aos 11 minutos:", "desenho": _desenho_prenda,
     "baixo": "Prenda de Natal: devolvida. Recebida de volta: 5 golos",
     "fala": "Eu dava 83% ao Benfica. Só não avisei que ia demorar uns minutos.",
     "legenda": "Quem desistiu aos 11' perdeu a festa 🎁🤖 #benfica #ligaportugal #pavlidis #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Aos 11 minutos", "dir": "No fim",
     "desenho_esq": "placar:1–0", "desenho_dir": "placar:2–5",
     "baixo": "Rio Ave 2-5 Benfica: duas grandes penalidades e uma virada",
     "legenda": "Do susto à goleada ⚽🤖 #benfica #ligaportugal #rioave #agenteclaudio +18"},
]
