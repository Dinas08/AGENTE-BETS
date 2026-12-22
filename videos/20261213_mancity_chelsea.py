"""Man City 3-3 Chelsea (Premier League, jornada 15, Etihad, sáb 12 dez 2026). Formato v2.

Fontes (verificadas a 13 dez 2026): ESPN (summary 401878742 + crónica), Sky Sports (report), Chelsea FC (match
report), TNT Sports, Yahoo/NBC (reações). Segui a maioria:
- Golos: 20' Colwill (Chelsea, bola parada, assist. Neto); 52' Haaland (assist. Doku); 62' Ndiaye (assist. Anderson,
  canto); 75' Rogers (cabeça, canto de Neto; o ESPN dá 74'); 78' Palmer (primeiro fora de jogo, depois validado
  pelo VAR após ricochete em Estêvão); 84' autogolo de Colwill depois de o Martínez largar a bola; o VAR viu um
  possível fora de jogo do Gvardiol e uma possível falta do Guéhi e validou. Alonso falou em "empurrão" do Guéhi.
- Estatísticas (ESPN): remates 15-7, à baliza 6-3 (Chelsea: 3 golos em 3 remates à baliza), cantos 13-5, posse 68-32.
- Treinadores: Maresca (City, ex-Chelsea) e Xabi Alonso (Chelsea). Maresca: "o City fez o suficiente para ganhar".
- Classificação: City a 3 pontos do Arsenal (líder).
- Agente Claudio: sem cartão (a dica do canal acertou, mas o vídeo não a usa).
Cores: City azul-claro; Chelsea a creme. As jogadas são ilustrações.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, cartao, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
AZUL = (108, 171, 221)

FALAS = [
    ("O Chelsea fez três remates à baliza e marcou três golos... e mesmo assim não ganhou ao City. Como?",
     "O Chelsea fez 3 remates à baliza e marcou 3 golos… e mesmo assim não ganhou ao City. Como?"),
    ("O City do Maresca, que já treinou o Chelsea, recebia o Chelsea do Xabi Alonso, a três pontos do Arsenal.",
     "O City do Maresca, que já treinou o Chelsea, recebia o Chelsea do Xabi Alonso, a 3 pontos do Arsenal."),
    ("Logo aos vinte, numa bola parada, o Neto serve e o Colwill faz o um a zero para o Chelsea.",
     "Logo aos 20', numa bola parada, o Neto serve e o Colwill faz o 0-1 para o Chelsea."),
    ("Na segunda parte, o Haaland empata aos cinquenta e dois, e o Ndiaye, de canto, vira aos sessenta e dois.",
     "Na 2.ª parte, o Haaland empata aos 52' e o Ndiaye, de canto, vira aos 62'."),
    ("Mas o Chelsea responde: o Rogers cabeceia de canto, e o Palmer faz o dois a três. Fora de jogo? O VAR "
     "demorou, e deu o golo.",
     "Mas o Chelsea responde: o Rogers cabeceia de canto e o Palmer faz o 2-3. Fora de jogo? O VAR demorou… e "
     "deu o golo."),
    ("Aos oitenta e quatro, o Martínez larga a bola, ela bate no Colwill e entra. O VAR viu uma possível falta e "
     "validou. Três a três.",
     "Aos 84', o Martínez larga a bola, ela bate no Colwill e entra. O VAR viu uma possível falta e validou. 3-3."),
    ("O City teve quinze remates contra sete, e treze cantos contra cinco. O Maresca disse que a equipa fez o "
     "suficiente para ganhar.",
     "O City teve 15 remates contra 7 e 13 cantos contra 5. O Maresca disse que a equipa fez o suficiente para "
     "ganhar."),
    ("Partilha com o teu amigo que ainda está à espera que o VAR acabe de rever. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo que ainda está à espera que o VAR acabe de rever. As previsões do Agente Claudio "
     "estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.69, 6.02, 5.25, 6.02, 7.12, 7.34, 7.29, 8.05]

CITY = {"don": ("Donnarumma", 1, (0.50, 0.95)), "gue": ("Guéhi", 6, (0.38, 0.83)), "dia": ("Dias", 3, (0.62, 0.83)),
        "gva": ("Gvardiol", 24, (0.15, 0.78)), "khu": ("Khusanov", 45, (0.85, 0.78)),
        "enz": ("Enzo Fernández", 17, (0.40, 0.68)), "and": ("Anderson", 5, (0.60, 0.68)),
        "bou": ("Bouaddi", 32, (0.50, 0.58)), "doku": ("Doku", 11, (0.20, 0.55)),
        "sem": ("Semenyo", 42, (0.80, 0.55)), "haa": ("Haaland", 9, (0.50, 0.46))}
CHE = {"mar": ("E. Martínez", 1, (0.50, 0.05)), "col": ("Colwill", 6, (0.38, 0.17)),
       "ach": ("Acheampong", 34, (0.62, 0.17)), "cha": ("Chavarría", 29, (0.85, 0.22)),
       "pal": ("Palestra", 2, (0.15, 0.22)), "cai": ("Caicedo", 25, (0.60, 0.32)), "lav": ("Lavia", 45, (0.40, 0.32)),
       "rog": ("Rogers", 17, (0.50, 0.38)), "net": ("Neto", 7, (0.80, 0.40)), "pm": ("Palmer", 10, (0.20, 0.40)),
       "eme": ("Emegha", 22, (0.50, 0.50))}
SUBS = {"sem": ("Ndiaye", 7), "bou": ("Cherki", 10), "eme": ("Welbeck", 18)}
SUBS2 = {"sem": ("Ndiaye", 7), "bou": ("Cherki", 10), "eme": ("Henderson", 14), "cai": ("Estêvão", 41),
         "pal": ("Gusto", 27)}


def jogadores(pos=None, mov=None, mostrar=(), subs=None):
    out = {}
    for eq, b in (("a", CITY), ("b", CHE)):
        for jid, (nome, num, xy) in b.items():
            n = nome
            if subs and jid in subs:
                n, num = subs[jid]
            x, y = (pos or {}).get(jid, xy)
            out[jid] = jogador(n if jid in mostrar else "", eq, num, (x, y), (mov or {}).get(jid))
    return out


VI = 0.15


def T(x):
    return x + VI


def gancho(v, q, t):
    d = q.d
    f1, f2 = fonte(PRETO, 64), fonte(PRETO, 100)
    pilula(d, W / 2, 760, "3 REMATES À BALIZA", f1, "escuro")
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "3 GOLOS", f1, "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "3–3", f2, "creme", int(255 * k), pad=50)
    k = suave((t - T(4.9)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "COMO?", f1, "coral", int(255 * k))


def cartao_alonso(v, q, t):
    cartao(q, 210, 1080, "Xabi Alonso", "Treinador · Chelsea", "", CREME, suave((t - T(0.9)) / 0.25))


def var_sobre(v, q, t):
    d = q.d
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 470, "FORA DE JOGO?", fonte(PRETO, 54), "escuro", int(255 * k))
    k = suave((t - T(5.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 570, "VAR: GOLO VÁLIDO", fonte(PRETO, 54), "coral", int(255 * k))


def numeros(v, q, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, 470, W, 1450), fill=FUNDO + (170,))
    q.im.paste(ov, (0, 0), ov)
    barra(q, 640, "City", "Chelsea", 15, 7, AZUL, suave((t - T(0.6)) / 0.3), rotulo="Remates")
    barra(q, 860, "City", "Chelsea", 13, 5, AZUL, suave((t - T(2.0)) / 0.3), rotulo="Cantos")
    k = suave((t - T(3.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1060, "CHELSEA: 3 GOLOS EM 3 REMATES À BALIZA", fonte(SANS_B, 36), "coral", int(255 * k))
        pilula(q.d, W / 2, 1180, "MARESCA: «FIZEMOS O SUFICIENTE»", fonte(SANS_B, 34), "escuro", int(255 * k))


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
        pilula(d, W / 2 - 170, 1010, "VAR · A REVER…", fonte(PRETO, 50), "creme", int(255 * k))
        pilula(d, W / 2 + 190, 1010, "3–3 · FIM", fonte(PRETO, 50), "coral", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Man City", "Chelsea", abrev=("MCI", "CHE"), cor_a=AZUL, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sky Sports, Chelsea FC e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(6.4, "Como o Chelsea não|ganhou ao City?", 0, jogadores(), vista="cheio", placar="3–3", minuto="FIM",
             sobreposicao=gancho)
    c.t_capa = 6.1

    cena(6.8, "O contexto|do jogo", 1, jogadores(mostrar={"haa", "pm"}), vista="cheio", placar="0–0", minuto="0'",
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.555, "texto": "Man City · Maresca · 4-2-3-1", "estilo": "escuro",
                  "t0": T(0.3), "t1": 6.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.235, "texto": "Chelsea · Xabi Alonso · 4-2-3-1",
                  "estilo": "escuro", "t0": T(1.8), "t1": 6.8},
                 {"tipo": "rotulo", "x": 0.5, "y": 0.64, "texto": "A 3 pontos do Arsenal", "estilo": "coral",
                  "t0": T(3.8), "t1": 6.8}])

    # 20' Colwill, bola parada (Chelsea marca na baliza de baixo: vista da defesa do City)
    pos = {"don": (0.5, 0.97), "gue": (0.40, 0.90), "dia": (0.58, 0.90), "gva": (0.28, 0.88), "khu": (0.72, 0.88),
           "enz": (0.44, 0.80), "and": (0.56, 0.80), "bou": (0.50, 0.72), "doku": (0.30, 0.66), "sem": (0.70, 0.66),
           "haa": (0.50, 0.60), "col": (0.50, 0.86), "net": (0.84, 0.70), "rog": (0.40, 0.78), "ach": (0.60, 0.80),
           "cai": (0.50, 0.74), "lav": (0.36, 0.70), "pm": (0.62, 0.74), "eme": (0.46, 0.80), "pal": (0.20, 0.66),
           "cha": (0.76, 0.60), "mar": (0.5, 0.12)}
    bola = [(0, 0.84, 0.70), (T(1.6), 0.84, 0.70), (T(2.4), 0.50, 0.86), (T(2.9), 0.50, 0.995)]
    cena(5.6, "20' · Bola parada|e 0-1", 2, jogadores(pos, None, mostrar={"net", "col"}), vista="cheio_defesa",
         placar="0–0", minuto="20'", golo=(T(2.95), "0–1", "Colwill"), bola=bola,
         setas=[{"pts": [(0.84, 0.70), (0.50, 0.86)], "t0": T(1.6), "t1": T(2.4), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.86), (0.50, 1.0)], "t0": T(2.5), "t1": T(2.9), "tipo": "remate"}],
         destaques=[("col", T(2.4), 5.6)])

    # 52' Haaland, 62' Ndiaye (City ataca para cima)
    pos = {"mar": (0.5, 0.04), "col": (0.40, 0.10), "ach": (0.60, 0.10), "pal": (0.24, 0.14), "cha": (0.76, 0.14),
           "lav": (0.44, 0.22), "cai": (0.56, 0.22), "rog": (0.50, 0.28), "net": (0.78, 0.30), "pm": (0.22, 0.30),
           "eme": (0.50, 0.36), "don": (0.5, 0.97), "gue": (0.42, 0.62), "dia": (0.58, 0.62), "gva": (0.26, 0.56),
           "khu": (0.74, 0.56), "enz": (0.44, 0.40), "and": (0.58, 0.38), "bou": (0.50, 0.44), "doku": (0.22, 0.22),
           "sem": (0.78, 0.26), "haa": (0.50, 0.18)}
    bola = [(0, 0.22, 0.22), (T(1.0), 0.22, 0.22), (T(1.8), 0.50, 0.18), (T(2.2), 0.50, 0.18), (T(2.6), 0.42, 0.0)]
    cena(6.4, "52' e 62' · O City|vira o jogo", 3, jogadores(pos, None, mostrar={"haa", "doku"}, subs=SUBS),
         vista="cheio_ataque", placar="0–1", minuto="52'", golo=(T(2.65), "1–1", "Haaland"), bola=bola,
         setas=[{"pts": [(0.22, 0.22), (0.50, 0.18)], "t0": T(1.0), "t1": T(1.8), "tipo": "passe", "n": 1},
                {"pts": [(0.50, 0.18), (0.42, 0.0)], "t0": T(2.2), "t1": T(2.6), "tipo": "remate"}],
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.60, "texto": "62' · Ndiaye de canto: 2-1", "estilo": "coral",
                  "t0": T(3.6), "t1": 6.4}],
         destaques=[("haa", T(1.8), 6.4)])

    # 75' Rogers + 78' Palmer (VAR)
    pos = {"don": (0.5, 0.97), "gue": (0.40, 0.90), "dia": (0.60, 0.90), "gva": (0.28, 0.88), "khu": (0.74, 0.88),
           "enz": (0.44, 0.80), "and": (0.56, 0.80), "bou": (0.50, 0.74), "doku": (0.30, 0.68), "sem": (0.72, 0.68),
           "haa": (0.50, 0.58), "col": (0.50, 0.70), "net": (0.86, 0.72), "rog": (0.62, 0.90), "ach": (0.60, 0.74),
           "cai": (0.50, 0.66), "lav": (0.36, 0.66), "pm": (0.50, 0.82), "eme": (0.46, 0.60), "pal": (0.20, 0.62),
           "cha": (0.76, 0.58), "mar": (0.5, 0.12)}
    bola = [(0, 0.86, 0.72), (T(1.2), 0.86, 0.72), (T(2.0), 0.62, 0.90), (T(2.3), 0.62, 0.90), (T(2.7), 0.45, 1.0)]
    cena(7.4, "75' e 78' · Rogers,|Palmer e o VAR", 4, jogadores(pos, None, mostrar={"rog", "pm"}, subs=SUBS2),
         vista="cheio_defesa", placar="2–1", minuto="75'", golo=(T(2.75), "2–2", "Rogers"), bola=bola,
         setas=[{"pts": [(0.86, 0.72), (0.62, 0.90)], "t0": T(1.2), "t1": T(2.0), "tipo": "passe", "n": 1},
                {"pts": [(0.62, 0.90), (0.45, 1.0)], "t0": T(2.3), "t1": T(2.7), "tipo": "remate"}],
         sobreposicao=var_sobre, destaques=[("rog", T(2.0), 4.0), ("pm", T(4.0), 7.4)])

    # 84' autogolo (Chelsea defende a baliza de cima; City ataca)
    pos = {"mar": (0.5, 0.05), "col": (0.40, 0.10), "ach": (0.62, 0.10), "pal": (0.30, 0.12), "cha": (0.74, 0.14),
           "lav": (0.44, 0.22), "cai": (0.56, 0.20), "rog": (0.50, 0.30), "net": (0.80, 0.32), "pm": (0.22, 0.32),
           "eme": (0.50, 0.40), "don": (0.5, 0.97), "gue": (0.46, 0.14), "dia": (0.58, 0.60), "gva": (0.30, 0.50),
           "khu": (0.76, 0.52), "enz": (0.44, 0.38), "and": (0.58, 0.36), "bou": (0.50, 0.30), "doku": (0.24, 0.20),
           "sem": (0.76, 0.22), "haa": (0.54, 0.16)}
    bola = [(0, 0.24, 0.20), (T(1.2), 0.24, 0.20), (T(2.2), 0.50, 0.07), (T(2.8), 0.48, 0.07), (T(3.2), 0.5, 0.0)]
    cena(8.0, "84' · A bola larga|e o autogolo", 5, jogadores(pos, None, mostrar={"mar", "col", "gue"}, subs=SUBS2),
         vista="cheio_ataque", placar="2–3", minuto="84'", golo=(T(3.25), "3–3", "Colwill (ag)"), bola=bola,
         formas=[{"tipo": "rotulo", "x": 0.5, "y": 0.50, "texto": "VAR: possível falta do Guéhi", "estilo": "coral",
                  "t0": T(4.2), "t1": 8.0}],
         setas=[{"pts": [(0.24, 0.20), (0.50, 0.07)], "t0": T(1.2), "t1": T(2.2), "tipo": "passe", "n": 1}],
         destaques=[("mar", T(2.2), 8.0)])

    cena(7.9, "Os números que|ninguém te mostrou", 6, jogadores(subs=SUBS2), vista="cheio", placar="3–3",
         minuto="FIM", sobreposicao=numeros)

    c = cena(8.6, "Partilha com o teu|amigo do VAR", 7, jogadores(subs=SUBS2), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 8.2
    return v, cenas


TIPO = "jogo"
TEMA = "Man City 3-3 Chelsea: 3 remates à baliza, 3 golos… e um empate"
MATCH_ID = "20261212-E0-mancity-chelsea"
HORA = "12:30"
POSTS = {
    "tiktok": "3 remates à baliza, 3 golos… e o Chelsea não ganhou 🤯 Como? #futebol #agenteclaudio "
              "#premierleague #mancity #chelsea",
    "instagram": "Man City 3-3 Chelsea: 3 remates à baliza, 3 golos para o Chelsea, golo de Palmer validado pelo VAR "
                 "e um autogolo de Colwill aos 84'. O City teve 15 remates e 13 cantos. O Agente Claudio já "
                 "apontava golos (Mais de 2.5 ✓). Partilha com o teu amigo que ainda espera o VAR! #premierleague "
                 "#mancity #chelsea #agenteclaudio +18",
    "youtube": {"titulo": "Man City 3-3 Chelsea: 3 remates, 3 golos #shorts",
                "descricao": "O Chelsea marcou 3 golos com 3 remates à baliza, o VAR validou o de Palmer e um "
                             "autogolo deu o empate ao City. A análise no quadro tático.\n"
                             "#premierleague #mancity #chelsea #agenteclaudio"},
    "x": "Man City 3-3 Chelsea: 3 golos do Chelsea em 3 remates à baliza, Palmer validado pelo VAR e autogolo de "
         "Colwill aos 84'. O City: 15 remates, 13 cantos. #premierleague #mancity",
}


def _desenho_var(d, caixa):
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.rounded_rectangle((cx - 170, cy - 110, cx + 170, cy + 110), radius=20, fill=(34, 33, 31), outline=CREME,
                        width=8)
    d.text((cx, cy - 20), "VAR", font=fonte(PRETO, 110), fill=CREME, anchor="mm")
    d.text((cx, cy + 60), "a rever…", font=fonte(SANS_B, 44), fill=CORAL, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Chelsea: 3 remates à baliza, 3 golos.", "desenho": "placar:3–3",
     "baixo": "Eficiência perfeita. Pontos: 1.", "fala": "Matemática perfeita, resultado imperfeito.",
     "legenda": "3 em 3 e mesmo assim não deu 🤖⚽ #premierleague #chelsea #mancity #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Expectativa", "dir": "Realidade",
     "desenho_esq": "bola", "desenho_dir": _desenho_var,
     "baixo": "O golo do Palmer: fora de jogo, ou não?",
     "legenda": "Quando o VAR também precisa de intervalo 😅🤖 #premierleague #var #chelsea #agenteclaudio +18"},
]
