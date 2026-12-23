"""Abertura: EDUARDO ARAÚJO. O primeiro O abre e mostra o pedido virando app; o segundo, o sistema na nuvem."""
from motor import *
from cores import *

T = Tempo(22)
# instantes da história
A1, A2 = 2.6, 3.9        # letras cedem, o primeiro O abre
LE, APP = 4.0, 6.5       # a frase; a frase vira tela
FIM1 = 9.6               # a tela se recolhe
V1, V2 = 10.3, 11.5      # a janela passa do primeiro para o segundo O
NOS = 11.6               # o bloco vira os cinco serviços
FIM2 = 16.5
F1, F2 = 16.9, 18.4      # as letras voltam
NOVO = 19.3              # chega um pedido novo


def geometria(g):
    X, W, Y, hR, vao = g["x"], g["W"], g["y"], g["hR"], g["vao"]
    hA, hB, nar = g["hA"], g["hB"], g["nar"]
    soma = 2 * hR
    assert hA + hB == soma
    L1, L2 = Linha("EDUARDO", X, W, 6, vao=g["ev"]), Linha("ARAÚJO", X, W, 5, vao=g["ev"])
    rel = {c: glifo(c, 100, 900)[0] for c in "EDUARAÚJO"}

    def rest(l):
        jan = g["janR"]
        tot = sum(rel[c] for c in l.p[:-1])
        liv = W - l.vao * (len(l.p) - 1) - jan
        return [rel[c] / tot * liv for c in l.p[:-1]] + [jan]
    r1, r2 = rest(L1), rest(L2)

    def cede(t, i, n_):
        """0 = nome inteiro; 1 = letras apertadas. Cada letra sai um pouco depois da vizinha."""
        at = (n_ - 1 - i) * .06
        d = A2 - A1 - .36
        if t < V1:
            return elastica((t - A1 - at) / d, .03)
        at = i * .06
        return 1 - elastica((t - F1 - at) / (F2 - F1 - .36), .03)

    def pende(t):
        """1 = linha de cima alta; -1 = linha de baixo alta."""
        if t < V1:
            return elastica((t - A1) / (A2 - A1), .04)
        if t < F1:
            return 1 - 2 * elastica((t - V1) / (V2 - V1), .025)
        return -1 + elastica((t - F1) / (F2 - F1), .04)

    def linhas(t):
        v = pende(t)
        h1 = hR + (hA - hR) * v
        h2 = soma - h1
        return (Y, h1), (Y + h1 + vao, h2)

    def pecas(t, qual):
        l, r = (L1, r1) if qual == 0 else (L2, r2)
        topo, h = linhas(t)[qual]
        nn = len(l.p)
        ls = [mistura(r[i], nar[qual], cede(t, i, nn)) for i in range(nn - 1)] + [None]
        cx = l.caixas(ls)
        c = cede(t, 0, nn)
        k = min(1, max(0, c))
        sx = mistura(g["tracoR"], g["traco"], k)
        sy = min(mistura(g["tracoR"] * .92, g["traco"], k), h * .26)
        return l, topo, h, cx, sx, sy, mistura(900, 700, k), mistura(1, g['raio'], k)
    return pecas


def nome(g):
    pecas = geometria(g)
    tr = [(A1, A2), (V1, V2), (F1, F2)]
    out = []
    for q in (0, 1):
        l = pecas(0, q)[0]

        def vazio(t, q=q):
            _, topo, h, cx, sx, sy, _w, r = pecas(t, q)
            return janela("O", cx[-1][0], topo, cx[-1][1], h, sx, sy, r)[1]
        out.append(T.desenho(vazio, tr, fill=CAL))

        def tudo(t, q=q):
            l, topo, h, cx, sx, sy, w, r = pecas(t, q)
            d = []
            for i, ch in enumerate(l.p[:-1]):
                d += letra(ch, cx[i][0], topo, cx[i][1], h, w)
            return d + janela("O", cx[-1][0], topo, cx[-1][1], h, sx, sy, r)[0]
        out.append(T.desenho(tudo, tr, fill=TINTA))

    def dentro_(t, q):
        _, topo, h, cx, sx, sy, _w, _r = pecas(t, q)
        return miolo("O", cx[-1][0], topo, cx[-1][1], h, sx, sy)
    return "".join(out), dentro_


