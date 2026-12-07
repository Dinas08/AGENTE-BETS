"""Formato v2 dos vídeos (inspirado nos quadros táticos de ecrã inteiro do TikTok), com a paleta do Agente Claudio.

Diferenças para o formato antigo (quadro_tatico.Video):
- O campo ocupa o ecrã todo (relva escura às riscas de ponta a ponta), sem moldura.
- Título grande em maiúsculas no topo, em duas linhas ("LINHA 1|LINHA 2"): a 1.ª creme, a 2.ª coral.
- Jogadores como círculos com o número da camisola (a equipa A na sua cor, a B a creme).
- Legenda em baixo, 2-3 palavras de cada vez, numa pílula escura, com a palavra dita a coral.
- Placar e minuto numa pílula no canto superior direito.
- Rótulos: pílula escura com texto creme ("escuro") ou coral com texto escuro (destaque).
- Setas de passe com números de sequência; cone de remate; linha de fora de jogo.
- Ajudas para cartões de jogador/treinador (camisola desenhada, sem caras), barras de estatística e pílulas.

Uso num guião: from quadro_v2 import VideoV2, CenaV2 (= Cena), jogador, ...; vistas "cheio", "cheio_ataque",
"cheio_defesa". Os tempos, a voz, os golos e o render são os do motor antigo.
"""
import math

from PIL import Image, ImageDraw

import quadro_tatico as qt
from quadro_tatico import (Cena, Quadro, P, interp, suave, fonte, usar_vista, W, H, FUNDO, CREME, CREME_70,
                           CREME_45, CORAL, CORAL_CLARO, LINHA, SANS, SANS_SB, SANS_B, SERIFA_N, blocos_legenda)

CenaV2 = Cena
PRETO = "seguibl.ttf"  # Segoe UI Black (no GitHub: Source Sans 3 Black)
RELVA_A, RELVA_B = (29, 43, 33), (35, 51, 40)

# o campo de ponta a ponta: 1000 px de largura -> 1544 px de comprimento (68 x 105 m)
qt.VISTAS["cheio"] = ((40, 210, 1000, 1544), 0.0, 1.0)
qt.VISTAS["cheio_ataque"] = ((-110, 360, 1300, 1124), 0.0, 0.56)
qt.VISTAS["cheio_defesa"] = ((-110, 1450 - 1124, 1300, 1124), 0.44, 0.56)
VISTAS_V2 = ("cheio", "cheio_ataque", "cheio_defesa")


def campo_v2(vista):
    usar_vista(vista)
    k = 2
    im = Image.new("RGB", (W * k, H * k), RELVA_A)
    d = ImageDraw.Draw(im)
    # riscas: 12 ao longo do campo, continuadas para fora das linhas até às bordas do ecrã
    _, ya = P(0, 0)
    _, yb = P(0, 1 / 12)
    passo = yb - ya
    i0 = int(math.floor(-ya / passo)) - 1
    for i in range(i0, i0 + int(H / passo) + 4):
        y0 = ya + i * passo
        d.rectangle((0, y0 * k, W * k, (y0 + passo) * k), fill=RELVA_B if i % 2 else RELVA_A)
    lw = 3 * k
    cor = (150, 160, 150)
    L = lambda *pts: d.line([(P(x, y)[0] * k, P(x, y)[1] * k) for x, y in pts], fill=cor, width=lw)
    L((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))
    L((0, 0.5), (1, 0.5))
    (_, _, fw, _), _, alcance = qt.VISTAS[vista]
    r = 0.135 * fw
    cx, cy = P(0.5, 0.5)
    d.ellipse(((cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k), outline=cor, width=lw)
    for y0, s in ((0, 1), (1, -1)):
        L((0.2, y0), (0.2, y0 + s * 0.157), (0.8, y0 + s * 0.157), (0.8, y0))
        L((0.37, y0), (0.37, y0 + s * 0.052), (0.63, y0 + s * 0.052), (0.63, y0))
        px, py = P(0.5, y0 + s * 0.105)
        d.ellipse(((px - 5) * k, (py - 5) * k, (px + 5) * k, (py + 5) * k), fill=cor)
        gx0, gy = P(0.44, y0)
        gx1, _ = P(0.56, y0)
        d.rectangle((gx0 * k, (gy - (16 if s == 1 else 0)) * k, gx1 * k, (gy + (0 if s == 1 else 16)) * k),
                    outline=cor, width=lw)
    im = im.resize((W, H), Image.LANCZOS)
    # sombra em cima (título) e em baixo (legenda), para ler sobre a relva
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sombra)
    for y in range(380):
        ds.line((0, y, W, y), fill=FUNDO + (int(235 * (1 - y / 380) ** 1.6),))
    for y in range(300):
        ds.line((0, H - y, W, H - y), fill=FUNDO + (int(200 * (1 - y / 300) ** 1.6),))
    im.paste(sombra, (0, 0), sombra)
    return im


