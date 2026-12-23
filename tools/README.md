# Como atualizar o perfil

O texto e os links ficam em `dados.py`. As imagens nascem do código; não edite os SVG nem o `README.md` da raiz à mão.

```
pip install fonttools
python3 tools/montar-readme.py
```

Na primeira vez ele baixa quatro fontes livres (OFL) do Google Fonts para `tools/.fontes/` e confere se são as certas.

| Quero | Onde mexer |
|---|---|
| Mudar um texto ou link | `dados.py` |
| Certificação nova | uma linha em `LINHAS` (`certificacoes.py`), com a letra O ou D que vai abrir, e o texto em `CERTIFICACOES` (`dados.py`) |
| Selos oficiais da AWS | salvar os três PNG em `assets/badges/`: `aws-ai-practitioner.png`, `aws-cloud-practitioner.png` e `aws-restart-graduate.png`. Eles entram sozinhos |
| Projeto novo | uma função de cena e uma linha em `CARTOES` (`cartoes.py`), e o texto em `PROJETOS` (`dados.py`) |
| Trocar uma ferramenta | `GRUPOS` em `ferramentas.py` e o ícone oficial em `marcas/`. O circuito tem 18 paradas; para mudar a quantidade, ajuste `nx` e `ny` |

Todo número, rota, preço ou frase que aparece dentro de uma animação precisa ter a fonte anotada em `dados.py`, na lista acima de `PROJETOS`.

## Quando o visual novo da Clínica Escola for publicado
Em `dados.py`, na linha `"clinica"` de `PROJETOS`:

1. Troque o link do cartão (terceiro item) por `https://clinica-ulbra.onrender.com`.
2. Troque o texto (último item) por:

   ```
   **[Clínica Escola](https://clinica-ulbra.onrender.com)** ([código](https://github.com/E-A-D-S/clinica-ulbra)). Meu TCC de 2022, um sistema de gestão de pacientes, refeito com IA em 2026: papéis de acesso, 2FA, LGPD e visual novo. A hospedagem é gratuita e pode levar até 2 minutos para abrir. Projeto de portfólio, não é o site oficial da clínica.
   ```
3. Rode `python3 tools/montar-readme.py`.

## A regra do desenho
Uma letra do nome (O, D ou P) é a janela. Ela abre e as outras cedem espaço, sem deformar o traço. O bloco laranja é o pedido: só ele usa essa cor de destaque.

- O primeiro quadro de cada imagem é sempre completo. É ele que aparece para quem pede menos movimento.
- No celular o nome fica sempre inteiro: a janela desce da letra e abre embaixo dele.
- Com a janela aberta, nenhum cartão fica mais de 5 segundos sem se mexer.
- Cada imagem tem duas versões: a larga e a `-estreito`, usada em janela de até 940 px.
- Nada de fonte, imagem ou script externo dentro do SVG: o GitHub bloqueia.

Ícones: [LobeHub Icons](https://github.com/lobehub/lobe-icons) (MIT) e [Simple Icons](https://simpleicons.org) (CC0). As marcas pertencem às suas empresas e indicam apenas as ferramentas usadas.
