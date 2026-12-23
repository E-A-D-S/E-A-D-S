"""Cartões dos projetos: uma letra do nome é a janela, e dentro dela o projeto funciona.

Tela larga: as letras cedem espaço para os lados. Tela estreita: o nome vira uma linha inteira em cima e a
janela desce da letra. Todo número, rota e frase que aparece aqui tem a fonte anotada em dados.py.
"""
from motor import *
from cores import *


class Cena:
    """Relógio de um cartão. Começa pronta; em S a cena sai, o nome toma o cartão por 2 s e em R ela recomeça."""

    def __init__(self, S, cena, largo):
        self.S, self.C0, self.C1 = S, S + .4, S + 1.4
        self.R0, self.R = S + 3.3, S + 4.3
        self.T, self.l = Tempo(self.R + cena + max(.6, 4.5 - S)), largo

    def monta(self, dentro, lado):
        self.dentro, self.lado, self.b = dentro, lado, dentro(0)

    def q(self, x, y, w=0, h=0):
        b = self.b
        return b[0] + b[2] * x, b[1] + b[3] * y, b[2] * w, b[3] * h

    def centro(self, t):
        b = self.dentro(t)
        l = min(self.lado, .68 * b[2], .68 * b[3])
        return b[0] + b[2] / 2 - l / 2, b[1] + b[3] / 2 - l / 2, l, l

    @property
    def meio(self):
        return self.centro(0)

    def vis(self, c, e, fim=None, dy=8):
        """Aparece em R+e. Sem 'fim', fica até a próxima saída e já está lá no primeiro quadro."""
        S, R = self.S, self.R
        if fim:
            q = [(0, 0), (R + e, 0), (R + e + .3, 1), (R + fim, 1), (R + fim + .2, 0)]
            d = [(0, f"0 {dy}"), (R + e, f"0 {dy}"), (R + e + .5, "0 0")]
        else:
            q = [(0, 1), (S, 1), (S + .25, 0), (R + e, 0), (R + e + .3, 1)]
            d = [(0, "0 0"), (S + .25, "0 0"), (S + .26, f"0 {dy}", "l"), (R + e, f"0 {dy}"), (R + e + .5, "0 0")]
        return self.T.surge(c, q, d if dy else None)

    def peca(self, box, e, cor, rx=0, de=None, fim=None):
        """Bloco que nasce do pedido, vira parte da tela e volta a ser pedido."""
        S, R, de = self.S, self.R, de or self.meio
        if fim:
            qs = [(0, de), (R + e, de), (R + e + .6, box), (R + fim, box), (R + fim + .35, self.meio)]
            r = self.T.bloco(qs, pisca([(0, PEDIDO), (R + e + .28, cor), (R + fim + .15, PEDIDO)]), rx=rx)
            return self.T.surge(r, [(0, 0), (R + e - .02, 0), (R + e, 1, "l"), (R + fim + .34, 1), (R + fim + .36, 0, "l")])
        qs = [(0, box), (S, box), (S + .4, self.meio), (S + .45, de, "l"), (R + e, de), (R + e + .6, box)]
        r = self.T.bloco(qs, pisca([(0, cor), (S + .2, PEDIDO), (R + e + .28, cor)]), rx=rx)
        return self.T.surge(r, [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (R + e - .02, 0), (R + e, 1, "l")])

    def mensageiro(self, ate=.1):
        S, R = self.S, self.R
        ts = [self.C0 + (self.C1 - self.C0) * i / 8 for i in range(9)] + [self.R0 + (R - self.R0) * i / 8 for i in range(9)]
        r = self.T.bloco([(0, self.meio), (S, self.meio)] + [(t, self.centro(t), "l") for t in ts], PEDIDO)
        return self.T.surge(r, [(0, 0), (S + .38, 0), (S + .4, 1, "l"), (R + ate, 1), (R + ate + .02, 0, "l")])

    def t(self, s, tam, x, y, cor, wdth=88, wght=700, a="i", nome="any", larg=None):
        if larg and nome == "any":
            wdth = cabe(s, larg, tam, wght, wmax=wdth)
        while larg and largura(s, tam, wdth, wght, nome) > larg:
            tam -= .5
        return cam(texto(s, tam, x, y, wdth, wght, a, nome), cor)