def nome_estreito(g):
    """No celular o nome nunca é espremido: encolhe para duas linhas inteiras e cada O solta a própria janela."""
    X, W, Y, hR, vao, ev, hL = g["x"], g["W"], g["y"], g["hR"], g["vao"], g["ev"], g["hL"]
    fim = Y + 2 * hR + vao
    P = (("EDUARDO", 6), ("ARAÚJO", 5))
    lr = [larguras(p, j, g["janR"], W, ev) for p, j in P]
    la = [larguras(p, j, g["janA"], W, ev) for p, j in P]

    def fase(t, q, i=None):
        """Quanto a janela q está aberta."""
        at = 0 if i is None else abs(i - P[q][1]) * .04
        if q == 0:
            return elastica((t - A1 - at) / (A2 - A1 - .25), .03) if t < V1 else 1 - elastica((t - V1) / (V2 - V1), .02)
        return elastica((t - V1) / (V2 - V1), .02) if t < F1 else 1 - elastica((t - F1 - at) / (F2 - F1 - .25), .03)

    def baixa(t, i, n_):
        """0 = nome alto; 1 = nome em linha. Vale para as duas linhas ao mesmo tempo."""
        at = (n_ - 1 - i) * .025
        if t < V1:
            return elastica((t - A1 - at) / (A2 - A1) / .7, .03)
        return 1 - elastica((t - F1 - .4 - at) / (F2 - F1 - .55), .03)

    def topo(t, q):
        if q == 0:
            return Y
        if t < V1:  # apoiada na base, para nunca invadir a frase de baixo
            return fim - mistura(hR, hL, min(1.02, max(0, baixa(t, 5, 6))))
        if t < F1:
            return mistura(fim - hL, Y + hL + vao, fase(t, 1))
        return mistura(Y + hR + vao, Y + hL + vao, min(1.02, max(0, baixa(t, 5, 6))))

    def cols(t, q):
        n_ = len(P[q][0])
        k = min(1.02, max(0, baixa(t, P[q][1], n_)))
        out, xx = [], X
        for a, b in zip(lr[q], la[q]):
            w = mistura(a, b, k)
            out.append((xx, w))
            xx += w + ev
        return out, k

    def o_nome(t, q):
        cs, k = cols(t, q)
        h = mistura(hR, hL, k)
        s = mistura(g["tracoR"], g["tracoL"], k)
        return cs[P[q][1]][0], topo(t, q), cs[P[q][1]][1], h, s, min(s, h * .27)

    def filha(t, q):
        o = o_nome(t, q)
        k = min(1.02, max(0, fase(t, q)))
        a = topo(t, q) + mistura(hR, hL, cols(t, q)[1]) + g["ar"]
        z = (topo(t, 1) - vao + g["ar"]) if q == 0 else fim
        b = descida(o[:4], (X, a, W, max(z - a, 2 * g["traco"] + 6)), k)
        tr = mistura(o[4], g["traco"], k)
        return b, tr, min(tr, b[3] * .3), mistura(1, g["raio"], k)
    tre = [(A1, A2), (V1, V2), (F1, F2)]
    fundos, tracos_, letras_ = "", "", ""
    for q in (0, 1):
        def vz(t, q=q):
            o = o_nome(t, q)
            return janela("O", *o, 1)[1]

        def lt(t, q=q):
            cs, _k = cols(t, q)
            p, j = P[q]
            d = []
            for i, ch in enumerate(p[:-1]):
                h = mistura(hR, hL, min(1.02, max(0, baixa(t, i, len(p)))))
                y = fim - h if q == 1 and t < V1 else topo(t, q)
                d += letra(ch, cs[i][0], y, cs[i][1], h, 900)
            return d + janela("O", *o_nome(t, q), 1)[0]

        def fl(parte, q=q):
            def f(t):
                b, sx, sy, r = filha(t, q)
                return janela("O", *b, sx, sy, r)[parte]
            return f
        st = dict(stroke=CAL, stroke_width=1)
        fundos += T.desenho(vz, tre, fill=CAL, **st)
        letras_ += T.desenho(lt, tre, fill=TINTA)
        tracos_ += T.desenho(fl(1), tre, fill=CAL, **st) + T.desenho(fl(0), tre, fill=TINTA)

    def dentro_(t, q):
        b, sx, sy, _r = filha(t, q)
        return miolo("O", *b, sx, sy)
    return fundos + letras_ + tracos_, dentro_


