"""Antevisão Gil Vicente–Sporting (Liga Portugal, 14.ª jornada, Barcelos, sábado 12 dez 2026, 20h30).
Formato v2 (modelo: docs/video/jogos/santaclara_porto_v2.py). Não há vídeo deste jogo.

Fontes (verificadas a 12 dez 2026; previews de 10/12):
- Sports Mole e Toffeeweb: Sporting 3.º com 27 pontos (10 atrás do Porto), Gil Vicente 6.º com 21 pontos; o Gil
  vem de 0-1 em Estrela (6/12). Quaresma castigado (vermelho contra o Marítimo), Nuno Santos fora, Ioannidis dúvida
  (Sports Mole; o modelo/ajustes também os dão fora). Elimbi (central do Gil) fora (Sports Mole, Footballwhispers).
- Histórico: Sports Mole e Sportskeeda concordam: o Gil não ganha ao Sporting há 15 jogos (12V 3E para o Sporting).
  Freetips diz "18 vitórias em 22" (outro intervalo): uso só os 15 jogos.
- DIVERGÊNCIAS: o Toffeeweb lista Alexandropoulos e Debast como castigados e ainda põe o Debast no onze: ignorado
  (só uma fonte). Treinador do Gil castigado (só Sports Mole): ignorado.
- Agente Claudio: Gil 19% / empate 28% / Sporting 53%, golos esperados 0,8-1,5. Sem cartão (antevisão).
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, jogador, pilula, barra, PRETO

import porto_napoli as base

vai, PFP = base.vai, base.PFP
VERDE_SCP = (20, 130, 75)

# Sporting "a" ataca para cima; Gil Vicente "b" em baixo. Onzes ainda não publicados: ilustrativos, sem nomes.
SCP = {"gr": (0.50, 0.95), "d1": (0.26, 0.84), "d2": (0.42, 0.86), "d3": (0.58, 0.86), "d4": (0.74, 0.84),
       "m1": (0.34, 0.70), "m2": (0.66, 0.70), "e1": (0.18, 0.54), "e2": (0.82, 0.54), "a1": (0.40, 0.50),
       "pl": (0.60, 0.45)}
GIL = {"gr": (0.50, 0.05), "d1": (0.26, 0.16), "d2": (0.42, 0.14), "d3": (0.58, 0.14), "d4": (0.74, 0.16),
       "m1": (0.34, 0.30), "m2": (0.66, 0.30), "e1": (0.18, 0.44), "e2": (0.82, 0.44), "a1": (0.40, 0.46),
       "pl": (0.60, 0.50)}


def jogadores(gil=True, scp=True, mov=None):
    out = {}
    for ativo, eq, b_ in ((scp, "a", SCP), (gil, "b", GIL)):
        if not ativo:
            continue
        for jid, xy in b_.items():
            out[eq + jid] = jogador("", eq, "", xy, (mov or {}).get(eq + jid))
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
    pilula(d, W / 2, 760, "PORTO 1.º EM PORTUGAL", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "22.º NA CHAMPIONS", f1, "coral", int(255 * k))
    k = suave((t - T(4.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "6 PONTOS  vs  12", fonte(PRETO, 60), "creme", int(255 * k), pad=40)
    k = suave((t - T(5.0)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "DÁ PARA SONHAR?", f1, "coral", int(255 * k))


def serie_porto(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    res = [("DERROTA", "creme"), ("DERROTA", "creme"), ("DERROTA", "creme"), ("VITÓRIA", "coral"), ("VITÓRIA", "coral")]
    for i, (n, est) in enumerate(res):
        k = suave((t - [0.4, 1.0, 1.6, 3.2, 4.2][i]) / 0.2)
        if k <= 0:
            continue
        pilula(d, W / 2, 650 + i * 105, f"{i + 1}.º JOGO · {n}", fonte(PRETO, 52), est, int(255 * k), pad=34)
    k = suave((t - T(4.8)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1230, "ÚLTIMA: 0–1 EM FEYENOORD", fonte(PRETO, 44), "escuro", int(255 * k))
    k = suave((t - T(6.1)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1310, "6 PONTOS · 22.º", fonte(SANS_B, 36), "coral", int(255 * k))


def lista_baixas(itens, subtitulo, tempos, y_sub=1290):
    def f(v, q, t):
        fundo(q, 560, 1330)
        d = q.d
        for i, (n, m) in enumerate(itens):
            k = suave((t - tempos[i]) / 0.25)
            if k <= 0:
                continue
            y = 670 + i * 170
            pilula(d, W / 2, y, n, fonte(PRETO, 70), "creme", int(255 * k), pad=46)
            d.text((W / 2, y + 80), m.upper(), font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),), anchor="mm")
        k = suave((t - T(0.8)) / 0.25)
        if k > 0:
            pilula(d, W / 2, y_sub, subtitulo, fonte(SANS_B, 34), "escuro", int(255 * k))
    return f



baixas_scp = lista_baixas((("QUARESMA", "castigo · vermelho"), ("NUNO SANTOS", "desconforto muscular"),
                           ("IOANNIDIS", "dúvida · perna")), "SEGUNDO A IMPRENSA", [1.4, 3.0, 4.8])


def hist(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - 0.3) / 0.2)
    if k > 0:
        pilula(d, W / 2, 680, "3.º · 27 PONTOS", fonte(PRETO, 70), "creme", int(255 * k), pad=46)
    k = suave((t - T(2.4)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 860, "A 10 DO PORTO", fonte(PRETO, 58), "coral", int(255 * k), pad=40)
    k = suave((t - T(4.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1040, "GIL: 6.º · 21 PONTOS", fonte(PRETO, 56), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1200, "ÚLTIMO JOGO: 0–1 EM ESTRELA", fonte(SANS_B, 36), "creme", int(255 * k))


def gil(v, q, t):
    fundo(q, 560, 1330)
    d = q.d
    k = suave((t - T(0.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 680, "ELIMBI", fonte(PRETO, 70), "creme", int(255 * k), pad=46)
        d.text((W / 2, 760), "CENTRAL · LESÃO MUSCULAR", font=fonte(SANS_SB, 30), fill=CORAL + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(3.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 940, "15 JOGOS", fonte(PRETO, 84), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1100, "SEM GANHAR AO SPORTING", fonte(PRETO, 50), "escuro", int(255 * k), pad=40)
    k = suave((t - T(6.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1230, "12 VITÓRIAS · 3 EMPATES", fonte(SANS_B, 36), "creme", int(255 * k))


def gancho(v, q, t):
    d = q.d
    f1 = fonte(PRETO, 64)
    pilula(d, W / 2, 760, "15 JOGOS SEM PERDER", f1, "escuro")  # já no frame 0
    k = suave((t - T(2.0)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 900, "COM O GIL VICENTE", f1, "coral", int(255 * k))
    k = suave((t - T(3.6)) / 0.2)
    if k > 0:
        pilula(d, W / 2, 1090, "12V · 3E · 0D", fonte(PRETO, 60), "creme", int(255 * k), pad=40)
    k = suave((t - T(4.6)) / 0.15)
    if k > 0:
        pilula(d, W / 2, 1260, "HOJE É A VEZ?", f1, "coral", int(255 * k))


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Gil Vicente", "Sporting", 19, 53, CORAL, suave((t - T(2.4)) / 0.3), suf="%", rotulo="Agente Claudio")
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 790, "EMPATE 28%", fonte(PRETO, 44), "escuro", int(255 * k))
    barra(q, 960, "Gil Vicente", "Sporting", 0.8, 1.5, CORAL, suave((t - T(7.0)) / 0.3), rotulo="Golos esperados")


def pergunta(v, q, t):
    fundo(q, 560, 1350, 150)
    d = q.d
    k = suave((t - T(3.0)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 700, "A · SPORTING GANHA", fonte(PRETO, 72), "coral", int(255 * k), pad=60)
    k = suave((t - T(4.4)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 900, "B · GIL QUEBRA A SÉRIE", fonte(PRETO, 66), "creme", int(255 * k), pad=60)
    k = suave((t - T(5.4)) / 0.25)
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
    k = suave((t - T(2.6)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1010, "APITO · 20H30", fonte(PRETO, 54), "creme", int(255 * k), pad=40)
    k = suave((t - T(3.3)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


FALAS = [
    ("O Sporting não perde com o Gil Vicente há quinze jogos. Será que hoje é a vez?",
     "O Sporting não perde com o Gil Vicente há 15 jogos. Será que hoje é a vez?"),
    ("O Sporting é terceiro, com vinte e sete pontos, a dez do Porto. O Gil é sexto, com vinte e um, mas vem "
     "de uma derrota por um a zero em Estrela.",
     "O Sporting é 3.º, com 27 pontos, a 10 do Porto. O Gil é 6.º, com 21, mas vem de uma derrota por 1-0 em Estrela."),
    ("Só que os leões chegam a Barcelos com baixas: o Quaresma está castigado, o Nuno Santos tem um desconforto "
     "muscular e o Ioanídis é dúvida.",
     "Só que os leões chegam a Barcelos com baixas: o Quaresma está castigado, o Nuno Santos tem um desconforto "
     "muscular e o Ioannidis é dúvida."),
    ("O Gil também não está inteiro: o central Elimbi está fora. Mas o que pesa é a história: quinze jogos sem "
     "ganhar ao Sporting, com doze derrotas e três empates.",
     "O Gil também não está inteiro: o central Elimbi está fora. Mas o que pesa é a história: 15 jogos sem ganhar "
     "ao Sporting, com 12 derrotas e 3 empates."),
    ("E os números? O Agente Claudio dá cinquenta e três por cento ao Sporting, vinte e oito ao empate e "
     "dezanove ao Gil. Esperam-se um golo e meio para os leões e oito décimas para os da casa.",
     "E os números? O Agente Claudio dá 53% ao Sporting, 28% ao empate e 19% ao Gil. Esperam-se 1,5 golos para "
     "os leões e 0,8 para a casa."),
    ("Sporting a manter a série ou Gil a quebrar o jejum? Comenta A, vitória do Sporting, ou B, o Gil quebra a "
     "série. As previsões estão na rede vizinha, link na bio.",
     "Sporting a manter a série ou Gil a quebrar o jejum? Comenta A, vitória do Sporting, ou B, o Gil quebra a "
     "série. As previsões estão na rede vizinha, link na bio."),
    ("Partilha com o teu amigo sportinguista que diz que está tranquilo… mas já viu o relógio dez vezes desde "
     "as três da tarde.",
     "Partilha com o teu amigo sportinguista que diz que está tranquilo… mas já viu o relógio 10 vezes desde "
     "as 3 da tarde."),
]
REF_VOZ = [4.59, 8.17, 7.83, 8.99, 10.59, 9.10, 6.96]


def construir():
    v = VideoV2("Gil Vicente", "Sporting", abrev=("GIL", "SCP"), cor_a=VERDE_SCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sports Mole, Toffeeweb e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, jog, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", jog, voz=voz, legenda=leg, voz_ini=VI, **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(5.2, "15 jogos|sem perder", 0, jogadores(), vista="cheio", placar="0–0", minuto="20H30",
             sobreposicao=gancho)
    c.t_capa = 4.9
    cena(8.8, "O Sporting|a dez do Porto", 1, jogadores(gil=False), vista="cheio", placar="0–0", minuto="3.º",
         sobreposicao=hist)
    cena(8.4, "Chega com|baixas", 2, jogadores(gil=False), vista="cheio", placar="0–0", minuto="BAIXAS",
         sobreposicao=baixas_scp)
    cena(9.6, "O Gil|e a história", 3, jogadores(scp=False), vista="cheio", placar="0–0", minuto="6.º",
         sobreposicao=gil)
    cena(11.2, "Os números que|ninguém te mostrou", 4, jogadores(), vista="cheio", placar="0–0", minuto="20H30",
         sobreposicao=numeros)
    cena(9.8, "A ou B?|Quem leva", 5, jogadores(), vista="cheio", placar="0–0", minuto="20H30",
         sobreposicao=pergunta)
    c = cena(7.4, "Partilha com o teu|amigo sportinguista", 6, jogadores(), vista="cheio", sobreposicao=partilha)
    c.t_capa = 7.0
    return v, cenas


TIPO = "antevisao"
TEMA = "Gil Vicente vs Sporting: 15 jogos sem perder com o Gil, mas com Quaresma castigado (53% para o Sporting)"
MATCH_ID = "20261212-P1-gilvicente-splisbon"
HORA = "12:30"
POSTS = {
    "tiktok": "O Sporting não perde com o Gil Vicente há 15 jogos… hoje é a vez? 👀 Sem Quaresma, a 10 pontos do Porto. "
              "#futebol #agenteclaudio #sporting #ligaportugal #futeboltiktok",
    "instagram": "Gil Vicente vs Sporting (hoje, 20h30): o Sporting (3.º, 27 pts) não perde com o Gil (6.º, 21 pts) há "
                 "15 jogos, mas chega sem Quaresma (castigo) e com Nuno Santos fora. O Agente Claudio dá 53% ao "
                 "Sporting, 28% ao empate e 19% ao Gil. A (Sporting) ou B (Gil)? #sporting #ligaportugal "
                 "#gilvicente #agenteclaudio +18",
    "youtube": {"titulo": "Gil Vicente vs Sporting: hoje é a vez? #shorts",
                "descricao": "15 jogos sem perder com o Gil Vicente, mas sem Quaresma. Baixas, números e a previsão "
                             "do Agente Claudio para Barcelos.\n#sporting #ligaportugal #agenteclaudio"},
    "x": "Gil Vicente vs Sporting (20h30): 15 jogos sem o Gil ganhar aos leões, mas o Sporting vai sem Quaresma. "
         "Agente Claudio: 53% Sporting, 28% empate, 19% Gil. A ou B? #sporting #ligaportugal",
}


def _desenho_relogio(d, caixa):
    """Relógio gigante às 15h00 com as horas até ao apito."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = 150
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREME, outline=(34, 33, 31), width=10)
    d.line((cx, cy, cx, cy - 110), fill=(34, 33, 31), width=10)
    d.line((cx, cy, cx + 80, cy), fill=(34, 33, 31), width=14)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=CORAL)
    d.text((cx, cy + r + 40), "20H30...", font=fonte(PRETO, 60), fill=CREME, anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "O adepto do Sporting, às 3 da tarde:", "desenho": _desenho_relogio,
     "baixo": "15 jogos sem perder com o Gil", "fala": "Eu dou 53%. Ele já roeu as unhas todas.",
     "legenda": "Tranquilo, tranquilo… mas o relógio não anda 😅🤖 #sporting #ligaportugal #gilvicente "
                "#agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "A série do Sporting", "dir": "O que Barcelos vai dizer",
     "desenho_esq": "placar:15–0", "desenho_dir": "placar:?–?",
     "baixo": "Antevisão do Agente Claudio: 53% Sporting, 28% empate, 19% Gil",
     "legenda": "Séries são séries, bola é bola ⚽🤖 #sporting #ligaportugal #gilvicente #agenteclaudio +18"},
]
