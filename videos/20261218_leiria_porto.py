"""Leiria 0-2 Porto (Taça de Portugal, oitavos de final, Estádio Magalhães Pessoa, 17 dez 2026, 19h00). Formato v2
(modelo: docs/video/jogos/santaclara_porto_v2.py). Não havia vídeo do jogo (só a antevisão dupla da Taça).

Fontes (verificadas a 18 dez 2026):
- ESPN (summary 401931828): 0-0 ao intervalo; 69' e 79' Samu (os dois golos); sem estatísticas de equipa nem
  onzes no ESPN (rosters vazios), por isso os remates/cantos/posse NÃO são usados. Números das camisolas do Porto do
  ESPN (roster da equipa 437); o Leiria (Liga 2) não tem números no ESPN: aparece sem número.
- Observador (liveblog), A Bola (liveblog e crónica), DN, Notícias ao Minuto, ineews: Samu entrou aos 61'/62' (A Bola/DN:
  62') e marcou aos 69' (Hwang desvia de cabeça um lançamento longo do Bednarek e isola o Samu, remate de pé direito) e
  79' (contra-ataque, passe em profundidade do Hwang, Samu faz um toque por cima do guarda-redes Christian Sánchez):
  as duas assistências são do Hwang. Aos 30' o Leiria viu anulado um golo do Nabil Ondó: falta sobre o Alan Varela
  assinalada antes do remate (polémica: Notícias ao Minuto e ineews dizem que o árbitro foi precipitado e o VAR não
  interveio; A Bola diz "VAR confirmou"; a voz diz só que o árbitro assinalou falta antes do remate). Fofana: remate
  defendido (41') e barra (42'). Onze (Observador/A Bola, 4-3-3 deduzido): Cláudio Ramos; Martim Fernandes, Nehuén Pérez,
  Bednarek, Souza; Alan Varela, Hwang, Fofana; Pietuszewski, André Silva, Borja Sainz. Substituições: 61' Pepê (por
  Pietuszewski) e Froholdt (por Fofana), 62' Samu (por André Silva), 74' Moura (por Souza), 81' Smalling (por Nehuén).
  Seis mudanças face ao 3-2 ao Estrela (ineews). Leiria (Observador, 4-4-2): Sánchez; Maga, Ntanda, Marcelo, Baró;
  Diogo Martins, Jair Matheus, Zé Pedro, Nabil Ondó; Guirassy, Muñoz. Farioli (Observador): "As substituições foram
  uma injeção de energia; na primeira parte tomámos decisões pobres." A Bola: equipa "apática" até aos reforços.
  Quartos de final: Porto junta-se a Mafra, Marítimo, Sporting e Benfica (ineews + vídeo Benfica-Tondela).
- DIVERGÊNCIAS: 2.º golo 78' (ineews) ou 79' (ESPN, Observador, DN): segui 79'. Minuto das entradas 61' vs 62':
  a voz diz "aos sessenta e um" para Pepê/Froholdt e "logo a seguir" para o Samu. Posições exatas dos jogadores são
  ilustração. O onze varia ligeiramente entre fontes: segui o Observador e a A Bola (coincidem nos 11).
- Agente Claudio: o modelo dava vitória ao Porto (77%) e acertou; não há dica publicada: o cartão mostra só a
  previsão do modelo.
Cores: Porto azul; Leiria a creme (equipamento não confirmado). As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL_FCP = (35, 85, 175)

FALAS = [
    ("Zero a zero ao intervalo, seis mudanças no onze e o Sá-mu no banco. Dezassete minutos depois de entrar, "
     "tinha feito dois golos. Como?",
     "0-0 ao intervalo, 6 mudanças no onze e o Samu no banco. 17 minutos depois de entrar, tinha feito 2 golos. "
     "Como?"),
    ("Oitavos de final da Taça, em Leiria, contra uma equipa da segunda divisão. O Fariôli mudou seis jogadores, "
     "e o Sá-mu começou no banco.",
     "Oitavos de final da Taça, em Leiria, contra uma equipa da 2.ª divisão. O Farioli mudou 6 jogadores, e o "
     "Samu começou no banco."),
    ("Na primeira parte, o Porto jogou sem ritmo. Aos trinta minutos, o Leiria festejou, mas o árbitro tinha "
     "assinalado falta antes do remate. Golo anulado.",
     "Na 1.ª parte, o Porto jogou sem ritmo. Aos 30', o Leiria festejou, mas o árbitro tinha assinalado falta "
     "antes do remate. Golo anulado."),
    ("Aos sessenta e um, o Fariôli mexe: entram o Pepê e o Fróholt. Logo a seguir, o Sá-mu entra para o lugar do "
     "André Silva. Segundo o treinador, foi uma injeção de energia.",
     "Aos 61', o Farioli mexe: entram o Pepê e o Froholdt. Logo a seguir, o Samu entra para o lugar do André "
     "Silva. Segundo o treinador, foi uma injeção de energia."),
    ("Aos sessenta e nove, lançamento longo do Bednárek, o Uang desvia de cabeça e isola o Sá-mu, que remata de "
     "pé direito. Zero a um.",
     "Aos 69', lançamento longo do Bednarek, o Hwang desvia de cabeça e isola o Samu, que remata de pé direito. "
     "0-1."),
    ("Aos setenta e nove, contra-ataque: o Uang abre uma brecha na defesa e serve o Sá-mu, que faz um toque por "
     "cima do guarda-redes. Zero a dois.",
     "Aos 79', contra-ataque: o Hwang abre uma brecha na defesa e serve o Samu, que faz um toque por cima do "
     "guarda-redes. 0-2."),
    ("Dois golos do Sá-mu, duas assistências do Uang, e o Porto está nos quartos de final. O Agente Claudio dava setenta e sete por cento ao Porto.",
     "2 golos do Samu, 2 assistências do Hwang, e o Porto está nos quartos de final. O Agente Claudio dava 77% ao Porto."),
    ("Partilha com o teu amigo portista que ao intervalo já pedia o Sá-mu aos gritos. As previsões estão na rede "
     "vizinha, link na bio.",
     "Partilha com o teu amigo portista que ao intervalo já pedia o Samu aos gritos. As previsões estão na rede "
     "vizinha, link na bio."),
]
REF_VOZ = [7.62, 7.67, 8.55, 9.54, 7.34, 8.0, 7.9, 7.34]

# ------------------------------------------------------------------ onzes (Porto ataca para cima)
POR = {"ramos": ("Cláudio Ramos", 14, (0.50, 0.95)), "souza": ("Souza", 33, (0.15, 0.80)),
       "nehuen": ("Nehuén Pérez", 18, (0.38, 0.84)), "bednarek": ("Bednarek", 5, (0.62, 0.84)),
       "martim": ("Martim Fernandes", 52, (0.85, 0.80)), "varela": ("Alan Varela", 22, (0.50, 0.70)),
       "hwang": ("Hwang", 16, (0.32, 0.62)), "fofana": ("Fofana", 42, (0.68, 0.62)),
       "pietu": ("Pietuszewski", 77, (0.20, 0.47)), "silva": ("André Silva", 19, (0.50, 0.44)),
       "sainz": ("Borja Sainz", 17, (0.80, 0.47))}
LEI = {"sanchez": ("Christian Sánchez", "", (0.50, 0.05)), "maga": ("Maga", "", (0.15, 0.18)),
       "ntanda": ("Ntanda", "", (0.38, 0.15)), "marcelo": ("Marcelo", "", (0.62, 0.15)),
       "baro": ("Baró", "", (0.85, 0.18)), "martins": ("Diogo Martins", "", (0.20, 0.30)),
       "jair": ("Jair Matheus", "", (0.40, 0.29)), "zepedro": ("Zé Pedro", "", (0.60, 0.29)),
       "ondo": ("Nabil Ondó", "", (0.80, 0.30)), "guirassy": ("Guirassy", "", (0.40, 0.40)),
       "munoz": ("Juan Muñoz", "", (0.60, 0.40))}
# Porto depois das substituições (61'-81')
SUBS = {"pietu": ("Pepê", 11), "fofana": ("Froholdt", 8), "silva": ("Samu", 9), "souza": ("Moura", 74),
        "nehuen": ("Smalling", 6)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, base_ in (("a", POR), ("b", LEI)):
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
    pilula(d, W / 2, 760, "INTERVALO 0–0", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "SAMU NO BANCO", fonte(PRETO, 54), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "17 MIN · 0–2", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(6.2)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def contexto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "TAÇA · OITAVOS", fonte(PRETO, 64), "creme", int(255 * k), pad=46)
    k = suave((t - T(1.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "LEIRIA (LIGA 2) vs PORTO", fonte(PRETO, 46), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "6 MUDANÇAS NO ONZE", fonte(SANS_B, 44), "escuro", int(255 * k))


def anulado(v, q, t):
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1180, "GOLO ANULADO · 30'", fonte(PRETO, 52), "coral", int(255 * k), pad=40)


def trocas(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    itens = [("61'", "PEPÊ + FROHOLDT", "entram", "escuro", 0.5), ("62'", "SAMU", "entra por André Silva", "coral", 3.2)]
    for i, (m, n, sub, est, t0) in enumerate(itens):
        k = suave((t - t0) / 0.25)
        if k <= 0:
            continue
        y = 720 + i * 210
        pilula(d, W / 2, y, f"{m} · {n}", fonte(PRETO, 66), est, int(255 * k), pad=46)
        d.text((W / 2, y + 80), sub, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1230, "«INJEÇÃO DE ENERGIA» · FARIOLI", fonte(SANS_B, 36), "escuro", int(255 * k))


def cartao_samu(v, q, t):
    cartao(q, 210, 1080, "Samu", "Entrou aos 62'", "9", AZUL_FCP,
           suave((t - T(0.2)) / 0.25) * suave((T(2.6) - t) / 0.25))


def numeros(v, q, t):
    fundo(q, 470, 1450, 238)
    d = q.d
    itens = [("SAMU", "2 GOLOS · 69' E 79'", "coral", 0.5, 640), ("HWANG", "2 ASSISTÊNCIAS", "creme", 2.2, 810),
             ("QUARTOS DE FINAL", "BENFICA · SPORTING · MARÍTIMO · MAFRA", "escuro", 3.8, 980)]
    for a, b, est, t0, y in itens:
        k = suave((t - T(t0)) / 0.25)
        if k <= 0:
            continue
        pilula(d, W / 2, y, a, fonte(PRETO, 70), est, int(255 * k), pad=46)
        d.text((W / 2, y + 78), b, font=fonte(SANS_SB, 32), fill=CORAL + (int(255 * k),), anchor="mm")
    k = suave((t - T(5.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1230, "AGENTE CLAUDIO: PORTO 77% ✓", fonte(PRETO, 46), "coral", int(255 * k), pad=40)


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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2 - 190, 1010, "INTERVALO · 0–0", fonte(PRETO, 34), "creme", int(255 * k))
        pilula(d, W / 2 + 200, 1010, "«QUERO O SAMU!»", fonte(PRETO, 34), "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


# ------------------------------------------------------------------ cenas

def construir():
    v = VideoV2("Leiria", "Porto", abrev=("LEI", "FCP"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Observador, A Bola, DN e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    # 0. gancho
    c = cena(8.0, "Como o Samu virou|um 0-0 em 17 minutos?", 0, jogadores(), vista="cheio",
             placar="0–2", minuto="FIM", sobreposicao=gancho)
    c.t_capa = 7.7

    # 1. contexto
    cena(8.0, "A Taça em|Leiria", 1, jogadores(mostrar={"silva"}), vista="cheio", placar="0–0", minuto="0'",
         sobreposicao=contexto,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Leiria · 4-4-2", "estilo": "escuro",
                  "t0": T(1.0), "t1": 8.0},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.765, "texto": "Porto · 4-3-3 · Farioli", "estilo": "escuro",
                  "t0": T(0.3), "t1": 8.0}])

    # 2. 30': golo anulado ao Leiria (vista da defesa do Porto)
    pos = {"ramos": (0.5, 0.97), "souza": (0.16, 0.88), "nehuen": (0.40, 0.90), "bednarek": (0.60, 0.90),
           "martim": (0.84, 0.88), "varela": (0.50, 0.80), "hwang": (0.34, 0.74), "fofana": (0.66, 0.74),
           "pietu": (0.22, 0.60), "silva": (0.50, 0.56), "sainz": (0.78, 0.60),
           "sanchez": (0.5, 0.12), "maga": (0.16, 0.50), "ntanda": (0.40, 0.46), "marcelo": (0.62, 0.46),
           "baro": (0.84, 0.50), "martins": (0.24, 0.66), "jair": (0.42, 0.68), "zepedro": (0.64, 0.66),
           "ondo": (0.54, 0.80), "guirassy": (0.38, 0.62), "munoz": (0.66, 0.60)}
    mov = {"ondo": vai((0.60, 0.74), (0.54, 0.80), T(0.6), T(1.6), 99),
           "varela": vai((0.50, 0.80), (0.52, 0.81), T(1.0), T(1.5), 99)}
    bola = [(0, 0.66, 0.66), (T(0.6), 0.66, 0.66), (T(1.7), 0.54, 0.82), (T(2.2), 0.54, 0.82),
            (T(2.9), 0.47, 0.995)]
    cena(8.8, "30' · O golo|que não valeu", 2, jogadores(pos, mov, mostrar={"ondo"}),
         vista="cheio_defesa", placar="0–0", minuto="30'", bola=bola, sobreposicao=anulado,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "falta antes do remate", "estilo": "coral",
                  "t0": T(2.8), "t1": 8.8},
                 {"tipo": "cone", "de": (0.54, 0.82), "t0": T(2.2), "t1": T(3.0)}],
         setas=[{"pts": [(0.54, 0.82), (0.47, 0.995)], "t0": T(2.2), "t1": T(2.9), "tipo": "remate"}],
         destaques=[("ondo", T(0.6), 8.8)])

    # 3. 61'-62': as trocas (campo inteiro)
    mov = {"silva": [(0, 0.50, 0.44), (99, 0.50, 0.44)]}
    cena(9.8, "61' · As mudanças|do Farioli", 3, jogadores(None, mov, subs=True),
         vista="cheio", placar="0–0", minuto="61'", sobreposicao=trocas, destaques=[("silva", T(4.8), 9.8)])

    # 4. 69': lançamento longo do Bednarek, cabeça do Hwang, Samu isolado remata (campo inteiro)
    pos = {"ramos": (0.5, 0.95), "souza": (0.18, 0.80), "nehuen": (0.38, 0.84), "martim": (0.82, 0.78),
           "varela": (0.50, 0.68), "fofana": (0.66, 0.60), "pietu": (0.22, 0.46), "sainz": (0.80, 0.46),
           "sanchez": (0.5, 0.05), "maga": (0.18, 0.20), "ntanda": (0.38, 0.17), "marcelo": (0.60, 0.17),
           "baro": (0.82, 0.20), "martins": (0.22, 0.34), "jair": (0.42, 0.32), "zepedro": (0.62, 0.32),
           "ondo": (0.80, 0.34), "guirassy": (0.40, 0.46), "munoz": (0.58, 0.50)}
    mov = {"bednarek": vai((0.62, 0.84), (0.60, 0.80), T(0.2), T(0.9), 99),
           "hwang": vai((0.32, 0.62), (0.46, 0.38), T(0.8), T(2.2), 99),
           "silva": vai((0.50, 0.50), (0.48, 0.26), T(2.0), T(3.0), 99),
           "sanchez": [(0, 0.5, 0.05), (T(4.4), 0.5, 0.05), (T(4.8), 0.58, 0.05), (99, 0.58, 0.05)]}
    bola = [(0, 0.60, 0.80), (T(0.9), 0.60, 0.80), (T(2.0), 0.46, 0.38), (T(2.2), 0.46, 0.38),
            (T(3.0), 0.48, 0.26), (T(3.6), 0.48, 0.26), (T(4.5), 0.545, 0.0)]
    cena(7.7, "69' · Lançamento longo,|cabeça e golo", 4,
         jogadores(pos, mov, mostrar={"bednarek", "hwang", "silva"}, subs=True), vista="cheio",
         placar="0–0", minuto="69'", golo=(T(4.55), "0–1", "Samu"), bola=bola, sobreposicao=cartao_samu,
         formas=[{"tipo": "rotulo", "x": 0.24, "y": 0.40, "texto": "desvio de cabeça", "estilo": "coral",
                  "t0": T(2.0), "t1": T(3.4)},
                 {"tipo": "cone", "de": (0.48, 0.26), "t0": T(3.6), "t1": T(4.6)}],
         setas=[{"pts": [(0.60, 0.80), (0.46, 0.38)], "t0": T(0.9), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.38), (0.48, 0.26)], "t0": T(2.2), "t1": T(3.0), "tipo": "passe", "n": 2},
                {"pts": [(0.48, 0.26), (0.545, 0.0)], "t0": T(3.6), "t1": T(4.5), "tipo": "remate"}],
         destaques=[("hwang", T(1.6), T(3.0)), ("silva", T(3.0), 7.7)])

    # 5. 79': contra-ataque, passe em profundidade do Hwang, toque por cima do guarda-redes (vista do ataque)
    pos = {"ramos": (0.5, 0.95), "souza": (0.20, 0.50), "nehuen": (0.40, 0.54), "bednarek": (0.60, 0.54),
           "martim": (0.80, 0.50), "varela": (0.50, 0.42), "fofana": (0.66, 0.40), "pietu": (0.24, 0.34),
           "sainz": (0.78, 0.30),
           "sanchez": (0.5, 0.04), "maga": (0.16, 0.12), "ntanda": (0.38, 0.09), "marcelo": (0.62, 0.09),
           "baro": (0.84, 0.12), "martins": (0.24, 0.24), "jair": (0.44, 0.34), "zepedro": (0.62, 0.30),
           "ondo": (0.80, 0.26), "guirassy": (0.38, 0.40), "munoz": (0.60, 0.44)}
    mov = {"hwang": vai((0.34, 0.50), (0.46, 0.30), T(0.3), T(1.4), 99),
           "silva": vai((0.54, 0.30), (0.50, 0.12), T(1.4), T(2.6), 99),
           "sanchez": [(0, 0.5, 0.04), (T(3.0), 0.5, 0.04), (T(3.5), 0.5, 0.075), (99, 0.5, 0.075)]}
    bola = [(0, 0.34, 0.50), (T(0.3), 0.34, 0.50), (T(1.4), 0.46, 0.30), (T(1.7), 0.46, 0.30),
            (T(2.6), 0.50, 0.12), (T(3.2), 0.50, 0.12), (T(3.6), 0.52, 0.0)]
    cena(8.3, "79' · Contra-ataque|e toque por cima", 5,
         jogadores(pos, mov, mostrar={"hwang", "silva"}, subs=True, fora={"nehuen"}), vista="cheio_ataque",
         placar="0–1", minuto="79'", golo=(T(3.7), "0–2", "Samu"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.26, "y": 0.18, "texto": "passe em profundidade", "estilo": "escuro",
                  "t0": T(1.5), "t1": T(3.0)},
                 {"tipo": "rotulo", "x": 0.72, "y": 0.06, "texto": "toque por cima", "estilo": "coral",
                  "t0": T(3.7), "t1": 8.3},
                 {"tipo": "cone", "de": (0.50, 0.12), "t0": T(3.0), "t1": T(3.8)}],
         setas=[{"pts": [(0.34, 0.50), (0.46, 0.30)], "t0": T(0.3), "t1": T(1.4), "tipo": "passe", "n": 1},
                {"pts": [(0.46, 0.30), (0.50, 0.12)], "t0": T(1.7), "t1": T(2.6), "tipo": "passe", "n": 2},
                {"pts": [(0.50, 0.12), (0.52, 0.0)], "t0": T(3.2), "t1": T(3.6), "tipo": "remate"}],
         destaques=[("hwang", T(0.6), T(2.0)), ("silva", T(2.2), 8.3)])

    # 6. os números
    cena(8.4, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="0–2",
         minuto="FIM", sobreposicao=numeros)

    # 7. partilha (fecho)
    c = cena(7.8, "Partilha com o teu|amigo portista", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 7.4
    return v, cenas


TIPO = "jogo"
TEMA = "Leiria 0-2 Porto: 0-0 ao intervalo e o Samu do banco com dois golos em 17 minutos"
MATCH_ID = "20261217-TP-uniaoleiria-porto"
HORA = "20:00"
POSTS = {
    "tiktok": "0-0 ao intervalo, 6 mudanças e o Samu no banco… 17 minutos depois de entrar, já tinha 2 golos 😮 "
              "Como? #futebol #fcporto #tacadeportugal #agenteclaudio #samu",
    "instagram": "Leiria 0-2 Porto (Taça de Portugal): o Porto jogou a 1.ª parte sem ritmo, com um golo anulado ao "
                 "Leiria aos 30'. O Farioli mexeu aos 61'-62' e o Samu, que começou no banco, fez o 0-1 (69') e o "
                 "0-2 (79'), os dois com assistência do Hwang. Quartos de final garantidos. O Agente Claudio dava "
                 "77% ao Porto ✅ #fcporto #tacadeportugal #samu #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Leiria 0-2 Porto: o Samu do banco decide em 17 minutos #shorts",
                "descricao": "0-0 ao intervalo e seis mudanças no onze. O Samu entrou aos 62', marcou aos 69' e 79' "
                             "(duas assistências do Hwang) e o Porto está nos quartos da Taça. Os golos no quadro "
                             "tático.\n#fcporto #tacadeportugal #agenteclaudio"},
    "x": "Leiria 0-2 Porto: 0-0 ao intervalo, Samu entra aos 62' e faz dois golos (69' e 79'), com assistências do "
         "Hwang. Agente Claudio: 77% Porto ✅ #fcporto #tacadeportugal",
}


def _desenho_banco(d, caixa):
    """Banco de suplentes com um relógio: o Samu à espera."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 230, cy + 20, cx + 230, cy + 70), 14, fill=(60, 58, 55), outline=CREME, width=8)
    for dx in (-190, 190):
        d.line((cx + dx, cy + 70, cx + dx, cy + 130), fill=CREME, width=10)
    d.rounded_rectangle((cx - 230, cy - 70, cx - 200, cy + 30), 10, fill=(60, 58, 55), outline=CREME, width=8)
    d.ellipse((cx - 90, cy - 150, cx + 90, cy + 30), fill=(34, 33, 31), outline=CORAL, width=10)
    d.line((cx, cy - 60, cx, cy - 120), fill=CREME, width=8)
    d.line((cx, cy - 60, cx + 50, cy - 40), fill=CORAL, width=8)
    d.text((cx, cy + 190), "0–0 · intervalo", font=fonte(PRETO, 54), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "expectativa", "esq": "Ao intervalo", "dir": "Aos 79 minutos",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:0–2",
     "baixo": "Leiria 0-2 Porto: o Samu fez os dois golos, saindo do banco",
     "legenda": "O banco também ganha jogos ⚽🤖 #fcporto #tacadeportugal #samu #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "O Porto ao intervalo, à espera do Samu:", "desenho": "relogio:45",
     "baixo": "17 minutos depois de entrar: dois golos",
     "fala": "Eu dei 77% ao Porto. Faltava só o Samu aquecer.",
     "legenda": "Quando o plano B aquece, é golo 🔥🤖 #fcporto #tacadeportugal #samu #agenteclaudio +18"},
]