def dentro(b, x, y, w, h):
    """Caixa relativa (0..1) dentro de b."""
    return b[0] + b[2] * x, b[1] + b[3] * y, b[2] * w, b[3] * h


def centro(b, lado):
    return b[0] + b[2] / 2 - lado / 2, b[1] + b[3] / 2 - lado / 2, lado, lado


def segue(pecas, q, lado, a, b, passos=8):
    """Quadros do bloco parado no meio da janela q enquanto ela muda de tamanho."""
    return [(a + (b - a) * i / passos, centro(pecas(a + (b - a) * i / passos, q), lado), "l") for i in range(passos + 1)]


def historia(g, pecas):
    largo, lado = True, g["lado"]
    j1, j2 = pecas(A2 + .5, 0), pecas(V2 + .5, 1)
    q1, q2 = centro(pecas(0, 0), lado), centro(pecas(0, 1), lado)
    meio1, meio2 = centro(j1, lado), centro(j2, lado)
    out = []

    # 1. o pedido: frase de abertura do documento que virou o Poupa
    pal = ["Quero", "criar", "um", "aplicativo"]
    tam, pad = g["frase"], g["pad"]
    alt, esp = tam * 1.28, tam * .14
    y = j1[1] + (j1[3] - len(g["quebra"]) * (alt + esp) + esp) / 2 + g.get("desce", 0)
    frase, letras = [], ""
    for ln in g["quebra"]:
        x = j1[0] + g["margem"]
        for i in ln:
            w = largura(pal[i], tam, g["fw"], 750) + 2 * pad
            frase.append((x, y, w, alt))
            letras += texto(pal[i], tam, x + pad, y + alt * .5 + tam * .3, g["fw"], 750)
            x += w + esp
        y += alt + esp

    # 2. as mesmas quatro peças, agora com papel na tela do Poupa: saldo, pergunta e dois botões
    tela = [dentro(j1, *c) for c in g["app"]]
    cores = [TINTA, PEDIDO, "#D5DDCD", VERDE]
    peca = ""
    for i in range(4):
        d = i * .08
        quad = [(0, meio1), (A2, meio1), (LE + .45 + d, frase[i], "o"), (APP + d, frase[i]), (APP + .75 + d, tela[i]),
                (FIM1 + (3 - i) * .05, tela[i]), (FIM1 + .55 + (3 - i) * .05, meio1)]
        cor = pisca([(0, PEDIDO), (APP + .3 + d, cores[i]), (FIM1 + .3, PEDIDO)])
        peca += T.surge(T.bloco(quad, cor), [(0, 0), (A2 - .02, 0), (A2, 1, "l"), (FIM1 + .75, 1), (FIM1 + .77, 0, "l")])
    out.append(peca)
    out.append(T.surge(cam(letras, TINTA), [(0, 0), (LE + .35, 0), (LE + .65, 1), (APP - .05, 1), (APP + .12, 0)]))

    def fala(d, cor, t0, dy=8):
        return T.surge(cam(d, cor), [(0, 0), (t0, 0), (t0 + .35, 1), (FIM1 - .1, 1), (FIM1 + .1, 0)], [(0, f"0 {dy}"), (t0, f"0 {dy}"), (t0 + .5, "0 0")])
    for d, cor, atraso in g["textos"](tela, j1):
        out.append(fala(d, cor, APP + .75 + atraso))

    # 3. a nuvem: cinco serviços em linha; quem está trabalhando se alarga, os outros cedem
    nn, s = 5, NOS
    bx, by, bw, bh = dentro(j2, *g["rede"])
    gp = g["gap"]
    comp = bw if largo else bh
    ativ = {i: s + 1.05 + i * .56 for i in range(5)}
    ativ[3] += .5
    ativ[4] += .5

    def carga(t, i):
        ini = ativ[i]
        fim = ini + (.56 if i != 2 else 1.06)
        if i == 4:
            fim = FIM2 - .5
        return suave((t - ini) / .34) - suave((t - fim) / .34)

    def nos(t):
        ab = suave((t - s) / .8) * (1 - suave((t - FIM2) / .5))
        pes = [1 + g["larga"] * carga(t, i) for i in range(nn)]
        liv = comp - gp * (nn - 1)
        out_, p = [], (bx if largo else by)
        for w in pes:
            l = w / sum(pes) * liv
            b = (p, by, l, bh) if largo else (bx, p, bw, l)
            out_.append(tuple(mistura(m, v, ab) for m, v in zip(meio2, b)))
            p += l + gp
        return out_
    marcos = sorted({round(x, 3) for i in range(nn) for a in (ativ[i], ativ[i] + (.56 if i != 2 else 1.06)) for x in [a + .34 * k / 5 for k in range(6)]} |
                    {round(s + .8 * k / 8, 3) for k in range(9)} | {round(FIM2 + .5 * k / 6, 3) for k in range(7)} |
                    {round(FIM2 - .5 + .34 * k / 5, 3) for k in range(6)})
    marcos = [m for m in marcos if s <= m <= FIM2 + .5]
    rede = ""
    for i in range(nn):
        b = T.bloco([(0, meio2)] + [(m, nos(m)[i], "l") for m in marcos], pisca([(0, PEDIDO), (s + .12, TINTA), (FIM2 + .4, PEDIDO)]))
        rede += T.surge(b, [(0, 0), (s - .02, 0), (s, 1, "l"), (FIM2 + .52, 1), (FIM2 + .54, 0, "l")])
    for i, r in enumerate(["CloudFront", "API Gateway", "SQS", "Lambda", "DynamoDB"]):
        pos = []
        for m in marcos:
            b = nos(m)[i]
            meia = largura(r, g["rot"], 92, 700) / 2 + g["rot"] * .9
            pos.append((m, f"{n(min(max(b[0] + b[2] / 2, j2[0] + meia), j2[0] + j2[2] - meia))} 0" if largo else f"0 {n(b[1] + b[3] / 2)}", "l"))
        if largo:
            yy = by - g["rot"] * .55 if i % 2 == 0 else by + bh + g["rot"] * 1.15
            d = texto(r, g["rot"], 0, yy, 92, 700, "m")
        else:
            d = texto(r, g["rot"], bx + bw + 7, g["rot"] * .33, cabe(r, j2[0] + j2[2] - bx - bw - 12, g["rot"], 700, wmax=95), 700)
        ti = s + .55 + i * .1
        tr = T.anima("transform", [(0, pos[0][1])] + pos, "io", "animateTransform", ' type="translate"')
        rede += T.surge(f'<g transform="translate({pos[0][1]})">{tr}{cam(d, TINTA)}</g>', [(0, 0), (ti, 0), (ti + .25, 1), (FIM2 - .25, 1), (FIM2 - .05, 0)])
    # quatro acessos: entram um a um, esperam na fila e saem de lá em lote
    pt = g["pt"]

    def lugar(t, i, k):
        b = nos(t)[i]
        cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
        return cx + (k - 1.5) * pt * 1.55 - pt / 2, cy - pt / 2, pt, pt
    for k in range(4):
        at = (3 - k) * .05
        ent = ativ[0] + .12 + at
        q = [(0, lugar(ativ[0] + .4, 0, k)), (ativ[0] + .4, lugar(ativ[0] + .4, 0, k))]
        for i in range(1, 5):
            q += [(ativ[i] - .02 + at, lugar(ativ[i], i - 1, k), "l"), (ativ[i] + .34 + at, lugar(ativ[i] + .5, i, k))]
        q += [(FIM2 - .55, lugar(FIM2 - .6, 4, k))]
        rede += T.surge(T.bloco(q, VERDE), [(0, 0), (ent - .02, 0), (ent + .12, 1), (FIM2 - .6, 1), (FIM2 - .45, 0)])
    out.append(rede)

    # a linha que está baixa narra a que está alta
    b1, b2 = (pecas(A2 + .5, 1), pecas(V2 + .5, 0)) if g["largo"] else (dentro(j1, 0, .025, 1, .14), dentro(j2, 0, .025, 1, .14))
    for b, frase_, a, z in ((b1, "eu descrevo", LE + .3, APP - .1), (b1, "a IA constrói comigo", APP + .35, FIM1 + .2), (b2, "a nuvem põe no ar", NOS + .3, FIM2)):
        tn = g["narra"]
        d = texto(frase_, tn, b[0] + tn * .7, b[1] + b[3] / 2 + tn * .33, cabe(frase_, b[2] - tn * 1.2, tn, 700, wmax=100), 700)
        out.append(T.surge(cam(d, TINTA), [(0, 0), (a, 0), (a + .3, 1), (z, 1), (z + .2, 0)]))

    # o mensageiro: um bloco só, do primeiro O ao segundo, e de lá para fora; um pedido novo chega por cima
    m1 = segue(pecas, 0, lado, A1, A2)
    m2 = segue(pecas, 1, lado, F1, F2)
    q = [(0, q1)] + m1 + [(FIM1 + .77, meio1, "l"), (V1 + .1, meio1), (V2 - .1, meio2, "io")] + m2 + \
        [(NOVO - .5, q2), (NOVO + .1, (q2[0], g["alt"] + 8, lado, lado), "i"), (NOVO + .11, (q1[0], -lado - 8, lado, lado), "l"), (NOVO + .75, q1, "o")]
    out.append(T.surge(T.bloco(q, PEDIDO), [(0, 1), (A2, 1), (A2 + .02, 0, "l"), (FIM1 + .74, 0), (FIM1 + .76, 1, "l"), (NOS, 1), (NOS + .02, 0, "l"), (FIM2 + .5, 0), (FIM2 + .52, 1, "l")]))
    return "".join(out)


