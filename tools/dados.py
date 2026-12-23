"""Tudo o que é texto e link do perfil. É aqui que se atualiza."""
PORTFOLIO = "https://portfolio-eduardo-nu.vercel.app"
CREDLY = "https://www.credly.com/users/eduardo-araujo-dos-santos"

ABERTURA = "Eduardo Araújo. IA, vibe coding, low-code e nuvem AWS. Animação: o pedido “Quero criar um aplicativo” vira a tela do app Poupa e, depois, cinco serviços da AWS trabalhando em sequência."

SOBRE = """**Eu planejo, construo e coloco no ar.** Uso IA como apoio, com o Claude Code e o Lovable, para ganhar tempo, revisar e melhorar o que faço. Automatizo com o n8n e publico na nuvem.

Sou formado em Sistemas de Informação pela ULBRA e já passei por suporte, infraestrutura e desenvolvimento. Hoje estudo nuvem a fundo."""

CONTATO = [
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/eduardoa-s/"),
    ("email", "E-mail", "mailto:eduardoeko7@gmail.com"),
    ("whatsapp", "WhatsApp", "https://wa.me/5551998962893"),
    ("instagram", "Instagram", "https://www.instagram.com/eduardoaraujodossantos93/"),
]

CERTIFICACOES = {
    "cert-ai": "AWS Certified AI Practitioner, de dezembro de 2026, válida até 2029",
    "cert-cloud": "AWS Certified Cloud Practitioner, de outubro de 2026, válida até 2029",
    "cert-restart": "AWS re/Start Graduate, programa de formação em nuvem concluído",
}
CERT_TEXTO = f"""AWS Certified AI Practitioner e AWS Certified Cloud Practitioner, válidas até 2029, e AWS re/Start Graduate. [Conferir no Credly]({CREDLY}).

Também tenho formação em segurança da informação pelo programa Hackers do Bem."""

# De onde veio cada informação que aparece DENTRO das animações (confira antes de mudar):
#   capa, "Quero criar um aplicativo": primeira frase do PRD, README do poupa-money-buddy
#   capa, tela do Poupa: textos de src/lib/poupa/i18n.ts. Conta: livre 595 - 500 = 95; 500 passa de metade de 595, então "Cabe, mas aperta."
#   capa, cinco serviços: fluxo do clique no README do FORGE (CloudFront, API Gateway, SQS, Lambda, DynamoDB)
#   contador: README do FORGE. A fila junta os cliques, a Lambda lê em lote (até 50) e faz uma soma única no DynamoDB
#   poupa: "gastei 45 no mercado ontem" está no README; "uber 18 ontem" está em i18n.ts; categorias em categorias.ts
#   pedix: produto, preço e botão vêm da imagem do app no portfólio (assets/projects/pedix); PEDIDOS e colunas vêm de AdminPedidos.tsx
#   clínica: horário das 13h às 22h e régua de horas do próprio site
#   jobmatch: frase e lista de partes do perfil vêm da página inicial do app
#   api: AuthController, PersonController (GET {id} sem [Authorize]) e EmployeeController v1 (POST e POST {id}/download com [Authorize]).
#        Vale antes e depois do PR 2 do repositório

# chave (igual à de cartoes.py), nome, link do cartão, descrição da imagem, texto
PROJETOS = [
    ("contador", "Contador de acessos na AWS", "https://github.com/E-A-D-S/FORGE-CONTADOR-DE-ACESSOS",
     "Animação: os cliques esperam na fila do SQS, a Lambda grava o lote inteiro de uma vez e o DynamoDB soma.",
     "**[Contador de acessos na AWS](https://github.com/E-A-D-S/FORGE-CONTADOR-DE-ACESSOS)** (projeto FORGE). Conta interessados sem servidor, com fila, Lambda, DynamoDB e toda a infraestrutura em CloudFormation. Trabalho em equipe na Escola da Nuvem."),
    ("poupa", "Poupa", "https://poupa-money-buddy.lovable.app",
     "Animação: frases como “gastei 45 no mercado ontem” se separam em valor, categoria e data.",
     "**[Poupa](https://poupa-money-buddy.lovable.app)** ([código](https://github.com/E-A-D-S/poupa-money-buddy)). App de finanças que ajuda a decidir antes de gastar. Feito com vibe coding, com os prompts abertos no repositório."),
    ("pedix", "Pedix", "https://pedix-sigma.vercel.app",
     "Animação: cada lanche adicionado vira um pedido, que anda pelo quadro do dono: em produção, pronto e finalizado.",
     "**[Pedix](https://pedix-sigma.vercel.app)**. App de delivery com cardápio, carrinho, checkout e painel do dono. É uma demonstração, com dados fictícios."),
    ("clinica", "Clínica Escola", "https://clinica-ulbra.onrender.com",
     "Animação: a luz atravessa a sala da clínica das 13h às 22h e o abajur acende.",
     "**[Clínica Escola](https://clinica-ulbra.onrender.com)** ([código](https://github.com/E-A-D-S/clinica-ulbra)). Meu TCC de 2022, um sistema de gestão de pacientes que modernizei em 2026: papéis de acesso, 2FA, LGPD e visual novo, com apoio de IA na revisão. A hospedagem é gratuita e pode levar até 2 minutos para abrir. Projeto de portfólio, não é o site oficial da clínica."),
    ("jobmatch", "JobMatch", "https://jobmatch-career-spark.lovable.app",
     "Animação: experiências, formação, cursos e projetos soltos se encaixam em um perfil, preenchido parte por parte.",
     "**[JobMatch](https://jobmatch-career-spark.lovable.app)**. Organiza a trajetória profissional em um perfil estruturado. O gerador de currículo e a análise para sistemas de triagem estão em construção."),
    ("api", "API de viagens", "https://github.com/E-A-D-S/Journey-Rocketseat-TripUsecase",
     "Animação: quem entra recebe um token, e com ele as rotas de funcionários são liberadas.",
     "**[API de viagens](https://github.com/E-A-D-S/Journey-Rocketseat-TripUsecase)**. API REST em C# .NET com JWT, versões de rota e testes."),
]