# ------------------------------------------------------------ cada projeto
def contador(c):
    """Cliques entram na fila; a Lambda pega o lote, se alarga para trabalhar, e o total sobe de uma vez."""
    q, T, S, R = c.q, c.T, c.S, c.R
    if c.l:
        fila, lam, num, tam = q(.045, .40, .40, .26), q(.485, .40, .15, .26), q(.70, .32, .26, .46), 22
        gordo = q(.465, .30, .19, .46)
        rot = [("SQS segura os cliques", fila[0], q(0, .30)[1], VERDE, c.b[2] * .40), ("grava em lote", lam[0] + lam[2] / 2, q(0, .88)[1], CAL, c.b[2] * .22),
               ("DynamoDB soma", num[0], q(0, .22)[1], CAL, c.b[2] * .27)]
        tl = 21
    else:
        fila, lam, num, tam = q(.06, .17, .88, .19), q(.06, .57, .36, .28), q(.52, .52, .42, .40), 15.5
        gordo = q(.045, .52, .39, .38)
        rot = [("SQS segura os cliques", fila[0], q(0, .125)[1], VERDE, c.b[2] * .86), ("grava em lote", lam[0] + lam[2] / 2, q(0, .475)[1], CAL, c.b[2] * .40),
               ("DynamoDB soma", num[0], q(0, .475)[1], CAL, c.b[2] * .42)]
        tl = 16
    k, m = 6, fila[3] * .44
    passo = fila[2] / k
    levas = [(.9, 2.3), (3.1, 4.5), (5.3, None)]
    out = c.peca(fila, 0, "#23401A")
    trab = [(0, lam), (S, lam), (S + .4, c.meio), (S + .45, c.meio, "l"), (R + .1, c.meio), (R + .7, lam)]
    for _a, z in levas[:2]:
        trab += [(R + z + .1, lam), (R + z + .4, gordo, "o"), (R + z + .75, gordo), (R + z + 1.05, lam)]
    out += T.surge(T.bloco(trab, pisca([(0, VERDE), (S + .2, PEDIDO), (R + .4, VERDE)])), [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (R + .08, 0), (R + .1, 1, "l")])
    for i, (s, x, y, cor, lg) in enumerate(rot):
        out += c.vis(c.t(s, tam, x, y, cor, 92, 650, "m" if i == 1 else "i", larg=lg), .3 + i * .2)
    lb = c.t("Lambda", tl, lam[0] + lam[2] / 2, lam[1] + lam[3] / 2 + tl * .34, TINTA, 88, 780, "m", larg=lam[2] - 8)
    for i in range(k):  # seis cliques por leva; as duas primeiras já foram gravadas
        casa = (fila[0] + passo * (k - 1 - i) + (passo - m) / 2, fila[1] + (fila[3] - m) / 2, m, m)
        fora = (fila[0], casa[1], m, m)
        alvo = (lam[0] + lam[2] / 2 - m / 2, lam[1] + lam[3] / 2 - m / 2, m, m)
        qs, op = [(0, casa), (S + .3, casa)], [(0, 1), (S, 1), (S + .2, 0)]
        for a, z in levas:
            e = R + a + i * .13
            qs += [(e, fora, "l"), (e + .4, casa, "o")]
            op += [(e, 0), (e + .1, 1)]
            if z:
                g = R + z + i * .02
                qs += [(g, casa), (g + .32, alvo, "i")]
                op += [(g + .26, 1), (g + .32, 0)]
        out += T.surge(T.bloco(qs, VERDE), op)
    out += c.vis(lb, .75, dy=0)
    v1, v2 = [R + z + 1.0 for _a, z in levas[:2]]
    for s, o in (("00", [(0, 0), (R + .7, 0), (R + 1, 1), (v1, 1), (v1 + .03, 0, "l")]), ("06", [(0, 0), (v1, 0), (v1 + .03, 1, "l"), (v2, 1), (v2 + .03, 0, "l")]),
                 ("12", [(0, 1), (S, 1), (S + .25, 0), (v2, 0), (v2 + .03, 1, "l")])):
        d = [z for i, ch in enumerate(s) for z in letra(ch, num[0] + num[2] / 2 * i, num[1], num[2] / 2 - 4, num[3], 850)]
        out += T.surge(cam(escreve(d), VERDE), o)
    return out