def frase_base(g):
    out = ""
    for s, y, w in g["base"]:
        tam = g["btam"]
        wd = cabe(s, w, tam, 800, wmax=125)
        out += cam(texto(s, tam, g["x"] + 2, y, wd, 800), TINTA)
    return out


def textos_largo(b, j):
    s, p, c, d = b
    x = p[0] + 2
    return [
        (texto("livre no mês", 21, s[0] + 18, s[1] + 34, 90, 600), VERDE, 0),
        (texto("+ R$", 40, s[0] + 18, s[1] + 92, 70, 800) + texto("595", 55, s[0] + 18, s[1] + 150, 80, 850), CAL, .05),
        (texto("posso gastar 500 reais numa alexa?", 21, p[0] + p[2] / 2, p[1] + p[3] / 2 + 7, cabe("posso gastar 500 reais numa alexa?", p[2] - 24, 21, 650), 650, "m"), TINTA, .15),
        (texto("Cabe, mas aperta.", 34, x, p[1] + p[3] + 45, wght=480, nome="serif"), TINTA, .75),
        (texto("Sobrariam R$ 95 livres neste mês.", 21, x, p[1] + p[3] + 80, wght=420, nome="serif"), TINTA, 1.0),
        (texto("Comprei", 21, c[0] + c[2] / 2, c[1] + c[3] / 2 + 7, 85, 600, "m"), TINTA, .3),
        (texto("Deixei pra lá", 21, d[0] + d[2] / 2, d[1] + d[3] / 2 + 7, 90, 750, "m"), TINTA, .35)]


