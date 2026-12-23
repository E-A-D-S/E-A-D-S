"""Títulos das seções, faixa do portfólio e botões de contato."""
from motor import *
from cores import *


def titulo(p, j, dentro_txt, largo, dur=15, a=4.2, faixa=False, alt_txt=None):
    W, mx = (1000, 28) if largo else (320, 10)
    tem_ac = any(ch in "ÕÇÍÓ" for ch in p)
    if faixa:
        H, topo, h = (118, 26, 66) if largo else (62, 13, 36)
        if tem_ac:
            topo += 9 if largo else 5
            H += 9 if largo else 5
    else:
        H, topo, h = (158, 26, 106) if largo else (92, 13, 66)
        if tem_ac:
            topo, H = topo + (20 if largo else 13), H + (38 if largo else 24)
    campo, tinta, fundo = (TINTA, VERDE, MATA) if faixa else (VERDE, TINTA, CAL)
    T = Tempo(dur)
    b, z, y_ = (a + .95, a + 2.85, a + 3.75) if faixa else (a + 1.1, a + 5.2, a + 6.4)

    def aberto(t, i, n_):
        at = abs(i - j) * .025
        if t < z:
            return elastica((t - a - at) / (b - a - .3), .03)
        return 1 - elastica((t - z - at) / (y_ - z - .3), .03)
    nn = len(p.replace(" ", ""))
    nar = (560 if largo else 158) / nn if not faixa else (620 if largo else 205) / nn
    janR = (h * .86 if largo else h * .56)
    trR = (h * .235 if largo else h * .17)
    f, l, dentro, _ = palavra(T, p, j, "O", (mx, topo, W - 2 * mx, h), janR, nar, 13 if largo else 5.5, trR, aberto, [(a, b), (z, y_)], tinta, fundo,
                              vao=4 if largo else 1.5, raio=.8)
    d0, d1 = dentro(0), dentro(b + .5)
    lado = min(d0[2] * .62, d0[3] * .5)

    def q(t):
        d = dentro(t)
        return d[0] + d[2] / 2 - lado / 2, d[1] + d[3] / 2 - lado / 2, lado, lado
    m = 8 if largo else 4
    corpo = ret(0, 0, W, H, campo) + f + l
    seg = [(0, q(0))] + [(a + (b - a) * i / 6, q(a + (b - a) * i / 6), "l") for i in range(7)]
    vol = [(z + (y_ - z) * i / 6, q(z + (y_ - z) * i / 6), "l") for i in range(7)]
    if faixa:  # o bloco atravessa a janela: é a porta abrindo
        g_ = d1[3] - 2 * m
        esq = (d1[0] + m, d1[1] + m, g_, g_)
        dir_ = (d1[0] + d1[2] - m - g_, esq[1], g_, g_)
        cheio = (esq[0], esq[1], d1[2] - 2 * m, g_)
        mv = [(b + .35, esq), (b + .7, cheio, "i"), (b + 1.1, dir_, "o"), (b + 1.35, dir_), (z - .05, q(b + .5))]
        corpo += T.bloco(seg + mv + vol, PEDIDO)
    else:  # o bloco se estica e vira o resumo da seção
        cheio = (d1[0] + m, d1[1] + m, d1[2] - 2 * m, d1[3] - 2 * m)
        mv = [(b + .6, cheio, "o"), (z - .6, cheio), (z - .05, q(b + .5))]
        corpo += T.bloco(seg + mv + vol, PEDIDO)
        tam = min(cheio[3] * .56, 40 if largo else 24)
        wd = cabe(dentro_txt, cheio[2] - tam * .7, tam, 750, wmax=100)
        while largura(dentro_txt, tam, wd, 750) > cheio[2] - tam * .5:
            tam -= .5
        corpo += T.surge(cam(texto(dentro_txt, tam, cheio[0] + cheio[2] / 2, cheio[1] + cheio[3] / 2 + tam * .33, wd, 750, "m"), TINTA),
                         [(0, 0), (b + .35, 0), (b + .65, 1), (z - .75, 1), (z - .55, 0)])
    return svg(W, H, corpo, alt_txt or p.capitalize())


def botao(nome):
    tam, h = 18, 44
    w = round(largura(nome, tam, 82, 750) + 30)
    return svg(w, h, ret(0, 0, w, h, VERDE) + cam(texto(nome, tam, w / 2, h / 2 + 6.1, 82, 750, "m"), TINTA), nome)


CONTATO = [("linkedin", "LinkedIn"), ("email", "E-mail"), ("whatsapp", "WhatsApp"), ("instagram", "Instagram")]


def gera(pasta, qtd=(2, 18, 6)):
    for s, g in (("", True), ("-estreito", False)):
        (pasta / f"titulo-certificacoes{s}.svg").write_text(titulo("CERTIFICAÇÕES", 10, f"{qtd[0]} da AWS", g, 13, 2.4, alt_txt="Certificações"))
        (pasta / f"titulo-ferramentas{s}.svg").write_text(titulo("O QUE EU USO", 11, f"{qtd[1]} ferramentas", g, 14, 3.2, alt_txt="O que eu uso"))
        (pasta / f"titulo-projetos{s}.svg").write_text(titulo("PROJETOS", 2, f"{qtd[2]} para ver", g, 13.5, 2.8, alt_txt="Projetos"))
        (pasta / f"portfolio{s}.svg").write_text(titulo("ABRIR O PORTFÓLIO", 16, "", g, 22, 18.2, faixa=True, alt_txt="Abrir o portfólio"))
    for a, nm in CONTATO:
        (pasta / f"contato-{a}.svg").write_text(botao(nm))