def jogador(nome, equipa, num, pos, mov=None):
    """Um jogador para o dicionário de jogadores da cena: nome (rótulo, "" para nenhum), equipa, número."""
    return {"nome": nome, "equipa": equipa, "num": str(num), "chaves": mov or [(0, *pos)]}


def pilula(d, x, y, txt, f, estilo="escuro", alpha=255, anchor="m", pad=26, alt=None):
    """Pílula de texto. estilo: "escuro" (fundo quase-preto, texto creme), "coral" (fundo coral, texto escuro),
    "creme" (fundo creme, texto escuro). anchor: "m" centro, "l" encostada à esquerda, "r" à direita."""
    lw = d.textlength(txt, font=f) + 2 * pad
    h = alt or f.size * 1.55
    x0 = x - lw / 2 if anchor == "m" else x if anchor == "l" else x - lw
    fundo, cor = {"escuro": (FUNDO, CREME), "coral": (CORAL, FUNDO), "creme": (CREME, FUNDO)}[estilo]
    d.rounded_rectangle((x0, y - h / 2, x0 + lw, y + h / 2), radius=h / 2, fill=fundo + (int(240 * alpha / 255),))
    d.text((x0 + lw / 2, y + 1), txt, font=f, fill=cor + (int(alpha),), anchor="mm")
    return x0, x0 + lw


def cartao(q, x, y, nome, papel, num="", cor=CORAL, k=1.0):
    """Cartão de jogador/treinador (sem cara: camisola com o número, ou fato para treinador quando num == "")."""
    if k <= 0:
        return
    a = int(255 * k)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    w, h = 300, 380
    x0, y0 = x - w / 2, y - h / 2 + (1 - k) * 30
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=26, fill=(30, 29, 27, int(245 * k)),
                        outline=CORAL + (a,), width=4)
    cx, cy = x0 + w / 2, y0 + 150
    if num:
        pts = [(cx - 95, cy - 70), (cx - 40, cy - 95), (cx - 18, cy - 78), (cx + 18, cy - 78), (cx + 40, cy - 95),
               (cx + 95, cy - 70), (cx + 120, cy - 15), (cx + 78, cy + 5), (cx + 70, cy - 20), (cx + 70, cy + 95),
               (cx - 70, cy + 95), (cx - 70, cy - 20), (cx - 78, cy + 5), (cx - 120, cy - 15)]
        d.polygon(pts, fill=cor + (a,))
        d.text((cx, cy + 15), num, font=fonte(PRETO, 82), fill=CREME + (a,), anchor="mm")
    else:  # treinador: fato e gravata
        d.polygon([(cx - 100, cy + 95), (cx - 85, cy - 40), (cx, cy - 75), (cx + 85, cy - 40), (cx + 100, cy + 95)],
                  fill=(55, 54, 52, a))
        d.polygon([(cx - 30, cy - 70), (cx, cy - 20), (cx + 30, cy - 70)], fill=CREME + (a,))
        d.polygon([(cx - 9, cy - 40), (cx + 9, cy - 40), (cx + 14, cy + 40), (cx, cy + 55), (cx - 14, cy + 40)],
                  fill=CORAL + (a,))
        d.ellipse((cx - 42, cy - 150, cx + 42, cy - 66), fill=(70, 68, 64, a))
    d.text((cx, y0 + h - 82), nome.upper(), font=fonte(PRETO, 30), fill=CREME + (a,), anchor="mm")
    d.text((cx, y0 + h - 42), papel.upper(), font=fonte(SANS_SB, 22), fill=CORAL + (a,), anchor="mm")
    q.im.paste(ov, (0, 0), ov)


def barra(q, y, nome_a, nome_b, va, vb, cor_a, k=1.0, suf="", rotulo=""):
    """Barra de estatística A vs B a toda a largura (ex.: posse 55% / 45%)."""
    if k <= 0:
        return
    a = int(255 * k)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    x0, x1 = 60, W - 60
    if rotulo:
        d.text((W / 2, y - 62), rotulo.upper(), font=fonte(PRETO, 30), fill=CREME + (a,), anchor="mm")
    d.text((x0, y - 62), nome_a.upper(), font=fonte(SANS_B, 26), fill=CREME_70 + (a,), anchor="lm")
    d.text((x1, y - 62), nome_b.upper(), font=fonte(SANS_B, 26), fill=CREME_70 + (a,), anchor="rm")
    xm = x0 + (x1 - x0) * va / (va + vb) * k + (x1 - x0) * 0.5 * (1 - k)
    d.rounded_rectangle((x0, y - 34, x1, y + 34), radius=18, fill=CREME + (a,))
    d.rounded_rectangle((x0, y - 34, xm, y + 34), radius=18, fill=cor_a + (a,))
    d.text((x0 + 24, y), f"{va}{suf}", font=fonte(PRETO, 46), fill=CREME + (a,), anchor="lm")
    d.text((x1 - 24, y), f"{vb}{suf}", font=fonte(PRETO, 46), fill=FUNDO + (a,), anchor="rm")
    q.im.paste(ov, (0, 0), ov)


