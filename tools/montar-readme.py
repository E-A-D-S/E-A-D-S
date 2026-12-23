#!/usr/bin/env python3
"""Gera todas as imagens e monta o README.md. Uso: python3 tools/montar-readme.py"""
import pathlib
import re
import capa, cartoes, certificacoes, ferramentas, secoes
from dados import *

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CENAS = RAIZ / "assets" / "cenas"
CENAS.mkdir(parents=True, exist_ok=True)
CORTE = 940  # até esta largura de janela entra o desenho estreito

n_ferr = sum(len(g[2]) for g in ferramentas.GRUPOS)
capa.gera(CENAS)
n_cert = sum(l[4] == "AWS Certified" for l in certificacoes.LINHAS)  # o re/Start é formação, não certificação
secoes.gera(CENAS, (n_cert, n_ferr, len(PROJETOS)))
certificacoes.gera(CENAS, CERTIFICACOES)
ferramentas.gera(CENAS)
cartoes.gera(CENAS, {k: nome for k, nome, *_ in PROJETOS})

# cópia parada em arquivo próprio: o Chrome não repassa "reduzir movimento" para dentro de <img>
PARADAS = CENAS / "paradas"
PARADAS.mkdir(exist_ok=True)
for f in CENAS.glob("*.svg"):
    m = re.match(r'(<svg.*?</title>)<style>.*?</style>.*<g class="p">(.*)</g></svg>', f.read_text(), re.S)
    if m:
        (PARADAS / f.name).write_text(f"{m[1]}{m[2]}</svg>\n")


def cena(arq, alt, link=None, estreito=None):
    e = estreito or f"{arq}-estreito"
    calmo = "(prefers-reduced-motion: reduce)"
    p = (f'<picture><source media="{calmo} and (max-width: {CORTE}px)" srcset="assets/cenas/paradas/{e}.svg">'
         f'<source media="{calmo}" srcset="assets/cenas/paradas/{arq}.svg">'
         f'<source media="(max-width: {CORTE}px)" srcset="assets/cenas/{e}.svg">'
         f'<img src="assets/cenas/{arq}.svg" width="100%" align="top" alt="{alt}"></picture>')
    return f'<a href="{link}">{p}</a>' if link else p


selos = [RAIZ / "assets/badges" / f"{a}.png" for a in ("aws-ai-practitioner", "aws-cloud-practitioner", "aws-restart-graduate")]
bloco_selos = ""
if all(s.exists() for s in selos):  # os selos oficiais entram sozinhos quando os três arquivos estiverem na pasta
    bloco_selos = '<p align="center">' + " ".join(f'<a href="{CREDLY}"><img src="assets/badges/{s.name}" width="30%" alt="Selo oficial: {a}"></a>' for s, a in zip(selos, CERTIFICACOES.values())) + "</p>\n\n"

lista = "\n".join(f"- **{'IA, vibe coding e low-code' if g[1] == 'IA' else g[0].capitalize()}:** " + ", ".join(nm for _, nm in g[2]) for g in ferramentas.GRUPOS)
proj = "\n\n".join(f"<p>{cena(k, f'{nome}. {alt}', link)}</p>\n\n{txt}" for k, nome, link, alt, txt in PROJETOS)

readme = f'''<p>{cena("capa", ABERTURA, PORTFOLIO, "capa-estreita")}{cena("portfolio", "Abrir o portfólio", PORTFOLIO)}</p>

{SOBRE}

<p>
{chr(10).join(f'  <a href="{u}"><img src="assets/cenas/contato-{a}.svg" height="44" alt="{nm}"></a>' for a, nm, u in CONTATO)}
</p>

<h3>{cena("titulo-certificacoes", "Certificações")}</h3>

<p>{"".join(cena(a, t, CREDLY) for a, t in CERTIFICACOES.items())}</p>

{bloco_selos}{CERT_TEXTO}

<h3>{cena("titulo-ferramentas", "O que eu uso")}</h3>

<p>{cena("ferramentas", "Circuito com as 18 ferramentas da lista abaixo, em quatro etapas: IA e low-code, código, dados e nuvem.")}</p>

{lista}

<h3>{cena("titulo-projetos", "Projetos")}</h3>

{proj}
'''
(RAIZ / "README.md").write_text(readme)
print("README.md e", len(list(CENAS.glob("*.svg"))), "imagens prontas")
