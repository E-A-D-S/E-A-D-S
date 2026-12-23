"""Motor do perfil: letras que esticam, blocos que mudam de papel e o relógio das animações.

Tudo sai como SVG puro: texto em contorno, movimento em SMIL (é o que funciona dentro de <img>
no GitHub) e uma cópia parada, já completa, para quem pede menos movimento.
"""
import hashlib, math, pathlib, re, urllib.request
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

AQUI = pathlib.Path(__file__).resolve().parent
CACHE = AQUI / ".fontes"
GF = "https://raw.githubusercontent.com/google/fonts/ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9/ofl/"
FONTES = {  # todas OFL; baixadas uma vez e conferidas pelo sha256
    "any": ("Anybody.ttf", "anybody/Anybody%5Bwdth,wght%5D.ttf"),
    "serif": ("SourceSerif4.ttf", "sourceserif4/SourceSerif4%5Bopsz,wght%5D.ttf"),
    "bebas": ("BebasNeue-Regular.ttf", "bebasneue/BebasNeue-Regular.ttf"),
    "gab": ("Gabriela-Regular.ttf", "gabriela/Gabriela-Regular.ttf"),
}
SHA = {"Anybody.ttf": "b184bd7e6ca8348b", "SourceSerif4.ttf": "97b2d4da6e3cb494",
       "BebasNeue-Regular.ttf": "08e4623805102d81", "Gabriela-Regular.ttf": "c38334bfff10cc97"}
_f, _cache = {}, {}


def fonte(nome):
    if nome not in _f:
        arq, url = FONTES[nome]
        p = CACHE / arq
        if not p.exists():
            CACHE.mkdir(exist_ok=True)
            p.write_bytes(urllib.request.urlopen(GF + url).read())
        if hashlib.sha256(p.read_bytes()).hexdigest()[:16] != SHA[arq]:
            raise SystemExit(f"{arq} não confere; apague tools/.fontes e rode de novo")
        _f[nome] = TTFont(p)
    return _f[nome]


def glifo(ch, wdth=100, wght=900, nome="any"):
    """Devolve (largura de avanço, contornos) em unidades de 1 em."""
    k = (nome, ch, round(wdth, 1), round(wght))
    if k in _cache:
        return _cache[k]
    f = fonte(nome)
    if nome == "any":
        loc = {"wdth": k[2], "wght": k[3]}
    elif nome == "serif":
        loc = {"opsz": 24, "wght": k[3]}
    else:
        loc = {}
    gs = f.getGlyphSet(location=loc)
    upm = f["head"].unitsPerEm
    g = gs[f.getBestCmap()[ord(ch)]]
    pen = DecomposingRecordingPen(gs)
    g.draw(pen)
    cont, ult = [], None
    for op, pts in pen.value:
        pts = [None if p is None else (p[0] / upm, p[1] / upm) for p in pts]
        if op == "qCurveTo":  # quebra em quadráticas simples
            if pts[-1] is None:
                raise ValueError("contorno sem ponto na curva: " + ch)
            offs, fim = pts[:-1], pts[-1]
            for i, c in enumerate(offs):
                p = fim if i == len(offs) - 1 else ((c[0] + offs[i + 1][0]) / 2, (c[1] + offs[i + 1][1]) / 2)
                cont.append(("Q", [c, p]))
        elif op == "curveTo":
            cont.append(("C", pts))
        elif op == "moveTo":
            cont.append(("M", pts))
        elif op == "lineTo":
            cont.append(("L", pts))
        else:
            cont.append(("Z", []))
    _cache[k] = (g.width / upm, cont)
    return _cache[k]