class VideoV2(qt.Video):
    def __init__(self, casa, fora, abrev, fonte_txt="", cor_a=(35, 85, 175), cor_b=CREME):
        super().__init__(casa, fora, abrev=abrev, fonte_txt=fonte_txt)
        self.bases = {v: campo_v2(v) for v in VISTAS_V2}
        self.cor_eq = {"a": cor_a, "b": cor_b}
        self._sp = {}
        self.f.update({"tit": fonte(PRETO, 86), "leg2": fonte(SANS_B, 60), "num": fonte(SANS_B, 22),
                       "rot": fonte(SANS_B, 28), "chip": fonte(SANS_B, 34), "marca": fonte(SERIFA_N, 26)})

    def _sprite(self, equipa, num):
        chave = (equipa, num)
        if chave not in self._sp:
            k, r = 4, 25
            im = Image.new("RGBA", ((2 * r + 10) * k, (2 * r + 10) * k), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            c = im.size[0] / 2
            fundo = self.cor_eq.get(equipa, CREME)
            claro = sum(fundo) > 500
            d.ellipse((c - r * k, c - r * k, c + r * k, c + r * k), fill=fundo + (255,),
                      outline=(FUNDO if claro else CREME) + (255,), width=int(2.5 * k))
            d.text((c, c + k), num, font=fonte(SANS_B, int((22 if len(num) < 3 else 18) * k)),
                   fill=(FUNDO if claro else CREME) + (255,), anchor="mm")
            self._sp[chave] = im.resize((im.size[0] // k, im.size[1] // k), Image.LANCZOS)
        return self._sp[chave]

    def desenhar(self, cena, t_real, tg):
        t = t_real / getattr(cena, "esc", 1.0)
        if getattr(cena, "golos", None):
            feitos = [g for g in cena.golos if g[0] <= t]
            cena.golo = feitos[-1] if feitos else cena.golos[0]
        abrev = getattr(cena, "abrev", None) or self.abrev
        vista = cena.vista if cena.vista in VISTAS_V2 else "cheio"
        usar_vista(vista)
        q = Quadro(self.bases[vista])
        d = q.d
        if cena.formas:
            self.formas_v2(q, cena, t)
        for s in cena.setas:
            prog = (t - s["t0"]) / max(0.01, s["t1"] - s["t0"])
            pts = [P(x, y) for x, y in s["pts"]]
            cor, tr, w = {"passe": (CORAL, False, 7), "corrida": (CREME, True, 5), "remate": (CORAL_CLARO, False, 9),
                          "conducao": (CREME, False, 5), "corrida_fora": (CREME_70, True, 5)}[s["tipo"]]
            q.seta(pts, prog, cor, w, tr, alpha=240)
            if s.get("n") and prog > 0:
                x, y = pts[0]
                d.ellipse((x - 19, y - 19, x + 19, y + 19), fill=CORAL + (255,), outline=FUNDO + (255,), width=3)
                d.text((x, y + 1), str(s["n"]), font=self.f["num"], fill=FUNDO + (255,), anchor="mm")
        rotulos = []
        for jid, j in cena.jogadores.items():
            jx, jy = interp(j["chaves"], t)
            x, y = P(jx, jy)
            if not (-40 < x < W + 40 and -40 < y < H + 40):
                continue
            for hid, t0, t1 in cena.destaques:
                if hid == jid and t0 <= t <= t1:
                    pulso = 1 + 0.12 * math.sin((t - t0) * 7)
                    an = self.sp["anel"].resize((int(self.sp["anel"].size[0] * pulso),) * 2, Image.LANCZOS)
                    q.colar(an, x, y)
            q.colar(self._sprite(j["equipa"], j.get("num", "")), x, y)
            if cena.nomes and j.get("nome"):
                rotulos.append((x, y - 44, j["nome"].upper()))
        for x, y, txt in rotulos:
            pilula(d, x, y, txt, self.f["rot"], "escuro", 235)
        if cena.bola:
            bx, by = P(*interp(cena.bola, t, linear=True))
            q.colar(self.sp["bola"], bx, by)
        if cena.sobreposicao:
            cena.sobreposicao(self, q, t)
        # título (duas linhas, maiúsculas): visível logo no primeiro frame da cena
        if cena.titulo:
            l1, _, l2 = cena.titulo.upper().partition("|")
            l1, l2 = l1.strip(), l2.strip()
            tam = 86  # encolhe até a linha mais comprida caber no ecrã
            while tam > 50 and max(q.d.textlength(l, font=fonte(PRETO, tam)) for l in (l1, l2)) > W - 120:
                tam -= 4
            ft = fonte(PRETO, tam)
            dx = -30 * (1 - suave(t_real / 0.18))
            q.texto((60 + dx, 150), l1, ft, CREME, "ls")
            if l2:
                q.texto((60 + dx, 150 + tam * 1.1), l2, ft, CORAL, "ls")
        q.texto((60, H - 78), "C L A U D I O", self.f["marca"], CORAL, "lm")
        # placar e minuto (canto superior direito, por baixo do título)
        if cena.placar:
            placar = cena.golo[1] if cena.golo and t >= cena.golo[0] else cena.placar
            txt = f"{abrev[0]} {placar} {abrev[1]}"
            x0, _ = pilula(d, W - 60, 320, txt, self.f["chip"], "escuro", 240, anchor="r")
            if cena.minuto:
                pilula(d, x0 - 14, 320, cena.minuto, self.f["chip"], "coral", 255, anchor="r")
        if cena.palavras:
            self.legenda_v2(q, cena, t_real)
        # cena.sem_faixa = True: os golos só mudam o placar (cenas-resumo com vários golos seguidos)
        if cena.golo and not getattr(cena, "sem_faixa", False) and cena.golo[0] <= t <= cena.golo[0] + 2.0:
            self.anim_golo(q, cena, t - cena.golo[0])
        q.texto((W / 2, H - 40), self.fonte_txt, self.f["peq"], CREME_45, "mm")
        d.rectangle((0, H - 6, W * tg, H), fill=CORAL + (255,))
        im = q.im
        if cena.golo and cena.golo[0] <= t <= cena.golo[0] + 0.35:
            z = 1.0 + 0.025 * (1 - suave((t - cena.golo[0]) / 0.35))
            cw, ch = int(W / z), int(H / z)
            im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H))
        return im

    def legenda_v2(self, q, cena, t):
        f = self.f["leg2"]
        blocos = blocos_legenda(cena.palavras, lambda s: q.d.textlength(s, font=f), maxw=880, maxn=3)
        atual = None
        for b in blocos:
            if b[0][1] <= t:
                atual = b
        if not atual or t > atual[-1][2] + 0.6:
            return
        txt = " ".join(p[0] for p in atual).upper()
        larg = q.d.textlength(txt, font=f)
        y = 1640
        q.d.rounded_rectangle((W / 2 - larg / 2 - 30, y - 50, W / 2 + larg / 2 + 30, y + 50), radius=22,
                              fill=FUNDO + (225,))
        x = W / 2 - larg / 2
        for p, t0, t1 in atual:
            cor = CORAL_CLARO if t0 <= t < t1 + 0.05 else CREME
            q.d.text((x, y + 2), p.upper(), font=f, fill=cor + (255,), anchor="lm")
            x += q.d.textlength(p.upper() + " ", font=f)

    def formas_v2(self, q, cena, t):
        """Formas: as do motor antigo (zona, entre, linha, liga) e ainda:
        {"tipo": "rotulo", "x", "y", "texto", "estilo": "escuro"/"coral"/"creme"}   pílula no campo
        {"tipo": "cone", "de": (x, y)}                                            zona de remate até à baliza
        {"tipo": "fora_jogo", "y": 0.2}                                            linha tracejada a toda a largura
        """
        normais = [f for f in cena.formas if f["tipo"] in ("zona", "entre", "linha", "liga")]
        if normais:
            guardadas, cena.formas = cena.formas, normais
            self.desenhar_formas(q, cena, t)
            cena.formas = guardadas
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        pils = []
        for f in cena.formas:
            t0, t1 = f.get("t0", 0), f.get("t1", 99)
            if not t0 <= t <= t1:
                continue
            a = suave((t - t0) / 0.25) * suave((t1 - t) / 0.25)
            if f["tipo"] == "cone":
                x, y = P(*f["de"])
                gy = 0 if f["de"][1] < 0.5 else 1
                od.polygon([(x, y), P(0.44, gy), P(0.56, gy)], fill=CORAL + (int(90 * a),))
            elif f["tipo"] == "fora_jogo":
                xa, ya = P(0, f["y"])
                xb, _ = P(1, f["y"])
                for i in range(0, int(xb - xa), 36):
                    od.line((xa + i, ya, xa + i + 20, ya), fill=CORAL + (int(230 * a),), width=4)
            elif f["tipo"] == "rotulo":
                x, y = P(f["x"], f["y"])
                pils.append((x, y, f["texto"].upper(), f.get("estilo", "escuro"), a))
        q.im.paste(ov, (0, 0), ov)
        for x, y, txt, est, a in pils:
            pilula(q.d, x, y, txt, self.f["rot"], est, int(255 * a))