def poupa(c):
    """Duas frases do jeito que se fala. Cada palavra vai para o seu lugar: valor, categoria e data."""
    q = c.q
    cor, papel = "#1B3442", "#E8E7E3"
    larg = c.b[2]

    def ato(pal, vals, resp, ini, fim):
        tam, wd = (32, 88) if c.l else (17.5, 84)
        soma = lambda w: sum(largura(p, tam, w, 700) for p in pal) + len(pal) * 2 * tam * .3 + (len(pal) - 1) * tam * .16
        while soma(wd) > larg * .88:
            wd -= 2
        pad, esp, alt = tam * .3, tam * .16, tam * 1.5
        x, y = q(.05 if c.l else .06, .085)[:2]
        cx = []
        for p in pal:
            w = largura(p, tam, wd, 700) + 2 * pad
            cx.append((x, y, w, alt))
            x += w + esp
        o = "".join(c.peca(b, ini + i * .06, PEDIDO, fim=fim) for i, b in enumerate(cx))
        falas = c.vis("".join(cam(texto(p, tam, b[0] + pad, b[1] + alt / 2 + tam * .32, wd, 700), TINTA) for p, b in zip(pal, cx)), ini + .6, fim=fim, dy=0)
        cols = [q(.05, .40, .22, .30), q(.29, .40, .38, .30), q(.69, .40, .26, .30)] if c.l else [q(.06, .385, .23, .30), q(.315, .385, .38, .30), q(.72, .385, .22, .30)]
        tr, tv, m = (19, 31, 14) if c.l else (12.5, 18, 7)
        for i, (r, (v, de), b) in enumerate(zip(("valor", "categoria", "data"), vals, cols)):
            o += c.peca(b, ini + 1.25 + i * .3, cor, de=cx[de], fim=fim)
            o += c.vis(c.t(r, tr, b[0] + m, b[1] + b[3] * .36, "#A9BDC6", 95, 600, larg=b[2] - 1.5 * m) + c.t(v, tv, b[0] + m, b[1] + b[3] * .80, papel, 90, 750, larg=b[2] - 1.7 * m), ini + 1.75 + i * .3, fim=fim, dy=0)
        return o + falas + c.vis(c.t(resp, 35 if c.l else 19.5, *q(.05 if c.l else .06, .90)[:2], cor, 0, 460, nome="serif", larg=larg * .88), ini + 2.75, fim=fim)
    return ato(["uber", "18", "ontem"], [("R$ 18", 1), ("Transporte", 0), ("ontem", 2)], "Anotei. Transporte, ontem.", 0, 4.6) + \
        ato(["gastei", "45", "no mercado", "ontem"], [("R$ 45", 1), ("Alimentação", 2), ("ontem", 3)], "Anotei. Alimentação, ontem.", 5.0, None)


def cachorro(x, y, k):
    """O dog simples do cardápio, em traço chapado."""
    def g(d, cor, **a):
        return cam(d, cor, **a)
    return (f'<g transform="translate({n(x)} {n(y)}) scale({n(k, 3)}) rotate(-14)">' +
            ret(-62, 2, 124, 34, "#D98E3F", 17) + ret(-70, -9, 140, 22, "#C8452B", 11) + ret(-62, -26, 124, 24, "#F0B15C", 12) +
            '<path d="M-54 -2q9 -11 18 0t18 0t18 0t18 0t18 0t18 0" fill="none" stroke="#FFD84A" stroke-width="5" stroke-linecap="round"/>' +
            "".join(ret(-46 + i * 19, -30 - (i % 3) * 3, 26, 5, "#FFE08A", 2, transform=f"rotate({(-1) ** i * 24} {-33 + i * 19} -27)") for i in range(5)) + "</g>")


