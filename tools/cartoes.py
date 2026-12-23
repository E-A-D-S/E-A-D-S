"""Cartões dos projetos: o nome é a moldura. Uma letra do nome é a janela, e dentro dela o projeto funciona."""
from motor import *
from cores import *

S, C0, C1, R0, R = 6.2, 6.6, 7.6, 8.5, 9.6  # a cena sai; o nome fecha; lê-se o nome; abre de novo; a cena recomeça


class Cena:
    def __init__(self, dur, largo, dentro, lado):
        self.T, self.l, self.lado, self.dentro = Tempo(dur), largo, lado, dentro
        self.b = dentro(0)

    def q(self, x, y, w=0, h=0):
        b = self.b
        return b[0] + b[2] * x, b[1] + b[3] * y, b[2] * w, b[3] * h

    @property
    def meio(self):
        b, l = self.b, self.lado
        return b[0] + b[2] / 2 - l / 2, b[1] + b[3] / 2 - l / 2, l, l

    def vis(self, c, e, sai=None, dy=8):
        q = [(0, 1), (S, 1), (S + .25, 0), (R + e, 0), (R + e + .3, 1)]
        if sai:
            q += [(R + sai, 1), (R + sai + .2, 0), (R + sai + .8, 0)]
        return self.T.surge(c, q, [(0, "0 0"), (S + .25, "0 0"), (S + .26, f"0 {dy}", "l"), (R + e, f"0 {dy}"), (R + e + .5, "0 0")] if dy else None)

    def peca(self, box, e, cor, rx=0, de=None):
        de = de or self.meio
        qs = [(0, box), (S, box), (S + .4, self.meio), (S + .45, de, "l"), (R + e, de), (R + e + .7, box)]
        r = self.T.bloco(qs, pisca([(0, cor), (S + .2, PEDIDO), (R + e + .3, cor)]), rx=rx)
        return self.T.surge(r, [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (R + e - .02, 0), (R + e, 1, "l")])

    def mensageiro(self):
        ts = [C0 + (C1 - C0) * i / 8 for i in range(9)] + [R0 + (R - R0) * i / 8 for i in range(9)]
        l = self.lado

        def c(t):
            b = self.dentro(t)
            return b[0] + b[2] / 2 - l / 2, b[1] + b[3] / 2 - l / 2, l, l
        r = self.T.bloco([(0, self.meio), (S, self.meio)] + [(t, c(t), "l") for t in ts], PEDIDO)
        return self.T.surge(r, [(0, 0), (S + .38, 0), (S + .4, 1, "l"), (R + .1, 1), (R + .12, 0, "l")])

    def t(self, s, tam, x, y, cor, wdth=88, wght=700, a="i", nome="any", larg=None):
        if larg and nome == "any":
            wdth = cabe(s, larg, tam, wght, wmax=wdth)
        elif larg:
            while largura(s, tam, wdth, wght, nome) > larg:
                tam -= .5
        return cam(texto(s, tam, x, y, wdth, wght, a, nome), cor)