def n(v, c=1):
    s = f"{v:.{c}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def escreve(cmds, c=1):
    """Comandos -> texto, em coordenadas relativas (bem menor) e sem acumular erro de arredondamento."""
    out, ax, ay, ix, iy, ant = [], 0, 0, 0, 0, ""
    for op, pts in cmds:
        if op == "Z":
            out.append("z")
            ax, ay, ant = ix, iy, ""
            continue
        ps = [(round(x, c), round(y, c)) for x, y in pts]
        nums = []
        for x, y in ps:
            nums += [n(x - ax, c), n(y - ay, c)]
        s = "".join((v if (k == 0 or v[0] == "-") else " " + v) for k, v in enumerate(nums))
        if not out:  # o primeiro ponto é absoluto: assim dois textos podem ser emendados
            out.append("M" + n(ps[0][0], c) + ("" if n(ps[0][1], c)[0] == "-" else " ") + n(ps[0][1], c))
        else:
            out.append(op.lower() + s)
        ax, ay = ps[-1]
        if op == "M":
            ix, iy = ax, ay
    return "".join(out)


CAP = 0.675  # altura das maiúsculas da Anybody, em em


def _avanco(ch, wdth, wght):
    return glifo(ch, wdth, wght)[0]


# alturas (em em) onde cada letra pode ser puxada sem entortar curva, trave ou terminal
CORTES = {"S": (.2, .485), "B": (.185, .488), "E": (.2, .47), "F": (.12, .45), "C": (.237, .335, .335, .44), "G": (.212, .39, .39, .46), "R": (.15, .49),
          "P": (.09, .465), "O": (.26, .42), "D": (.24, .43), "Q": (.24, .43), "K": (.15, .53), "X": (.15, .55), "A": (.42,)}
SEM_ACENTO = {**dict.fromkeys("ÁÀÂÃ", "A"), "Ç": "C", **dict.fromkeys("ÓÔÕ", "O"), **dict.fromkeys("ÉÊ", "E")}


def letra(ch, x, topo, w, h, wght=900):
    """Letra ocupando a caixa (x, topo, w, h). Nunca deforma o traço: usa a largura da fonte
    variável e, quando ela acaba, puxa só as hastes."""
    a50, a150 = _avanco(ch, 50, wght), _avanco(ch, 150, wght)
    s = h / CAP
    if w / s <= a50:
        s, wd = w / a50, 50
    elif w / s >= a150:
        wd = 150
    else:
        lo, hi = 50, 150
        for _ in range(18):
            m = (lo + hi) / 2
            if _avanco(ch, m, wght) * s < w:
                lo = m
            else:
                hi = m
        wd = (lo + hi) / 2
    adv, cont = glifo(ch, wd, wght)
    dy = h - CAP * s
    cs = CORTES.get(SEM_ACENTO.get(ch, ch), (.36,)) if dy > 0.5 else ()
    fx = w / (adv * s) if wd == 150 else 1
    base = topo + h
    return [(op, [(x + px * s * fx, base - py * s - sum(dy / len(cs) for k in cs if py > k)) for px, py in ps]) for op, ps in cont]


def _arco(x0, y0, x1, y1, vert):
    c = (x0, y1) if vert else (x1, y0)
    return ("Q", [c, (x1, y1)])


def caixa(x, y, w, h, r, inv=False, cantos=(1, 1, 1, 1)):
    """Retângulo de cantos 'quadráticos' (o canto do O da Anybody). r = (rx, ry). Sempre 9 comandos."""
    rx, ry = min(r[0], w / 2), min(r[1], h / 2)
    a, b, c, d = [(rx * k, ry * k) for k in cantos]  # sup esq, sup dir, inf dir, inf esq
    p = [("M", [(x + a[0], y)]), ("L", [(x + w - b[0], y)]), ("Q", [(x + w, y), (x + w, y + b[1])]),
         ("L", [(x + w, y + h - c[1])]), ("Q", [(x + w, y + h), (x + w - c[0], y + h)]),
         ("L", [(x + d[0], y + h)]), ("Q", [(x, y + h), (x, y + h - d[1])]),
         ("L", [(x, y + a[1])]), ("Q", [(x, y), (x + a[0], y)]), ("Z", [])]
    if not inv:
        return p
    q = [("M", [(x + a[0], y)]), ("Q", [(x, y), (x, y + a[1])]), ("L", [(x, y + h - d[1])]),
         ("Q", [(x, y + h), (x + d[0], y + h)]), ("L", [(x + w - c[0], y + h)]),
         ("Q", [(x + w, y + h), (x + w, y + h - c[1])]), ("L", [(x + w, y + b[1])]),
         ("Q", [(x + w, y), (x + w - b[0], y)]), ("L", [(x + a[0], y)]), ("Z", [])]
    return q


