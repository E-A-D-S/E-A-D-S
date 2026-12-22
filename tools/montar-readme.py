#!/usr/bin/env python3
"""Monta o README.md do perfil. Edite os textos aqui e rode: python3 tools/montar-readme.py"""
import pathlib
def t(*nomes): return "\n  ".join(f'<img src="assets/stack/{a}.svg" width="92" alt="{n}">' for a,n in nomes)
def c(a,n,u): return f'<a href="{u}"><img src="assets/contato/{a}.svg" height="36" alt="{n}"></a>'
CR="https://www.credly.com/users/eduardo-araujo-dos-santos"
IMG="https://images.credly.com/images/"
readme=f'''<p align="center">
  <img src="assets/capa.svg" width="100%" alt="Eduardo Araújo. IA, vibe coding, low-code e nuvem AWS. Da ideia à IA, da IA ao código, do código à nuvem.">
</p>

Tiro ideias do papel usando IA como parceira de desenvolvimento. Descrevo o que preciso, construo com o Claude Code e o Lovable, automatizo com o n8n e publico na nuvem. Sou formado em Sistemas de Informação pela ULBRA e já passei por suporte, infraestrutura e desenvolvimento. Hoje estudo nuvem a fundo.

<p align="center">
  {c("portfolio","Portfólio","https://portfolio-eduardo-nu.vercel.app")}
  {c("linkedin","LinkedIn","https://www.linkedin.com/in/eduardoa-s/")}
  {c("gmail","E-mail","mailto:eduardoeko7@gmail.com")}
  {c("whatsapp","WhatsApp","https://wa.me/5551998962893")}
  {c("instagram","Instagram","https://www.instagram.com/eduardoaraujodossantos93/")}
</p>

## Certificações AWS

<p align="center">
  <a href="{CR}"><img src="{IMG}4d4693bb-530e-4bca-9327-de07f3aa2348/image.png" width="30%" alt="AWS Certified AI Practitioner"></a>
  <a href="{CR}"><img src="{IMG}00634f82-b07f-4bbd-a6bb-53de397fc3a6/image.png" width="30%" alt="AWS Certified Cloud Practitioner"></a>
  <a href="{CR}"><img src="assets/badges/aws-restart-graduate.png" width="30%" alt="AWS re/Start Graduate"></a>
</p>

<p align="center">AI Practitioner e Cloud Practitioner válidas até 2029. <a href="{CR}">Conferir no Credly</a></p>

## O que eu uso

**IA, vibe coding e low-code**

<p>
  {t(("claude-code","Claude Code"),("chatgpt","ChatGPT"),("lovable","Lovable"),("n8n","n8n"),("ollama","Ollama"),("openrouter","OpenRouter"))}
</p>

**Nuvem e dados**

<p>
  {t(("aws","AWS"),("docker","Docker"),("vercel","Vercel"),("supabase","Supabase"),("postgresql","PostgreSQL"),("mysql","MySQL"))}
</p>

**Código**

<p>
  {t(("python","Python"),("typescript","TypeScript"),("dotnet","C# e .NET"),("angular","Angular"),("laravel","Laravel"),("git","Git"))}
</p>

## Projetos para ver

- **[Contador de acessos na AWS](https://github.com/E-A-D-S/FORGE-CONTADOR-DE-ACESSOS)**: contador de interessados sem servidor, com fila, Lambda, DynamoDB e toda a infraestrutura em CloudFormation. Trabalho em equipe na Escola da Nuvem.
- **[Poupa](https://poupa-money-buddy.lovable.app)** ([código](https://github.com/E-A-D-S/poupa-money-buddy)): app de finanças que ajuda a decidir antes de gastar. Feito com vibe coding, com os prompts abertos no repositório.
- **[Pedix](https://pedix-sigma.vercel.app)**: app de delivery com cardápio, carrinho, checkout e painel do dono. É uma demonstração, com dados fictícios.
- **[JobMatch](https://jobmatch-career-spark.lovable.app)**: organiza a trajetória profissional em um perfil estruturado. O gerador de currículo e a análise para sistemas de triagem estão em construção.
- **[Clínica Escola](https://clinica-ulbra.onrender.com)** ([código](https://github.com/E-A-D-S/clinica-ulbra)): meu [TCC de 2022](https://github.com/E-A-D-S/projeto-final-tcc), modernizado com IA em 2026, com papéis de acesso, 2FA e LGPD. O primeiro acesso pode demorar até 1 minuto.
- **[API de viagens](https://github.com/E-A-D-S/Journey-Rocketseat-TripUsecase)**: API REST em C# .NET com JWT, versões de rota e testes.

Também tenho formação em segurança da informação pelo programa Hackers do Bem.
'''
pathlib.Path(__file__).resolve().parent.parent.joinpath("README.md").write_text(readme)
