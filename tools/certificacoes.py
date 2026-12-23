"""Certificações: cada nome ocupa a linha inteira e a letra-janela mostra a validade."""
from motor import *
from cores import *

LINHAS = [  # arquivo, palavras, (linha, letra) da janela, tipo, legenda, texto da janela, atraso
    ("cert-ai", ("AI", "PRACTITIONER"), 8, "O", "AWS Certified", "dezembro de 2026", "vale até 2029", 0),
    ("cert-cloud", ("CLOUD", "PRACTITIONER"), 8, "O", "AWS Certified", "outubro de 2026", "vale até 2029", 1.2),
    ("cert-restart", ("RE/START", "GRADUATE"), 3, "D", "AWS", "formação em nuvem", "concluído", 2.4),
]


def linha(pal, j, tipo, leg, data, janela_txt, atraso, largo, ultima, titulo_):
    W, mx = (1000, 28) if largo else (320, 10)
    T = Tempo(12.5)
    a = 2.2 + atraso
    b, z, y_ = a + 1.1, a + 5.6, a + 6.7
    if largo:
        H, tl, topo, h = 184, 48, 68, 92
        p, jj, cx = " ".join(pal), len(pal[0]) + 1 + j, (mx, topo, W - 2 * mx, h)
        nar, janR, tr, trR, vao = 640 / len(p), 74, 12, 20, 4
    else:
        H, tl, topo, h = 152, 26, 88, 50
        p, jj, cx = pal[1], j, (mx, topo, W - 2 * mx, h)
        nar, janR, tr, trR, vao = 178 / len(p), 32, 5, 9, 1.5

    def aberto(t, i, n_):
        at = abs(i - jj) * .02
        if t < z:
            return elastica((t - a - at) / (b - a - .35), .03)
        return 1 - elastica((t - z - at) / (y_ - z - .35), .03)
    f, l, dentro, _ = palavra(T, p, jj, tipo, cx, janR, nar, tr, trR, aberto, [(a, b), (z, y_)], TINTA, VERDE, vao=vao, raio=.8)
    corpo = ret(0, 0, W, H, CAL)
    ta = 27 if largo else 15.5
    curta = not largo and len(pal[0]) < 3
    if curta:  # palavra curta não se deforma: cresce e divide a linha com a legenda
        corpo += cam(texto(leg, 14.5, W - mx, 55, 90, 750, "f") + texto(data, 14.5, W - mx, 76, 80, 550, "f"), TINTA)
    else:
        corpo += cam(texto(leg, ta, mx, tl, 95, 750) + texto(data, ta, W - mx, tl, 90, 550, "f"), TINTA)
    if not largo:
        r, lr, tr_, hr = pal[0], (168 if curta else W - 2 * mx), (13 if curta else 38), (67 if curta else 42)
        tot = sum(glifo(ch, 120, 900)[0] for ch in r)
        cm, xx = [], mx
        for ch in r:
            wl = glifo(ch, 120, 900)[0] / tot * (lr - 1.5 * (len(r) - 1))
            cm += letra(ch, xx, tr_, wl, hr, 900)
            xx += wl + 1.5
        corpo += cam(escreve(cm), TINTA)
    corpo += f + l
    d1 = dentro(b + .5)
    d0 = dentro(0)
    lado = min(d0[2], d0[3]) * .5

    def q(t):
        d = dentro(t)
        return d[0] + d[2] / 2 - lado / 2, d[1] + d[3] / 2 - lado / 2, lado, lado
    m = 6 if largo else 3
    cheio = (d1[0] + m, d1[1] + m, d1[2] - 2 * m, d1[3] - 2 * m)
    qs = [(0, q(0))] + [(a + (b - a) * i / 6, q(a + (b - a) * i / 6), "l") for i in range(7)] + [(b + .55, cheio, "o"), (z - .6, cheio), (z - .05, q(b + .5))] + \
         [(z + (y_ - z) * i / 6, q(z + (y_ - z) * i / 6), "l") for i in range(7)]
    corpo += T.bloco(qs, PEDIDO)
    tam = min(cheio[3] * .58, 34 if largo else 19)
    wd = cabe(janela_txt, cheio[2] - tam * .7, tam, 750, wmax=100)
    corpo += T.surge(cam(texto(janela_txt, tam, cheio[0] + cheio[2] / 2, cheio[1] + cheio[3] / 2 + tam * .33, wd, 750, "m"), TINTA),
                     [(0, 0), (b + .3, 0), (b + .6, 1), (z - .75, 1), (z - .55, 0)])
    if not ultima:
        corpo += ret(mx, H - 3, W - 2 * mx, 3, TINTA)
    return svg(W, H, corpo, titulo_)


def gera(pasta, titulos=None):
    for i, (arq, pal, j, tipo, leg, data, jt, at) in enumerate(LINHAS):
        t = (titulos or {}).get(arq, " ".join(pal))
        for s, g in (("", True), ("-estreito", False)):
            (pasta / f"{arq}{s}.svg").write_text(linha(pal, j, tipo, leg, data, jt, at, g, i == len(LINHAS) - 1, t))
