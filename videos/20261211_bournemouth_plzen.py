"""Bournemouth 2-3 Viktoria Plzen (Liga Europa, fase de liga, Vitality Stadium, 10 dez 2026, 20h00). Formato V2.

Fontes (verificadas a 11 dez 2026):
- ESPN (summary 401915488): 7' Kroupi; 17' Kabongo; 40' Adli (cabeça); 46' Prebsl (de fora da área); 66' Paliscak
  (pé esquerdo; ESPN dá Vydra a entrar aos 58'); 2-1 ao intervalo. Remates 20-9, à baliza 6-4, cantos 10-2, posse
  64,8%-35,2%. Onzes e números das camisolas do ESPN (Bournemouth 4-4-2, Plzen 3-4-3).
- Sky Sports (relato): 7' Kroupi após cruzamento de Brooks (canto curto); 17' Kabongo na recarga a remate de
  Hrosovsky ao poste; 40' Adli de cabeça a cruzamento de Brooks; Prebsl empata 44 segundos após o reatamento;
  66' Paliscak, assist. Vydra, ao canto distante; Prebsl saiu de maca (90+3') e o Plzen acabou com 10, sem
  substituições. Eurofotbal.cz/ceskenoviny: Paliscak, 19 anos, primeiro golo na equipa principal; Plzen tinha
  ganho 4-0 ao Benfica em Plzen (26 nov; confirmado no vídeo anterior).
- Divergências: Sky e Czech diferem na jornada e na série de vitórias do Bournemouth; sigo a maioria (Yahoo,
  Czech: 5 vitórias em 5 e 15 pontos). NÃO digo o treinador (fontes estranhas), nem a classificação, nem o erro
  Cook/William (só uma fonte). Golo de Rodriguez anulado por fora de jogo: não uso.
- Agente Claudio: previsão do modelo falhada (dava o Bournemouth como favorito): sem cartão.
Cores: Plzen azul; Bournemouth a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL = (40, 100, 190)

TIPO = "jogo"
TEMA = "Bournemouth 2-3 Plzen: 20 remates, 0 pontos"
MATCH_ID = "20261210-UEL-bournemouth-viktoriaplzen"
HORA = "12:30"
POSTS = {
    "tiktok": "5 vitórias em 5 na Liga Europa… e o Plzen, o que goleou o Benfica, foi a Inglaterra e ganhou 3-2 😳 "
              "20 remates contra 9, e não chegou. #ligaeuropa #futebol #agenteclaudio #futeboltiktok",
    "instagram": "Bournemouth 2-3 Plzen 🤖⚽ 20 remates, 10 cantos e 65% da bola… e três golos do Plzen em quatro "
                 "remates à baliza. A análise no quadro tático. #ligaeuropa #futebol #agenteclaudio +18",
    "youtube": {"titulo": "Bournemouth 2-3 Plzen: 20 remates, 0 pontos #shorts",
                "descricao": "O Plzen, que goleou o Benfica por 4-0, foi a Inglaterra e virou o jogo ao líder "
                             "da Liga Europa. Explicado no quadro tático.\n#ligaeuropa #futebol #agenteclaudio"},
    "x": "Bournemouth: 20 remates, 10 cantos, 65% da bola. Plzen: 9 remates e 3 golos. Resultado: 2-3 em Inglaterra "
         "(o Plzen é o mesmo que goleou o Benfica). #LigaEuropa",
}

FALAS = [
    ("Cinco jogos, cinco vitórias. O Bournemouth ganhava dois a um ao intervalo... e perdeu em casa com o Plzen, "
     "o mesmo que goleou o Benfica. Como?",
     "5 jogos, 5 vitórias. O Bournemouth ganhava 2-1 ao intervalo… e perdeu em casa com o Plzen, o mesmo que "
     "goleou o Benfica. Como?"),
    ("Aos sete minutos, o Brooks cruza e o Kroupi abre o marcador. Um a zero.",
     "Aos 7', o Brooks cruza e o Kroupi abre o marcador. 1-0."),
    ("Aos dezassete, o Hrosovski acerta no poste, e o Kabongo, na recarga, empata. Um a um.",
     "Aos 17', o Hrosovsky acerta no poste e o Kabongo, na recarga, empata. 1-1."),
    ("Aos quarenta, o Brooks volta a cruzar, o Plzen não afasta, e o Adli cabeceia. Dois a um ao intervalo.",
     "Aos 40', o Brooks volta a cruzar, o Plzen não afasta e o Adli cabeceia. 2-1 ao intervalo."),
    ("Mas a segunda parte demorou quarenta e quatro segundos. O Prebsl recebe e remata de fora da área. "
     "Dois a dois.",
     "Mas a 2.ª parte demorou 44 segundos. O Prebsl remata de fora da área. 2-2."),
    ("Aos sessenta e seis, o Vidra, acabado de entrar, serve o Paliscák. Dezanove anos, o primeiro golo na equipa "
     "principal, ao canto distante. Dois a três.",
     "Aos 66', o Vydra, acabado de entrar, serve o Paliscák. 19 anos, o 1.º golo na equipa principal, ao canto "
     "distante. 2-3."),
    ("O Bournemouth fez vinte remates e dez cantos, contra nove remates e dois cantos. O Plzen precisou de quatro "
     "remates à baliza para marcar três. E acabou com dez, sem mudanças.",
     "O Bournemouth fez 20 remates e 10 cantos, contra 9 e 2. O Plzen precisou de 4 remates à baliza para marcar "
     "3. E acabou com 10, sem mudanças."),
    ("Partilha com o teu amigo que acha que vinte remates valem mais do que três golos. As previsões do Agente "
     "Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo que acha que 20 remates valem mais do que 3 golos. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [8.11, 4.21, 4.97, 5.85, 6.35, 8.55, 9.87, 8.44]

PLZ = {"wiegele": ("Wiegele", 44, (0.50, 0.95)), "prebsl": ("Prebsl", 98, (0.28, 0.83)),
       "dweh": ("Dweh", 40, (0.50, 0.85)), "vavro": ("Vavro", 3, (0.72, 0.83)),
       "doski": ("Doski", 14, (0.12, 0.67)), "cerv": ("Cerv", 6, (0.38, 0.69)),
       "hrosovsky": ("Hrosovský", 17, (0.62, 0.69)), "paliscak": ("Paliscák", 2, (0.88, 0.67)),
       "kabongo": ("Kabongo", 25, (0.25, 0.48)), "adu": ("Adu", 80, (0.50, 0.43)),
       "memic": ("Memic", 99, (0.75, 0.48))}
BOU = {"digregorio": ("Di Gregorio", 20, (0.50, 0.05)), "soler": ("Soler", 6, (0.85, 0.17)),
       "silva": ("António Silva", 14, (0.62, 0.15)), "william": ("William", 56, (0.38, 0.15)),
       "smith": ("Smith", 15, (0.15, 0.17)), "adli": ("Adli", 21, (0.85, 0.31)),
       "cook": ("Cook", 4, (0.62, 0.29)), "christie": ("Christie", 10, (0.38, 0.29)),
       "brooks": ("Brooks", 7, (0.15, 0.31)), "rodriguez": ("Á. Rodríguez", 30, (0.62, 0.41)),
       "kroupi": ("Kroupi", 22, (0.38, 0.41))}
SUBS = {"adu": ("Vydra", 11), "memic": ("Souaré", 19), "kabongo": ("Visinský", 9), "paliscak": ("Paliscák", 2),
        "kroupi": ("Kluivert", 19), "rodriguez": ("Evanilson", 9), "cook": ("Scott", 8), "smith": ("Truffert", 3),
        "william": ("Hill", 5)}


def jogadores(pos=None, mov=None, mostrar=(), subs=False, fora=()):
    out = {}
    for eq, b in (("a", PLZ), ("b", BOU)):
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
    pilula(d, W / 2, 760, "BOURNEMOUTH · 5/5", f1, "escuro")
    k = suave((t - T(2.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "2–1 AO INTERVALO", f1, "coral", int(255 * k))
    k = suave((t - T(4.7)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "2–3", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(7.1)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def relogio44(v, q, t):
    k = suave((t - T(1.7)) / 0.2)
    if k > 0:
        pilula(q.d, W / 2, 1180, "44 SEGUNDOS DEPOIS DO INTERVALO", fonte(PRETO, 44), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "Plzen", "Bournemouth", 9, 20, AZUL, suave((t - T(1.0)) / 0.3), rotulo="Remates")
    barra(q, 850, "Plzen", "Bournemouth", 2, 10, AZUL, suave((t - T(1.9)) / 0.3), rotulo="Cantos")
    barra(q, 1060, "Plzen", "Bournemouth", 4, 6, AZUL, suave((t - T(4.7)) / 0.3), rotulo="À baliza")
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1270, "PLZEN · 3 GOLOS EM 4", fonte(PRETO, 44), "coral", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "20 REMATES", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "3 GOLOS", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(6.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Bournemouth", "Plzen", abrev=("BOU", "PLZ"), cor_a=AZUL, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports e Eurofotbal")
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

    c = cena(8.6, "Como o Bournemouth|perdeu o 2-1?", 0, jogadores(), vista="cheio", placar="2–3",
             minuto="FIM", sobreposicao=gancho)
    c.t_capa = 8.3

    # 7': cruzamento de Brooks, Kroupi (Bournemouth ataca para baixo, vista da defesa do Plzen)
    pos = {"wiegele": (0.5, 0.97), "prebsl": (0.30, 0.90), "dweh": (0.50, 0.91), "vavro": (0.70, 0.90),
           "doski": (0.14, 0.82), "cerv": (0.40, 0.78), "hrosovsky": (0.62, 0.78), "paliscak": (0.88, 0.82),
           "kabongo": (0.30, 0.62), "adu": (0.50, 0.58), "memic": (0.70, 0.62),
           "digregorio": (0.5, 0.30), "soler": (0.86, 0.60), "silva": (0.62, 0.50), "william": (0.38, 0.50),
           "smith": (0.14, 0.60), "adli": (0.82, 0.74), "cook": (0.60, 0.66), "christie": (0.40, 0.66),
           "brooks": (0.12, 0.72), "rodriguez": (0.58, 0.86), "kroupi": (0.40, 0.86)}
    mov = {"brooks": vai((0.12, 0.72), (0.14, 0.80), T(0.4), T(1.2), 99),
           "kroupi": vai((0.40, 0.86), (0.44, 0.90), T(1.4), T(2.1), 99)}
    bola = [(0, 0.12, 0.72), (T(1.2), 0.14, 0.80), (T(2.0), 0.44, 0.90), (T(2.15), 0.44, 0.90), (T(2.5), 0.50, 1.0)]
    cena(4.7, "7' · Cruzamento|e golo", 1, jogadores(pos, mov, mostrar={"brooks", "kroupi"}), vista="cheio_defesa",
         placar="0–0", minuto="7'", golos=[(T(2.6), "1–0", "Kroupi")], bola=bola,
         setas=[{"pts": [(0.14, 0.80), (0.44, 0.90)], "t0": T(1.2), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.44, 0.90), (0.50, 1.0)], "t0": T(2.15), "t1": T(2.5), "tipo": "remate"}],
         destaques=[("brooks", T(0.8), T(1.6)), ("kroupi", T(1.8), 5.0)])

    # 17': Hrosovsky ao poste, Kabongo na recarga (Plzen ataca para cima)
    pos = {"digregorio": (0.5, 0.04), "soler": (0.80, 0.14), "silva": (0.60, 0.10), "william": (0.40, 0.10),
           "smith": (0.20, 0.14), "adli": (0.82, 0.26), "cook": (0.60, 0.22), "christie": (0.40, 0.22),
           "brooks": (0.15, 0.26), "rodriguez": (0.60, 0.36), "kroupi": (0.40, 0.36),
           "dweh": (0.50, 0.55), "vavro": (0.70, 0.52), "prebsl": (0.30, 0.52), "doski": (0.14, 0.40),
           "paliscak": (0.88, 0.40), "cerv": (0.38, 0.38)}
    mov = {"hrosovsky": vai((0.62, 0.32), (0.58, 0.24), T(0.9), T(1.5), 99),
           "kabongo": vai((0.35, 0.24), (0.50, 0.08), T(2.3), T(3.1), 99),
           "adu": [(0, 0.55, 0.18), (99, 0.55, 0.18)], "memic": [(0, 0.72, 0.20), (99, 0.72, 0.20)]}
    bola = [(0, 0.62, 0.32), (T(1.5), 0.58, 0.24), (T(1.9), 0.46, 0.0), (T(3.1), 0.50, 0.08), (T(3.55), 0.50, 0.0)]
    cena(5.4, "17' · Poste e|recarga", 2, jogadores(pos, mov, mostrar={"hrosovsky", "kabongo"}),
         vista="cheio_ataque", placar="1–0", minuto="17'", golos=[(T(3.6), "1–1", "Kabongo")], bola=bola,
         setas=[{"pts": [(0.58, 0.24), (0.46, 0.0)], "t0": T(1.5), "t1": T(1.9), "tipo": "remate"},
                {"pts": [(0.50, 0.08), (0.50, 0.0)], "t0": T(3.1), "t1": T(3.55), "tipo": "remate"}],
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.06, "texto": "poste", "estilo": "coral",
                  "t0": T(1.9), "t1": T(2.8)}],
         destaques=[("hrosovsky", T(0.8), T(1.8)), ("kabongo", T(2.0), 5.8)])

    # 40': Brooks cruza, Adli cabeceia (vista da defesa do Plzen)
    pos = {"wiegele": (0.5, 0.97), "prebsl": (0.30, 0.91), "dweh": (0.50, 0.92), "vavro": (0.70, 0.91),
           "doski": (0.16, 0.84), "cerv": (0.40, 0.80), "hrosovsky": (0.60, 0.80), "paliscak": (0.86, 0.84),
           "kabongo": (0.30, 0.64), "adu": (0.50, 0.60), "memic": (0.70, 0.64),
           "digregorio": (0.5, 0.30), "soler": (0.86, 0.60), "silva": (0.62, 0.50), "william": (0.38, 0.50),
           "smith": (0.14, 0.60), "cook": (0.62, 0.70), "christie": (0.42, 0.68), "rodriguez": (0.56, 0.86),
           "kroupi": (0.38, 0.84)}
    mov = {"brooks": vai((0.20, 0.74), (0.24, 0.82), T(0.8), T(1.6), 99),
           "adli": vai((0.84, 0.74), (0.62, 0.90), T(1.8), T(3.2), 99)}
    bola = [(0, 0.20, 0.74), (T(1.6), 0.24, 0.82), (T(3.2), 0.62, 0.90), (T(3.4), 0.62, 0.90), (T(3.8), 0.55, 1.0)]
    cena(6.2, "40' · O cruzamento|que ninguém afastou", 3, jogadores(pos, mov, mostrar={"brooks", "adli"}),
         vista="cheio_defesa", placar="1–1", minuto="40'", golos=[(T(3.8), "2–1", "Adli")], bola=bola,
         setas=[{"pts": [(0.24, 0.82), (0.62, 0.90)], "t0": T(1.6), "t1": T(3.2), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.90), (0.55, 1.0)], "t0": T(3.4), "t1": T(3.8), "tipo": "remate"}],
         destaques=[("brooks", T(0.8), T(1.8)), ("adli", T(2.4), 6.2)])

    # 46': Prebsl remata de fora da área (vista do ataque)
    pos = {"digregorio": (0.5, 0.04), "soler": (0.84, 0.12), "silva": (0.62, 0.10), "william": (0.38, 0.10),
           "smith": (0.16, 0.12), "adli": (0.82, 0.24), "cook": (0.62, 0.22), "christie": (0.40, 0.22),
           "brooks": (0.16, 0.24), "rodriguez": (0.60, 0.34), "kroupi": (0.40, 0.34),
           "dweh": (0.50, 0.60), "vavro": (0.70, 0.56), "doski": (0.14, 0.46), "paliscak": (0.88, 0.46),
           "cerv": (0.40, 0.46), "hrosovsky": (0.62, 0.44), "kabongo": (0.28, 0.40), "adu": (0.50, 0.40),
           "memic": (0.74, 0.40)}
    mov = {"prebsl": vai((0.30, 0.56), (0.44, 0.26), T(2.2), T(3.4), 99)}
    bola = [(0, 0.30, 0.56), (T(3.4), 0.44, 0.26), (T(3.6), 0.44, 0.26), (T(4.0), 0.52, 0.0)]
    cena(6.8, "46' · Mal começou|a 2.ª parte", 4, jogadores(pos, mov, mostrar={"prebsl"}), vista="cheio_ataque",
         placar="2–1", minuto="46'", golos=[(T(4.0), "2–2", "Prebsl")], bola=bola, sobreposicao=relogio44,
         setas=[{"pts": [(0.44, 0.26), (0.52, 0.0)], "t0": T(3.6), "t1": T(4.0), "tipo": "remate"}],
         destaques=[("prebsl", T(2.8), 6.8)])

    # 66': Vydra serve Paliscak (vista do ataque)
    pos = dict(pos)
    pos.update({"adu": (0.50, 0.40)})
    mov = {"adu": vai((0.50, 0.36), (0.72, 0.22), T(1.6), T(2.9), 99),
           "paliscak": vai((0.88, 0.46), (0.66, 0.20), T(2.0), T(3.4), 99)}
    bola = [(0, 0.50, 0.36), (T(1.6), 0.50, 0.36), (T(2.9), 0.72, 0.22), (T(3.0), 0.72, 0.22), (T(3.4), 0.66, 0.20),
            (T(6.5), 0.66, 0.20), (T(6.9), 0.44, 0.0)]
    cena(9.0, "66' · O suplente serve|o golo da vitória", 5,
         jogadores(pos, mov, mostrar={"adu", "paliscak"}, subs=True), vista="cheio_ataque", placar="2–2",
         minuto="66'", golos=[(T(6.9), "2–3", "Paliscák")], bola=bola,
         setas=[{"pts": [(0.50, 0.36), (0.72, 0.22)], "t0": T(1.6), "t1": T(2.9), "tipo": "passe", "n": 1},
                {"pts": [(0.66, 0.20), (0.44, 0.0)], "t0": T(6.5), "t1": T(6.9), "tipo": "remate"}],
         formas=[{"tipo": "rotulo", "x": 0.30, "y": 0.08, "texto": "19 anos · 1.º golo", "estilo": "coral",
                  "t0": T(4.0), "t1": 9.0}],
         destaques=[("adu", T(1.4), T(3.0)), ("paliscak", T(3.2), 9.0)])

    cena(10.3, "Os números que|ninguém te mostrou", 6, jogadores(subs=True), vista="cheio", placar="2–3",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8.9, "Partilha com o teu|amigo dos remates", 7, jogadores(subs=True), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.5
    return v, cenas


MEMES = [
    {"modelo": "expectativa", "esq": "Os remates do Bournemouth", "dir": "Os pontos do Bournemouth",
     "desenho_esq": "placar:20", "desenho_dir": "placar:0",
     "baixo": "Vinte remates dão para o resumo. Os golos dão para a tabela.",
     "fala": "Remates são como cartas de amor: contam quando chegam.",
     "legenda": "20 remates, 10 cantos, 65% da bola… e zero pontos 🤖⚽ O Plzen precisou de 4 remates à baliza para "
                "marcar 3. #ligaeuropa #futebol #agenteclaudio +18"},
    {"modelo": "reacao", "topo": "2-1 ao intervalo. Segunda parte:", "desenho": "relogio:46",
     "baixo": "O Bournemouth: «Já voltámos ao relvado?»",
     "fala": "Quarenta e quatro segundos. Nem deu para atar as chuteiras.",
     "legenda": "44 segundos depois do intervalo já estava 2-2 ⏱️🤖 Bournemouth 2-3 Plzen. "
                "#ligaeuropa #futebol #agenteclaudio +18"},
]
