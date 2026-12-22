"""Nacional 0-4 Benfica, Liga Portugal (13.ª jornada), Choupana (Funchal), sábado 5 dez 2026, 15h30.

Fontes (verificadas a 6 dez 2026; ESPN summary 401885379, A Bola (crónica, aberta), e resumos de pesquisa de
Observador, Maisfutebol, O Jogo, Diário de Jogo, RTP, DN, Golo FM, BeIN; Maisfutebol deu 403 no artigo completo):
- Marcadores (ESPN + A Bola + resumos): Pavlidis 3', Prestianni 21' (passe de Lenglet), Pavlidis 53' (tabelou com
  Schjelderup), Pavlidis 84'. 0-2 ao intervalo. Um golo de Pavlidis foi anulado por fora de jogo (A Bola).
- 4.º golo: ESPN dá assistência a Manu Silva; A Bola e Maisfutebol: remate de Manu da entrada da área que desvia em
  Pavlidis. Pavlidis disse (O Jogo, título) que "o quarto golo é do Manu, não meu". Sigo a maioria: remate de Manu
  desvia em Pavlidis; o golo foi dado a Pavlidis (hat-trick).
- Estatísticas ESPN: posse 63% / 37%, remates 16 / 9, à baliza 8 / 3, cantos 4 / 2. A Bola: aos 16' o Benfica tinha
  8 remates contra 0.
- Classificação (RTP, Golo FM): Benfica 34 pontos, a 3 do Porto (37, que empatou 2-2 em Santa Clara). BeIN diz 2
  pontos: descarto (uma fonte). Observador: melhor ataque em 37 anos à 13.ª jornada; Pavlidis 16 golos na Liga
  (RTP, Golo FM) e 24 em todas as provas (Observador); o hat-trick iguala Diamantino (Dia de Jogo): NÃO digo.
- Agente Claudio: o modelo dava 72% ao Benfica e acertou: cartão de previsão mostrado.
Cores: Benfica vermelho, Nacional preto/branco (assumido).
"""
from PIL import ImageDraw

from quadro_tatico import (cena_fecho, sprite, CORAL, CREME, CREME_70, CY0, CH, W, Cena, Video, fonte, suave,
                           SERIFA_N, SANS, SANS_SB)

import porto_napoli as base
import benfica_lech as bl
import taca_grandes as tg

_ov, PFP, _visto = base._ov, base.PFP, base._visto
_fundo, _chip = bl._fundo, bl._chip
vazio = tg.vazio
VERM_SLB = (190, 25, 40)
PRETO_NAC = (45, 45, 48)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("Pavlidis fez um hat-trick ao Nacional. E diz que um dos golos nem é dele. Qual?",
     "Pavlidis fez um hat-trick ao Nacional. E diz que um dos golos nem é dele. Qual?"),
    ("Aos três minutos, Pavlidis abre. Aos vinte e um, Prestianni isola-se na esquerda e faz o segundo. Aos dezasseis, o Benfica tinha oito remates. O Nacional, zero.",
     "Aos 3', Pavlidis abre. Aos 21', Prestianni faz o 2.º. Aos 16', o Benfica tinha 8 remates. O Nacional, 0."),
    ("Na segunda parte, aos cinquenta e três, Pavlidis tabela com Schjelderup e faz o terceiro. Antes, já tinha visto um golo anulado por fora de jogo.",
     "Aos 53', Pavlidis tabela com Schjelderup e faz o 3–0. Antes, tinha visto um golo anulado por fora de jogo."),
    ("E o quarto? Aos oitenta e quatro, Manu Silva remata da entrada da área, a bola desvia em Pavlidis e entra. Hat-trick. Mas Pavlidis diz: o quarto golo é do Manu.",
     "E o 4.º? Aos 84', Manu Silva remata, a bola desvia em Pavlidis e entra. Hat-trick. Mas ele diz: o golo é do Manu."),
    ("O Benfica teve sessenta e três por cento da bola e dezasseis remates, contra nove. Fica com trinta e quatro pontos, a três do Porto, e com o melhor ataque em trinta e sete anos a esta altura.",
     "O Benfica teve 63% da bola e 16 remates, contra 9. Fica com 34 pontos, a 3 do Porto, e com o melhor ataque em 37 anos a esta altura."),
    ("O Agente Claudio dava setenta e dois por cento ao Benfica. Certo. As previsões estão na rede vizinha, link na bio.",
     "O Agente Claudio dava 72% ao Benfica. Certo. As previsões estão na rede vizinha, link na bio."),
    ("Quarto golo: de Pavlidis, ou de Manu Silva? Comenta.",
     "4.º golo: de Pavlidis, ou de Manu Silva? Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que diz que o golo é dele... só porque a bola passou por lá.",
         ["Manda isto ao teu amigo", "que diz que o |golo é dele|", "só porque a bola |passou por lá|."])