def miolo(tipo, x, topo, w, h, sx, sy):
    """Caixa do vazio da letra-janela (é onde a cena acontece)."""
    m = w * 0 + 0.018 * min(w, h) + 1
    if tipo == "P":
        pe = h * .24
        return x + m + sx, topo + sy, w - 2 * m - 2 * sx, h - pe - 2 * sy
    return x + m + sx, topo + sy, w - 2 * m - 2 * sx, h - 2 * sy


def janela(tipo, x, topo, w, h, sx, sy, raio=1):
    """Letra-janela: O, D ou P desenhados com o mesmo canto, que abrem sem limite."""
    m = 0.018 * min(w, h) + 1
    ix, iy, iw, ih = miolo(tipo, x, topo, w, h, sx, sy)
    ox, ow = x + m, w - 2 * m
    r = (min(ow * .5, h * .42) * raio, min(h * .30, ow * .5) * raio)
    ri = (max(r[0] - sx, 2) * .92, max(r[1] - sy, 2) * .92)
    ri = (min(ri[0], iw / 2), min(ri[1], ih / 2))
    if tipo == "O":
        return caixa(ox, topo, ow, h, r) + caixa(ix, iy, iw, ih, ri, True), caixa(ix, iy, iw, ih, ri)
    c = (0, 1, 1, 0)
    if tipo == "D":
        return caixa(ox, topo, ow, h, r, cantos=c) + caixa(ix, iy, iw, ih, ri, True, c), caixa(ix, iy, iw, ih, ri, cantos=c)
    hh = ih + 2 * sy
    corpo = caixa(ox, topo, ow, hh, r, cantos=c) + caixa(ix, iy, iw, ih, ri, True, c)
    perna = [("M", [(ox, topo + hh - 2)]), ("L", [(ox + sx, topo + hh - 2)]), ("L", [(ox + sx, topo + h)]), ("L", [(ox, topo + h)]), ("Z", [])]
    return corpo + perna, caixa(ix, iy, iw, ih, ri, cantos=c)


def texto(s, tam, x, y, wdth=100, wght=700, ancora="i", nome="any", entre=0, c=1):
    """Texto em contorno, com a linha de base em y. Devolve (d, largura)."""
    larg = largura(s, tam, wdth, wght, nome, entre)
    x -= {"i": 0, "m": larg / 2, "f": larg}[ancora]
    out = []
    for ch in s:
        if ch != " ":
            _, cont = glifo(ch, wdth, wght, nome)
            out += [(op, [(x + px * tam, y - py * tam) for px, py in ps]) for op, ps in cont]
        x += (glifo(ch, wdth, wght, nome)[0] if ch != " " else _espaco(wdth, wght, nome)) * tam + entre
    return escreve(out, c)


def _espaco(wdth, wght, nome):
    return max(glifo(" ", wdth, wght, nome)[0], .2)


def largura(s, tam, wdth=100, wght=700, nome="any", entre=0):
    return sum((glifo(ch, wdth, wght, nome)[0] if ch != " " else _espaco(wdth, wght, nome)) * tam + entre for ch in s) - entre


def cabe(s, larg, tam, wght=700, nome="any", wmax=100, wmin=50):
    """Maior largura de fonte (wdth) em que o texto cabe em 'larg'."""
    w = wmax
    while w > wmin and largura(s, tam, w, wght, nome) > larg:
        w -= 2.5
    return w