# ------------------------------------------------------------ cada projeto
def contador(c):
    q, T = c.q, c.T
    out = ""
    if c.l:
        fila, num, tam = q(.05, .40, .50, .24), q(.66, .30, .28, .44), 23
        rot = [("SQS segura os cliques", q(.05, .30)), ("Lambda grava em lote", q(.05, .82))]
        rn = ("DynamoDB soma", q(.66, .20))
    else:
        fila, num, tam = q(.08, .16, .84, .15), q(.08, .56, .84, .36), 15.5
        rot = [("SQS segura", q(.08, .11)), ("Lambda grava em lote", q(.08, .405))]
        rn = ("DynamoDB soma", q(.08, .515))
    out += c.peca(fila, 0, "#23401A")
    for i, (s, p) in enumerate(rot):
        out += c.vis(c.t(s, tam, p[0], p[1], VERDE if i == 0 else CAL, 92, 650, larg=c.b[2] * (.55 if c.l else .86)), .3 + i * .25)
    out += c.vis(c.t(rn[0], tam, rn[1][0], rn[1][1], CAL, 92, 650, larg=c.b[2] * (.30 if c.l else .86)), .6)
    k, m = 6, fila[3] * .46
    passo = fila[2] / k
    # três levas de seis cliques; as duas primeiras são gravadas de uma vez só
    levas = [(1.0, 2.6), (3.2, 4.8), (5.4, None)]
    for i in range(k):
        casa = (fila[0] + passo * (k - 1 - i) + (passo - m) / 2, fila[1] + (fila[3] - m) / 2, m, m)
        fora = (fila[0] - m * .2, casa[1], m, m)
        if c.l:
            alvo = (num[0] - m, num[1] + num[3] / 2 - m / 2, m, m)
        else:
            alvo = (num[0] + num[2] / 2 - m / 2, num[1], m, m)
        qs, op = [(0, casa), (S, casa), (S + .3, casa)], [(0, 1), (S, 1), (S + .2, 0)]
        for a, z in levas:
            e = R + a + i * .14
            qs += [(e, fora, "l"), (e + .4, casa, "o")]
            op += [(e, 0), (e + .1, 1)]
            if z:
                g = R + z + i * .03
                qs += [(g, casa), (g + .4, alvo, "i")]
                op += [(g + .34, 1), (g + .4, 0)]
        out += T.surge(T.bloco(qs, VERDE), op)
    ops = {"00": [(0, 0), (R + .7, 0), (R + 1, 1), (R + 3.05, 1), (R + 3.1, 0, "l")],
           "06": [(0, 0), (R + 3.05, 0), (R + 3.1, 1, "l"), (R + 5.25, 1), (R + 5.3, 0, "l")],
           "12": [(0, 1), (S, 1), (S + .25, 0), (R + 5.25, 0), (R + 5.3, 1, "l")]}
    for s, o in ops.items():
        d = escreve([z for i, ch in enumerate(s) for z in letra(ch, num[0] + num[2] / 2 * i, num[1], num[2] / 2 - 4, num[3], 850)])
        out += T.surge(cam(d, VERDE), o)
    return out


def poupa(c):
    q, T = c.q, c.T
    cor, papel = "#1B3442", "#E8E7E3"
    out = ""
    pal = ["gastei", "45", "no mercado", "ontem"]
    tam, wd = (32, 88) if c.l else (17, 76)
    pad, esp = tam * .32, tam * .16
    alt = tam * 1.45
    lin = [(0, 1, 2, 3)] if c.l else [(0, 1), (2, 3)]
    y = q(0, .09)[1] if c.l else q(0, .06)[1]
    cx = {}
    for ln in lin:
        x = q(.05 if c.l else .08, 0)[0]
        for i in ln:
            w = largura(pal[i], tam, wd, 700) + 2 * pad
            cx[i] = (x, y, w, alt)
            x += w + esp
        y += alt + esp
    for i in range(4):
        out += c.peca(cx[i], i * .07, PEDIDO)
    out += c.vis("".join(cam(texto(pal[i], tam, cx[i][0] + pad, cx[i][1] + alt / 2 + tam * .32, wd, 700), TINTA) for i in range(4)), .75, dy=0)
    dados = [("valor", "R$ 45", 1), ("categoria", "Alimentação", 2), ("data", "ontem", 3)]
    if c.l:
        cols = [q(.05, .40, .22, .30), q(.29, .40, .38, .30), q(.69, .40, .26, .30)]
    else:
        cols = [q(.08, .355 + i * .135, .84, .115) for i in range(3)]
    for i, ((r, v, de), b) in enumerate(zip(dados, cols)):
        out += c.peca(b, 1.5 + i * .35, cor, de=cx[de])
        if c.l:
            tx = c.t(r, 19, b[0] + 14, b[1] + 25, "#A9BDC6", 95, 600) + c.t(v, 31, b[0] + 14, b[1] + b[3] - 13, papel, 90, 750, larg=b[2] - 24)
        else:
            tx = c.t(r, 13, b[0] + 7, b[1] + b[3] / 2 + 4.4, "#A9BDC6", 80, 600) + c.t(v, 15, b[0] + b[2] - 7, b[1] + b[3] / 2 + 5, papel, 80, 750, "f")
        out += c.vis(tx, 2.05 + i * .35, dy=0)
    if c.l:
        out += c.vis(c.t("Anotei. Alimentação, ontem.", 35, *q(.05, .90)[:2], cor, 0, 460, nome="serif"), 3.4)
    else:
        out += c.vis(c.t("Anotei.", 20, *q(.08, .865)[:2], cor, 0, 480, nome="serif") + c.t("Alimentação, ontem.", 20, *q(.08, .945)[:2], cor, 0, 480, nome="serif", larg=c.b[2] * .84), 3.4)
    return out


