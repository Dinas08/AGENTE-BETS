"""Conteúdo geral: a Liga Portugal no Natal (depois da 15.ª jornada, 23 dez 2026). Formato v2 (modelo:
docs/video/jogos/santaclara_porto_v2.py), sem jogadores: só o campo e a classificação em pílulas e barras.

Fontes (verificadas a 23 dez 2026):
- ESPN (standings por.1, lido a 23 dez): 1.º Porto 43 pts (15 j: 14V 1E 0D, 38 golos marcados, 12 sofridos, +26);
  2.º Benfica 40 (13V 1E 1D, 46-14, +32); 3.º Sporting 33 (10V 3E 2D, 34-16, +18); 4.º Santa Clara 26.
  Porto: melhor defesa (12 sofridos); Benfica: melhor ataque (46) e melhor diferença (+32).
- Sapo («Classificação da Liga Portugal: FC Porto é líder no Natal de 2026») e Rádio Metropolitana Porto: Porto
  líder isolado e invicto, 43 pontos, 3 à frente do Benfica; Sporting a 10 do líder depois de vencer o Estoril (3-1)
  com 33 pontos. Próxima jornada (16.ª): Porto recebe o Nacional a 28 dez.
- Sem divergências nos números. Não há tática nem polémica neste vídeo: só a tabela.
- Agente Claudio: sem cartão (conteúdo geral).
Cores: Porto azul; o resto a creme.
"""
from PIL import Image, ImageDraw

from quadro_tatico import CORAL, CREME, CREME_70, FUNDO, W, H, fonte, suave, SANS_SB, SANS_B
from quadro_v2 import VideoV2, CenaV2, pilula, barra, PRETO

import porto_napoli as base

PFP = base.PFP
AZUL_FCP = (35, 85, 175)
VI = 0.15

FALAS = [
    ("Três pontos separam o Porto do Benfica no Natal. Mas só um dos dois ainda não perdeu. Qual?",
     "3 pontos separam o Porto do Benfica no Natal. Mas só um dos dois ainda não perdeu. Qual?"),
    ("O Porto. Quarenta e três pontos em quinze jogos: catorze vitórias, um empate e zero derrotas.",
     "O Porto. 43 pontos em 15 jogos: 14 vitórias, 1 empate e 0 derrotas."),
    ("E só sofreu doze golos. É a melhor defesa da Liga.",
     "E só sofreu 12 golos. É a melhor defesa da Liga."),
    ("O Benfica tem quarenta pontos e uma única derrota. Mas tem o melhor ataque, quarenta e seis golos, e a "
     "melhor diferença de golos, mais trinta e dois.",
     "O Benfica tem 40 pontos e uma única derrota. Mas tem o melhor ataque, 46 golos, e a melhor diferença de "
     "golos, +32."),
    ("O Sporting é terceiro, com trinta e três pontos: dez vitórias, três empates e duas derrotas. Está a dez "
     "pontos do líder.",
     "O Sporting é 3.º, com 33 pontos: 10 vitórias, 3 empates e 2 derrotas. Está a 10 pontos do líder."),
    ("Em golos marcados, o Benfica ganha: quarenta e seis contra trinta e oito. Em golos sofridos, ganha o "
     "Porto: doze contra catorze.",
     "Em golos marcados, o Benfica ganha: 46 contra 38. Em golos sofridos, ganha o Porto: 12 contra 14."),
    ("Então, quem é campeão? Porto, que não perde, ou Benfica, que marca mais? Diz nos comentários.",
     "Então, quem é campeão? Porto, que não perde, ou Benfica, que marca mais? Diz nos comentários."),
    ("Partilha com o teu amigo sportinguista que jura que ainda há muito campeonato pela frente. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio.",
     "Partilha com o teu amigo sportinguista que jura que ainda há muito campeonato pela frente. As previsões "
     "do Agente Claudio estão na rede vizinha, link na bio."),
]
REF_VOZ = [5.30, 5.42, 3.05, 8.50, 6.90, 7.34, 5.42, 8.94]  # ajustado com medir_voz --estimar


def T(x):
    return x + VI


def fundo(q, y0, y1, a=170):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle((0, y0, W, y1), fill=FUNDO + (a,))
    q.im.paste(ov, (0, 0), ov)


