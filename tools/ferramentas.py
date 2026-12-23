"""Ferramentas como circuito: um O enorme com 18 paradas. O seletor corre a pista e a palavra do meio cresce."""
import re
from motor import *
from cores import *

GRUPOS = [
    ("IA E LOW-CODE", "IA", [("claude-code", "Claude Code"), ("chatgpt", "ChatGPT"), ("lovable", "Lovable"), ("n8n", "n8n"), ("ollama", "Ollama"), ("openrouter", "OpenRouter")]),
    ("CÓDIGO", "CÓDIGO", [("python", "Python"), ("typescript", "TypeScript"), ("dotnet", "C# e .NET"), ("angular", "Angular"), ("laravel", "Laravel"), ("git", "Git")]),
    ("DADOS", "DADOS", [("supabase", "Supabase"), ("postgresql", "PostgreSQL"), ("mysql", "MySQL")]),
    ("NUVEM", "NUVEM", [("docker", "Docker"), ("aws", "AWS"), ("vercel", "Vercel")]),
]


GRANDE = {"mysql": 1.42, "n8n": 1.15, "aws": 1.15}  # desenhos com muito respiro dentro do próprio arquivo


def marca(arq, x, y, t):
    s = (AQUI / "marcas" / f"{arq}.svg").read_text()
    vb, cor, m = re.search(r'viewBox="([^"]+)" fill="([^"]+)">(.*)</svg>', s, re.S).groups()
    return f'<svg x="{n(x)}" y="{n(y)}" width="{n(t)}" height="{n(t)}" viewBox="{vb}" fill="{cor}">{m}</svg>'