def pedix(c):
    """Dois pedidos: cada toque em Adicionar vira uma ficha, que anda pelas colunas do quadro de pedidos."""
    q, T, S, R = c.q, c.T, c.S, c.R
    am, esc, cin = "#FFC90E", "#0C0B08", "#CFC8B4"
    if c.l:
        card = q(.04, .09, .35, .82)
        dog, kd = (card[0] + card[2] / 2, card[1] + 50), .92
        y1, y2, t1, t2, mx = card[1] + 118, card[1] + 162, 30, 34, 16
        botao = (card[0] + card[2] - 117, card[1] + 134, 102, 36)
        cols = [q(.43 + i * .185, .27, .165, .64) for i in range(3)]
        rt, tt, ft = 19, (cols[0][0], cols[0][1] - 15, 34), 21
    else:
        card = q(.045, .07, .43, .86)
        dog, kd = (card[0] + card[2] / 2, card[1] + 37), .66
        y1, y2, t1, t2, mx = card[1] + 92, card[1] + 118, 21, 25, 11
        botao = (card[0] + mx, card[1] + 134, card[2] - 2 * mx, 32)
        cols = [q(.515, .235 + i * .235, .44, .21) for i in range(3)]
        rt, tt, ft = 14, (cols[0][0], cols[0][1] - 10, 24), 14.5
    out = c.peca(card, 0, esc, rx=10 if c.l else 7)
    out += c.vis(cachorro(*dog, kd), .4) + c.vis(c.t("DOG SIMPLES", t1, card[0] + mx, y1, CAL, nome="bebas"), .5) + c.vis(c.t("R$ 18,00", t2, card[0] + mx, y2, am, nome="bebas"), .6)
    toques = [R + 1.5, R + 4.0]
    b2 = tuple(v + d for v, d in zip(botao, (4, 3, -8, -6)))
    bq = [(0, botao)] + [k for a in toques for k in ((a, botao), (a + .1, b2, "o"), (a + .35, botao, "o"))]
    out += c.vis(T.bloco(bq, am, rx=n(botao[3] / 2)) + cam(texto("Adicionar", 18 if c.l else 15, botao[0] + botao[2] / 2, botao[1] + botao[3] / 2 + (6 if c.l else 5.2), 88, 750, "m"), "#0A0A0A"), .7)
    out += c.vis(c.t("PEDIDOS", tt[2], tt[0], tt[1], CAL, nome="bebas"), .8)
    for i, (r, b) in enumerate(zip(("Em produção", "Pronto", "Finalizado"), cols)):
        tx = c.t(r, rt, b[0] + b[2] / 2, b[1] + 27, cin, 88, 650, "m", larg=b[2] - 10) if c.l else c.t(r, rt, b[0] + 8, b[1] + b[3] / 2 + 5, cin, 82, 650, larg=b[2] - 50)
        out += c.vis(ret(*b, esc, 8 if c.l else 5) + tx, .85 + i * .1)

    def ficha(i):
        b = cols[i]
        return (b[0] + 10, b[1] + 44, b[2] - 20, 40) if c.l else (b[0] + b[2] - 40, b[1] + 6, 34, b[3] - 12)
    s0 = (botao[0] + botao[2] / 2 - 9, botao[1] + botao[3] / 2 - 9, 18, 18)
    f0 = ficha(0)
    for num, a, passos in (("#1", toques[0], [(1.7, 1), (3.3, 2)]), ("#2", toques[1], [(1.9, 1)])):
        fim = ficha(passos[-1][1])
        qs = [(0, fim), (S, fim), (S + .4, c.meio), (S + .45, s0, "l"), (a + .1, s0), (a + .75, f0)]
        ant = f0
        ps = [(0, fim), (S + .5, fim), (S + .6, f0, "l")]
        for dt, i in passos:
            qs += [(a + dt, ant), (a + dt + .5, ficha(i))]
            ps += [(a + dt, ant), (a + dt + .5, ficha(i))]
            ant = ficha(i)
        out += T.surge(T.bloco(qs, PEDIDO, rx=3), [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (a + .1, 0), (a + .15, 1, "l")])
        pos = [(p[0], f"{n(p[1][0] - f0[0])} {n(p[1][1] - f0[1])}") + tuple(p[2:]) for p in ps]
        tr = T.anima("transform", pos, "io", "animateTransform", ' type="translate"')
        tx = cam(texto(num, ft, f0[0] + f0[2] / 2, f0[1] + f0[3] / 2 + ft * .34, 90, 780, "m"), TINTA)
        out += T.surge(f'<g transform="translate({pos[0][1]})">{tr}{tx}</g>', [(0, 1), (S, 1), (S + .15, 0), (a + .7, 0), (a + .9, 1)])
    return out