def tracos(w, h, wght=900):
    """Espessura do O da fonte numa caixa (w, h): (lateral, em cima)."""
    d = letra("O", 0, 0, w, h, wght)
    m = [i for i, c in enumerate(d) if c[0] == "M"]
    fora, dentro = [[p for _, ps in parte for p in ps] for parte in (d[:m[1]], d[m[1]:])]
    return min(p[0] for p in dentro) - min(p[0] for p in fora), min(p[1] for p in dentro) - min(p[1] for p in fora)


# ---------------------------------------------------------------- tempo
def suave(p):  # arranca devagar, chega com calma
    p = min(1, max(0, p))
    return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2


def elastica(p, k=.055):  # passa um pouco do ponto e assenta
    p = min(1, max(0, p))
    b = suave(min(1, p / .72))
    if p <= .6:
        return b
    q = (p - .6) / .4
    return b + k * math.sin(q * math.pi) * (1 - q * .35)


SPL = {"io": ".65 0 .2 1", "o": ".16 1 .3 1", "i": ".6 0 .9 .4", "l": "0 0 1 1", "b": ".3 1.5 .5 1"}
_ = SPL.pop("b")  # keySplines não aceita valor fora de 0..1


class Tempo:
    """Relógio de um ciclo. Tudo no arquivo tem a mesma duração, então nada sai de sincronia."""

    def __init__(self, dur):
        self.T = dur

    def _t(self, t):
        return n(min(1, max(0, t / self.T)), 4)

    def anima(self, attr, quadros, ease="io", tag="animate", extra=""):
        """quadros = [(t, valor[, ease até este quadro])]. Completa as pontas do ciclo sozinho."""
        q = [(a[0], str(a[1]), a[2] if len(a) > 2 else ease) for a in quadros]
        if any(b[0] < a[0] - 1e-6 for a, b in zip(q, q[1:])) or q[-1][0] > self.T + 1e-6:
            raise ValueError(f"quadros fora de ordem em {attr}: {[round(a[0], 2) for a in q]}")
        if q[0][0] > 0:
            q.insert(0, (0, q[0][1], "l"))
        if q[-1][0] < self.T:
            q.append((self.T, q[-1][1], "l"))
        lim = [q[0]]
        for i in range(1, len(q)):  # tira repetidos no meio de uma pausa
            if 0 < i < len(q) - 1 and q[i][1] == q[i - 1][1] == q[i + 1][1]:
                continue
            lim.append(q[i])
        if all(a[1] == lim[0][1] for a in lim):
            return ""
        vals = ";".join(a[1] for a in lim)
        kt = ";".join(self._t(a[0]) for a in lim)
        if all(a[2] == "l" for a in lim[1:]):
            modo = ""
        else:
            modo = ' calcMode="spline" keySplines="' + ";".join(SPL["l"] if lim[i][1] == lim[i - 1][1] else SPL[lim[i][2]] for i in range(1, len(lim))) + '"'
        return f'<{tag} attributeName="{attr}"{extra} dur="{n(self.T,2)}s" repeatCount="indefinite" values="{vals}" keyTimes="{kt}"{modo}/>'

    def desenho(self, func, trechos, fim=None, passos=10, **at):
        """Caminho cujo formato muda: func(t) -> comandos. trechos = [(ini, fim)] em que ele se mexe."""
        ts = [0]
        for a, b in trechos:
            ts += [a + (b - a) * i / passos for i in range(passos + 1)]
        ts.append(self.T)
        ds = [escreve(func(t), 1 if i in (0, len(ts) - 1) or (i - 1) % (passos + 1) in (0, passos) else 0) for i, t in enumerate(ts)]
        a = self.anima("d", [(t, d, "l") for t, d in zip(ts, ds)])
        return f'<path d="{ds[0]}"{atrs(at)}>{a}</path>' if a else f'<path d="{ds[0]}"{atrs(at)}/>'

    def bloco(self, quadros, cor=None, ease="io", rx=0, extra=""):
        """Retângulo que muda de lugar, tamanho e cor. quadros = [(t, (x, y, w, h)[, ease])]."""
        x0 = quadros[0][1]
        an = "".join(self.anima(at, [(q[0], n(q[1][i])) + tuple(q[2:]) for q in quadros], ease) for i, at in enumerate(("x", "y", "width", "height")))
        cor = cor or "#000"
        if isinstance(cor, list):
            an += self.anima("fill", cor)
            cor = cor[0][1]
        r = f' rx="{rx}"' if rx else ""
        return f'<rect x="{n(x0[0])}" y="{n(x0[1])}" width="{n(x0[2])}" height="{n(x0[3])}"{r} fill="{cor}"{extra}>{an}</rect>'

    def surge(self, conteudo, quadros, desl=None, ease="io"):
        """Grupo que aparece e some. quadros = [(t, opacidade)]; desl = [(t, 'dx dy')]."""
        op = self.anima("opacity", quadros, ease)
        o0 = quadros[0][1]
        g = f'<g opacity="{o0}">{op}{conteudo}</g>' if o0 != 1 else f'<g>{op}{conteudo}</g>'
        if desl:
            tr = self.anima("transform", desl, "o", "animateTransform", ' type="translate"')
            g = f'<g transform="translate({desl[0][1]})">{tr}{g}</g>'
        return g


