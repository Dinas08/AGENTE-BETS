"""Top 3 do Boxing Day (sábado 26 dez 2026): Newcastle–Man City, Hull–Liverpool, Aston Villa–Leeds.
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Formato novo da semana: ranking "1/3, 2/3, 3/3".
Antevisão de 3 jogos, sem vídeo anterior destes jogos (nenhum dos 3 grandes joga nos próximos dias: pausa de Natal).

Fontes (verificadas a 24 dez 2026):
- ESPN (classificação, 24/12, 16 jogos): Arsenal 37, Man City 2.º com 31, Liverpool 4.º com 29, Leeds 5.º com 27,
  Aston Villa 7.º com 25, Newcastle 8.º com 25, Hull 9.º com 24.
- Newcastle United (site oficial): Burn "big question mark" (tornozelo, saiu aos 60' no 4-1 ao Brentford); apito
  às 20h GMT (Sky). Yahoo/Sports Bank: Kovacic é a única dúvida do City; árbitro Attwell (fontes secundárias,
  não uso o árbitro nem os pormenores de Botman/Dedic/Wissa que divergem).
- Goal / Yardbarker / Yahoo (Iraola): Van Dijk dúvida forte (joelho, não treinou); Araújo castigado (5.º
  amarelo); McBurnie (Hull) fora 3-4 semanas; Hull sem perder em casa há 8 jogos na Liga (fonte única, atribuo
  a "uma das fontes" e uso só "sem perder em casa"; ver ficha do Hull: 2-0 aos Spurs).
- Aston Villa–Leeds: fontes divergem nas baixas do Villa (Lindelöf/Goretzka) → não menciono ausentes.
- Agente Claudio: Newcastle 29% / empate 24% / City 47%; Hull 27% / 26% / Liverpool 47%; Villa 40% / 28% / Leeds 32%.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base


PFP = base.PFP
VERDE = (20, 130, 75)

SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
EST = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(fam=True, fcp=True):
    out = {}
    for ativo, eq, b_ in ((fcp, "a", SCP), (fam, "b", EST)):
        if not ativo:
            continue
        for jid, xy in b_.items():
            out[eq + jid] = jogador("", eq, "", xy)
    return out


VI = 0.15


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)



def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "3 JOGOS · 26 DEZ", f1, "escuro")  # já no frame 0
    k = suave((t - T(4.3)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "VAN DIJK EM DÚVIDA", f1, "coral", int(255 * k), pad=50)
    k = suave((t - T(5.2)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "CITY EM ST JAMES'", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(6.5)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "QUAL É O Nº 1?", f1, "coral", int(255 * k))


def tres(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 690, "VILLA 7.º · 25 PTS", fonte(PRETO, 60), "coral", int(255 * k), pad=46)
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 860, "LEEDS 5.º · 27 PTS", fonte(PRETO, 60), "creme", int(255 * k), pad=46)
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "VILLA 40% · LEEDS 32%", fonte(PRETO, 50), "escuro", int(255 * k), pad=40)
    k = suave((t - T(8.9)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "O MAIS EQUILIBRADO", fonte(SANS_B, 38), "creme", int(255 * k))


def hull(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Hull", "Liverpool", 24, 29, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Pontos na Liga")
    k = suave((t - T(3.2)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "SEM ARAÚJO · CASTIGADO", fonte(PRETO, 54), "coral", int(255 * k), pad=44)
    k = suave((t - T(4.6)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "VAN DIJK: DÚVIDA (JOELHO)", fonte(PRETO, 44), "escuro", int(255 * k), pad=40)
    k = suave((t - T(8.8)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "HULL SEM McBURNIE", fonte(SANS_B, 38), "creme", int(255 * k))


def newcastle(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Newcastle", "Man City", 25, 31, CORAL, suave((t - T(1.0)) / 0.3), rotulo="Pontos na Liga")
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 860, "NEWCASTLE: 4-1 AO BRENTFORD", fonte(PRETO, 50), "coral", int(255 * k), pad=44)
    k = suave((t - T(8.7)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1010, "BURN: \"BIG QUESTION MARK\"", fonte(PRETO, 44), "escuro", int(255 * k), pad=40)
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1160, "APITO · 20H", fonte(SANS_B, 38), "creme", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Newcastle", "Man City", 29, 47, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 24%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Newcastle", "Man City", 1.42, 1.82, CORAL, suave((t - T(6.6)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · O CITY GANHA", fonte(PRETO, 68), "coral", int(255 * k), pad=60)
    k = suave((t - T(3.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · NEWCASTLE SEGURA", fonte(PRETO, 58), "creme", int(255 * k), pad=60)
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1160, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 34), "escuro", int(255 * k))
        d.text((W / 2, 1250), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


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
        pilula(d, W / 2, 1010, "SÁBADO · 12H30 · 17H30 · 20H", fonte(PRETO, 44), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.5)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("Dia vinte e seis, três jogos, e só um é o número um. O Liverpool pode ir a Hull sem o Van Dijk, e o City "
     "vai a Newcastle. Qual é o jogo do dia?",
     "Dia 26, três jogos, e só um é o número um. O Liverpool pode ir a Hull sem o Van Dijk, e o City vai a "
     "Newcastle. Qual é o jogo do dia?"),
    ("Três de três. O Aston Villa, sétimo, recebe o Leeds, quinto. Só dois pontos entre eles, e o Agente Claudio "
     "dá quarenta por cento ao Villa e trinta e dois ao Leeds. O mais equilibrado.",
     "3/3. O Aston Villa, 7.º, recebe o Leeds, 5.º. Só 2 pontos entre eles, e o Agente Claudio dá 40% ao Villa e "
     "32% ao Leeds. O mais equilibrado."),
    ("Dois de três. Hull contra Liverpool. O Liverpool não tem o Araújo, castigado, e o Van Dijk é dúvida, com um "
     "problema no joelho. O Hull também não tem o McBurnie. Quarenta e sete por cento para o Liverpool.",
     "2/3. Hull contra Liverpool. O Liverpool não tem o Araújo, castigado, e o Van Dijk é dúvida, com um problema "
     "no joelho. O Hull também não tem o McBurnie. 47% para o Liverpool."),
    ("E o número um? Newcastle contra Man City, às oito da noite. O City é segundo, com trinta e um pontos. O "
     "Newcastle vem de uma vitória por quatro a um em Brentford, mas o Burn é um grande ponto de interrogação.",
     "E o número 1? Newcastle contra Man City, às 20h. O City é 2.º, com 31 pontos. O Newcastle vem de uma vitória "
     "por 4-1 em Brentford, mas o Burn é um grande ponto de interrogação."),
    ("Os números? Quarenta e sete por cento para o City, vinte e nove para o Newcastle e vinte e quatro para o "
     "empate. Golos esperados: um e oito para o City, um e quatro para o Newcastle.",
     "Os números? 47% para o City, 29% para o Newcastle e 24% para o empate. Golos esperados: 1,8 para o City, 1,4 "
     "para o Newcastle."),
    ("A ou B? Comenta A, o City ganha, ou B, o Newcastle segura. As previsões estão na rede vizinha, link na bio.",
     "A ou B? Comenta A, o City ganha, ou B, o Newcastle segura. As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo que ainda está a recuperar do bacalhau… mas já tem o sofá reservado para sábado.",
     "Partilha com o teu amigo que ainda está a recuperar do bacalhau… mas já tem o sofá reservado para sábado."),
]
REF_VOZ = [8.17, 10.37, 11.58, 11.74, 10.31, 6.18, 6.08]


def construir():
    v = VideoV2("Newcastle", "Man City", abrev=("NEW", "MCI"), cor_a=CORAL, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Newcastle United, Goal e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(REF_VOZ[0] + 0.3, "Boxing Day:|qual é o nº 1?", 0, jogadores(), vista="cheio", placar="0–0",
             minuto="26 DEZ", sobreposicao=gancho)
    c.t_capa = 5.0
    cena(REF_VOZ[1] + 0.3, "3/3 · O mais|equilibrado", 1, jogadores(fam=False), vista="cheio", placar="0–0",
         minuto="3/3", sobreposicao=tres)
    cena(REF_VOZ[2] + 0.3, "2/3 · Hull|e as baixas", 2, jogadores(fcp=False), vista="cheio", placar="0–0",
         minuto="2/3", sobreposicao=hull)
    cena(REF_VOZ[3] + 0.3, "1/3 · O jogo|das oito", 3, jogadores(), vista="cheio", placar="0–0",
         minuto="1/3", sobreposicao=newcastle)
    cena(REF_VOZ[4] + 0.3, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0",
         minuto="20H", sobreposicao=numeros)
    cena(REF_VOZ[5] + 0.3, "A ou B?|O City em St James'", 5, jogadores(), vista="cheio", placar="0–0",
         minuto="20H", sobreposicao=pergunta)
    c = cena(REF_VOZ[6] + 0.3, "Partilha com o teu|amigo da Premier", 6, jogadores(), vista="cheio",
             sobreposicao=partilha)
    c.t_capa = 6.0
    return v, cenas


TIPO = "antevisao"
TEMA = "Top 3 do Boxing Day: Newcastle vs City, Hull vs Liverpool e Villa vs Leeds (City 47%)"
MATCH_ID = "20261226-E0-newcastle-mancity"
HORA = "20:00"
POSTS = {
    "tiktok": "Dia 26: 3 jogos, 1 número um 👀 O Liverpool pode ir a Hull sem o Van Dijk e o City vai a Newcastle. "
              "Qual é o jogo do dia? #futebol #agenteclaudio #premierleague #boxingday #futeboltiktok",
    "instagram": "Top 3 do Boxing Day (sábado 26): 3/3 Aston Villa vs Leeds (40% / 28% / 32%), 2/3 Hull vs Liverpool "
                 "(Araújo castigado, Van Dijk dúvida; Liverpool 47%) e 1/3 Newcastle vs Man City, às 20h (City 47%, "
                 "empate 24%, Newcastle 29%). A (o City ganha) ou B (o Newcastle segura)? "
                 "#premierleague #boxingday #agenteclaudio +18",
    "youtube": {"titulo": "Top 3 do Boxing Day: qual é o jogo do dia? #shorts",
                "descricao": "Newcastle vs City, Hull vs Liverpool e Villa vs Leeds: as baixas, a classificação e "
                             "a previsão do Agente Claudio.\n#premierleague #boxingday #agenteclaudio"},
    "x": "Top 3 do Boxing Day: 1/3 Newcastle–City (20h; City 47%), 2/3 Hull–Liverpool (Araújo castigado, Van "
         "Dijk dúvida), 3/3 Villa–Leeds (o mais equilibrado). A ou B? #premierleague #boxingday",
}


def _desenho_peru(d, caixa):
    """Prato com um osso e uma bola ao lado: o jantar de Natal ainda a digerir."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc = (34, 33, 31)
    d.ellipse((cx - 150, cy - 40, cx + 150, cy + 110), fill=CREME, outline=esc, width=8)
    d.ellipse((cx - 70, cy - 20, cx + 70, cy + 70), fill=CORAL, outline=esc, width=6)
    d.ellipse((cx - 140, cy - 150, cx - 60, cy - 70), fill=CREME, outline=esc, width=6)
    d.polygon([(cx - 100, cy - 135), (cx - 80, cy - 115), (cx - 100, cy - 95), (cx - 120, cy - 115)], fill=esc)


MEMES = [
    {"modelo": "reacao", "topo": "O adepto no dia 26, depois do jantar de Natal:", "desenho": _desenho_peru,
     "baixo": "Três jogos, um sofá e zero vontade de levantar", "fala": "Eu calculo 47%. Ele calcula a sobremesa.",
     "legenda": "Há dias em que o melhor lance é o do sofá 🤖⚽ #premierleague #boxingday #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Liverpool pensa", "dir": "A realidade em Hull",
     "desenho_esq": "placar:3–0", "desenho_dir": "placar:?–?",
     "baixo": "Sem Araújo (castigo) e com Van Dijk em dúvida · Agente Claudio: Liverpool 47%",
     "legenda": "Boxing Day em Hull: o Liverpool é favorito, mas com a defesa em dúvida 🤖 #liverpool "
                "#premierleague #boxingday #agenteclaudio +18"},
]