def linhas(itens):
    """itens: [(t0, y, texto, tamanho, estilo)] em pílulas que aparecem em t0 (t0=0 já no frame 0)."""
    def f(v, q, t):
        for t0, y, txt, tam, est in itens:
            k = 1.0 if t0 == 0 else suave((t - T(t0)) / 0.2)
            if k > 0:
                pilula(q.d, W / 2, y, txt, fonte(PRETO, tam), est, int(255 * k))
    return f


def tabela(v, q, t):
    fundo(q, 470, 1450)
    d = q.d
    linhas_ = [("1.º", "PORTO", "43", "0 derrotas"), ("2.º", "BENFICA", "40", "46 golos"),
               ("3.º", "SPORTING", "33", "a 10 do líder")]
    for i, (p, n, pts, nota) in enumerate(linhas_):
        k = suave((t - T(0.2 + 0.7 * i)) / 0.25)
        if k > 0:
            pilula(d, W / 2, 640 + 190 * i, f"{p}  {n} · {pts} PTS", fonte(PRETO, 54), "coral" if i == 0 else "escuro",
                   int(255 * k))
            d.text((W / 2, 715 + 190 * i), nota, font=fonte(SANS_B, 34), fill=CREME + (int(255 * k),), anchor="mm")


def numeros(v, q, t):
    fundo(q, 470, 1450)
    barra(q, 640, "Porto", "Benfica", 38, 46, AZUL_FCP, suave((t - T(0.6)) / 0.3), rotulo="Golos marcados")
    barra(q, 860, "Porto", "Benfica", 12, 14, AZUL_FCP, suave((t - T(4.6)) / 0.3), rotulo="Golos sofridos")
    k = suave((t - T(6.5)) / 0.25)
    if k > 0:
        pilula(q.d, W / 2, 1120, "PORTO 43 · BENFICA 40", fonte(PRETO, 52), "coral", int(255 * k))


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
        pilula(d, W / 2, 1010, "A 10 PONTOS · MUITO CAMPEONATO", fonte(PRETO, 44), "creme", int(255 * k))
    k = suave((t - T(4.2)) / 0.25)
    if k > 0:
        pilula(d, W / 2, 1180, "PREVISÕES NA REDE VIZINHA · LINK NA BIO", fonte(SANS_B, 36), "coral", int(255 * k))
        d.text((W / 2, 1270), "+18 · Joga com responsabilidade", font=fonte(SANS_SB, 28),
               fill=CREME_70 + (int(255 * k),), anchor="mm")


def construir():
    v = VideoV2("Porto", "Benfica", abrev=("FCP", "SLB"), cor_a=AZUL_FCP, cor_b=CREME,
                fonte_txt="Ilustração · dados ESPN, Sapo e Agente Claudio")
    v.folga, v.bpm = 0.2, 124
    cenas = []

    def cena(dur, titulo, i, **kw):
        voz, leg = FALAS[i]
        c = CenaV2(dur, titulo, "", {}, voz=voz, legenda=leg, voz_ini=VI, vista="cheio", **kw)
        c.voz_ref = REF_VOZ[i]
        cenas.append(c)
        return c

    c = cena(6.3, "Quem ainda não|perdeu?", 0, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0, 760, "PORTO 43 · BENFICA 40", 60, "escuro"), (2.8, 920, "SÓ UM NÃO PERDEU", 64, "coral"),
        (4.6, 1090, "QUAL?", 110, "creme")]))
    c.t_capa = 5.8
    cena(6.3, "Porto: zero|derrotas", 1, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0.3, 760, "43 PONTOS · 15 JOGOS", 56, "escuro"), (2.0, 920, "14V · 1E · 0D", 80, "coral")]))
    cena(3.9, "A melhor defesa|da Liga", 2, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0.3, 820, "SÓ 12 GOLOS SOFRIDOS", 60, "coral"), (1.6, 980, "MELHOR DEFESA", 56, "escuro")]))
    cena(9.3, "Benfica: o melhor|ataque", 3, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0.3, 720, "40 PONTOS · 1 DERROTA", 54, "escuro"), (4.7, 880, "46 GOLOS · MELHOR ATAQUE", 50, "coral"),
        (7.5, 1040, "+32 · MELHOR DIFERENÇA", 50, "creme")]))
    cena(7.7, "Sporting: a dez|pontos", 4, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0.3, 720, "3.º · 33 PONTOS", 60, "escuro"), (2.4, 880, "10V · 3E · 2D", 70, "creme"),
        (5.0, 1040, "A 10 DO LÍDER", 60, "coral")]))
    cena(8.2, "Marcar mais ou|sofrer menos?", 5, placar="43–40", minuto="PTS", sobreposicao=numeros)
    cena(6.3, "Quem é|campeão?", 6, placar="43–40", minuto="PTS", sobreposicao=linhas([
        (0.3, 760, "PORTO · NÃO PERDE", 56, "escuro"), (2.4, 920, "BENFICA · MARCA MAIS", 56, "coral"),
        (4.2, 1090, "COMENTA A OU B", 56, "creme")]))
    c = cena(9.8, "Partilha com o teu|amigo sportinguista", 7, sobreposicao=partilha)
    c.t_capa = 9.2
    return v, cenas