def atrs(d):
    return "".join(f' {k.replace("_", "-")}="{v}"' for k, v in d.items() if v is not None)


def cam(d, cor, **at):
    return f'<path d="{d}" fill="{cor}"{atrs(at)}/>'


def ret(x, y, w, h, cor, rx=0, **at):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{n(rx)}"' if rx else "") + f' fill="{cor}"{atrs(at)}/>'


def svg(w, h, corpo, titulo):
    """Fecha o arquivo com as duas versões: em movimento e parada (o primeiro quadro, já completo)."""
    parado = re.sub(r"<animate(?:Transform|Motion)?\b[^>]*/>", "", corpo)
    parado = re.sub(r'(<path [^>]*)></path>', r"\1/>", re.sub(r"(<rect [^>]*)></rect>", r"\1/>", parado))
    parado = re.sub(r'id="(\w+)"', r'id="\1p"', parado)
    parado = re.sub(r"url\(#(\w+)\)", r"url(#\1p)", parado)
    parado = re.sub(r'href="#(\w+)"', r'href="#\1p"', parado)
    tem = parado != corpo
    est = "<style>.p{display:none}@media (prefers-reduced-motion:reduce){.m{display:none}.p{display:inline}}</style>" if tem else ""
    miolo_ = f'<g class="m">{corpo}</g><g class="p">{parado}</g>' if tem else corpo
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" height="{n(h)}" role="img" aria-label="{titulo}">'
            f"<title>{titulo}</title>{est}{miolo_}</svg>\n")


# ---------------------------------------------------------------- linha de letras
class Linha:
    """Uma palavra que ocupa sempre a largura inteira. Uma letra (a janela) abre; as outras cedem espaço."""

    def __init__(self, palavra, x, W, jan=None, tipo="O", vao=6, peso=900, peso_ab=800):
        self.p, self.x, self.W, self.j, self.tipo, self.vao = palavra, x, W, jan, tipo, vao
        self.peso, self.peso_ab = peso, peso_ab

    def caixas(self, larguras):
        """larguras: lista por letra; None na janela = o que sobrar."""
        resto = self.W - self.vao * (len(self.p) - 1) - sum(l for l in larguras if l is not None)
        ls = [resto if l is None else l for l in larguras]
        if self.j is None or larguras[self.j] is not None:
            k = (self.W - self.vao * (len(self.p) - 1)) / sum(ls)
            ls = [l * k for l in ls]
        xs, x = [], self.x
        for l in ls:
            xs.append((x, l))
            x += l + self.vao
        return xs


