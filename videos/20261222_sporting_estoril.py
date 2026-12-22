"""Sporting 3-1 Estoril (Liga Portugal, 15.ª jornada, Alvalade, terça 22 dez 2026, 20h45). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Havia só a antevisão; não havia vídeo do jogo.

Fontes (verificadas a 22 dez 2026):
- ESPN (summary 401885358): 36' Begraoui (Estoril, pé esquerdo, centro da área, ao meio da baliza, assist. João
  Carvalho); 49' Zalazar (pé direito, canto inferior esquerdo, assist. Luís Guilherme); 62' Luís Guilherme (pé
  esquerdo, canto inferior esquerdo, assist. Luis Suárez em contra-ataque); 75' Ioannidis (cabeça, canto inferior
  direito, assist. Zalazar, cruzamento). Entra o Ioannidis aos 71' (por Suárez). Remates 19-9 (à baliza 7-4), posse
  70-30, cantos 6-5, amarelos 2-5 (Estoril: Tsoungui, Ferro, Sánchez, Camblan, Holsgrove; Sporting: Andersen e
  Flávio Gonçalves). Onzes e camisolas do ESPN (onze deduzido das posições). Sporting 4-2-3-1, Estoril 5-4-1.
- Observador (liveblog) e Bola na Rede: sequência dos golos igual ao ESPN; erro na saída de bola do Sporting no
  0-1; três golos anulados ao Sporting: Andersen (bola bateu-lhe no braço, livre do Zalazar), Gonçalo Inácio
  (falta do Altimira sobre Ricard Sánchez, num livre lateral, no fim da 1.ª parte) e Suárez (fora de jogo, após
  cruzamento de Luís Guilherme). Título da Renascença: "marcou seis, mas só contaram três". Homenagem a Nuno Santos
  (fim de carreira aos 31 anos por lesões; aplausos aos 11'). Sporting 3.º com 33 pontos; Estoril último com 6.
- Crónicas do Maisfutebol, O Jogo e Renascença: 403 no WebFetch; só li o resumo da pesquisa. Sem declarações dos
  treinadores nas fontes abertas: não as uso. Sem minutos dos golos anulados do Andersen e do Suárez: a voz não os diz.
- DIVERGÊNCIAS: nenhuma nos golos e minutos (ESPN, Observador, Bola na Rede, Maisfutebol concordam).
- Agente Claudio: o modelo dava vitória do Sporting (88%) e acertou; a dica "Mais de 2.5 golos" (odd 1.34) saiu no
  canal e foi green, mas nas redes TikTok/YouTube só mostro a previsão em percentagem.
Cores: Sporting verde; Estoril a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE = (20, 130, 75)

FALAS = [
    ("O Sporting marcou seis golos em Alvalade... e só três contaram. Ao intervalo perdia com o último da Liga. "
     "Como?",
     "O Sporting marcou 6 golos em Alvalade… e só 3 contaram. Ao intervalo perdia com o último da Liga. Como?"),
    ("Sporting contra Estoril, décima quinta jornada, num dia de homenagem ao Nuno Santos. O Estoril chegava "
     "em último, com seis pontos.",
     "Sporting contra Estoril, 15.ª jornada, num dia de homenagem ao Nuno Santos. O Estoril chegava em último, "
     "com 6 pontos."),
    ("Aos trinta e seis, depois de um erro na saída de bola, o Begraui remata ao meio da baliza. Zero a um "
     "para o Estoril.",
     "Aos 36', depois de um erro na saída de bola, o Begraui remata ao meio da baliza. 0-1 para o Estoril."),
    ("Três golos do Sporting foram anulados. Um do Andersen, por mão, num livre do Zalazar. Outro do Inácio, "
     "por falta do Altimira, no fim da primeira parte. E o do Suárez, na segunda, por fora de jogo.",
     "3 golos do Sporting foram anulados. Um do Andersen, por mão, num livre do Zalazar. Outro do Inácio, por "
     "falta do Altimira, no fim da 1.ª parte. E o do Suárez, na 2.ª, por fora de jogo."),
    ("Aos quarenta e nove, o Zalazar empata, com passe do Luís Guilherme. Aos sessenta e dois, o Suárez isola o "
     "Luís Guilherme no contra-ataque: dois a um. E aos setenta e cinco, o Ioannidis, saído do banco, cabeceia "
     "o cruzamento do Zalazar.",
     "Aos 49', o Zalazar empata, com passe do Luís Guilherme. Aos 62', o Suárez isola o Luís Guilherme no "
     "contra-ataque: 2-1. E aos 75', o Ioannidis, saído do banco, cabeceia o cruzamento do Zalazar."),
    ("Dezanove remates contra nove, e setenta por cento de posse. O Estoril levou cinco amarelos, o Sporting dois. "
     "O Agente Claudio dava oitenta e oito por cento ao Sporting.",
     "19 remates contra 9 e 70% de posse. O Estoril levou 5 amarelos, o Sporting 2. O Agente Claudio dava 88% "
     "ao Sporting."),
    ("Partilha com o teu amigo sportinguista que contou seis golos e ainda assim só festejou três. As previsões "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que contou 6 golos e ainda assim só festejou 3. As previsões estão "
     "na rede vizinha, link na bio."),
]
REF_VOZ = [6.41, 7.45, 6.68, 11.08, 13.23, 9.54, 8.05]  # medir_voz --estimar

# ------------------------------------------------------------------ onzes (Sporting ataca para cima)
SCP = {"kaique": ("Kaique", 30, (0.50, 0.95)), "blopa": ("Blopa", 70, (0.15, 0.80)),
       "inacio": ("Gonçalo Inácio", 25, (0.38, 0.84)), "felic": ("Felicíssimo", 73, (0.62, 0.84)),
       "fresneda": ("Fresneda", 22, (0.85, 0.80)),
       "altimira": ("Altimira", 5, (0.40, 0.68)), "andersen": ("Andersen", 4, (0.62, 0.68)),
       "flavio": ("Flávio Gonçalves", 58, (0.20, 0.50)), "zalazar": ("Zalazar", 17, (0.50, 0.52)),
       "guilherme": ("Luís Guilherme", 31, (0.80, 0.50)), "suarez": ("Luis Suárez", 97, (0.50, 0.44))}
EST = {"turk": ("Turk", 16, (0.50, 0.05)), "camblan": ("Camblan", 9, (0.12, 0.15)),
       "amissah": ("Amissah", 35, (0.31, 0.13)), "ferro": ("Ferro", 4, (0.50, 0.12)),
       "andreou": ("Andreou", 25, (0.69, 0.13)), "sanchez": ("Sánchez", 2, (0.88, 0.15)),
       "carvalho": ("João Carvalho", 12, (0.20, 0.30)), "tsoungui": ("Tsoungui", 5, (0.40, 0.30)),
       "holsgrove": ("Holsgrove", 10, (0.60, 0.30)), "guitane": ("Guitane", 99, (0.80, 0.30)),
       "begraoui": ("Begraoui", 14, (0.50, 0.46))}
# depois das substituições (60'-84')
SUBS = {"suarez": ("Ioannidis", 7), "andersen": ("Doumbia", 77), "flavio": ("João Simões", 8),
        "zalazar": ("Pedro Lima", 21), "tsoungui": ("Medrano", 3), "camblan": ("Robin", 44),
        "guitane": ("Peixinho", 17), "sanchez": ("Pedro Carvalho", 22), "holsgrove": ("Tiago Brito", 90)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", SCP), ("b", EST)):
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
    pilula(d, W / 2, 760, "6 GOLOS · SÓ 3 CONTAM", f1, "escuro")  # já no frame 0
    k = suave((t - T(3.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "INTERVALO · 0–1", fonte(PRETO, 54), "coral", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "FIM 3–1", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(5.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "LIGA · 15.ª JORNADA", fonte(PRETO, 60), "creme", int(255 * k), pad=46)
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "HOMENAGEM A NUNO SANTOS", fonte(PRETO, 42), "escuro", int(255 * k), pad=40)
    k = suave((t - T(4.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "ESTORIL · ÚLTIMO · 6 PONTOS", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


def anulados(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("ANDERSEN", "MÃO NUM LIVRE", "escuro", 2.2), ("INÁCIO", "FALTA DO ALTIMIRA", "creme", 4.8),
             ("SUÁREZ", "FORA DE JOGO", "coral", 8.1)]
    for i, (n, m, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 700 + i * 210
        pilula(d, W / 2, y, f"{n} · ANULADO", fonte(PRETO, 66), est, int(255 * k), pad=46)
        d.text((W / 2, y + 85), m, font=fonte(SANS_SB, 34), fill=CORAL + (int(255 * k),), anchor="mm")


def golos_lista(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("49'", "ZALAZAR", "1–1", "escuro", 0.3), ("62'", "LUÍS GUILHERME", "2–1", "creme", 3.8),
             ("75'", "IOANNIDIS", "3–1", "coral", 8.0)]
    for i, (m, n, p, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 680 + i * 190
        pilula(d, W / 2, y, f"{m} · {p}", fonte(PRETO, 76), est, int(255 * k), pad=46)
        d.text((W / 2, y + 80), n, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Sporting", "Estoril", 19, 9, VERDE, suave((t - T(0.5)) / 0.3), rotulo="Remates")
    barra(q, 860, "Sporting", "Estoril", 2, 5, VERDE, suave((t - T(3.6)) / 0.3), rotulo="Amarelos")
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1100, "AGENTE CLAUDIO: SPORTING 88% ✓", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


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
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 170, 1010, "6 GOLOS", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "3 VALEM", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Sporting", "Estoril", abrev=("SCP", "EST"), cor_a=VERDE, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Observador, Bola na Rede e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    D = lambda i, extra=0.3: REF_VOZ[i] + extra  # noqa: E731

    # 0. gancho
    c = cena(D(0), "Como o Sporting virou|com 3 golos anulados?", 0, jogadores(), vista="cheio", placar="3–1",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = D(0) - 0.3

    # 1. contexto
    cena(D(1), "O Sporting|contra o último", 1, jogadores(mostrar={"suarez", "begraoui"}), vista="cheio",
         placar="0–0", minuto="0'", sobreposicao=contexto)

    # 2. 36': Begraoui remata ao meio da baliza (vista da defesa do Sporting)
    pos = {"kaique": (0.5, 0.97), "blopa": (0.18, 0.88), "inacio": (0.40, 0.90), "felic": (0.60, 0.90),
           "fresneda": (0.80, 0.86), "altimira": (0.38, 0.62), "andersen": (0.62, 0.62), "flavio": (0.22, 0.46),
           "zalazar": (0.48, 0.52), "guilherme": (0.78, 0.46), "suarez": (0.50, 0.40),
           "begraoui": (0.55, 0.74), "carvalho": (0.74, 0.62), "tsoungui": (0.40, 0.72), "holsgrove": (0.58, 0.60),
           "guitane": (0.84, 0.56), "camblan": (0.16, 0.56), "amissah": (0.30, 0.44), "ferro": (0.50, 0.34),
           "andreou": (0.68, 0.38), "sanchez": (0.90, 0.46), "turk": (0.5, 0.10)}
    mov = {"begraoui": vai((0.62, 0.70), (0.55, 0.745), T(1.6), T(2.8), 99),
           "kaique": [(0, 0.5, 0.97), (T(4.0), 0.5, 0.97), (T(4.3), 0.44, 0.975), (99, 0.44, 0.975)]}
    bola = [(0, 0.74, 0.62), (T(1.6), 0.74, 0.62), (T(2.8), 0.55, 0.745), (T(3.4), 0.55, 0.745), (T(4.1), 0.50, 1.0)]
    cena(D(2), "36' · Erro na saída|e golo", 2, jogadores(pos, mov, mostrar={"begraoui"}), vista="cheio_defesa",
         placar="0–0", minuto="36'", golo=(T(4.15), "0–1", "Begraoui"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.47, "texto": "ao meio da baliza", "estilo": "coral",
                  "t0": T(4.3), "t1": D(2)},
                 {"tipo": "cone", "de": (0.55, 0.745), "t0": T(3.4), "t1": T(4.2)}],
         setas=[{"pts": [(0.74, 0.62), (0.55, 0.745)], "t0": T(1.6), "t1": T(2.8), "tipo": "passe", "n": 1},
                {"pts": [(0.55, 0.745), (0.50, 1.0)], "t0": T(3.4), "t1": T(4.1), "tipo": "remate"}],
         destaques=[("begraoui", T(2.4), D(2))])

    # 3. três golos anulados
    cena(D(3), "Três golos|anulados", 3, jogadores(), vista="cheio", placar="0–1",
         minuto="45+'", sobreposicao=anulados)

    # 4. 49'-75'
    cena(D(4), "49'–75' · A|reviravolta", 4, jogadores(subs=True), vista="cheio", placar="0–1", minuto="49'",
         sobreposicao=golos_lista)

    # 5. números
    cena(D(5), "Os números que|ninguém te mostrou", 5, jogadores(subs=True), vista="cheio", placar="3–1",
         minuto="FIM", sobreposicao=numeros)

    # 6. partilha (fecho)
    c = cena(D(6), "Partilha com o teu|amigo sportinguista", 6, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = D(6) - 0.3
    return v, cenas


TIPO = "jogo"
TEMA = "Sporting 3-1 Estoril: seis golos, três anulados e a reviravolta ao último da Liga"
MATCH_ID = "20261222-P1-splisbon-estoril"
HORA = "12:30"
POSTS = {
    "tiktok": "O Sporting marcou 6 golos… e só 3 contaram 😮 Perdia ao intervalo com o último da Liga. Como? "
              "#futebol #sporting #ligaportugal #agenteclaudio #alvalade",
    "instagram": "Sporting 3-1 Estoril (15.ª jornada): Begraoui fez o 0-1 aos 36', mas o Sporting ainda viu 3 golos "
                 "anulados (Andersen, Inácio e Suárez). Na 2.ª parte o Zalazar (49'), o Luís Guilherme (62') e o "
                 "Ioannidis (75') viraram o jogo. 19 remates contra 9. O Agente Claudio dava 88% ao Sporting ✅ "
                 "#sporting #ligaportugal #alvalade #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Sporting 3-1 Estoril: 6 golos, só 3 contaram #shorts",
                "descricao": "O Sporting perdia ao intervalo com o último da Liga, viu 3 golos anulados e virou "
                             "com Zalazar, Luís Guilherme e Ioannidis. Os golos no quadro tático e os números do "
                             "jogo.\n#sporting #ligaportugal #agenteclaudio"},
    "x": "Sporting 3-1 Estoril: 0-1 aos 36', 3 golos anulados e reviravolta com Zalazar, Luís Guilherme e "
         "Ioannidis. 19 remates contra 9. Agente Claudio: 88% Sporting ✅ #sporting #ligaportugal",
}


def _desenho_var(d, caixa):
    """Ecrã do VAR com três cruzes: os golos anulados."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 190, cy - 130, cx + 190, cy + 90), radius=24, fill=(30, 30, 29), outline=CREME,
                        width=8)
    d.rectangle((cx - 40, cy + 90, cx + 40, cy + 140), fill=CREME)
    d.rectangle((cx - 110, cy + 140, cx + 110, cy + 160), fill=CREME)
    d.text((cx, cy - 85), "VAR", font=fonte(PRETO, 54), fill=CORAL, anchor="mm")
    for i in range(3):
        x = cx - 110 + i * 110
        d.line((x - 30, cy - 20, x + 30, cy + 40), fill=CORAL, width=14)
        d.line((x - 30, cy + 40, x + 30, cy - 20), fill=CORAL, width=14)
    d.text((cx, cy + 210), "6 golos · 3 valem", font=fonte(PRETO, 50), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O sportinguista a ver o VAR a anular o terceiro golo:", "desenho": _desenho_var,
     "baixo": "Seis golos marcados. Três no resultado. O resto é cultura geral",
     "fala": "Eu dava 88% ao Sporting. Não disse que o VAR ia entrar na conta.",
     "legenda": "Quem marcou seis e só contou três 🤖📺 #sporting #ligaportugal #alvalade #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Ao intervalo", "dir": "No fim",
     "desenho_esq": "placar:0–1", "desenho_dir": "placar:3–1",
     "baixo": "Sporting 3-1 Estoril: três golos anulados e três que valeram",
     "legenda": "Do susto à reviravolta ⚽🤖 #sporting #ligaportugal #estoril #agenteclaudio +18"},
]