def cachorro(x, y, k):
    """O dog simples do cardápio, em traço chapado."""
    def g(d, cor, **a):
        return cam(d, cor, **a)
    return (f'<g transform="translate({n(x)} {n(y)}) scale({n(k, 3)}) rotate(-14)">' +
            ret(-62, 2, 124, 34, "#D98E3F", 17) + ret(-70, -9, 140, 22, "#C8452B", 11) + ret(-62, -26, 124, 24, "#F0B15C", 12) +
            '<path d="M-54 -2q9 -11 18 0t18 0t18 0t18 0t18 0t18 0" fill="none" stroke="#FFD84A" stroke-width="5" stroke-linecap="round"/>' +
            "".join(ret(-46 + i * 19, -30 - (i % 3) * 3, 26, 5, "#FFE08A", 2, transform=f"rotate({(-1) ** i * 24} {-33 + i * 19} -27)") for i in range(5)) + "</g>")


def pedix(c):
    q, T = c.q, c.T
    am, esc, cin = "#FFC90E", "#0C0B08", "#CFC8B4"
    out = ""
    if c.l:
        card, botao = q(.04, .09, .35, .82), None
        out += c.peca(card, 0, esc, rx=10)
        f = cachorro(card[0] + card[2] / 2, card[1] + 50, .92)
        out += c.vis(f, .5)
        out += c.vis(c.t("DOG SIMPLES", 30, card[0] + 16, card[1] + 118, CAL, nome="bebas"), .65)
        out += c.vis(c.t("R$ 18,00", 34, card[0] + 16, card[1] + 162, am, nome="bebas"), .75)
        botao = (card[0] + card[2] - 117, card[1] + 134, 102, 36)
        cols = [q(.43 + i * .185, .27, .165, .64) for i in range(3)]
        rt = 19
    else:
        card = q(.07, .05, .86, .47)
        out += c.peca(card, 0, esc, rx=7)
        out += c.vis(cachorro(card[0] + card[2] / 2, card[1] + 30, .55), .5)
        out += c.vis(c.t("DOG SIMPLES", 19, card[0] + 9, card[1] + 73, CAL, nome="bebas"), .65)
        out += c.vis(c.t("R$ 18,00", 22, card[0] + 9, card[1] + 97, am, nome="bebas"), .75)
        botao = (card[0] + card[2] - 78, card[1] + 78, 70, 23)
        cols = [q(.07 + i * .295, .68, .27, .27) for i in range(3)]
        rt = 13
    b2 = tuple(v + d for v, d in zip(botao, (4, 3, -8, -6)))
    a = R + 2.0
    out += c.vis(T.bloco([(0, botao), (a, botao), (a + .12, b2, "o"), (a + .4, botao, "o")], am, rx=n(botao[3] / 2)) +
                 cam(texto("Adicionar", 18 if c.l else 12.5, botao[0] + botao[2] / 2, botao[1] + botao[3] / 2 + (6 if c.l else 4.3), 88, 750, "m"), "#0A0A0A"), .85)
    out += c.vis(c.t("Painel do dono", 25 if c.l else 15, cols[0][0], cols[0][1] - (17 if c.l else 9), CAL, 92, 700), 1.0)
    nomes = ["Em produção", "Pronto", "Finalizado"]
    fic = (cols[0][2] - (20 if c.l else 10), 40 if c.l else 17)
    for i, (r, b) in enumerate(zip(nomes, cols)):
        out += c.vis(ret(*b, esc, 8 if c.l else 5) + c.t(r, rt, b[0] + b[2] / 2, b[1] + (27 if c.l else 15), cin, 88, 650, "m", larg=b[2] - (10 if c.l else 4)), 1.05 + i * .1)

    def ficha(i):
        b = cols[i]
        return (b[0] + (b[2] - fic[0]) / 2, b[1] + (42 if c.l else 24), *fic)
    s0 = (botao[0] + botao[2] / 2 - 9, botao[1] + botao[3] / 2 - 9, 18, 18)
    qs = [(0, ficha(2)), (S, ficha(2)), (S + .4, c.meio), (S + .45, s0, "l"), (a + .15, s0), (a + .9, ficha(0)),
          (a + 2.1, ficha(0)), (a + 2.7, ficha(1)), (a + 3.8, ficha(1)), (a + 4.4, ficha(2))]
    out += T.surge(T.bloco(qs, PEDIDO, rx=3), [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (a + .15, 0), (a + .2, 1, "l")])
    # a etiqueta do pedido viaja junto com ele
    ps = [(t, f"{n(b[0] - ficha(2)[0])} {n(b[1] - ficha(2)[1])}") for t, b in ((0, ficha(2)), (S + .5, ficha(2)), (S + .6, ficha(0)), (a + 2.1, ficha(0)), (a + 2.7, ficha(1)), (a + 3.8, ficha(1)), (a + 4.4, ficha(2)))]
    f = ficha(2)
    tr = T.anima("transform", ps, "io", "animateTransform", ' type="translate"')
    rot = cam(texto("1 dog", 19 if c.l else 11.5, f[0] + f[2] / 2, f[1] + f[3] / 2 + (7 if c.l else 4), 80, 750, "m"), TINTA)
    out += T.surge(f"<g>{tr}{rot}</g>", [(0, 1), (S, 1), (S + .15, 0), (a + .85, 0), (a + 1.1, 1)])
    return out