def textos_estreito(b, j):
    s, p, c, d = b
    x = p[0] + 1
    return [
        (texto("livre no mês", 12.5, s[0] + 7, s[1] + 18, cabe("livre no mês", s[2] - 12, 12.5, 600), 600), VERDE, 0),
        (texto("+ R$", 20, s[0] + 7, s[1] + 54, 72, 800) + texto("595", 34, s[0] + 7, s[1] + 88, 88, 850), CAL, .05),
        (texto("posso gastar", 14, p[0] + 7, p[1] + 18, 85, 650) + texto("500 reais numa alexa?", 14, p[0] + 7, p[1] + 34.5, cabe("500 reais numa alexa?", p[2] - 12, 14, 650), 650), TINTA, .15),
        (texto("Cabe, mas aperta.", 18.5, x, p[1] + p[3] + 20, wght=500, nome="serif"), TINTA, .75),
        (texto("Sobrariam R$ 95 livres.", 14, x, p[1] + p[3] + 37, wght=440, nome="serif"), TINTA, 1.0),
        (texto("Comprei", 13.5, c[0] + c[2] / 2, c[1] + c[3] / 2 + 4.7, 74, 620, "m"), TINTA, .3),
        (texto("Deixei pra lá", 13.5, d[0] + d[2] / 2, d[1] + d[3] / 2 + 4.7, 82, 750, "m"), TINTA, .35)]