def pisca(quadros_cor):
    """Troca de cor no meio do movimento, sem passar por marrom: [(t, cor)] vira degrau curto."""
    q = [quadros_cor[0]]
    for t, c in quadros_cor[1:]:
        q += [(t, q[-1][1]), (t + .03, c, "l")]
    return q


def mistura(a, b, p):
    return a + (b - a) * p


def palavra(T, p, jan, tipo, cx, janR, nar, traco, tracoR, aberto, trechos, tinta, fundo, vao=5, raio=.8, peso_ab=690, largs=None, corte=None):
    """Uma palavra com a letra 'jan' que abre e fecha. aberto(t, i, n) -> 0 fechada, 1 aberta.
    Devolve (svg, dentro) em que dentro(t) é a caixa do vazio da janela."""
    x, y, W, H = cx
    assert p[jan] in {"O": "OÕÓÔ"}.get(tipo, tipo), f"{p}: a letra {jan} é {p[jan]}, não {tipo}"
    liv = W - vao * (len(p) - 1) - janR
    rel = [.45 if c == " " else glifo(c, 100, 900)[0] for c in p]
    tot = sum(r for i, r in enumerate(rel) if i != jan)

    def pos(t):
        ls = [None if i == jan else mistura(rel[i] / tot * liv, nar * (.4 if c == " " else .62 if c == "I" else 1), aberto(t, i, len(p))) for i, c in enumerate(p)]
        resto = W - vao * (len(p) - 1) - sum(l for l in ls if l is not None)
        out, xx = [], x
        for l in ls:
            l = resto if l is None else l
            out.append((xx, l))
            xx += l + vao
        return out

    def jan_(t):
        k = min(1, max(0, aberto(t, jan, len(p))))
        px, pw = pos(t)[jan]
        s = mistura(tracoR, traco, k)
        return px, pw, s, min(s, H * .26), mistura(1, raio, k), k

    def vazio(t):
        px, pw, sx, sy, r, _k = jan_(t)
        return janela(tipo, px, y, pw, H, sx, sy, r)[1]

    def letras(t):
        ps, d = pos(t), []
        px, pw, sx, sy, r, k = jan_(t)
        for i, ch in enumerate(p):
            if i == jan:
                d += janela(tipo, px, y, pw, H, sx, sy, r)[0]
                if ch in "ÕÓÔ":
                    a = acento(ch, H)
                    d += [(op, [(px + pw / 2 + ax, y + ay) for ax, ay in q]) for op, q in a]
            elif ch != " ":
                d += letra(ch, ps[i][0], y, ps[i][1], H, mistura(900, peso_ab, min(1, max(0, aberto(t, i, len(p))))))
        return d

    def dentro(t):
        px, pw, sx, sy, r, _k = jan_(t)
        return miolo(tipo, px, y, pw, H, sx, sy)
    f = T.desenho(vazio, trechos, fill=fundo, stroke=fundo, stroke_width=1.5) if fundo else ""
    return f, T.desenho(letras, trechos, fill=tinta), dentro, vazio


def acento(ch, h):
    """Só o acento de uma letra, centrado em x=0 e medido a partir do topo da caixa alta."""
    _, cont = glifo(ch, 85, 900)
    partes, at = [], []
    for c in cont:
        at.append(c)
        if c[0] == "Z":
            partes.append(at)
            at = []
    s = h / CAP
    ac = [p for p in partes if min(q[1] for _, ps in p for q in ps) > CAP * .98]
    xs = [q[0] for p in ac for _, ps in p for q in ps]
    m = (min(xs) + max(xs)) / 2
    return [(op, [((px - m) * s, (CAP - py) * s) for px, py in ps]) for p in ac for op, ps in p]