TIPO = "outro"
TEMA = "A Liga ao Natal: Porto 43 pontos e zero derrotas, Benfica 40 e o melhor ataque, Sporting a 10"
MATCH_ID = ""
HORA = "12:30"
POSTS = {
    "tiktok": "3 pontos separam o Porto do Benfica no Natal. Só um ainda não perdeu 👀 Quem é campeão? "
              "#futebol #ligaportugal #fcporto #benfica #agenteclaudio",
    "instagram": "A Liga no Natal (depois da 15.ª jornada): Porto 43 pts (14V 1E 0D, melhor defesa: 12 golos "
                 "sofridos), Benfica 40 (melhor ataque: 46 golos, +32) e Sporting 33, a 10 do líder. Porto, que não "
                 "perde, ou Benfica, que marca mais? Diz nos comentários 👇 #ligaportugal #fcporto #benfica "
                 "#sporting #agenteclaudio +18 · joga com responsabilidade",
    "youtube": {"titulo": "Quem passa o Natal em 1.º? Porto, Benfica ou Sporting #shorts",
                "descricao": "Porto 43 pontos e zero derrotas, Benfica 40 com o melhor ataque, Sporting a 10 do "
                             "líder. Os números da Liga ao Natal.\n#ligaportugal #fcporto #agenteclaudio"},
    "x": "Liga no Natal: Porto 43 pts e 0 derrotas (só 12 golos sofridos), Benfica 40 e 46 golos marcados, "
         "Sporting 33. Quem é campeão? #ligaportugal #fcporto",
}


def _desenho_arvore(d, caixa):
    """Árvore de Natal feita de três pontos de tabela: 43, 40, 33."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for i, (txt, w) in enumerate((("33", 120), ("40", 190), ("43", 260))):
        y = cy - 150 + i * 120
        d.polygon([(cx, y - 80), (cx - w, y + 60), (cx + w, y + 60)], fill=(60, 120, 70), outline=CREME)
        d.text((cx, y + 20), txt, font=fonte(PRETO, 60), fill=CREME, anchor="mm")
    d.rectangle((cx - 30, cy + 215, cx + 30, cy + 270), fill=(120, 80, 50))
    d.ellipse((cx - 28, cy - 250, cx + 28, cy - 194), fill=CORAL)


MEMES = [
    {"modelo": "reacao", "topo": "A tabela da Liga ao Natal:", "desenho": _desenho_arvore,
     "baixo": "43, 40 e 33: cada um com a sua prenda",
     "fala": "Eu só leio os números. A prenda de cada um é com Fevereiro.",
     "legenda": "Árvore de Natal da Liga 🎄🤖 #ligaportugal #fcporto #benfica #sporting #agenteclaudio +18"},
    {"modelo": "expectativa", "esq": "O Porto: zero derrotas", "dir": "O Benfica: 46 golos",
     "desenho_esq": "placar:0 D", "desenho_dir": "placar:46 G",
     "baixo": "Quem passa o Natal melhor? O Porto, por 3 pontos",
     "legenda": "Não perder ou marcar mais? ⚽🤖 #ligaportugal #fcporto #benfica #agenteclaudio +18"},
]
