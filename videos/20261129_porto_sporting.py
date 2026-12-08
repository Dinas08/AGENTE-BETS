"""FC Porto 2-0 Sporting, Liga Portugal (12.ª jornada), Dragão, domingo 29 nov 2026, 20h30.

Fontes (verificadas a 29 nov 2026; observador.pt, jn.pt e outros sites bloqueados na sessão, por isso só resumos de
pesquisa web — Maisfutebol, O Jogo, A Bola, DN, Sapo, Superportistas, Goal, VAVEL — e a base de dados do projeto):
- Golos (todas as fontes concordam): Gabri Veiga 13' (Froholdt inicia a jogada, Veiga escapa a Catamo, combina com
  Samu e remata rasteiro, Kaique não chega) e Samu 17' (Alberto Costa ganha a bola lá em cima e serve Samu, que
  ganha no corpo a Ibrahima Ba e finaliza de pé direito). 2-0 ao intervalo (base de dados).
- Contexto: 12 vitórias em 12 jogos, 36 pontos, 12 de avanço sobre o Sporting (3.º). Farioli (O Jogo/Maisfutebol):
  "Tivemos o início de jogo que queríamos"; "Nunca vi alguém a ganhar um campeonato em novembro" (O Jogo).
  William Gomes e Samu titulares; Giménez 90 minutos no banco (Goal).
- Sporting com mais bola na 2.ª parte; cantos 2-4 (ESPN, base de dados). Percentagem de posse (77%) e remates (16-8):
  só uma fonte, por isso NÃO uso os números. Golo anulado a Borja Sainz: fontes divergem, NÃO o menciono.
- Agente Claudio (base de dados): Porto 44%, empate 30%, Sporting 26%; previsões certas: vitória do Porto,
  menos de 2,5 golos (55%), ambas não marcam (51%). A dica extra "Ambas marcam" falhou: não aparece.
Cores: Porto azul, Sporting verde.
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
VERDE_SCP = tg.VERDE_SCP
AZUL_FCP = (40, 90, 170)
VI = 0.15


def T(x):
    return x + VI


FALAS = [
    ("O clássico ficou decidido em quatro minutos... e o Sporting até teve mais bola. Como é que isto aconteceu?",
     "O clássico ficou decidido em 4 minutos… e o Sporting até teve mais bola. Como é que isto aconteceu?"),
    ("Minuto treze. O Froholdt começa a jogada, o Gabri Veiga escapa ao Catamo, combina com o Samu e remata rasteiro.",
     "Minuto 13. O Froholdt começa a jogada, o Gabri Veiga escapa ao Catamo, combina com o Samu e remata rasteiro."),
    ("Minuto dezassete. O Alberto Costa ganha a bola lá em cima, serve o Samu, e ele ganha no corpo ao Ibrahima "
     "Ba e finaliza. Dois a zero.",
     "Minuto 17. O Alberto Costa ganha a bola lá em cima, serve o Samu, que ganha no corpo ao Ibrahima Ba e "
     "finaliza. 2–0."),
    ("Resposta: pressão alta do Porto no momento certo. Depois, o Sporting teve mais bola e até mais cantos, quatro "
     "contra dois... mas sem golos.",
     "Resposta: pressão alta do Porto no momento certo. Depois, o Sporting teve mais bola e até mais cantos, 4 "
     "contra 2… mas sem golos."),
    ("Doze jogos, doze vitórias, trinta e seis pontos. O Porto tem doze de avanço sobre o Sporting.",
     "12 jogos, 12 vitórias, 36 pontos. O Porto tem 12 de avanço sobre o Sporting."),
    ("O Agente Claudio dava quarenta e quatro por cento ao Porto, e acertou: vitória do Porto, menos de dois "
     "golos e meio e ambas não marcam. As previsões estão na rede vizinha, link na bio.",
     "O Agente Claudio dava 44% ao Porto e acertou: vitória do Porto, menos de 2,5 golos e ambas não marcam. "
     "As previsões estão na rede vizinha, link na bio."),
    ("O que decidiu o clássico? A, a pressão do Porto nos primeiros dezassete minutos. Ou B, o Sporting sem "
     "eficácia. Comenta.",
     "O que decidiu o clássico? A: a pressão do Porto nos primeiros 17 minutos. B: o Sporting sem eficácia. "
     "Comenta."),
]
FECHO = ("[laughs] Manda isto ao teu amigo que chega sempre a horas... e perde o melhor do jogo.",
         ["Manda isto ao teu amigo", "que chega sempre a |horas|", "e perde o |melhor| do jogo."])
REF_VOZ = [6.13, 6.41, 7.62, 7.95, 5.42, 10.42, 6.9]


def _painel(q):
    ov = _ov(q)
    d = ImageDraw.Draw(ov)
    d.rectangle((0, CY0 + CH * 0.06, W, CY0 + CH * 0.90), fill=(20, 20, 19, 238))
    return ov, d


def gancho(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 120), "O CLÁSSICO · DRAGÃO", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    pulso = 1 + 0.04 * max(0, 1 - t / 0.4)
    d.text((W / 2 - 280, CY0 + 230), "PORTO", font=fonte(SANS_SB, 46), fill=AZUL_FCP + (255,), anchor="mm")
    d.text((W / 2 + 280, CY0 + 230), "SPORTING", font=fonte(SANS_SB, 46), fill=(60, 170, 100, 255), anchor="mm")
    d.text((W / 2, CY0 + 400), "2–0", font=fonte(SERIFA_N, int(200 * pulso)), fill=CREME + (255,), anchor="mm")
    d.text((W / 2, CY0 + 560), "aos 17 minutos", font=fonte(SERIFA_N, 66), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(2.5)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 700), "e o Sporting teve mais bola…", font=fonte(SERIFA_N, 56),
               fill=CREME + (int(255 * k),), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def _golo(titulo, minuto, nome, passos, final=None, tf=0):
    def f(v, q, t):
        ov, d = _painel(q)
        d.text((W / 2, CY0 + 130), titulo, font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
        k = suave((t - 0.1) / 0.3)
        d.text((W / 2, CY0 + 270), minuto, font=fonte(SERIFA_N, 150), fill=CORAL + (int(255 * k),), anchor="mm")
        d.text((W / 2, CY0 + 400), nome, font=fonte(SERIFA_N, 70), fill=CREME + (int(255 * k),), anchor="mm")
        for i, (txt, ti) in enumerate(passos):
            kk = suave((t - T(ti)) / 0.25)
            if kk > 0:
                _chip(d, W / 2, CY0 + 530 + i * 120, txt, AZUL_FCP, kk, tam=46)
        if final:
            k = suave((t - T(tf)) / 0.3)
            if k > 0:
                d.text((W / 2, CY0 + 530 + len(passos) * 120 + 50), final, font=fonte(SERIFA_N, 70),
                       fill=CREME + (int(255 * k),), anchor="mm")
        q.im.paste(ov, (0, 0), ov)
    return f


golo1 = _golo("GOLO 1 · PORTO", "13'", "Gabri Veiga",
              [("Froholdt inicia", 0.9), ("Veiga escapa a Catamo", 2.4), ("1-2 com Samu e remate rasteiro", 4.0)])
golo2 = _golo("GOLO 2 · PORTO 2–0", "17'", "Samu",
              [("Alberto Costa ganha a bola alta", 1.0), ("Serve Samu", 3.2), ("Ganha no corpo e finaliza", 4.3)])


def resposta(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "A RESPOSTA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    k = suave((t - T(0.3)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 290), "pressão alta", font=fonte(SERIFA_N, 96), fill=AZUL_FCP + (int(255 * k),),
               anchor="mm")
        d.text((W / 2, CY0 + 400), "no momento certo", font=fonte(SERIFA_N, 56), fill=CREME + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(5.0)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 560), "CANTOS", font=fonte(SANS_SB, 34), fill=CORAL + (int(255 * k),), anchor="mm")
        d.text((W / 2 - 180, CY0 + 680), "2", font=fonte(SERIFA_N, 150), fill=AZUL_FCP + (int(255 * k),),
               anchor="mm")
        d.text((W / 2 + 180, CY0 + 680), "4", font=fonte(SERIFA_N, 150), fill=(60, 170, 100, int(255 * k)),
               anchor="mm")
        d.text((W / 2, CY0 + 800), "Porto · Sporting", font=fonte(SANS, 32), fill=CREME_70 + (int(255 * k),),
               anchor="mm")
    k = suave((t - T(6.4)) / 0.3)
    if k > 0:
        d.text((W / 2, CY0 + 880), "mas 0 golos", font=fonte(SERIFA_N, 60), fill=CREME + (int(255 * k),),
               anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def numeros(v, q, t):
    ov, d = _painel(q)
    d.text((W / 2, CY0 + 130), "PORTO · LIGA", font=fonte(SANS_SB, 34), fill=CORAL + (255,), anchor="mm")
    for i, (num, txt, ti) in enumerate((("12", "jogos, 12 vitórias", 0.5), ("36", "pontos", 1.5),
                                        ("+12", "sobre o Sporting", 3.1))):
        k = suave((t - T(ti)) / 0.3)
        if k > 0:
            al = int(255 * k)
            y = CY0 + 300 + i * 220
            d.text((W / 2 - 140, y), num, font=fonte(SERIFA_N, 150), fill=AZUL_FCP + (al,), anchor="rm")
            d.text((W / 2 - 110, y + 10), txt, font=fonte(SANS_SB, 42), fill=CREME + (al,), anchor="lm")
    q.im.paste(ov, (0, 0), ov)


def previsao(v, q, t):
    _fundo(q, t)
    d = q.d
    if PFP.exists():
        from PIL import Image
        k = suave((t - 0.05) / 0.3)
        r = int(90 * (0.85 + 0.15 * k))
        im = Image.open(PFP).convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
        m = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=int(255 * k))
        q.im.paste(im, (int(W / 2 - r), int(CY0 + 100 - r)), m)
    linhas = [("Previsão · 44%", "Vitória do Porto", T(2.0), T(2.9)),
              ("Previsão · 55%", "Menos de 2,5 golos", T(3.9), T(4.6)),
              ("Previsão · 51%", "Ambas não marcam", T(5.1), T(5.9))]
    for i, (cab, txt, ti, tv) in enumerate(linhas):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        y = CY0 + 270 + i * 135
        d.rounded_rectangle((80, y - 56, W - 80, y + 56), radius=22, fill=(36, 34, 32, al),
                            outline=(70, 66, 60, al), width=2)
        d.text((190, y - 22), cab, font=fonte(SANS, 26), fill=CREME_70 + (al,), anchor="lm")
        d.text((190, y + 18), txt, font=fonte(SERIFA_N, 42), fill=CREME + (al,), anchor="lm")
        kv = suave((t - tv) / 0.2)
        if kv > 0:
            _visto(d, 135, y, kv, r=26)
    k = suave((t - T(6.8)) / 0.25)
    if k > 0:
        _chip(d, W / 2, CY0 + 690, "Previsões na rede vizinha · link na bio", CORAL, k, tam=34)


def pergunta(v, q, t):
    _fundo(q, t)
    d = q.d
    d.text((W / 2, CY0 + 170), "O que decidiu o clássico?", font=fonte(SERIFA_N, 58), fill=CREME + (255,),
           anchor="mm")
    for i, (letra, l1, l2, ti, cor) in enumerate((("A", "Pressão do Porto", "primeiros 17'", T(1.6), AZUL_FCP),
                                                  ("B", "Sporting", "sem eficácia", T(4.2), VERDE_SCP))):
        kk = suave((t - ti) / 0.25)
        if kk <= 0:
            continue
        al = int(255 * kk)
        cx, cy = W / 2 + (-215 if i == 0 else 215), CY0 + 410
        d.rounded_rectangle((cx - 200, cy - 125, cx + 200, cy + 125), radius=28, fill=cor + (al,))
        d.text((cx, cy - 50), letra, font=fonte(SERIFA_N, 66), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 25), l1, font=fonte(SANS_SB, 32), fill=CREME + (al,), anchor="mm")
        d.text((cx, cy + 72), l2, font=fonte(SANS, 28), fill=CREME + (al,), anchor="mm")
    k = suave((t - T(5.9)) / 0.25)
    if k > 0:
        d.text((W / 2, CY0 + 680), "Comenta A ou B", font=fonte(SANS_SB, 50), fill=CORAL + (int(255 * k),),
               anchor="mm")


def construir():
    v = Video("Porto", "Sporting", abrev=("FCP", "SCP"),
              fonte_txt="Ilustração · dados ESPN, fontes da imprensa e Agente Claudio")
    v.folga, v.bpm = 0.25, 120
    v.sp['fcp'] = sprite(17, AZUL_FCP, (236, 234, 226), 3)
    v.sp['adv'] = sprite(17, VERDE_SCP, (236, 234, 226), 3)
    cenas = []
    for dur, i, so, tit in ((6.6, 0, gancho, "Porto 2–0 Sporting"), (7.4, 1, golo1, "Golo 1"),
                            (8.9, 2, golo2, "Golo 2"), (9.3, 3, resposta, "A resposta"),
                            (5.8, 4, numeros, "Porto · Liga"), (10.8, 5, previsao, "Previsão do Agente"),
                            (7.6, 6, pergunta, "")):
        voz, leg = FALAS[i]
        c = Cena(dur, tit, "", vazio(), voz=voz, legenda=leg, voz_ini=VI, sobreposicao=so, nomes=False)
        c.voz_ref = REF_VOZ[i]
        c.abrev = ("FCP", "SCP")
        c.t_capa = dur - 0.2
        cenas.append(c)
    cenas.append(cena_fecho(vazio(), placar="2–0", minuto="FIM", frase=FECHO))
    return v, cenas


TIPO = "jogo"
TEMA = "Porto 2-0 Sporting: decidido em 4 minutos, com o Sporting a ter mais bola"
MATCH_ID = "20261129-P1-porto-splisbon"
HORA = "23:30"
POSTS = {
    "tiktok": "O clássico ficou decidido em 4 minutos… e o Sporting até teve mais bola 👀 Como? "
              "#futebol #agenteclaudio #fcporto #sporting #futeboltiktok",
    "instagram": "Porto 2–0 Sporting: Gabri Veiga (13') e Samu (17') resolveram o clássico em 4 minutos. O Porto "
                 "soma 12 vitórias em 12 jogos e está 12 pontos à frente. O Agente Claudio tinha 44% no Porto: "
                 "acertou na vitória, no menos de 2,5 golos e em ambas não marcam. A ou B? "
                 "#fcporto #sporting #ligaportugal #agenteclaudio +18",
    "youtube": {"titulo": "Porto 2-0 Sporting: decidido em 4 minutos #shorts",
                "descricao": "Gabri Veiga e Samu resolvem o clássico no Dragão. Pressão alta, 12 vitórias em 12 jogos "
                             "e a previsão do Agente Claudio.\n#fcporto #sporting #ligaportugal #agenteclaudio"},
    "x": "Porto 2–0 Sporting: Gabri Veiga (13') e Samu (17') e o clássico acabou. 12 vitórias em 12 jogos, +12 "
         "pontos. Agente Claudio acertou na vitória do Porto. #FCPorto #SportingCP",
}
MEMES = [
    {"modelo": "reacao", "topo": "Sporting com mais bola, Porto com 2 golos aos 17':", "desenho": "placar:2–0",
     "baixo": "O Agente Claudio, a rever os números do clássico", "fala": "A bola é bonita. Os golos é que contam.",
     "legenda": "Mais bola não é mais golos 🤖⚽ #fcporto #sporting #ligaportugal #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O adepto do Sporting ao minuto 12", "dir": "O adepto do Sporting ao minuto 18",
     "desenho_esq": "placar:0–0", "desenho_dir": "placar:2–0", "baixo": "Seis minutos que parecem uma época.",
     "fala": "Eu calculo tudo. Seis minutos, não.",
     "legenda": "Expectativa vs realidade num clássico ⏱️ #fcporto #sporting #futebol #agenteclaudio +18"},
]