def jobmatch(c):
    q, T = c.q, c.T
    cor, verde = "#16252C", "#1F7A5C"
    itens = ["experiências", "formação", "competências", "cursos", "certificações", "idiomas", "projetos"]
    out = ""
    if c.l:
        tit, tam = [("Entenda seu perfil.", 33, q(.05, .19))], 20
        casas = [q(.05 + (i % 3) * .305, .29 + (i // 3) * .225, .285, .185) for i in range(6)] + [q(.05, .29 + 2 * .225, .895, .185)]
    else:
        tit, tam = [("Entenda", 21, q(.08, .115)), ("seu perfil.", 21, q(.08, .195))], 14
        casas = [q(.08, .235 + i * .103, .84, .088) for i in range(7)]
    solto = [(.10, .50, -1), (.55, .16, 1), (.62, .66, -1), (.08, .16, 1), (.36, .80, 1), (.70, .40, -1), (.30, .36, 1)]
    for s, tm, p in tit:
        out += c.vis(c.t(s, tm, p[0], p[1], cor, 0, 700, nome="serif", larg=c.b[2] * .86), 1.7)
    for i, (nm, b) in enumerate(zip(itens, casas)):
        w0 = largura(nm, tam, 88, 650) + tam * 1.2
        w0 = min(w0, c.b[2] * .7)
        sx, sy, _ = solto[i]
        p0 = q(sx * (1 if c.l else .55), sy)
        s0 = (min(p0[0], c.b[0] + c.b[2] - w0 - 6), p0[1], w0, b[3])
        e = i * .06
        qs = [(0, b), (S, b), (S + .4, c.meio), (R + e, c.meio), (R + e + .6, s0, "o"), (R + 1.5 + e, s0), (R + 2.2 + e, b)]
        op = [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (R + e - .02, 0), (R + e, 1, "l")]
        fim = cor if i < 6 else verde
        out += T.surge(T.bloco(qs, pisca([(0, fim), (S + .2, PEDIDO), (R + 1.8 + e, fim)]), rx=3), op)
        tx, ty = b[0] + tam * .6, b[1] + b[3] / 2 + tam * .33
        dx, dy = s0[0] - b[0], s0[1] - b[1]
        tr = T.anima("transform", [(0, "0 0"), (S + .4, "0 0"), (S + .41, f"{n(dx)} {n(dy)}", "l"), (R + 1.5 + e, f"{n(dx)} {n(dy)}"), (R + 2.2 + e, "0 0")], "io", "animateTransform", ' type="translate"')
        d = texto(nm, tam, tx, ty, cabe(nm, min(b[2], w0) - tam, tam, 650, wmax=88), 650)
        cl = "".join(T.anima("fill", pisca([(0, "#F1F6F4"), (S + .2, TINTA), (R + 1.8 + e, "#F1F6F4")])))
        out += T.surge(f'<g>{tr}<path d="{d}" fill="#F1F6F4">{cl}</path></g>', [(0, 1), (S, 1), (S + .15, 0), (R + e + .45, 0), (R + e + .7, 1)])
    return out


def poltrona(x, y, k, cor, som):
    return (f'<g transform="translate({n(x)} {n(y)}) scale({n(k, 3)})">' + '<path d="M-30 34l-5 24M30 34l5 24M-18 34v22M18 34v22" stroke="#3A2A1C" stroke-width="4" stroke-linecap="round"/>' +
            ret(-32, -36, 64, 36, cor, 9) + ret(-12, -4, 24, 16, "#3A2A1C") + ret(-38, 10, 76, 26, cor, 11) + ret(-38, 26, 76, 10, som, 5) + "</g>")


def clinica(c):
    """A tarde da clínica: a luz atravessa a sala das 13h às 22h e o abajur acende."""
    q, T = c.q, c.T
    x, y, w, h = c.b
    barra, chao = y + h * .47, y + h * .80
    out = ret(x - 40, y - 5, w + 80, h + 10, "#F3EBDD") + ret(x - 40, barra, w + 80, h, "#27508F") + ret(x - 40, chao, w + 80, h, "#8A5A35")
    for i in range(5):
        out += ret(x - 40, chao + (i + 1) * h * .045, w + 80, 1.5, "#6F4526")
    A, B = R + .5, R + 6.6
    # sol: um paralelogramo de janela que anda, estica e some
    lw = w * (.20 if c.l else .42)

    def sol(px, k, fy):
        a, b_ = y + h * fy, chao + h * .1
        return f"M{n(px)} {n(a)}L{n(px + lw * k)} {n(a)}L{n(px + lw * k * 1.7 + h * .5)} {n(b_)}L{n(px + lw * .7 + h * .5)} {n(b_)}Z"
    pts = [(0, sol(x + w * .60, 1.5, .3)), (R, sol(x - w * .22, .8, .02)), (A, sol(x - w * .15, .8, .02)), (B - 1.6, sol(x + w * .62, 1.5, .3))]
    out += f'<path d="{pts[0][1]}" fill="#FFF3C9" opacity="0">{T.anima("d", pts)}{T.anima("opacity", [(0, 0), (R, .85), (B - 2.6, .85), (B - 1.5, 0)])}{T.anima("fill", [(0, "#FFF3C9"), (B - 4, "#FFF3C9"), (B - 2.2, "#FFB35C")])}</path>'
    k = h / (205 if c.l else 175)
    # planta, poltronas e abajur
    if c.l:
        px, am, lp, az = x + w * .10, x + w * .60, x + w * .76, x + w * .33
    else:
        px, am, lp, az = x + w * .02, x + w * .36, x + w * .78, None
    base = chao + h * .02
    ab = [(0, 1), (R - .2, 1), (R - .1, 0, "l"), (B - .5, 0), (B - .2, 1), (T.T, 1)]
    noite = T.surge(ret(x - 40, y - 5, w + 80, h + 10, "#0E1730"), [(0, .8), (R - .2, .8), (R - .1, 0, "l"), (A + 3, 0), (B - .8, .8), (T.T, .8)])
    movel = ""
    if c.l:
        movel += cam(f"M{n(px - 16 * k)} {n(base - 4)}h{n(32 * k)}l{n(-5 * k)} {n(26 * k)}h{n(-22 * k)}z", "#C2562B")
        for a, l_ in ((-62, 46), (-30, 58), (0, 64), (32, 56), (62, 44)):
            movel += f'<ellipse cx="0" cy="{n(-l_ * k * .62)}" rx="{n(9 * k)}" ry="{n(l_ * k * .5)}" fill="#3E7D3A" transform="translate({n(px)} {n(base - 2)}) rotate({a})"/>'
        movel += poltrona(az, base - 34 * k, k, "#7E9BD0", "#5F7DB6")
    movel += poltrona(am, base - 34 * k, k, "#F5B324", "#C98A12")
    movel += ret(lp - 2, y + h * .34, 4, base - y - h * .34 + 20 * k, "#1D1B1A") + ret(lp - 17 * k, base + 18 * k, 34 * k, 5 * k, "#1D1B1A")
    cup = f"M{n(lp - 15 * k)} {n(y + h * .16)}h{n(30 * k)}l{n(12 * k)} {n(h * .19)}h{n(-54 * k)}z"
    movel += cam(cup, "#D9C3A0")
    cone = f"M{n(lp - 26 * k)} {n(y + h * .35)}h{n(52 * k)}L{n(lp + 105 * k)} {n(chao + h * .16)}H{n(lp - 105 * k)}Z"
    cima = f"M{n(lp - 14 * k)} {n(y + h * .16)}h{n(28 * k)}L{n(lp + 60 * k)} {n(y - 6)}H{n(lp - 60 * k)}Z"
    out += ('<linearGradient id="a" gradientUnits="userSpaceOnUse" x1="0" x2="0" ' + f'y1="{n(y + h * .3)}" y2="{n(chao + h * .16)}"><stop stop-color="#FFC35A" stop-opacity=".85"/><stop offset="1" stop-color="#FF9A3D" stop-opacity=".12"/></linearGradient>')
    luz = T.surge(cam(cone, "url(#a)") + cam(cima, "url(#a)", opacity=".6") + cam(cup, "#FFE7B0") +
                  (poltrona(am, base - 34 * k, k, "#F5B324", "#C98A12")), ab)
    out += movel + noite + luz
    # régua de horas: o horário real de atendimento
    hs = ["13h", "16h", "18h", "22h"]
    rt = 22 if c.l else 14.5
    rw, rh = (rt * 11.5, rt * 1.75) if c.l else (w * .84, rt * 1.8)
    rx_, ry_ = x + w * (.04 if c.l else .08), y + h * (.06 if c.l else .045)
    passo = rw / 4
    out2 = ret(rx_, ry_, rw, rh, "#101829", 5)
    te = [A - .3, A + 1.8, A + 3.6, B - .4]
    cs = [(rx_ + passo * i + 3, ry_ + 3, passo - 6, rh - 6) for i in range(4)]
    out2 += T.bloco([(0, cs[3]), (R - .2, cs[3]), (R - .1, cs[0], "l"), (te[1], cs[0]), (te[1] + .5, cs[1]), (te[2], cs[1]), (te[2] + .5, cs[2]), (te[3], cs[2]), (te[3] + .5, cs[3])], PEDIDO, rx=3)
    for i, s in enumerate(hs):
        out2 += cam(texto(s, rt, rx_ + passo * (i + .5), ry_ + rh / 2 + rt * .33, 85, 700, "m"), CAL)
    return out + out2


def api(c):
    q, T = c.q, c.T
    linhas = [("POST", "/api/v1/auth", "#49CC90", "entra e recebe o token"), ("GET", "/api/v1/person/{id}", "#61AFFE", "busca"),
              ("PUT", "/api/v1/person/{id}", "#FCA130", "altera"), ("DELETE", "/api/v1/person/{id}", "#F93E3E", "apaga")]
    out = ""
    hh = .205 if c.l else .20
    tam = 21 if c.l else 14.5
    # com token, as rotas trancadas abrem; a busca já é aberta
    for i, (m, r, cor, o) in enumerate(linhas):
        b = q(.03 if c.l else .06, .055 + i * .23 if c.l else .06 + i * .225, .94 if c.l else .88, hh)
        out += c.peca(b, i * .07, "#1D2A33")
        mw = 118 if c.l else 48
        ab = 2.4 + i * .3 if i >= 2 else .7
        tag = (b[0], b[1], mw, b[3])
        cq = [(0, cor), (R - .5, cor), (R - .45, "#5B6670" if i >= 2 else cor, "l"), (R + ab, "#5B6670" if i >= 2 else cor), (R + ab + .2, cor)]
        out += c.vis(T.bloco([(0, tag)], cq), .6 + i * .07, dy=0)
        if c.l:
            tx = c.t(m, tam, b[0] + mw / 2, b[1] + b[3] / 2 + tam * .34, "#0B1217", 85, 800, "m") + c.t(r, tam + 1, b[0] + mw + 16, b[1] + b[3] / 2 + tam * .34, CAL, 90, 600) + \
                c.t(o, tam - 1, b[0] + b[2] - 16, b[1] + b[3] / 2 + tam * .34, "#A8B6BF", 88, 550, "f")
        else:
            tx = c.t(m, 12.5, b[0] + mw / 2, b[1] + b[3] / 2 + 4.3, "#0B1217", 70, 800, "m", larg=mw - 6) + c.t(r.replace("/api/v1", ""), tam, b[0] + mw + 7, b[1] + b[3] / 2 + 4.8, CAL, 85, 650, larg=b[2] - mw - 12)
        out += c.vis(tx, .65 + i * .07, dy=0)
    # o pedido: entra, pega o token e passa pelas rotas
    m = 16 if c.l else 9
    fx = q(.60 if c.l else .90, 0)[0]
    ys = [q(0, (.055 + i * .23 if c.l else .06 + i * .225) + hh / 2)[1] - m / 2 for i in range(4)]
    px = [(0, (fx, ys[3], m, m)), (R + 1.0, (fx, ys[0] - 30, m, m)), (R + 1.5, (fx, ys[0], m, m), "o"), (R + 2.2, (fx, ys[0], m, m)), (R + 2.6, (fx, ys[1], m, m)), (R + 3.0, (fx, ys[1], m, m)),
          (R + 3.4, (fx, ys[2], m, m)), (R + 3.8, (fx, ys[2], m, m)), (R + 4.2, (fx, ys[3], m, m))]
    out += T.surge(T.bloco([(px[0][0], px[0][1]), (S, px[0][1]), (S + .3, px[1][1], "l")] + px[1:], PEDIDO), [(0, 1), (S, 1), (S + .2, 0), (R + 1.0, 0), (R + 1.3, 1)])
    return out


# arquivo: palavra, janela, tipo, cena, duração, cor do campo, letra, janela por dentro, lados (largo, estreito)
CARTOES = {
    "contador": dict(p="CONTADOR", j=1, tipo="O", cena=contador, T=18, campo=MATA, tinta=VERDE, fundo=TINTA, nar=(46, 16.5)),
    "poupa": dict(p="POUPA", j=1, tipo="O", cena=poupa, T=17, campo="#D9D8D2", tinta="#1B3442", fundo="#F4F3EF", nar=(48, 18.5)),
    "pedix": dict(p="PEDIX", j=2, tipo="D", cena=pedix, T=18.5, campo="#FFC90E", tinta="#0A0A0A", fundo="#2B2614", nar=(48, 18.5)),
    "clinica": dict(p="ESCOLA", j=3, tipo="O", cena=clinica, T=19, campo="#1E3F75", tinta="#F3EBDD", fundo="#F3EBDD", nar=(46, 17), cima="CLÍNICA", recorta=True),
    "jobmatch": dict(p="JOBMATCH", j=1, tipo="O", cena=jobmatch, T=17.5, campo="#CFE3DA", tinta="#16252C", fundo="#F6FAF8", nar=(43, 15)),
    "api": dict(p="API", j=1, tipo="P", cena=api, T=18, campo=TINTA, tinta=CAL, fundo="#0B1217", nar=(56, 26), perna="DE VIAGENS"),
}


def cartao(k, largo, titulo):
    d = CARTOES[k]
    W, H, mx = (1000, 320, 26) if largo else (320, 280, 10)
    if d.get("cima"):
        H += 80 if largo else 40
    topo, alt = mx, H - 2 * mx
    corpo = ret(0, 0, W, H, d["campo"])
    if d.get("cima"):
        a = 58 if largo else 36
        esp = 14 if largo else 9
        pal = d["cima"]
        tot = sum(glifo(ch, 150 if largo else 120, 900)[0] for ch in pal)
        ac = 16 if largo else 9
        xx, cm = mx, []
        for ch in pal:
            wl = glifo(ch, 150 if largo else 120, 900)[0] / tot * (W - 2 * mx - (len(pal) - 1) * (5 if largo else 2))
            cm += letra(ch, xx, topo + ac, wl, a, 900)
            xx += wl + (5 if largo else 2)
        corpo += cam(escreve(cm), d["tinta"])
        topo += a + ac + esp
        alt -= a + ac + esp
    T = Tempo(d["T"])

    def aberto(t, i, n_):
        at = abs(i - d["j"]) * .05
        if t < C0:
            return 1
        if t < R0:
            return 1 - elastica((t - C0 - at) / (C1 - C0 - .3), .03)
        return elastica((t - R0 - at) / (R - R0 - .3), .02)
    pal = d["p"]
    m = largo
    janR = {"contador": 150, "poupa": 210, "pedix": 190, "clinica": 200, "jobmatch": 140, "api": 330}[k] * (1 if m else .31)
    f, l, dentro, vazio = palavra(T, pal, d["j"], d["tipo"], (mx, topo, W - 2 * mx, alt), janR, d["nar"][0 if m else 1], 17 if m else 7,
                                  42 if m else 15, aberto, [(C0, C1), (R0, R)], d["tinta"], d["fundo"], vao=5 if m else 2, raio=.62 if m else .5)
    c = Cena(d["T"], largo, dentro, 40 if m else 16)
    c.T = T
    cena = d["cena"](c)
    if d.get("recorta"):
        cp = T.desenho(vazio, [(C0, C1), (R0, R)])
        cena = f'<clipPath id="j">{cp}</clipPath><g clip-path="url(#j)">{cena}</g>'
        corpo += f + cena + l
    else:
        corpo += f + l + cena + c.mensageiro()
    if d.get("perna"):
        s = d["perna"]
        px = dentro(0)
        ph = alt * .24
        x0 = px[0] + (24 if m else 9)
        w0 = px[0] + px[2] - x0
        tm = (ph - (12 if m else 9)) / CAP
        while largura(s, tm, 50, 900) > w0:
            tm -= .5
        corpo += T.surge(cam(texto(s, tm, x0, topo + alt, cabe(s, w0, tm, 900, wmax=150), 900), d["tinta"]), [(0, 1), (C0, 1), (C0 + .3, 0), (R0 + .5, 0), (R0 + .9, 1)])
    return svg(W, H, corpo, titulo)


def gera(pasta, titulos=None):
    for k in CARTOES:
        t = (titulos or {}).get(k, k)
        (pasta / f"{k}.svg").write_text(cartao(k, True, t))
        (pasta / f"{k}-estreito.svg").write_text(cartao(k, False, t))