def descida(o, w, p):
    """Caixa da janela que sai da letra (o) e abre embaixo do nome (w): primeiro desce, depois alarga."""
    c = lambda v: min(1.03, max(0, v))
    lado = c((p - .3) / .7)
    sobe, desce = c(p / .85), c(p)
    x, y0, y1 = mistura(o[0], w[0], lado), mistura(o[1], w[1], sobe), mistura(o[1] + o[3], w[1] + w[3], desce)
    return x, y0, mistura(o[2], w[2], lado), y1 - y0


def larguras(p, jan, janR, W, vao):
    """Larguras naturais das letras para a palavra ocupar W; a letra-janela recebe janR."""
    rel = [.4 if c == " " else glifo(c, 100, 900)[0] for c in p]
    liv = W - vao * (len(p) - 1) - janR
    tot = sum(r for i, r in enumerate(rel) if i != jan)
    return [janR if i == jan else r / tot * liv for i, r in enumerate(rel)]


def palavra_com_descida(T, p, jan, tipo, cx, hA, vaoj, traco, tracoR, trecos_nome, janR, janA, linha, solta, trechos, tinta, fundo, vao=2, raio=.55, Hn=None):
    """Tela estreita: o nome encolhe para uma linha inteira, sempre legível, e a janela desce da letra e abre
    na largura toda. linha(t, i, n) -> 0 (nome alto) a 1 (nome em linha); solta(t) -> 0 a 1 é a janela. Devolve (fundos, traços, dentro)."""
    x, y, W, H = cx
    Hn = Hn or H
    assert p[jan] == tipo, f"{p}: a letra {jan} é {p[jan]}, não {tipo}"
    lR, lA = larguras(p, jan, janR, W, vao), larguras(p, jan, janA, W, vao)
    N = len(p)

    def cols(t):
        k = min(1.03, max(0, linha(t, jan, N)))
        out, xx = [], x
        for a, b in zip(lR, lA):
            w = mistura(a, b, k)
            out.append((xx, w))
            xx += w + vao
        return out, k

    def no_nome(t):
        cs, k = cols(t)
        s = mistura(tracoR, trecos_nome, k)
        h = mistura(Hn, hA, k)
        return cs[jan][0], cs[jan][1], h, s, min(s, h * .27)

    def filha(t):
        k = min(1.03, max(0, solta(t)))
        ox, ow, _h, s, sy = no_nome(t)
        o = (ox, y, ow, _h)
        b = descida(o, (x, y + hA + vaoj, W, H - hA - vaoj), k)
        tr = mistura(s, traco, k)
        return b, tr, mistura(1, raio, k)

    def desenho_filha(parte):
        def f(t):
            b, tr, r = filha(t)
            return janela(tipo, b[0], b[1], b[2], b[3], tr, min(tr, b[3] * .3), r)[parte]
        return f

    def letras(t):
        cs, _k = cols(t)
        d = []
        for i, ch in enumerate(p):
            if ch != " " and i != jan:
                d += letra(ch, cs[i][0], y, cs[i][1], mistura(Hn, hA, min(1.03, max(0, linha(t, i, N)))), 900)
        jx, jw, h, sx, sy = no_nome(t)
        return d + janela(tipo, jx, y, jw, h, sx, sy, 1)[0]

    def vazio_nome(t):
        jx, jw, h, sx, sy = no_nome(t)
        return janela(tipo, jx, y, jw, h, sx, sy, 1)[1]

    def dentro(t):
        b, tr, _r = filha(t)
        return miolo(tipo, *b, tr, min(tr, b[3] * .3))
    st = dict(stroke=fundo, stroke_width=1)
    return (T.desenho(vazio_nome, trechos, fill=fundo, **st), T.desenho(letras, trechos, fill=tinta),
            T.desenho(desenho_filha(1), trechos, fill=fundo, **st) + T.desenho(desenho_filha(0), trechos, fill=tinta), dentro, desenho_filha(1))