def jobmatch(c):
    """A trajetória chega solta, encaixa em um perfil e cada parte é preenchida."""
    q, T, S, R = c.q, c.T, c.S, c.R
    cor, verde, claro = "#16252C", "#1F7A5C", "#F1F6F4"
    itens = ["experiências", "formação", "competências", "cursos", "certificações", "idiomas", "projetos"]
    if c.l:
        tit, tam = ("Entenda seu perfil.", 33, q(.05, .19)), 20
        casas = [q(.05 + (i % 3) * .305, .29 + (i // 3) * .225, .285, .185) for i in range(6)] + [q(.05, .74, .895, .185)]
        solto = [(.05, .05), (.40, .13), (.70, .05), (.10, .38), (.42, .47), (.75, .38), (.32, .78)]
    else:
        tit, tam = ("Entenda seu perfil.", 21, q(.06, .15)), 15
        casas = [q(.06 + (i % 2) * .455, .215 + (i // 2) * .185, .425, .155) for i in range(6)] + [q(.06, .77, .88, .155)]
        solto = [(.05, .04), (.60, .12), (.10, .27), (.68, .36), (.05, .51), (.58, .61), (.28, .79)]
    out = c.vis(c.t(*tit[:2], *tit[2][:2], cor, 0, 700, nome="serif", larg=c.b[2] * .86), 2.6)
    meio = c.meio
    for i, (nm, b) in enumerate(zip(itens, casas)):
        w0 = largura(nm, tam, 88, 650) + tam * 1.2
        p0 = q(*solto[i])
        s0 = (min(p0[0], c.b[0] + c.b[2] - w0 - 8), p0[1], w0, b[3])
        va = R + 2.0
        qs = [(0, b), (S, b), (S + .4, meio), (R, meio), (R + .5, s0, "o"), (va, s0), (va + .6, b)]
        out += T.surge(T.bloco(qs, pisca([(0, cor), (S + .2, PEDIDO), (va + .3, cor)]), rx=3), [(0, 1), (S + .4, 1), (S + .42, 0, "l"), (R - .02, 0), (R, 1, "l")])
        # preenchimento, uma parte por vez
        e = R + 3.2 + i * .42
        vz, ch = (b[0], b[1], 0, b[3]), b
        out += T.surge(T.bloco([(0, ch), (S + .2, ch), (S + .3, vz, "l"), (e, vz), (e + .45, ch, "o")], verde, rx=3), [(0, 1), (S, 1), (S + .1, 0), (e - .02, 0), (e, 1, "l")])
        dx, dy = s0[0] - b[0], s0[1] - b[1]
        tr = T.anima("transform", [(0, "0 0"), (S + .4, "0 0"), (S + .41, f"{n(dx)} {n(dy)}", "l"), (va, f"{n(dx)} {n(dy)}"), (va + .6, "0 0")], "io", "animateTransform", ' type="translate"')
        d = texto(nm, tam, b[0] + tam * .6, b[1] + b[3] / 2 + tam * .33, 88, 650)
        cl = T.anima("fill", pisca([(0, claro), (S + .2, TINTA), (va + .3, claro)]))
        out += T.surge(f'<g>{tr}<path d="{d}" fill="{claro}">{cl}</path></g>', [(0, 1), (S, 1), (S + .15, 0), (R + .4, 0), (R + .6, 1)])
    return out


def poltrona(x, y, k, cor, som):
    return (f'<g transform="translate({n(x)} {n(y)}) scale({n(k, 3)})">' + '<path d="M-30 34l-5 24M30 34l5 24M-18 34v22M18 34v22" stroke="#3A2A1C" stroke-width="4" stroke-linecap="round"/>' +
            ret(-32, -36, 64, 36, cor, 9) + ret(-12, -4, 24, 16, "#3A2A1C") + ret(-38, 10, 76, 26, cor, 11) + ret(-38, 26, 76, 10, som, 5) + "</g>")


def clinica(c):
    """A tarde da clínica: a luz atravessa a sala das 13h às 22h e o abajur acende."""
    q, T, R = c.q, c.T, c.R0 - .1  # já é de manhã quando a janela abre
    x, y, w, h = c.b
    barra, chao = y + h * .47, y + h * .80
    out = ret(x - 40, y - 5, w + 80, h + 10, "#F3EBDD") + ret(x - 40, barra, w + 80, h, "#27508F") + ret(x - 40, chao, w + 80, h, "#8A5A35")
    for i in range(5):
        out += ret(x - 40, chao + (i + 1) * h * .045, w + 80, 1.5, "#6F4526")
    A, B = R + 1.4, R + 7.6
    # sol: um paralelogramo de janela que anda, estica e some
    lw = w * (.20 if c.l else .42)

    def sol(px, k, fy):
        a, b_ = y + h * fy, chao + h * .1
        return f"M{n(px)} {n(a)}L{n(px + lw * k)} {n(a)}L{n(px + lw * k * 1.7 + h * .5)} {n(b_)}L{n(px + lw * .7 + h * .5)} {n(b_)}Z"
    pts = [(0, sol(x + w * .60, 1.5, .3)), (R, sol(x - w * .22, .8, .02)), (A, sol(x - w * .15, .8, .02)), (B - 1.6, sol(x + w * .62, 1.5, .3))]
    out += f'<path d="{pts[0][1]}" fill="#FFF3C9" opacity="0">{T.anima("d", pts)}{T.anima("opacity", [(0, 0), (R - .1, 0), (R, .85, "l"), (B - 2.6, .85), (B - 1.5, 0)])}{T.anima("fill", [(0, "#FFF3C9"), (B - 4, "#FFF3C9"), (B - 2.2, "#FFB35C")])}</path>'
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
    vira = [(R - .15, 0), (te[1] + .25, 1), (te[2] + .25, 2), (te[3] + .25, 3)]  # em que instante o bloco chega em cada hora
    for i, s in enumerate(hs):
        d = texto(s, rt, rx_ + passo * (i + .5), ry_ + rh / 2 + rt * .33, 85, 700, "m")
        cor = [(0, TINTA if i == 3 else CAL)] + [(t, TINTA if k_ == i else CAL) for t, k_ in vira]
        out2 += f'<path d="{d}" fill="{cor[0][1]}">{T.anima("fill", pisca(cor))}</path>'
    return out + out2


def api(c):
    """Entrar devolve o token. A busca de pessoa já é aberta; as duas rotas de funcionário só abrem com ele."""
    q, T, S, R = c.q, c.T, c.S, c.R
    linhas = [("POST", "/api/v1/auth", "#49CC90", "entra e recebe o"), ("GET", "/api/v1/person/{id}", "#61AFFE", "busca, aberta"),
              ("POST", "/api/v1/employee", "#49CC90", "cadastra"), ("POST", "/api/v1/employee/{id}/download", "#49CC90", "baixa a foto")]
    out, txt = "", ""
    hh, y0, dy = (.205, .055, .23) if c.l else (.20, .06, .225)
    tam = 21 if c.l else 14.5
    mw = 104 if c.l else 42
    fch = (72, 28) if c.l else (43, 19)  # ficha do token
    pega, abre = R + 1.7, [None, None, R + 3.1, R + 5.0]
    cx = [q(.03 if c.l else .05, y0 + i * dy, .94 if c.l else .90, hh) for i in range(4)]

    def lugar(i):
        b = cx[i]
        return b[0] + b[2] - fch[0] - (12 if c.l else 5), b[1] + (b[3] - fch[1]) / 2, *fch
    for i, ((m, r, cor, o), b) in enumerate(zip(linhas, cx)):
        out += c.peca(b, i * .07, "#1D2A33")
        tag, tranc = (b[0], b[1], mw, b[3]), "#8996A0"
        cq = [(0, cor)] + ([(S + .4, cor), (S + .5, tranc, "l"), (abre[i] + .4, tranc), (abre[i] + .55, cor)] if abre[i] else [])
        out += c.vis(T.bloco([(0, tag)], cq), .55 + i * .07, dy=0)
        y = b[1] + b[3] / 2 + tam * .34
        tx = c.t(m, tam if c.l else 13, b[0] + mw / 2, y, "#0B1217", 85, 800, "m", larg=mw - 6)
        fim = b[0] + b[2] - (12 if c.l else 5)
        if c.l:
            tx += c.t(r, tam + 1, b[0] + mw + 16, y, CAL, 88, 600) + c.t(o, tam - 1, fim - (fch[0] + 8 if i != 1 else 0), y, "#B9C5CD", 86, 550, "f")
        elif i == 3:
            tx += c.t("/employee/{id}", 13.5, b[0] + mw + 6, b[1] + b[3] / 2 - 2.5, CAL, 80, 650, larg=b[2] - mw - fch[0] - 15) + c.t("/download", 13.5, b[0] + mw + 6, b[1] + b[3] / 2 + 13, CAL, 80, 650)
        else:
            tx += c.t(r.replace("/api/v1", ""), tam, b[0] + mw + 6, y, CAL, 82, 650, larg=b[2] - mw - fch[0] - 15 if i != 1 else b[2] - mw - 12)
        txt += c.vis(tx, .6 + i * .07, dy=0)
    out += txt
    # um pedido chega em /auth, vira a ficha "token" e essa ficha abre as rotas trancadas

    def ficha(qs, op, liga):
        """Ficha com a palavra token; o texto acompanha o bloco."""
        b0 = qs[0][1]
        tr = T.anima("transform", [(p[0], f"{n(p[1][0] - b0[0])} {n(p[1][1] - b0[1])}") + tuple(p[2:]) for p in qs], "io", "animateTransform", ' type="translate"')
        tt = 18.5 if c.l else 13
        return T.surge(f'<g>{tr}{ret(*b0, PEDIDO, 3)}{cam(texto("token", tt, b0[0] + b0[2] / 2, b0[1] + b0[3] / 2 + tt * .32, 84 if c.l else 72, 750, "m"), TINTA)}</g>', op)
    a, m = lugar(0), 14 if c.l else 9
    ini = (a[0] + a[2] / 2 - m / 2, cx[0][1] - 60, m, m)
    out += T.surge(T.bloco([(0, a), (S + .3, ini, "l"), (R + 1.0, ini), (R + 1.4, (ini[0], a[1] + a[3] / 2 - m / 2, m, m), "o"), (pega, (ini[0], a[1] + a[3] / 2 - m / 2, m, m)), (pega + .3, a, "o")], PEDIDO, rx=3),
                   [(0, 0), (R + 1.0, 0), (R + 1.2, 1), (pega + .3, 1), (pega + .35, 0, "l")])
    out += ficha([(0, a)], [(0, 1), (S, 1), (S + .2, 0), (pega + .25, 0), (pega + .32, 1)], None)
    for i in (2, 3):
        out += ficha([(0, lugar(i)), (S + .28, lugar(i)), (S + .3, a, "l"), (abre[i] - .25, a), (abre[i] + .45, lugar(i))], [(0, 1), (S, 1), (S + .2, 0), (abre[i] - .27, 0), (abre[i] - .25, 1, "l")], None)
    return out


# palavra, letra-janela, tipo, cena, duração da cena, saída (S), cores: campo, letra, dentro da janela; letras apertadas; vão da janela fechada
CARTOES = {
    "contador": dict(sub=(172, "de acessos", "na nuvem AWS"), p="CONTADOR", j=1, tipo="O", cena=contador, dur=6.6, S=3.2, campo=MATA, tinta=VERDE, fundo=TINTA, nar=46, vf=(150, 60, 36)),
    "poupa": dict(sub=(180, "decida antes", "de gastar"), p="POUPA", j=1, tipo="O", cena=poupa, dur=8.6, S=2.0, campo="#D9D8D2", tinta="#1B3442", fundo="#F4F3EF", nar=48, vf=(210, 82, 60)),
    "pedix": dict(sub=(180, "do cardápio", "ao pedido"), p="PEDIX", j=2, tipo="D", cena=pedix, dur=6.5, S=4.1, campo="#FFC90E", tinta="#0A0A0A", fundo="#2B2614", nar=48, vf=(200, 76, 64)),
    "clinica": dict(p="ESCOLA", j=3, tipo="O", cena=clinica, dur=6.4, S=2.6, campo="#1E3F75", tinta="#F3EBDD", fundo="#F3EBDD", nar=(46, 17), vf=(200, 62), cima="CLÍNICA", recorta=True),
    "jobmatch": dict(sub=(172, "seu perfil", "organizado"), p="JOBMATCH", j=1, tipo="O", cena=jobmatch, dur=6.3, S=3.6, campo="#CFE3DA", tinta="#16252C", fundo="#F6FAF8", nar=43, vf=(140, 58, 38)),
    "api": dict(p="API", j=1, tipo="P", cena=api, dur=5.7, S=1.4, campo=TINTA, tinta=CAL, fundo="#0B1217", nar=(56, 26), vf=(330, 102), perna="DE VIAGENS"),
}


def cartao(k, largo, titulo):
    d = CARTOES[k]
    desce = not largo and not (d.get("cima") or d.get("perna"))
    W, H, mx = (1000, 320, 26) if largo else (320, 320 if desce or d.get("cima") else 290, 10)
    if d.get("cima") and largo:
        H += 80
    topo, alt = mx, H - 2 * mx
    corpo = ret(0, 0, W, H, d["campo"])
    if d.get("cima"):
        a, esp, ac, v = (58, 14, 16, 5) if largo else (36, 9, 9, 2)
        pal = d["cima"]
        ad = [glifo(ch, 150 if largo else 120, 900)[0] for ch in pal]
        xx, cm = mx, []
        for ch, r in zip(pal, ad):
            wl = r / sum(ad) * (W - 2 * mx - (len(pal) - 1) * v)
            cm += letra(ch, xx, topo + ac, wl, a, 900)
            xx += wl + v
        corpo += cam(escreve(cm), d["tinta"])
        topo += a + ac + esp
        alt -= a + ac + esp
    c = Cena(d["S"], d["dur"], largo)
    T, m, j = c.T, largo, d["j"]
    trechos = [(c.C0, c.C1), (c.R0, c.R)]

    def aberto(t, i, n_):
        at = abs(i - j) * .05
        if t < c.C0:
            return 1
        if t < c.R0:
            return 1 - elastica((t - c.C0 - at) / (c.C1 - c.C0 - .3), .03)
        return elastica((t - c.R0 - at) / (c.R - c.R0 - .3), .02)
    if desce:
        def em_linha(t, i, n_):  # ao abrir, o nome encolhe antes de a janela alargar; ao fechar, espera a janela subir
            at = abs(i - j) * .02
            if t < c.R0:
                return 1 - elastica((t - c.C0 - .3 - at) / (c.C1 - c.C0 - .44), .03)
            return elastica((t - c.R0 - at) / (c.R - c.R0) / .62, .02)

        def solta(t):
            return 1 - elastica((t - c.C0) / (c.C1 - c.C0) / .8, .0) if t < c.R0 else elastica((t - c.R0) / (c.R - c.R0), .02)
        fundo_nome, letras, filha, dentro, vazio = palavra_com_descida(
            T, d["p"], j, d["tipo"], (mx, topo, W - 2 * mx, alt), 50, 8, 7, 14, 10, d["vf"][1], d["vf"][2], em_linha, solta, trechos, d["tinta"], d["fundo"], Hn=d["sub"][0])
        corpo += fundo_nome + letras + filha
        ls = d["sub"][1:]  # com o nome grande, a linha de baixo diz o que é
        esp = 12
        hl = (alt - d["sub"][0] - esp * len(ls)) / len(ls)
        sub = ""
        for i, s in enumerate(ls):
            tm = hl / (CAP + .12)
            wd = cabe(s, W - 2 * mx, tm, 800, wmax=150)
            while largura(s, tm, wd, 800) > W - 2 * mx:
                tm -= .5
            sub += texto(s, tm, mx, topo + d["sub"][0] + (esp + hl) * i + esp + CAP * tm, wd, 800)
        corpo += T.surge(cam(sub, d["tinta"]), [(0, 0), (c.C1 - .15, 0), (c.C1 + .15, 1), (c.R0, 1), (c.R0 + .15, 0)], [(0, "0 10"), (c.C1 - .15, "0 10"), (c.C1 + .3, "0 0")])
    else:
        f, l, dentro, vazio = palavra(T, d["p"], j, d["tipo"], (mx, topo, W - 2 * mx, alt), d["vf"][0 if m else 1], d["nar"] if m and not isinstance(d["nar"], tuple) else d["nar"][0 if m else 1],
                                      17 if m else 7, 42 if m else 15, aberto, trechos, d["tinta"], d["fundo"], vao=5 if m else 2, raio=.62 if m else .5)
        corpo += f + ("" if d.get("recorta") else l)
    c.monta(dentro, 40 if m else 18)
    cena = d["cena"](c)
    if d.get("recorta"):
        corpo += f'<clipPath id="j">{T.desenho(vazio, trechos)}</clipPath><g clip-path="url(#j)">{cena}</g>' + l
    else:
        corpo += cena + c.mensageiro()
    if d.get("perna"):
        s, px = d["perna"], dentro(0)
        x0 = px[0] + (24 if m else 9)
        w0 = px[0] + px[2] - x0
        tm = (alt * .24 - (12 if m else 9)) / CAP
        while largura(s, tm, 50, 900) > w0:
            tm -= .5
        corpo += T.surge(cam(texto(s, tm, x0, topo + alt, cabe(s, w0, tm, 900, wmax=150), 900), d["tinta"]), [(0, 1), (c.C0, 1), (c.C0 + .3, 0), (c.R0 + .5, 0), (c.R0 + .9, 1)])
    return svg(W, H, corpo, titulo)


def gera(pasta, titulos=None):
    for k in CARTOES:
        t = (titulos or {}).get(k, k)
        (pasta / f"{k}.svg").write_text(cartao(k, True, t))
        (pasta / f"{k}-estreito.svg").write_text(cartao(k, False, t))
