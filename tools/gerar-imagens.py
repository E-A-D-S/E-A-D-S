#!/usr/bin/env python3
"""Gera as imagens do perfil (capa, blocos da stack e botões de contato).

Uso: python3 tools/gerar-imagens.py <pasta icons do simple-icons> <pasta assets/tools do portfolio>
As imagens ficam no próprio repositório: nada depende de serviço externo e o
bloco escuro garante contraste no modo claro e no modo escuro do GitHub.
"""
import re, sys, pathlib
SI, PF = map(pathlib.Path, sys.argv[1:3])
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
FONTE = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

def miolo(p):
    s = p.read_text()
    vb = re.search(r'viewBox="([^"]+)"', s)[1]
    s = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<title>.*?</title>", "", s, flags=re.S)
    return vb, re.search(r"<svg[^>]*>(.*)</svg>", s, re.S)[1].strip()

def icone(p, cor, x, y, t):
    vb, m = miolo(p)
    if cor: m = re.sub(r'fill="(?!none)[^"]*"', f'fill="{cor}"', m)
    # letras da AWS sao azul-escuras no original; no bloco escuro ficam claras
    m = m.replace("#252F3E", "#F0F3F6")
    f = f' fill="{cor}"' if cor else ""
    return f'<svg x="{x}" y="{y}" width="{t}" height="{t}" viewBox="{vb}"{f}>{m}</svg>'

STACK = [  # arquivo, nome, origem, cor (None = cores do proprio arquivo)
 ("claude-code","Claude Code",SI/"claude.svg","#D97757"),("chatgpt","ChatGPT",PF/"openai.svg","#F0F3F6"),
 ("lovable","Lovable",PF/"lovable.svg","#FF6A8B"),("n8n","n8n",SI/"n8n.svg","#EA4B71"),
 ("ollama","Ollama",SI/"ollama.svg","#F0F3F6"),("openrouter","OpenRouter",SI/"openrouter.svg","#A5B4FC"),
 ("aws","AWS",PF/"aws.svg",None),("docker","Docker",SI/"docker.svg","#2496ED"),
 ("vercel","Vercel",SI/"vercel.svg","#F0F3F6"),("supabase","Supabase",SI/"supabase.svg","#3FCF8E"),
 ("postgresql","PostgreSQL",SI/"postgresql.svg","#6FA3D8"),("mysql","MySQL",SI/"mysql.svg","#8FD0E8"),
 ("python","Python",SI/"python.svg","#FFD43B"),("dotnet","C# / .NET",SI/"dotnet.svg","#9B7BEA"),
 ("angular","Angular",SI/"angular.svg","#F0437A"),("typescript","TypeScript",SI/"typescript.svg","#4B8FE2"),
 ("laravel","Laravel",SI/"laravel.svg","#FF5A4D"),("git","Git",SI/"git.svg","#F05032"),
]
for arq, nome, p, cor in STACK:
    (OUT/"stack"/f"{arq}.svg").write_text(
     f'<svg xmlns="http://www.w3.org/2000/svg" width="104" height="96" viewBox="0 0 104 96" role="img" aria-label="{nome}">'
     f'<rect x="1" y="1" width="102" height="94" rx="14" fill="#151B23" stroke="#30363D"/>'
     f'{icone(p,cor,33,15,38)}<text x="52" y="78" text-anchor="middle" font-family="{FONTE}" font-size="13" font-weight="600" fill="#E6EDF3">{nome}</text></svg>\n')

CONTATO = [("portfolio","Portfólio",None,"#3FB950","#0D1117"),("linkedin","LinkedIn",None,"#0A66C2","#FFFFFF"),
 ("gmail","E-mail",SI/"gmail.svg","#B3261E","#FFFFFF"),("whatsapp","WhatsApp",SI/"whatsapp.svg","#0B6B3A","#FFFFFF"),
 ("instagram","Instagram",SI/"instagram.svg","#B02A5B","#FFFFFF"),("credly","Credly",SI/"credly.svg","#C2410C","#FFFFFF")]
for arq, nome, p, fundo, txt in CONTATO:
    if arq == "credly": p = None
    w = int(len(nome)*8.6 + (58 if p else 36))
    ic = icone(p, txt, 15, 11, 18) if p else ""
    tx = (41 + (w-41-15)/2) if p else w/2
    (OUT/"contato"/f"{arq}.svg").write_text(
     f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="40" viewBox="0 0 {w} 40" role="img" aria-label="{nome}">'
     f'<rect width="{w}" height="40" rx="9" fill="{fundo}"/>{ic}<text x="{tx:.0f}" y="25.5" text-anchor="middle" font-family="{FONTE}" font-size="15" font-weight="600" fill="{txt}">{nome}</text></svg>\n')

ACC="#3FB950"
nos=[("ideia",110),("IA",370),("código",630),("nuvem",890)]
fluxo="".join(f'<path d="M{a+75} 268H{b-75}" stroke="#30363D" stroke-width="3"/><circle r="6" cy="268" fill="{ACC}" class="p" style="--a:{a+75}px;--b:{b-75}px;animation-delay:{i*.8}s"/>' for i,((_,a),(_,b)) in enumerate(zip(nos,nos[1:])))
fluxo+="".join(f'<rect x="{x-75}" y="238" width="150" height="60" rx="14" fill="#151B23" stroke="{ACC if i==3 else "#3D444D"}" stroke-width="2"/><text x="{x}" y="277" text-anchor="middle" font-size="27" font-weight="600" fill="#E6EDF3">{n}</text>' for i,(n,x) in enumerate(nos))
(OUT/"capa.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" role="img" aria-label="Eduardo Araújo. IA, vibe coding, low-code e nuvem AWS.">
<style>.p{{opacity:0;animation:c 3.2s linear infinite}}@keyframes c{{0%{{transform:translateX(var(--a));opacity:0}}5%{{opacity:1}}22%{{opacity:1}}25%{{transform:translateX(var(--b));opacity:0}}100%{{transform:translateX(var(--b));opacity:0}}}}@media (prefers-reduced-motion:reduce){{.p{{animation:none}}}}</style>
<rect x="1" y="1" width="998" height="338" rx="22" fill="#0D1117" stroke="#30363D" stroke-width="2"/>
<g font-family="{FONTE}"><text x="36" y="104" font-size="70" font-weight="750" letter-spacing="-1.5" fill="#F0F6FC">Eduardo Araújo</text>
<text x="38" y="166" font-size="35" fill="#B7C0CA">IA, vibe coding, low-code e nuvem AWS</text>{fluxo}</g></svg>
''')