REF_VOZ = [4.64, 9.10, 8.28, 9.10, 10.81, 6.57, 3.16]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "NACIONAL · BENFICA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    d.rounded_rectangle((W / 2 - 380, CY0 + 220, W / 2 + 380, CY0 + 470), radius=28, fill=VERM_SLB + (255,))
    d.text((W / 2, CY0 + 330), "0–4", font=fonte(SERIFA_N, 150), fill=CREME + (255,), anchor="mm")
    d.text((W / 2, CY0 + 430), "hat-trick de Pavlidis", font=fonte(SANS_SB, 38), fill=CREME_70 + (255,), anchor="mm")
    k = suave((t - T(2.6)) / 0.3)
    if k > 0:
        d.rounded_rectangle((W / 2 - 380, CY0 + 520, W / 2 + 380, CY0 + 720), radius=28,
                            fill=PRETO_NAC + (int(255 * k),))
        d.text((W / 2, CY0 + 590), "um golo", font=fonte(SANS_SB, 48), fill=CREME + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 665), "não é dele?", font=fonte(SERIFA_N, 76), fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _linhas(q, t, titulo, lin, extra=None):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (txt, pl, cor, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 280 + i * 160
        d.rounded_rectangle((90, y - 62, W - 90, y + 62), radius=20, fill=cor + (al,))
        d.text((130, y), txt, font=fonte(SANS_SB, 42), fill=CREME + (al,), anchor="lm")
        d.text((W - 130, y), pl, font=fonte(SERIFA_N, 64), fill=CREME + (al,), anchor="rm")
    if extra:
        txt, ti = extra
        k = suave((t - ti) / 0.3)
        if k > 0:
            d.text((W / 2, CY0 + 780), txt, font=fonte(SERIFA_N, 50), fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def primeira(v, q, t):
    _linhas(q, t, "1.ª PARTE · CHOUPANA",
            [("3'  Pavlidis", "0–1", VERM_SLB, T(1.0)), ("21'  Prestianni", "0–2", VERM_SLB, T(2.3)),
             ("16'  remates", "8 – 0", (60, 56, 52), T(5.0))],
            ("Nacional – Benfica", T(7.2)))


def terceiro(v, q, t):
    _linhas(q, t, "2.ª PARTE",
            [("53'  Pavlidis", "0–3", VERM_SLB, T(0.9)), ("golo anulado", "fora de jogo", (60, 56, 52), T(5.9))],
            ("tabela com Schjelderup", T(2.2)))


def quarto(v, q, t):
    _linhas(q, t, "O 4.º GOLO",
            [("84'  Manu Silva remata", "", (60, 56, 52), T(1.6)), ("desvia em Pavlidis", "0–4", VERM_SLB, T(3.4))],
            ("«O golo é do Manu»", T(7.2)))


def numeros(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "OS NÚMEROS", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    lin = [("Bola", "63% – 37%", T(1.1)), ("Remates", "16 – 9", T(2.1)), ("Pontos", "34 · a 3 do Porto", T(4.6))]
    for i, (a, b, ti) in enumerate(lin):
        kk = suave((t - ti) / 0.25)
        if kk > 0:
            y = CY0 + 300 + i * 160
            al = int(255 * kk)
            d.text((120, y), a, font=fonte(SANS_SB, 46), fill=CREME_70 + (al,), anchor="lm")
            d.text((W - 120, y), b, font=fonte(SERIFA_N, 58 if i == 2 else 70), fill=CREME + (al,), anchor="rm")
    k = suave((t - T(7.2)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 800), "melhor ataque em 37 anos à 13.ª jornada", font=fonte(SANS_SB, 34),
               fill=CORAL + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def agente(v, q, t):
    _fundo(q, t)
    d = q.d
    if PFP.exists():
        from PIL import Image
        k = suave((t - 0.05) / 0.3)
        r = int(110 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        q.im.paste(im, (int(W / 2 - r), int(CY0 + 220 - r)), m)
    k = suave((t - T(1.5)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 470), "Previsão: Benfica 72%", font=fonte(SERIFA_N, 58), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(2.8)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 640, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "4.º golo:", font=fonte(SERIFA_N, 56), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Pavlidis", "desviou e marcou", T(1.0), VERM_SLB),
                                                  ("B", "Manu Silva", "rematou", T(1.6), PRETO_NAC))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 26), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(2.4)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")



def construir():
    v = Video("Nacional", "Benfica", abrev=("NAC", "SLB"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, PRETO_NAC, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, VERM_SLB, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((5.4, 0, gancho, "Nacional 0–4 Benfica"), (9.9, 1, primeira, "O Benfica na frente"),
                            (9.1, 2, terceiro, "O terceiro"), (9.9, 3, quarto, "O quarto golo"),
                            (11.6, 4, numeros, "Os números"), (7.4, 5, agente, "Agente Claudio"),
                            (4.0, 6, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("NAC", "SLB")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="0–4", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Nacional 0-4 Benfica: hat-trick de Pavlidis… e um golo que ele diz não ser dele"
MATCH_ID = "20261205-P1-nacional-benfica"
HORA = "12:30"
POSTS = {
    "tiktok": "Pavlidis fez hat-trick ao Nacional… e diz que um dos golos não é dele 👀 Quem marcou o 4–0? "
              "#futebol #agenteclaudio #benfica #ligaportugal #futeboltiktok",
    "instagram": "Nacional 0–4 Benfica: Pavlidis (3', 53', 84') e Prestianni (21') na Choupana. O Benfica teve 63% da "
                 "bola, 16 remates contra 9 e fica a 3 pontos do Porto. O 4.º golo: do Pavlidis ou do Manu Silva? "
                 "A ou B? O Agente Claudio dava 72% ao Benfica. #benfica #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Nacional 0-4 Benfica: hat-trick e um golo em dúvida #shorts",
                "descricao": "Pavlidis fez três golos ao Nacional, mas diz que o último é do Manu Silva. A análise do "
                             "jogo com os números.\n#benfica #ligaportugal #agenteclaudio"},
    "x": "Nacional 0–4 Benfica: hat-trick de Pavlidis… que diz que o 4.º golo é do Manu Silva. 63% de bola, 16 "
         "remates e a 3 pontos do Porto. #Benfica #LigaPortugal",
}


def _relogio_golo(d, c):
    x0, y0, x1, y1 = c
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx, cy - 40), "84'", font=fonte(SERIFA_N, 160), fill=CORAL + (255,), anchor="mm")
    d.text((cx, cy + 90), "Manu remata → desvia", font=fonte(SANS_SB, 44), fill=CREME + (255,), anchor="mm")


MEMES = [
    {"modelo": "reacao", "topo": "Pavlidis, depois do hat-trick:", "desenho": _relogio_golo,
     "baixo": "O Agente Claudio a rever o golo do 4–0",
     "fala": "Três golos? Duas conclusões e meia. Já tenho o VAR da modéstia.",
     "legenda": "Hat-trick ou 2,5 golos? 🤖⚽ #benfica #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "Nacional, 1.ª parte: bloco baixo", "dir": "Benfica: 8 remates aos 16'",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:0–2", "baixo": "Plano A: fechar a porta.",
     "fala": "Foi só abrir a porta… e já estavam lá dentro.",
     "legenda": "Expectativa vs realidade na Choupana 🚪 #benfica #futebol #agenteclaudio +18"},
]