def painel(largo):
    todas = [(gi, a, nm) for gi, g in enumerate(GRUPOS) for a, nm in g[2]]
    if largo:
        W, H, faixa, tile, ic, tl = 1000, 660, 128, 68, 40, 18.5
        x0, x1, y0, y1 = 92, 908, 88, 566
        nx, ny = 7, 2
    else:
        W, H, faixa, tile, ic, tl = 320, 640, 78, 42, 26, 12.6
        x0, x1, y0, y1 = 45, 275, 43, 591
        nx, ny = 4, 5
    # paradas no sentido do relógio, começando em cima à esquerda
    dx, dy = (x1 - x0) / (nx - 1), (y1 - y0) / (ny + 1)
    P = [(x0 + dx * i, y0) for i in range(nx)] + [(x1, y0 + dy * (i + 1)) for i in range(ny)] + \
        [(x1 - dx * i, y1) for i in range(nx)] + [(x0, y1 - dy * (i + 1)) for i in range(ny)]
    N = len(todas)
    assert len(P) == N, "o circuito tem 18 paradas: ajuste nx e ny se mudar o número de ferramentas"
    passo, ini = .78, 3.4
    T = Tempo(ini + passo * N + 1.6)
    corpo = ret(0, 0, W, H, TINTA)
    fx, fy = x0 - faixa / 2 + (0 if largo else 1), y0 - faixa / 2 + (12 if largo else 7)
    fw, fh = x1 - x0 + faixa - (0 if largo else 2), y1 - y0 + faixa
    r = (56, 52) if largo else (24, 24)
    corpo += cam(escreve(caixa(fx, fy, fw, fh, r) + caixa(fx + faixa, fy + faixa, fw - 2 * faixa, fh - 2 * faixa, (34, 34) if largo else (14, 14), True)), MATA)

    # o seletor se estica até a próxima parada e puxa o resto do corpo
    e = 5 if largo else 3.5

    def cx(i):
        x, y = P[i % N]
        return x - tile / 2 - e, y - tile / 2 - e, tile + 2 * e, tile + 2 * e

    def uniao(a, b):
        x, y = min(a[0], b[0]), min(a[1], b[1])
        return x, y, max(a[0] + a[2], b[0] + b[2]) - x, max(a[1] + a[3], b[1] + b[3]) - y
    qs = [(0, cx(0))]
    chega = [0]
    for i in range(N):
        t = ini + i * passo
        qs += [(t, cx(i)), (t + .2, uniao(cx(i), cx(i + 1)), "i"), (t + .42, cx(i + 1), "o")]
        chega.append(t + .2)
    corpo += T.bloco(qs, PEDIDO, rx=5 if largo else 3)
    for i, (gi, a, nm) in enumerate(todas):
        x, y = P[i]
        corpo += ret(x - tile / 2, y - tile / 2, tile, tile, CAL, 3 if largo else 2) + marca(a, x - (ic * GRANDE.get(a, 1)) / 2, y - (ic * GRANDE.get(a, 1)) / 2, ic * GRANDE.get(a, 1))
        corpo += cam(texto(nm, tl, x, y + tile / 2 + e + tl * .95, cabe(nm, dx * .94 if largo else dx - 5, tl, 650, wmax=92), 650, "m"), CAL)

    # no meio, as quatro etapas dividem a mesma altura; a da vez toma o espaço das outras
    ix, iy, iw, ih = fx + faixa + (18 if largo else 7), fy + faixa + (20 if largo else 9), fw - 2 * faixa - (36 if largo else 14), fh - 2 * faixa - (40 if largo else 18)
    vao = 12 if largo else 7
    liv = ih - vao * 3
    tr, k = [], 0
    troca = []
    for g in GRUPOS:
        troca.append((ini - .5) if k == 0 else chega[k])
        k += len(g[2])
    fim = chega[N]
    D = .75

    def peso(t, g):
        a = elastica((t - troca[g]) / D, .04)
        z = elastica((t - (troca[g + 1] if g < 3 else fim)) / D, .04)
        return 1 + (a - z) * (2.6 if largo else 1.9) - .0
    trechos = [(t, t + D) for t in troca + [fim]]
    for g, (pl, pe, _i) in enumerate(GRUPOS):
        pal = pl if largo else pe
        rel = [.35 if c == " " else glifo(c, 100, 900)[0] for c in pal]
        v = 5 if largo else 2
        livw = iw - v * (len(pal) - 1)

        def des(t, g=g, pal=pal, rel=rel, livw=livw, v=v):
            ps = [peso(t, k_) for k_ in range(4)]
            hs = [p / sum(ps) * liv for p in ps]
            y = iy + sum(hs[:g]) + vao * g
            ac = any(c in "ÓÍÕ" for c in pal)
            h = hs[g]
            if ac:  # o acento mora dentro da própria linha
                y, h = y + h * .16, h * .84
            d, x = [], ix
            for c, r_ in zip(pal, rel):
                w = r_ / sum(rel) * livw
                if c != " ":
                    d += letra(c, x, y, w, h, 850)
                x += w + v
            return d
        ligado, deslig = troca[g], (troca[g + 1] if g < 3 else fim)
        cor = T.anima("fill", [(0, VERDE), (troca[0], VERDE), (troca[0] + .3, "#5E9C49" if g else VERDE)] + ([] if g == 0 else [(ligado, "#5E9C49"), (ligado + .3, VERDE)]) +
                      ([(deslig, VERDE), (deslig + .3, "#5E9C49")] if g < 3 else []) + ([(fim, "#5E9C49"), (fim + .4, VERDE)] if g < 3 else []))
        p = T.desenho(des, trechos, passos=8, fill=VERDE)
        corpo += p.replace("</path>", cor + "</path>")
    nomes = ". ".join(f"{g[0].capitalize() if g[1] != 'IA' else 'IA e low-code'}: " + ", ".join(nm for _, nm in g[2]) for g in GRUPOS)
    return svg(W, H, corpo, nomes)


def gera(pasta):
    (pasta / "ferramentas.svg").write_text(painel(True))
    (pasta / "ferramentas-estreito.svg").write_text(painel(False))
