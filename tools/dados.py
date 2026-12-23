"""Tudo o que é texto e link do perfil. É aqui que se atualiza."""
PORTFOLIO = "https://portfolio-eduardo-nu.vercel.app"
CREDLY = "https://www.credly.com/users/eduardo-araujo-dos-santos"

ABERTURA = "Eduardo Araújo. IA, vibe coding, low-code e nuvem AWS. Animação: o pedido “Quero criar um aplicativo” vira a tela do app Poupa e, depois, cinco serviços da AWS trabalhando em sequência."

SOBRE = """**Eu descrevo, a IA constrói comigo e a nuvem põe no ar.** Uso o Claude Code e o Lovable para tirar ideias do papel, automatizo com o n8n e publico na nuvem.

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

# chave (igual à de cartoes.py), nome, link do cartão, descrição da imagem, texto
PROJETOS = [
    ("contador", "Contador de acessos na AWS", "https://github.com/E-A-D-S/FORGE-CONTADOR-DE-ACESSOS",
     "Animação: os cliques esperam na fila do SQS, a Lambda grava em lote e o DynamoDB soma.",
     "**[Contador de acessos na AWS](https://github.com/E-A-D-S/FORGE-CONTADOR-DE-ACESSOS)**. Conta interessados sem servidor, com fila, Lambda, DynamoDB e toda a infraestrutura em CloudFormation. Trabalho em equipe na Escola da Nuvem."),
    ("poupa", "Poupa", "https://poupa-money-buddy.lovable.app",
     "Animação: a frase “gastei 45 no mercado ontem” se separa em valor, categoria e data.",
     "**[Poupa](https://poupa-money-buddy.lovable.app)** ([código](https://github.com/E-A-D-S/poupa-money-buddy)). App de finanças que ajuda a decidir antes de gastar. Feito com vibe coding, com os prompts abertos no repositório."),
    ("pedix", "Pedix", "https://pedix-sigma.vercel.app",
     "Animação: um lanche é adicionado e o pedido anda pelo painel do dono até ser finalizado.",
     "**[Pedix](https://pedix-sigma.vercel.app)**. App de delivery com cardápio, carrinho, checkout e painel do dono. É uma demonstração, com dados fictícios."),
    ("clinica", "Clínica Escola", "https://github.com/E-A-D-S/clinica-ulbra",
     "Animação: a luz atravessa a sala da clínica das 13h às 22h e o abajur acende.",
     "**[Clínica Escola](https://github.com/E-A-D-S/clinica-ulbra)**. Meu TCC de 2022, um sistema de gestão de pacientes, refeito com IA em 2026: papéis de acesso, 2FA, LGPD e visual novo. O visual do cartão ainda não foi publicado; a [versão no ar](https://clinica-ulbra.onrender.com) é a anterior e pode demorar até 1 minuto para abrir. Projeto de portfólio, não é o site oficial da clínica."),
    ("jobmatch", "JobMatch", "https://jobmatch-career-spark.lovable.app",
     "Animação: experiências, formação, cursos e projetos soltos se encaixam em um perfil organizado.",
     "**[JobMatch](https://jobmatch-career-spark.lovable.app)**. Organiza a trajetória profissional em um perfil estruturado. O gerador de currículo e a análise para sistemas de triagem estão em construção."),
    ("api", "API de viagens", "https://github.com/E-A-D-S/Journey-Rocketseat-TripUsecase",
     "Animação: com o token em mãos, as rotas de alterar e apagar são liberadas.",
     "**[API de viagens](https://github.com/E-A-D-S/Journey-Rocketseat-TripUsecase)**. API REST em C# .NET com JWT, versões de rota e testes."),
]