LARGO = dict(largo=True, x=28, W=944, y=34, hR=190, vao=60, hA=300, hB=80, nar=(47, 56), ev=5, alt=572, traco=20, tracoR=40, raio=.8, narra=30,
             janR=172, lado=54, frase=59, pad=15, fw=88, quebra=[(0, 1, 2), (3,)], margem=26,
             app=[(.045, .11, .30, .78), (.385, .11, .57, .20), (.385, .70, .20, .19), (.605, .70, .35, .19)], textos=textos_largo,
             rede=(.06, .29, .88, .42), gap=8, larga=1.7, rot=24, pt=18,
             base=[("IA, vibe coding, low-code e nuvem AWS", 542, 940)], btam=52)
ESTREITO = dict(largo=False, x=10, W=300, y=14, hR=137, vao=29, hL=46, ar=7, ev=2, alt=417, traco=7, tracoR=15, tracoL=10, raio=.5, narra=15,
                janR=74, janA=52, lado=22, frase=30, pad=6.5, fw=84, quebra=[(0, 1, 2), (3,)], margem=13, desce=11,
                app=[(.04, .20, .29, .72), (.37, .20, .59, .255), (.37, .765, .215, .155), (.605, .765, .355, .155)], textos=textos_estreito,
                rede=(.05, .36, .90, .34), gap=4, larga=1.6, rot=14.5, pt=8,
                base=[("IA, vibe coding,", 364, 300), ("low-code e nuvem AWS", 398, 300)], btam=33)
ALT = "Eduardo Araújo. IA, vibe coding, low-code e nuvem AWS."


def capa(g):
    letras, pecas = nome(g) if g["largo"] else nome_estreito(g)
    w = g["W"] + 2 * g["x"]
    corpo = ret(0, 0, w, g["alt"], VERDE) + letras + historia(g, pecas) + frase_base(g)
    return svg(w, g["alt"], corpo, ALT)


def gera(pasta):
    (pasta / "capa.svg").write_text(capa(LARGO))
    (pasta / "capa-estreita.svg").write_text(capa(ESTREITO))
