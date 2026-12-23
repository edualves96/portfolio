"""Content for the project pages, English and Portuguese side by side.

Edit text here, then run:  python -I tools/build_projects.py
Each text is a pair: ("English", "Português").
Body blocks: ("p", pair) | ("ul", [pair, ...]) | ("specs", [(pair_label, pair_value), ...])
             | ("table", {"head": [pair, ...], "rows": [[pair, ...], ...]})
             | ("flow", [(pair_title, pair_detail), ...]) | ("note", pair) | ("devices", None) | ("hand", None)
Gallery items: {"src", "w", "h", "kind": "wide" | "phone", "cap": pair}
"""

ORDER = ["ezluga", "upcc", "findyourclub", "5aside", "vende-o-teu-carro", "ai-mentoring", "hands-3d", "football-bets", "gatebreaker-3d", "homecontrol", "hand-gestures", "drive-helper"]

PROJECTS = {
    # ------------------------------------------------------------------ EZLuga
    "ezluga": {
        "name": "EZLuga",
        "section": "products",
        "live": ("https://ezluga.pt", ("Visit ezluga.pt", "Visitar ezluga.pt")),
        "lead": (
            "A marketplace where people and companies in Portugal rent out equipment they already own, from a drill to a mini excavator. I co-founded it with a friend and built the product end to end.",
            "Um marketplace onde pessoas e empresas em Portugal alugam o equipamento que já têm, de um berbequim a uma mini escavadora. Cofundei-o com um amigo e construí o produto de ponta a ponta.",
        ),
        "facts": [
            (("Role", "Papel"), ("Co-founder & developer", "Cofundador e programador")),
            (("Team", "Equipa"), ("Two co-founders", "Dois cofundadores")),
            (("Status", "Estado"), ("Live in Portugal", "No ar em Portugal")),
        ],
        "stack": ["React", "TypeScript", "Go", "PostgreSQL", "Redis", "MinIO", "Docker", "Claude API", "Playwright"],
        "cover": {"src": "hero.webp", "w": 1600, "h": 1000, "alt": ("EZLuga home page: search, equipment categories and EZLuga Ads", "Página inicial da EZLuga: pesquisa, categorias de equipamento e EZLuga Ads")},
        "sections": [
            (("The idea", "A ideia"), [
                ("p", (
                    "Most equipment is bought for one job and then sits idle for months. EZLuga lets owners list it and lets anyone nearby find it, compare it and ask for it, with no middleman and no commission. Rental companies get a profile and visibility; private owners get extra income from what they already have.",
                    "A maioria do equipamento é comprado para uma obra e depois fica parado durante meses. A EZLuga deixa os donos anunciá-lo e qualquer pessoa por perto encontrá-lo, compará-lo e pedi-lo, sem intermediários e sem comissões. As empresas de aluguer ganham perfil e visibilidade; os particulares ganham um rendimento extra com o que já têm.",
                )),
            ]),
            (("What I built", "O que construí"), [
                ("ul", [
                    ("Public site in Portuguese, English and Spanish that also installs on the phone as an app: search by district, category and price, sort by nearest, listing pages, favourites, reviews, reports and verified profiles.",
                     "Site público em português, inglês e espanhol que também se instala no telemóvel como app: pesquisa por distrito, categoria e preço, ordenação pelos mais perto, páginas de anúncio, favoritos, avaliações, denúncias e perfis verificados."),
                    ("Companies answer requests on EZLuga itself: the request email carries a signed link that opens the request without signing in, with ready-made replies and call and email buttons; signed-in owners get a board that tracks each request from unread to rented.",
                     "As empresas respondem aos pedidos na própria EZLuga: o email do pedido traz um link assinado que abre o pedido sem iniciar sessão, com respostas prontas e botões para ligar ou enviar email; quem tem sessão iniciada tem um quadro que acompanha cada pedido de por ler até alugado."),
                    ("A step-by-step listing wizard that works on a phone and only asks you to sign in when you publish.",
                     "Um assistente de criação de anúncios passo a passo, pensado para o telemóvel, que só pede para iniciar sessão no momento de publicar."),
                    ("A request list: add several items, choose the dates and send everything in one go.",
                     "Uma lista de pedido: juntas vários equipamentos, escolhes as datas e envias tudo de uma vez."),
                    ("EZLuga Facilita: when a search finds nothing, describe what you need and the team looks for it.",
                     "EZLuga Facilita: quando a pesquisa não encontra nada, descreves o que precisas e a equipa procura por ti."),
                    ("A staff admin with three role levels: users, listings, reports, reviews, revenue, promotions, a supplier map and an audit log.",
                     "Um painel de administração com três níveis de permissões: utilizadores, anúncios, denúncias, avaliações, receitas, promoções, um mapa de fornecedores e um registo de auditoria."),
                    ("EZLuga Ads, paid placements for brands, and ZÉ, an AI assistant in testing that asks a few questions, recommends the right machine, searches live listings and drafts the request.",
                     "EZLuga Ads, espaços pagos para marcas, e o ZÉ, um assistente de IA em testes que faz algumas perguntas, recomenda a máquina certa, pesquisa anúncios reais e prepara o pedido."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("Site", "Site"), ("React 18, TypeScript, Vite, TanStack Query, shadcn/ui and Tailwind; its own i18n with a test that keeps the three languages in sync", "React 18, TypeScript, Vite, TanStack Query, shadcn/ui e Tailwind; i18n próprio com um teste que mantém as três línguas alinhadas")),
                    (("Admin", "Admin"), ("React 19 and TypeScript with Recharts; every permission is enforced by the API, not the browser", "React 19 e TypeScript com Recharts; todas as permissões são verificadas pela API, não pelo browser")),
                    (("API", "API"), ("Go with Echo and raw SQL on PostgreSQL 16 (no ORM), Redis for caching and rate limits, MinIO for photos; two databases, product and admin, with separate sign-in", "Go com Echo e SQL puro sobre PostgreSQL 16 (sem ORM), Redis para cache e limites de pedidos, MinIO para fotografias; duas bases de dados, produto e administração, com autenticação separada")),
                    (("Sign-in", "Autenticação"), ("Short-lived access tokens kept in memory, rotating refresh tokens in httpOnly cookies, two-factor codes for staff", "Tokens de acesso de curta duração guardados em memória, refresh tokens rotativos em cookies httpOnly, códigos de dois fatores para a equipa")),
                    (("Services", "Serviços"), ("Eupago payments, Resend and SMTP email, Web Push notifications, Prometheus metrics", "Pagamentos Eupago, email Resend e SMTP, notificações Web Push, métricas Prometheus")),
                    (("Privacy", "Privacidade"), ("Analytics (GA4, Cloudflare, Tag Manager) load only after the visitor accepts; marketing emails carry an opt-out page and are checked against Portugal's official opt-out list for businesses before they go out", "A análise de tráfego (GA4, Cloudflare, Tag Manager) só carrega depois de o visitante aceitar; os emails de marketing têm página para deixar de receber e são verificados contra a lista oficial de oposição das empresas antes de saírem")),
                    (("Quality", "Qualidade"), ("About 90 Go test files, Vitest with property-based tests, a Playwright end-to-end suite, the whole stack in Docker Compose", "Cerca de 90 ficheiros de testes em Go, Vitest com testes baseados em propriedades, uma suite end-to-end em Playwright, todo o sistema em Docker Compose")),
                ]),
            ]),
            (("Beyond the code", "Para lá do código"), [
                ("p", (
                    "A marketplace is half product, half getting the word out, so I built the tools around it too: a supplier map that finds rental companies from the business registry and Google Places (with a quota cap), an Instagram pipeline that renders HTML designs to images with Playwright (more than 50 posts and carousels so far), and a short launch film made in code.",
                    "Um marketplace é metade produto, metade divulgação, por isso também construí as ferramentas à volta: um mapa de fornecedores que encontra empresas de aluguer a partir do registo comercial e do Google Places (com limite de quota), um processo para o Instagram que transforma desenhos em HTML em imagens com o Playwright (mais de 50 publicações e carrosséis até agora) e um pequeno filme de lançamento feito em código.",
                )),
            ]),
        ],
        "gallery": [
            {"src": "search.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("Search with filters by place, price and subcategory.", "Pesquisa com filtros por local, preço e subcategoria.")},
            {"src": "listing.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("A listing: photos, the advertiser's profile and Add to request list.", "Um anúncio: fotografias, perfil do anunciante e Adicionar ao pedido.")},
            {"src": "request.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("Choosing the dates before sending a request.", "Escolher as datas antes de enviar o pedido.")},
            {"src": "facilita.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("EZLuga Facilita: describe what you can't find and the team looks for it.", "EZLuga Facilita: descreves o que não encontras e a equipa procura por ti.")},
            {"src": "m-create.webp", "w": 600, "h": 1222, "kind": "phone", "cap": ("Listing wizard on a phone: choosing the category.", "Criar anúncio no telemóvel: escolher a categoria.")},
            {"src": "m-details.webp", "w": 600, "h": 1222, "kind": "phone", "cap": ("Adding photos, title and description.", "Juntar fotografias, título e descrição.")},
            {"src": "m-partners.webp", "w": 600, "h": 1222, "kind": "phone", "cap": ("The page for rental companies that join as partners.", "A página para empresas de aluguer que se juntam como parceiras.")},
        ],
    },

    # ------------------------------------------------------------------ upcc.pt
    "upcc": {
        "name": "upcc.pt",
        "section": "products",
        "live": ("https://upcc.pt", ("Visit upcc.pt", "Visitar upcc.pt")),
        "lead": (
            "A self-protection app for the parish of Caranguejeira, in Leiria: today's risk and forecast, what to do in an emergency, push alerts, a way to report problems and an AI assistant you can talk to, in an app anyone installs straight from the website.",
            "Uma app de autoproteção para a freguesia de Caranguejeira, em Leiria: o risco e a previsão do dia, o que fazer numa emergência, alertas no telemóvel, uma forma de reportar problemas e um assistente de IA com quem se pode falar, numa app que qualquer pessoa instala diretamente a partir do site.",
        ),
        "facts": [
            (("Role", "Papel"), ("Outside developer for the local civil protection unit", "Programador externo para a unidade local de proteção civil")),
            (("Client", "Cliente"), ("Unidade Local de Proteção Civil de Caranguejeira", "Unidade Local de Proteção Civil de Caranguejeira")),
            (("Status", "Estado"), ("Live, version 0.16, installable on Android and iPhone", "No ar, versão 0.16, instalável em Android e iPhone")),
        ],
        "stack": ["PWA", "JavaScript", "Supabase", "Claude API", "Web Push", "GitHub Actions", "Pages CMS", "IPMA", "Open-Meteo", "OpenStreetMap"],
        "cover": {"phones": [
            {"src": "home.webp", "alt": ("upcc.pt home turned red: an active wildfire 7.7 km away", "Início do upcc.pt a vermelho: um incêndio ativo a 7,7 km")},
            {"src": "assistant.webp", "alt": ("The assistant: suggested questions, typed or spoken", "O assistente: perguntas sugeridas, escritas ou faladas")},
            {"src": "map.webp", "alt": ("The parish map with fires, meeting points and closed roads", "O mapa da freguesia com incêndios, pontos de encontro e estradas cortadas")},
        ], "w": 600, "h": 1298},
        "sections": [
            (("Why", "Porquê"), [
                ("p", (
                    "When a storm or a wildfire hits, people need clear, local information fast, often on a bad connection. I built this app for the Unidade Local de Proteção Civil de Caranguejeira as an outside developer: the unit owns the content and the message, I build and run the app.",
                    "Quando chega uma tempestade ou um incêndio, as pessoas precisam de informação clara e local, depressa, muitas vezes com pouca rede. Construí esta app para a Unidade Local de Proteção Civil de Caranguejeira como programador externo: o conteúdo e a mensagem são da unidade, eu construo e mantenho a app.",
                )),
                ("p", (
                    "It started as an offline guide. After a planning meeting with the unit at the end of November, it gained a forecast for the parish itself, a map that works without internet, push alerts, reports from residents, an admin area and an AI assistant, in about a week.",
                    "Começou como um guia offline. Depois de uma reunião de planeamento com a unidade no fim de novembro, ganhou uma previsão para a própria freguesia, um mapa que funciona sem internet, alertas no telemóvel, relatos dos moradores, uma área de administração e um assistente de IA, em cerca de uma semana.",
                )),
            ]),
            (("What it does", "O que faz"), [
                ("ul", [
                    ("Home shows the most serious local risk first: red for a fire within 10 km, then IPMA warnings, then green, with today's weather in the corner.",
                     "O início mostra primeiro o risco local mais grave: vermelho para um incêndio a menos de 10 km, depois os avisos do IPMA, depois verde, com o tempo de hoje ao canto."),
                    ("A forecast for Caranguejeira itself, with day cards and an hour slider for rain and gusts that shows the advice when they get dangerous.",
                     "Uma previsão para a própria Caranguejeira, com cartões por dia e um seletor por hora para chuva e rajadas que mostra o que fazer quando ficam perigosas."),
                    ("An AI assistant you can type or talk to: short answers in European Portuguese drawn only from the app's content, buttons to the right screens and tap-to-call numbers, a red Call 112 button when it spots an emergency, and answers read aloud.",
                     "Um assistente de IA a quem se escreve ou fala: respostas curtas em português europeu tiradas só do conteúdo da app, botões para os ecrãs certos e números para tocar e ligar, um botão vermelho Ligar 112 quando deteta uma emergência, e respostas lidas em voz alta."),
                    ("Push alerts by topic: a fire within 10 km, IPMA warnings, heavy rain in the next 12 hours, notices from the unit and the status of your own reports.",
                     "Alertas no telemóvel por tema: um incêndio a menos de 10 km, avisos do IPMA, chuva forte nas próximas 12 horas, avisos da unidade e o estado dos teus relatos."),
                    ("Report a situation, such as a fallen tree, a blocked road or flooding, with a photo and the place, and send suggestions; decided suggestions are published.",
                     "Reportar uma situação, como uma árvore caída, uma estrada cortada ou uma inundação, com fotografia e local, e enviar sugestões; as sugestões decididas ficam públicas."),
                    ("A parish map with fires, meeting points, reference places and closed roads that still works without internet.",
                     "Um mapa da freguesia com incêndios, pontos de encontro, locais de referência e estradas cortadas, que funciona sem internet."),
                    ("'What to do if…' guides, emergency kit and grab-bag checklists, a family plan, a drill timer, 'warn the family' by text message, and a Call 112 button always at the bottom.",
                     "Guias «O que fazer se…», listas do kit e da mochila, plano familiar, cronómetro de simulacro, «avisar a família» por SMS e um botão Ligar 112 sempre no fundo do ecrã."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("App", "App"), ("Plain HTML, CSS and JavaScript, no framework; a service worker caches it so it opens without a connection", "HTML, CSS e JavaScript simples, sem framework; um service worker guarda-a em cache para abrir sem rede")),
                    (("Server", "Servidor"), ("Supabase: Postgres with row-level security for reports, suggestions, road closures and admins, private photo storage, and an admin area with sign-in", "Supabase: Postgres com segurança por linha para relatos, sugestões, estradas cortadas e administradores, armazenamento privado de fotografias e uma área de administração com autenticação")),
                    (("Assistant", "Assistente"), ("A Supabase Edge Function calls Claude, Haiku by default: the app's content as a cached prompt of about 9,400 tokens plus the live situation, and a JSON answer whose links and phone numbers can only be the app's own. A monthly spend cap, hourly limits, no messages stored; the admin tab shows spend and usage", "Uma Edge Function do Supabase chama o Claude, Haiku por omissão: o conteúdo da app como prompt em cache de cerca de 9400 tokens mais a situação atual, e uma resposta JSON cujos links e números só podem ser os da própria app. Limite de gasto mensal, limites por hora, nenhuma mensagem guardada; o separador de administração mostra gastos e utilização")),
                    (("Alerts", "Alertas"), ("Web Push: a database trigger starts a GitHub Actions job that sends a unit notice in about a minute, with a 10-minute check as the fallback", "Web Push: um trigger na base de dados lança uma tarefa no GitHub Actions que envia um aviso da unidade em cerca de um minuto, com uma verificação de 10 em 10 minutos como recurso")),
                    (("Data", "Dados"), ("Fires from Fogos.pt and the forecast from Open-Meteo, fetched every 10 minutes by GitHub Actions so no key reaches the public app; IPMA for warnings, earthquakes and fire risk", "Incêndios do Fogos.pt e previsão do Open-Meteo, obtidos de 10 em 10 minutos pelo GitHub Actions para nenhuma chave chegar à app pública; IPMA para avisos, sismos e risco de incêndio")),
                    (("Map", "Mapa"), ("The parish's roads, rivers and 97 place names saved from OpenStreetMap (about 105 KB) and drawn by the app's own renderer, so the map works offline", "As estradas, rios e 97 topónimos da freguesia guardados a partir do OpenStreetMap (cerca de 105 KB) e desenhados pela própria app, para o mapa funcionar offline")),
                    (("Content", "Conteúdo"), ("Kit, contacts, guides and texts are JSON files the unit's editors change through Pages CMS forms; each save is a commit, live about a minute later", "Kit, contactos, guias e textos são ficheiros JSON que os editores da unidade alteram em formulários do Pages CMS; cada gravação é um commit, publicado cerca de um minuto depois")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "home.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Home: the most serious local risk comes first, here a real wildfire 7.7 km away when this was captured.", "Início: primeiro o risco local mais grave, aqui um incêndio real a 7,7 km no momento da captura.")},
            {"src": "assistant.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("The assistant: type or speak, with suggested questions to start.", "O assistente: escreve ou fala, com perguntas sugeridas para começar.")},
            {"src": "forecast.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("IPMA warnings, today's fire risk and the forecast for the parish.", "Avisos do IPMA, risco de incêndio de hoje e a previsão para a freguesia.")},
            {"src": "map.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("The parish map, stored on the phone so it works offline.", "O mapa da freguesia, guardado no telemóvel para funcionar offline.")},
            {"src": "notifications.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Push alerts, chosen by topic.", "Alertas no telemóvel, escolhidos por tema.")},
            {"src": "report.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Reporting a situation to the unit, with a photo and the place.", "Reportar uma situação à unidade, com fotografia e local.")},
            {"src": "fogos.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Active wildfires in the Leiria district, from Fogos.pt.", "Incêndios ativos no distrito de Leiria, do Fogos.pt.")},
            {"src": "agir.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("What to do if…: one guide per risk.", "O que fazer se…: um guia por risco.")},
            {"src": "kit.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Emergency kit: a checklist that adjusts to the household.", "Kit de emergência: uma lista que se ajusta ao agregado.")},
            {"src": "mochila.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Grab bag: what to take if you have to leave in minutes.", "Mochila: o que levar se tiveres de sair em minutos.")},
            {"src": "plano.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Family plan: who lives with you and what each person needs.", "Plano da família: quem vive contigo e o que cada pessoa precisa.")},
            {"src": "simulacro.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Drill mode with a timer.", "Simulacro com cronómetro.")},
        ],
    },

    # ------------------------------------------------------------------ FindYourClub
    "findyourclub": {
        "name": "FindYourClub",
        "section": "products",
        "live": ("https://findyourclub.pt", ("Visit findyourclub.pt", "Visitar findyourclub.pt")),
        "lead": (
            "A recruitment platform for sport: players, coaches, clubs and scouts post opportunities, apply and talk, in English and Portuguese. It launches with football and is built for any sport.",
            "Uma plataforma de recrutamento desportivo: jogadores, treinadores, clubes e olheiros publicam oportunidades, candidatam-se e conversam, em inglês e português. Arranca com o futebol e está feita para qualquer desporto.",
        ),
        "facts": [
            (("Role", "Papel"), ("Built solo: product, code, deploy and brand", "Feito a solo: produto, código, deploy e marca")),
            (("Users", "Utilizadores"), ("Players, coaches, clubs and scouts", "Jogadores, treinadores, clubes e olheiros")),
            (("Status", "Estado"), ("Online at findyourclub.pt", "Online em findyourclub.pt")),
        ],
        "stack": [".NET 10", "Blazor WebAssembly", "ASP.NET Core", "EF Core", "SQL Server", "Stripe", "Docker", "Caddy"],
        "cover": {"src": "hero.webp", "w": 1280, "h": 720, "alt": ("An opportunity on FindYourClub: a club looking for a forward (demo data)", "Uma oportunidade no FindYourClub: um clube à procura de um avançado (dados de demonstração)")},
        "sections": [
            (("The idea", "A ideia"), [
                ("p", (
                    "Grassroots and semi-professional sport still recruits through word of mouth and group chats. FindYourClub gives each side a profile and a place to say what they're looking for: a club that needs a goalkeeper coach, a player looking for a team, a scout looking for talent. It comes from my own life in football: I coach goalkeepers, and my first software project in school was a club management app.",
                    "O desporto de formação e semiprofissional ainda recruta de boca em boca e em grupos de mensagens. O FindYourClub dá a cada parte um perfil e um sítio para dizer o que procura: um clube que precisa de treinador de guarda-redes, um jogador à procura de equipa, um olheiro à procura de talento. Vem da minha vida no futebol: treino guarda-redes, e o meu primeiro projeto de software na escola foi uma aplicação de gestão de clubes.",
                )),
            ]),
            (("What I built", "O que construí"), [
                ("ul", [
                    ("Four profile types, player, coach, club and scout, with fields for each role, a completion bar and highlight-reel videos.",
                     "Quatro tipos de perfil, jogador, treinador, clube e olheiro, com campos próprios, barra de perfil completo e vídeos de destaques."),
                    ("An opportunity feed with infinite scroll and filters for wage, age, nationality, league level and distance, up to 500 km.",
                     "Um feed de oportunidades com scroll infinito e filtros por salário, idade, nacionalidade, nível de liga e distância, até 500 km."),
                    ("Applications with a chat per application, and ratings from both sides once one is accepted.",
                     "Candidaturas com um chat por candidatura e avaliações das duas partes depois de aceite."),
                    ("Ranks, Bronze to Platinum, that set the limits, a Stripe store to upgrade, boosted and pinned posts, and a 5% affiliate programme.",
                     "Ranks, do Bronze à Platina, que definem os limites, uma loja Stripe para subir de rank, publicações em destaque e afixadas, e um programa de afiliados com 5%."),
                    ("An admin area: post review queue, user management, verified badges and per-rank store settings.",
                     "Uma área de administração: fila de revisão de publicações, gestão de utilizadores, selos de verificado e configuração da loja por rank."),
                    ("Emails in both languages for every key event, and posts that expire on their own through a background worker.",
                     "Emails nas duas línguas para cada momento importante e publicações que expiram sozinhas através de um processo em segundo plano."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("Interface", "Interface"), ("Blazor WebAssembly on .NET 10 with Syncfusion components and English/Portuguese dictionaries", "Blazor WebAssembly em .NET 10 com componentes Syncfusion e dicionários de inglês e português")),
                    (("API", "API"), ("ASP.NET Core with EF Core code-first on SQL Server, ASP.NET Identity and JWT", "ASP.NET Core com EF Core code-first sobre SQL Server, ASP.NET Identity e JWT")),
                    (("Shared", "Partilhado"), ("One project of DTOs and constants used by both the API and the interface", "Um projeto de DTOs e constantes usado pela API e pela interface")),
                    (("Location", "Localização"), ("Profile locations geocoded with Nominatim to power the distance filter", "Localizações dos perfis geocodificadas com o Nominatim para o filtro por distância")),
                    (("Hosting", "Alojamento"), ("Docker Compose on a Hetzner server behind Caddy, deployed with a pull and a rebuild", "Docker Compose num servidor Hetzner atrás do Caddy, publicado com um pull e um rebuild")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "browse.webp", "w": 700, "h": 720, "kind": "wide", "cap": ("The opportunity feed (demo data).", "O feed de oportunidades (dados de demonstração).")},
            {"src": "dashboard.webp", "w": 1280, "h": 720, "kind": "wide", "cap": ("Dashboard: profile views, post views and applications over seven days.", "Dashboard: visitas ao perfil, às publicações e candidaturas em sete dias.")},
            {"src": "create.webp", "w": 1280, "h": 720, "kind": "wide", "cap": ("Posting an opportunity.", "Publicar uma oportunidade.")},
            {"src": "store.webp", "w": 1280, "h": 720, "kind": "wide", "cap": ("The store: four ranks and what each one unlocks.", "A loja: quatro ranks e o que cada um desbloqueia.")},
            {"src": "soon.webp", "w": 1280, "h": 632, "kind": "wide", "cap": ("The early-access page used before launch.", "A página de acesso antecipado usada antes do lançamento.")},
        ],
    },

    # ------------------------------------------------------------------ 5aside
    "5aside": {
        "name": "5aside",
        "section": "lab",
        "live": ("https://edualves96.github.io/peladinhas/", ("Try the demo (in Portuguese)", "Experimentar a demo")),
        "lead": (
            "A web app that runs a casual 5-a-side group: who's coming on Thursday, who can fill in, how to split the sides and who still owes for the pitch. It's in development, and you can already try the whole app in a demo.",
            "Uma app web que organiza um grupo de futebol de 5 entre amigos: quem vai na quinta, quem pode completar a equipa, como dividir os lados e quem ainda deve o campo. Está em desenvolvimento, e já podes experimentar a app inteira numa demonstração.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project: product and code", "Projeto pessoal: produto e código")),
            (("Status", "Estado"), ("In development: foundations live at 5aside.site, the whole app in the demo", "Em desenvolvimento: bases no ar em 5aside.site, a app inteira na demonstração")),
            (("Runs", "Corre"), ("On phones and computers, from one web app", "Em telemóveis e computadores, a partir de uma só app web")),
        ],
        "stack": ["React 19", "TypeScript", "Vite", "TanStack Router", "TanStack Query", "Tailwind CSS 4", "PWA", "Supabase", "Cloudflare"],
        "cover": {"phones": [
            {"src": "home.webp", "alt": ("5aside home: the next game has 6 of 10 players, four missing", "Início do 5aside: o próximo jogo tem 6 de 10 jogadores, faltam quatro")},
            {"src": "find.webp", "alt": ("Players near the pitch who are open to a game, each with an Invite button", "Jogadores perto do campo abertos para jogo, cada um com um botão Convidar")},
            {"src": "balance.webp", "alt": ("Two balanced sides of five, both averaging 6.6", "Duas equipas de cinco equilibradas, ambas com média de 6,6")},
        ], "w": 600, "h": 1298},
        "sections": [
            (("The idea", "A ideia"), [
                ("p", (
                    "A weekly game usually lives in a WhatsApp group, where the same questions get buried: who's coming, who can fill in, who paid for the pitch. 5aside answers them in one place. It has no chat on purpose: decisions happen in polls, and the banter stays on WhatsApp. A real group is lined up to be its first users.",
                    "Um jogo semanal costuma viver num grupo de WhatsApp, onde as mesmas perguntas se perdem: quem vai, quem pode completar, quem pagou o campo. O 5aside responde-lhes num só sítio. Não tem chat de propósito: as decisões tomam-se em sondagens e a conversa fica no WhatsApp. Já há um grupo real à espera para ser o primeiro a usá-lo.",
                )),
            ]),
            (("What you can do in the demo", "O que podes fazer na demonstração"), [
                ("ul", [
                    ("Answer Going, Maybe or Not going in one tap, and see how many players are still missing from the ten.",
                     "Responder Vou, Talvez ou Não vou num toque e ver quantos jogadores ainda faltam para os dez."),
                    ("Short of players? Find people near the pitch who are open to a game, shown only with an approximate distance, and invite one or all of them.",
                     "Falta gente? Encontrar pessoas perto do campo abertas para jogo, só com a distância aproximada, e convidar uma ou todas."),
                    ("Balance the sides from the captain's scores: goalkeepers are split first, then players are swapped until the averages are close. Only the captain and the admin see the scores.",
                     "Equilibrar as equipas a partir das pontuações do capitão: primeiro separam-se os guarda-redes, depois trocam-se jogadores até as médias ficarem próximas. Só o capitão e o admin veem as pontuações."),
                    ("Settle things in a poll, from the date of the team dinner to a new kick-off time.",
                     "Decidir em sondagens, da data do jantar da equipa a uma nova hora de jogo."),
                    ("Split the cost of the pitch and mark who has paid. It only keeps track; the app never moves money.",
                     "Dividir o custo do campo e marcar quem já pagou. Só regista; a app nunca mexe em dinheiro."),
                    ("Go through the whole start: create an account, create a team and invite players with a link.",
                     "Fazer o percurso inicial completo: criar conta, criar uma equipa e convidar jogadores com um link."),
                ]),
                ("note", (
                    "The team and players in the demo are invented. Everything you do stays in your browser, nothing is sent, and one button puts it back to the start. The app is in Portuguese.",
                    "A equipa e os jogadores da demonstração são inventados. Tudo o que fizeres fica no teu browser, nada é enviado, e um botão volta a pôr tudo como no início.",
                )),
            ]),
            (("Where it stands", "Em que ponto está"), [
                ("table", {
                    "head": [("Stage", "Fase"), ("What's in it", "O que inclui")],
                    "rows": [
                        [("Live", "No ar"), ("5aside.site: the app itself, installable on the phone and opening without a connection. Email sign-in and profiles are built, but not open to players yet", "5aside.site: a app em si, instalável no telemóvel e a abrir sem ligação. A entrada por email e o perfil já estão feitos, mas ainda não estão abertos aos jogadores")],
                        [("In the demo", "Na demonstração"), ("Teams, games and attendance, finding players, balancing sides, polls and pitch money, on sample data", "Equipas, jogos e presenças, encontrar jogadores, equilibrar equipas, sondagens e contas do campo, com dados de exemplo")],
                        [("Next", "A seguir"), ("Moving each of those to the real database, starting with teams, then reminders on the phone", "Passar cada uma dessas partes para a base de dados real, a começar pelas equipas, e depois lembretes no telemóvel")],
                        [("Later", "Mais tarde"), ("A team subscription, matches against other teams and tournaments", "Uma subscrição por equipa, jogos contra outras equipas e torneios")],
                    ],
                }),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("App", "App"), ("React 19 and TypeScript as a single-page app with Vite and TanStack Router, so moving between screens never needs the server", "React 19 e TypeScript numa single-page app com Vite e TanStack Router, para mudar de ecrã nunca depender do servidor")),
                    (("Offline", "Offline"), ("A service worker stores the app on the device, and TanStack Query keeps the last known data in the browser's own database", "Um service worker guarda a app no aparelho, e o TanStack Query mantém os últimos dados conhecidos na base de dados do browser")),
                    (("Sign-in", "Entrada"), ("A 6-digit email code instead of a link: on iPhone an email link opens in Safari, which would leave the installed app signed out", "Um código de 6 dígitos por email em vez de um link: no iPhone, o link do email abre no Safari e a app instalada continuava sem sessão")),
                    (("Server", "Servidor"), ("Supabase, with row-level security so each player can only read and change their own profile, and database tests that check it", "Supabase, com segurança por linha para cada jogador só ler e alterar o próprio perfil, e testes à base de dados que o confirmam")),
                    (("Demo", "Demonstração"), ("The same app built in a second mode, with an in-browser store shaped like the planned tables. Screens read data through one layer, so each feature can move to the server on its own; the real build carries none of the demo", "A mesma app compilada num segundo modo, com dados no browser organizados como as tabelas planeadas. Os ecrãs leem os dados através de uma só camada, por isso cada funcionalidade pode passar para o servidor à sua vez; a versão real não leva nada da demonstração")),
                    (("Quality", "Qualidade"), ("GitHub Actions runs the type check, linter, 36 unit tests and the database tests on every pull request; Cloudflare publishes the main branch", "O GitHub Actions corre a verificação de tipos, o linter, 36 testes unitários e os testes à base de dados em cada pull request; o Cloudflare publica o ramo principal")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "desk-home.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("On a computer: the next game, what's coming up and the open polls (demo).", "No computador: o próximo jogo, o que vem a seguir e as sondagens abertas (demonstração).")},
            {"src": "desk-team.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("The team as the captain sees it, with each player's score (demo).", "A equipa vista pelo capitão, com a pontuação de cada jogador (demonstração).")},
            {"src": "home.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Four players short for Thursday (demo).", "Faltam quatro jogadores para quinta-feira (demonstração).")},
            {"src": "find.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Finding players near the pitch (demo).", "Encontrar jogadores perto do campo (demonstração).")},
            {"src": "game.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Ten confirmed, four of them guests (demo).", "Dez confirmados, quatro deles convidados (demonstração).")},
            {"src": "balance.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Balanced sides: 6.6 against 6.6 (demo).", "Equipas equilibradas: 6,6 contra 6,6 (demonstração).")},
            {"src": "poll.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("A poll for the team dinner (demo).", "Uma sondagem para o jantar da equipa (demonstração).")},
            {"src": "money.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("Who has paid for the pitch, and the planned team subscription. Nothing is charged in the demo.", "Quem já pagou o campo, e a subscrição de equipa planeada. Na demonstração nada é cobrado.")},
        ],
    },

    # ------------------------------------------------------------------ Vende o Teu Carro
    "vende-o-teu-carro": {
        "name": "Vende o Teu Carro",
        "section": "lab",
        "live": ("https://edualves96.github.io/carsales/?demo", ("Open the prototype", "Abrir o protótipo")),
        "lead": (
            "A concept for selling a car privately without ever meeting the buyer. One company inspects the car, agrees the price with the owner, deals with the buyers and handles the payment. The interactive prototype covers the public site, the seller's dashboard and the staff area.",
            "Um conceito para vender um carro entre particulares sem nunca conhecer o comprador. Uma empresa inspeciona o carro, combina o preço com o dono, trata dos compradores e do pagamento. O protótipo interativo cobre o site público, o painel do vendedor e a área interna da equipa.",
        ),
        "facts": [
            (("Role", "Papel"), ("Design and development", "Design e desenvolvimento")),
            (("Status", "Estado"), ("Interactive prototype; a version with a real server has been started", "Protótipo interativo; já foi começada uma versão com servidor")),
            (("Runs", "Corre"), ("In the browser, installable on the phone", "No browser, instalável no telemóvel")),
        ],
        "stack": ["Next.js 16", "React 19", "TypeScript", "PWA", "GitHub Pages"],
        "cover": {"src": "desk-home.webp", "w": 1600, "h": 1000, "alt": ("Home page of the prototype: a car under a fitted cover in a dark, wood-panelled room, with the words “Sell your car. Never meet the buyer.”", "Página inicial do protótipo: um carro tapado numa sala escura forrada a madeira, com as palavras «Vende o teu carro. Nunca conheces o comprador.»")},
        "sections": [
            (("The idea", "A ideia"), [
                ("p", (
                    "Selling a car yourself usually means calls from strangers, haggling and visits that never happen. In this concept a company stands in the middle, so the seller and the buyer each talk only to it. A person sees the car and agrees the price with the owner before anything is published: there is no automatic valuation and no self-service listing.",
                    "Vender um carro por conta própria costuma significar chamadas de desconhecidos, regateio e visitas que nunca acontecem. Neste conceito há uma empresa no meio, e tanto o vendedor como o comprador falam só com ela. Uma pessoa vê o carro e combina o preço com o dono antes de se publicar o que quer que seja: não há avaliação automática nem anúncios feitos pelo próprio.",
                )),
                ("p", (
                    "The name means “Sell Your Car” and is still a working title.",
                    "O nome ainda é provisório.",
                )),
            ]),
            (("A quiet room", "Uma sala calma"), [
                ("p", (
                    "The car waits under a fitted cover in a dark room while someone else deals with the buyer. That picture sets the whole design: the main screens keep to one picture, one short sentence and one next step, with the details a press away.",
                    "O carro espera tapado numa sala escura enquanto outra pessoa trata do comprador. É essa imagem que define o design: os ecrãs principais ficam-se por uma imagem, uma frase curta e um passo seguinte, com os detalhes à distância de um toque.",
                )),
                ("p", (
                    "The first version was built around motorway signs and numbered exits. The redesign dropped all of that to say less on every screen. The staff area uses the same lettering on a light ground, because people read tables and fill in forms there for hours.",
                    "A primeira versão partia das placas de autoestrada e de saídas numeradas. O novo design deixou tudo isso para trás para dizer menos em cada ecrã. A área da equipa usa as mesmas letras sobre fundo claro, porque ali leem-se tabelas e preenchem-se formulários durante horas.",
                )),
            ]),
            (("One sale, six steps", "Uma venda, seis passos"), [
                ("p", (
                    "The seller and the staff follow the same six steps, so both always know where a sale stands.",
                    "O vendedor e a equipa seguem os mesmos seis passos, por isso ambos sabem sempre em que ponto está a venda.",
                )),
                ("flow", [
                    (("Call", "Chamada"), ("The owner asks for a call to talk about the car.", "O dono pede uma chamada para falar do carro.")),
                    (("Inspection", "Inspeção"), ("Staff check the car against a ten-point list and take the photos.", "A equipa verifica o carro com uma lista de dez pontos e tira as fotografias.")),
                    (("Agreed price", "Preço acordado"), ("Set with the owner by someone who has seen the car.", "Combinado com o dono por quem viu o carro.")),
                    (("Listing", "Anúncio"), ("Published with the photos and the inspection report.", "Publicado com as fotografias e o relatório da inspeção.")),
                    (("Buyer", "Comprador"), ("Questions, visits and offers all go through the company.", "Perguntas, visitas e propostas passam todas pela empresa.")),
                    (("Payment and handover", "Pagamento e entrega"), ("The buyer pays, the car is handed over and the seller gets the money.", "O comprador paga, o carro é entregue e o vendedor recebe o dinheiro.")),
                ]),
            ]),
            (("What you can try", "O que podes experimentar"), [
                ("ul", [
                    ("Ask for a call, filter the sample cars, open one and request a visit, ask a question or make an offer.",
                     "Pedir uma chamada, filtrar os carros de exemplo, abrir um e marcar visita, fazer uma pergunta ou uma proposta."),
                    ("Create a seller account: the form checks that the tax number (NIF) is well formed and turns away company numbers.",
                     "Criar uma conta de vendedor: o formulário verifica se o NIF está bem formado e recusa números de empresas."),
                    ("Follow a sale as the owner: the step it's on, how many people saw it, and an offer to accept or counter.",
                     "Acompanhar uma venda como dono: o passo em que está, quantas pessoas a viram e uma proposta para aceitar ou contrapor."),
                    ("Work as staff: move cars from step to step, log calls, book visits in the calendar and undo a step taken by mistake.",
                     "Trabalhar como equipa: passar carros de um passo ao seguinte, registar chamadas, marcar visitas na agenda e desfazer um passo dado por engano."),
                    ("Fill in the inspection checklist and see it become the report buyers read on the car's page.",
                     "Preencher a lista de inspeção e vê-la tornar-se o relatório que os compradores leem na página do carro."),
                    ("Follow the built-in guided tour, which goes through all of it in about 15 minutes.",
                     "Seguir a visita guiada incluída, que passa por tudo em cerca de 15 minutos."),
                ]),
                ("note", (
                    "This is a prototype, not a real service. The cars, people and figures are sample data, 3D renders stand in for the photos, and nobody receives the forms: what you type stays in your own browser. It opens in Portuguese, with an English switch at the top.",
                    "Isto é um protótipo, não um serviço real. Os carros, as pessoas e os números são dados de exemplo, há imagens 3D no lugar das fotografias e ninguém recebe os formulários: o que escreveres fica no teu browser.",
                )),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("App", "App"), ("Next.js with React and TypeScript, exported as static pages, so the prototype runs without a server", "Next.js com React e TypeScript, exportado em páginas estáticas, para o protótipo funcionar sem servidor")),
                    (("Data", "Dados"), ("Sample data plus a small store in the browser. An inspection recorded by staff shows up on the car's public page, and one button puts everything back to the start", "Dados de exemplo e um pequeno armazém no browser. Uma inspeção registada pela equipa aparece na página pública do carro, e um botão volta a pôr tudo como no início")),
                    (("Pictures", "Imagens"), ("Covered cars in three body shapes, rendered in 3D ahead of time with a small WebGL path tracer. They are marked as provisional until there are real photos", "Carros tapados em três formas de carroçaria, renderizados previamente em 3D com um pequeno path tracer em WebGL. Estão marcados como provisórios até haver fotografias reais")),
                    (("Languages", "Línguas"), ("Portuguese and English from one dictionary, switchable on every screen", "Português e inglês a partir de um só dicionário, com troca em todos os ecrãs")),
                    (("Phone", "Telemóvel"), ("Designed for the phone first, installable, with the main actions within thumb's reach", "Desenhado primeiro para o telemóvel, instalável, com as ações principais ao alcance do polegar")),
                    (("Next", "A seguir"), ("A version with real accounts and a shared database has been started. It isn't public", "Já foi começada uma versão com contas reais e uma base de dados partilhada. Não é pública")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "desk-sale.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("The seller's page opens with what needs an answer: an offer to accept or counter (sample data).", "A página do vendedor abre com o que precisa de resposta: uma proposta para aceitar ou contrapor (dados de exemplo).")},
            {"src": "desk-buy.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("The cars for sale (sample data).", "Os carros à venda (dados de exemplo).")},
            {"src": "desk-car.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("A car's page: the picture, the price and one button (sample data).", "A página de um carro: a imagem, o preço e um botão (dados de exemplo).")},
            {"src": "desk-board.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("The staff board, with every car under its current step (sample data).", "O quadro da equipa, com cada carro no passo em que está (dados de exemplo).")},
            {"src": "home.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("The home page on a phone.", "A página inicial no telemóvel.")},
            {"src": "car.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("A car's page on a phone (sample data).", "A página de um carro no telemóvel (dados de exemplo).")},
            {"src": "sale.webp", "w": 600, "h": 1298, "kind": "phone", "cap": ("How a sale is going: the step it's on and how many people saw it (sample data).", "Como corre uma venda: o passo em que está e quantas pessoas a viram (dados de exemplo).")},
        ],
    },

    # ------------------------------------------------------------------ AI Mentoring
    "ai-mentoring": {
        "name": "AI Mentoring",
        "section": "lab",
        "live": None,
        "lead": (
            "Specialist AI mentors for people who have a software idea and don't code. The mentor plans the next step, writes a prompt to paste into the AI they already use, and reviews what comes back. It's a working MVP that hasn't launched yet.",
            "Mentores de IA especializados para quem tem uma ideia de software e não programa. O mentor planeia o passo seguinte, escreve um prompt para colar na IA que a pessoa já usa e revê o que ela devolve. É um MVP a funcionar que ainda não foi lançado.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project: product, design and code", "Projeto pessoal: produto, design e código")),
            (("Status", "Estado"), ("Working MVP, not launched yet", "MVP a funcionar, ainda por lançar")),
            (("Runs", "Corre"), ("In the browser, in English and Portuguese", "No browser, em inglês e português")),
        ],
        "stack": ["Next.js 16", "React 19", "TypeScript", "Tailwind CSS 4", "Claude API", "Supabase", "Stripe"],
        "cover": {"src": "home.webp", "w": 1600, "h": 1000, "alt": ("AI Mentoring home page, laid out like an assembly manual with four numbered steps", "Página inicial do AI Mentoring, desenhada como um manual de montagem com quatro passos numerados")},
        "sections": [
            (("The idea", "A ideia"), [
                ("p", (
                    "A general AI assistant can write the code, but it often doesn't bring up what a professional in the field would. Ask for an invoicing app and it may store money as decimals, where rounding errors add up. A mentor here knows one field and asks the questions that come with it.",
                    "Um assistante de IA geral consegue escrever o código, mas muitas vezes não levanta as questões que um profissional da área levantaria. Pede-se uma app de faturação e ele pode guardar o dinheiro em decimais, onde os erros de arredondamento se acumulam. Aqui, cada mentor conhece uma área e faz as perguntas que ela exige.",
                )),
                ("p", (
                    "It deliberately doesn't write the app. The person's own AI does the building, the mentor teaches them to direct it, and the goal is that they stop needing the mentor.",
                    "De propósito, não escreve a aplicação. Quem constrói é a IA da própria pessoa, o mentor ensina-a a dirigi-la, e o objetivo é que deixe de precisar do mentor.",
                )),
            ]),
            (("How a project goes", "Como corre um projeto"), [
                ("flow", [
                    (("Describe the idea", "Descrever a ideia"), ("Pick a mentor, say what you want to build, which AI tool you use and how much you've coded.", "Escolher um mentor, dizer o que se quer construir, que ferramenta de IA se usa e que experiência se tem.")),
                    (("Plan it", "Planear"), ("The mentor asks what an expert would ask and cuts the idea down to a first version.", "O mentor pergunta o que um especialista perguntaria e reduz a ideia a uma primeira versão.")),
                    (("Copy the prompt", "Copiar o prompt"), ("Each step comes with a prompt written for that AI tool, in a card with a copy button.", "Cada passo traz um prompt escrito para essa ferramenta, num cartão com botão de copiar.")),
                    (("Bring back the result", "Trazer o resultado"), ("Paste what the AI made and the mentor reviews it and gives the next step.", "Cola-se o que a IA fez, e o mentor revê e dá o passo seguinte.")),
                ]),
            ]),
            (("What's built", "O que já está feito"), [
                ("ul", [
                    ("Two mentors: Clara for accounting and invoicing software, and Leo for web apps and SaaS.",
                     "Dois mentores: a Clara, para software de contabilidade e faturação, e o Leo, para aplicações web e SaaS."),
                    ("A chat that streams its answers, with every prompt ready to copy.",
                     "Um chat que mostra a resposta à medida que é escrita, com cada prompt pronto a copiar."),
                    ("Project memory: a finished session is summarised, and the next one starts from there.",
                     "Memória do projeto: cada sessão terminada é resumida, e a seguinte começa a partir daí."),
                    ("Accounts, and plans with a monthly number of questions. If the mentor fails to answer, the question is given back.",
                     "Contas e planos com um número de perguntas por mês. Se o mentor não conseguir responder, a pergunta é devolvida."),
                    ("Stripe subscriptions, built but not switched on.",
                     "Subscrições com Stripe, feitas mas ainda não ligadas."),
                ]),
            ]),
            (("Testing the mentors", "Testar os mentores"), [
                ("p", (
                    "A small change to a mentor's instructions can quietly make its answers worse, so they have their own test set: 37 situations, from a beginner's first message to a flawed database design pasted in for review. Each one is sent exactly as the chat would send it, and a second Claude model grades the reply against written criteria.",
                    "Uma pequena alteração nas instruções de um mentor pode piorar as respostas sem se dar por isso, por isso eles têm os seus próprios testes: 37 situações, da primeira mensagem de um principiante a uma base de dados com erros colada para revisão. Cada uma é enviada tal como o chat a enviaria, e um segundo modelo Claude avalia a resposta segundo critérios escritos.",
                )),
                ("table", {
                    "head": [("First run, free plan, December 2026", "Primeira ronda, plano grátis, dezembro de 2026"), ("Result", "Resultado")],
                    "rows": [
                        [("Answers that meet every criterion", "Respostas que cumprem todos os critérios"), ("79% (±11 points)", "79% (±11 pontos)")],
                        [("Single criteria met", "Critérios cumpridos, um a um"), ("91%", "91%")],
                    ],
                }),
                ("note", (
                    "The situations were written for this project and an AI does the grading, so this is a baseline to compare changes against, not an independent score.",
                    "As situações foram escritas para este projeto e quem avalia é uma IA, por isso isto é uma base para comparar alterações, não uma nota independente.",
                )),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("Mentors", "Mentores"), ("Each one is a persona plus the knowledge of its field, on top of one shared teaching method. A new mentor is one file plus its texts in both languages", "Cada um é uma personagem com o conhecimento da sua área, sobre um método de ensino comum. Um novo mentor é um ficheiro mais os seus textos nas duas línguas")),
                    (("Claude API", "API Claude"), ("Streamed replies, with the mentor's instructions cached and shared between users so they aren't processed from scratch on every question", "Respostas em streaming, com as instruções do mentor em cache e partilhadas entre utilizadores, para não serem processadas do zero a cada pergunta")),
                    (("Limits", "Limites"), ("One database function reserves each question, so two quick messages can't both use the last one", "Uma só função na base de dados reserva cada pergunta, para duas mensagens rápidas não gastarem ambas a última")),
                    (("Data", "Dados"), ("Supabase, with every table closed to the public. The server reads and writes only for the signed-in user", "Supabase, com todas as tabelas fechadas ao público. O servidor só lê e escreve em nome do utilizador com sessão iniciada")),
                    (("Payments", "Pagamentos"), ("Stripe Checkout and customer portal, with a webhook that keeps the plan in sync and handles each event once", "Stripe Checkout e portal do cliente, com um webhook que mantém o plano certo e trata cada evento uma só vez")),
                    (("Before launch", "Antes de lançar"), ("Putting it online, sign-up emails that reach everyone, and the privacy policy and terms", "Pôr o site no ar, emails de registo que cheguem a toda a gente e a política de privacidade e os termos")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "steps.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("The four steps, with a mentor's note on the last one. Step 1 is a working form.", "Os quatro passos, com uma nota do mentor no último. O passo 1 é um formulário que funciona.")},
            {"src": "mentors.webp", "w": 1600, "h": 1000, "kind": "wide", "cap": ("Two mentors are ready and two are announced.", "Dois mentores estão prontos e dois estão anunciados.")},
            {"src": "new-project.webp", "w": 1160, "h": 725, "kind": "wide", "cap": ("Starting a project: choose a mentor and describe the idea.", "Começar um projeto: escolher um mentor e descrever a ideia.")},
            {"src": "chat.webp", "w": 800, "h": 500, "kind": "wide", "cap": ("A prompt card in the chat. This is the app's built-in sample reply, not a live answer.", "Um cartão de prompt no chat. Esta é a resposta de exemplo da app, não uma resposta real.")},
        ],
    },

    # ------------------------------------------------------------------ Hands 3D
    "hands-3d": {
        "name": "Hands 3D",
        "section": "lab",
        "live": None,
        "lead": (
            "Webcam hand tracking in the browser: put an IKEA LACK table together with your bare hands, pull it apart into a hologram, or draw in the air.",
            "Deteção das mãos pela webcam, no browser: monta uma mesa LACK do IKEA com as mãos, desmonta-a em holograma ou desenha no ar.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project", "Projeto pessoal")),
            (("Runs", "Corre"), ("In the browser and as a Windows app", "No browser e como app para Windows")),
            (("Input", "Entrada"), ("Any webcam, or the mouse", "Qualquer webcam, ou o rato")),
        ],
        "stack": ["three.js", "MediaPipe", "TypeScript", "Vite", "Node single executable"],
        "cover": {"src": "hero.webp", "w": 1440, "h": 900, "alt": ("Explode mode: both hands pulling a table apart into a blue hologram", "Modo explodir: as duas mãos a afastar as peças de uma mesa em holograma azul")},
        "sections": [
            (("Why", "Porquê"), [
                ("p", (
                    "It started as one mode of my Hand Gestures desktop app and outgrew it. I wanted to see how far a plain webcam can go as a 3D input device, with no gloves and no depth camera.",
                    "Começou como um modo da minha app Hand Gestures e acabou por crescer sozinho. Queria ver até onde uma webcam normal chega como dispositivo de entrada 3D, sem luvas e sem câmara de profundidade.",
                )),
            ]),
            (("Three modes", "Três modos"), [
                ("ul", [
                    ("Build: the loose pieces lie in a row and a green shape shows where each one goes. Bring a piece there and it snaps in, through the manual's eight steps, with the manual page beside you.",
                     "Montar: as peças soltas estão em fila e uma forma verde mostra onde vai cada uma. Leva a peça até lá e ela encaixa, ao longo dos oito passos do manual, com a página do manual ao lado."),
                    ("Explode: pinch with both hands and pull to take the table apart layer by layer, push together to put it back. Each part shows its real part number.",
                     "Explodir: faz pinça com as duas mãos e puxa para desmontar a mesa camada a camada, junta-as para a voltar a montar. Cada peça mostra o seu número real."),
                    ("Canvas: draw in the air with your index finger, or load a 3D file and move, turn and resize it with pinches.",
                     "Tela: desenha no ar com o indicador, ou abre um ficheiro 3D e move-o, roda-o e redimensiona-o com pinças."),
                    ("No webcam? A mouse mode does the same with clicks.",
                     "Sem webcam? Um modo com rato faz o mesmo com cliques."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("Tracking", "Deteção"), ("MediaPipe hand landmarks through the open-source-hands kit, smoothed every frame", "Pontos das mãos do MediaPipe através do kit open-source-hands, suavizados a cada frame")),
                    (("3D", "3D"), ("three.js scenes per mode; pieces snap by type, so any piece fits any free place of its kind", "Cenas three.js por modo; as peças encaixam por tipo, por isso qualquer peça serve em qualquer lugar livre do seu tipo")),
                    (("Data", "Dados"), ("Part shapes and manual pages from Stanford's IKEA-Manual research dataset (102 products). It has no licence, so it's never bundled: a setup script downloads it on the user's own machine", "Formas das peças e páginas dos manuais do conjunto de dados de investigação IKEA-Manual de Stanford (102 produtos). Não tem licença, por isso nunca é incluído: um script descarrega-o no próprio computador")),
                    (("Desktop", "Desktop"), ("A 140 MB Windows exe (a Node single executable) that serves the app locally and opens it in its own window; a headless check drives the built exe", "Um exe para Windows de 140 MB (um executável único de Node) que serve a app localmente e a abre numa janela própria; um teste sem ecrã controla o exe já construído")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "holding.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("Holding a piece: the green marker shows where it goes.", "A segurar uma peça: o marcador verde mostra onde encaixa.")},
            {"src": "brackets.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("Step 4 of 8, with the manual page in the corner.", "Passo 4 de 8, com a página do manual no canto.")},
            {"src": "done.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("Finished.", "Montada.")},
            {"src": "manual.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("The manual page at full size.", "A página do manual em tamanho grande.")},
            {"src": "apart.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("All 22 pieces apart, labelled with their part numbers.", "As 22 peças afastadas, com os números das peças.")},
            {"src": "white.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("The same view in light mode.", "A mesma vista em modo claro.")},
            {"src": "draw.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("Canvas: drawing in the air.", "Tela: desenhar no ar.")},
            {"src": "model.webp", "w": 1440, "h": 900, "kind": "wide", "cap": ("Canvas: a 3D model moved and turned with pinches.", "Tela: um modelo 3D movido e rodado com pinças.")},
        ],
    },

    # ------------------------------------------------------------------ Football Bets
    "football-bets": {
        "name": "Football Bets",
        "section": "lab",
        "live": None,
        "lead": (
            "A desktop app that lists today's football games, has a Claude agent analyse the ones you pick and suggest three bets, then keeps score of whether its estimates actually beat the bookmakers'.",
            "Uma app de desktop que lista os jogos de futebol do dia, pede a um agente Claude que analise os que escolhes e sugira três apostas, e depois vai medindo se as estimativas batem mesmo as das casas de apostas.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project, for fun with friends", "Projeto pessoal, para diversão entre amigos")),
            (("Track record", "Histórico"), ("1,473 decided suggestions measured", "1473 sugestões decididas medidas")),
            (("Cost", "Custo"), ("About 0.2 cents per game analysed", "Cerca de 0,2 cêntimos por jogo analisado")),
        ],
        "stack": ["Electron", "React", "TypeScript", "Claude Haiku", "football-data.org", "API-Football", "The Odds API", "Excel export"],
        "cover": {"src": "hero.webp", "w": 1180, "h": 900, "alt": ("Football Bets main screen: today's games, the Mission and recent picks", "Ecrã principal do Football Bets: jogos do dia, a Missão e as escolhas recentes")},
        "sections": [
            (("How an analysis works", "Como funciona uma análise"), [
                ("ul", [
                    ("Gather: standings, recent form and head-to-head from football-data.org; prediction, team stats, injuries and odds from API-Football. Every source is cached and can fail on its own.",
                     "Recolher: classificação, forma recente e confrontos diretos do football-data.org; previsão, estatísticas, lesões e odds da API-Football. Cada fonte tem cache e pode falhar sozinha."),
                    ("Analyse: one Claude Haiku call returns a fixed JSON shape: summary, key factors, data gaps, three bets (low, medium and high risk) and a top pick. The model refers to odds by reference, so it can't invent a number.",
                     "Analisar: uma chamada ao Claude Haiku devolve um JSON com forma fixa: resumo, fatores-chave, dados em falta, três apostas (risco baixo, médio e alto) e uma escolha de topo. O modelo refere as odds por referência, por isso não consegue inventar números."),
                    ("Assess: you type the odd you'd bet at, and the app works out risk and value from the estimated chance and shows the lowest odd still worth taking.",
                     "Avaliar: escreves a odd a que apostarias e a app calcula o risco e o valor a partir da probabilidade estimada e mostra a odd mínima que ainda compensa."),
                ]),
            ]),
            (("What the numbers said", "O que os números disseram"), [
                ("p", (
                    "After 1,473 decided suggestions, the app's own scoreboard was clear: the analysis's chances were no better than the bookmakers' (a Brier score of 0.192 against their 0.191), and backing every suggestion lost about 6.7 cents per euro staked, most of it at odds above 3.00.",
                    "Depois de 1473 sugestões decididas, o próprio marcador da app foi claro: as probabilidades da análise não eram melhores do que as das casas de apostas (Brier score de 0,192 contra 0,191), e apostar em todas as sugestões perdia cerca de 6,7 cêntimos por cada euro, sobretudo em odds acima de 3,00.",
                )),
                ("p", (
                    "So the app changed. A bet is now suggested only when it has value: an odd of 3.00 or less, at or above its take-it-at price, and not below the bookmakers' own fair price. Many games now get no suggestion at all, which is the point. Whether that pays will take a few hundred more bets to tell.",
                    "Por isso a app mudou. Uma aposta só é sugerida quando tem valor: odd até 3,00, igual ou acima do preço mínimo e não abaixo do preço justo das próprias casas de apostas. Muitos jogos ficam agora sem sugestão, e é essa a ideia. Se compensa, só umas centenas de apostas o dirão.",
                )),
            ]),
            (("Keeping it honest", "Sem ilusões"), [
                ("ul", [
                    ("Learn from results: per risk level, how often bets won against how often the analysis said they would.",
                     "Aprender com os resultados: por nível de risco, quantas apostas ganharam face às que a análise previa."),
                    ("Is the analysis better than the market? Brier scores for the analysis against the bookmakers' own chances with the margin removed.",
                     "A análise é melhor do que o mercado? Brier scores da análise contra as probabilidades das casas de apostas sem margem."),
                    ("Closing line value: compares the odd you took with the last odds before kick-off.",
                     "Closing line value: compara a odd que apanhaste com as últimas odds antes do jogo."),
                    ("A Mission mode with a hard bankroll limit, a Monday report on the week before, bets grouped across 13 competitions from the Champions League to the Taça de Portugal, and an assistant chat on every screen.",
                     "Um modo Missão com limite fixo de banca, um relatório à segunda-feira sobre a semana anterior, apostas agrupadas por 13 competições, da Liga dos Campeões à Taça de Portugal, e um assistente em conversa em todos os ecrãs."),
                ]),
                ("note", ("Built for fun among friends. It can't make the analysis know more about football; it shows when it's too sure of itself, and the numbers above are why it now suggests far fewer bets.",
                          "Feito para diversão entre amigos. Não faz a análise saber mais de futebol; mostra quando está demasiado confiante, e os números acima são a razão de agora sugerir muito menos apostas.")),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("App", "App"), ("Electron, React and TypeScript with electron-vite; API keys stored encrypted with the operating system's keychain", "Electron, React e TypeScript com electron-vite; chaves de API guardadas encriptadas no cofre do sistema operativo")),
                    (("Limits", "Limites"), ("A rate limiter and a quota guard counted from each API's response headers, with a reserve so the games list always loads; cache per data type, from 10 minutes for odds to 24 hours for head-to-head", "Um limitador de pedidos e um controlo de quota contado a partir dos cabeçalhos de cada API, com reserva para a lista de jogos carregar sempre; cache por tipo de dados, de 10 minutos para odds a 24 horas para confrontos diretos")),
                    (("Data", "Dados"), ("Picks exported to Excel, a daily backup, and the app keeps working in the tray to fetch results", "Escolhas exportadas para Excel, uma cópia de segurança diária, e a app continua no tabuleiro do sistema a buscar resultados")),
                    (("Tests", "Testes"), ("Unit tests for merge logic, odds, risk, cache and quota; a self-test that runs one real analysis; a packaging check that no keys or data end up in the installer", "Testes unitários para junção de dados, odds, risco, cache e quota; um autoteste que corre uma análise real; uma verificação de que nenhuma chave ou dado vai parar ao instalador")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "suggested.webp", "w": 1180, "h": 900, "kind": "wide", "cap": ("Suggested bets with price badges: green when the odd is at or above its value line.", "Apostas sugeridas com selos de preço: verde quando a odd está na linha de valor ou acima.")},
            {"src": "reliability.webp", "w": 1180, "h": 900, "kind": "wide", "cap": ("Reliability: estimated chance against how often bets really won.", "Fiabilidade: probabilidade estimada face às vezes que as apostas ganharam mesmo.")},
            {"src": "assistant.webp", "w": 1084, "h": 742, "kind": "wide", "cap": ("The assistant: ask for a pick and add it to the Mission.", "O assistente: pede uma escolha e junta-a à Missão.")},
            {"src": "mission.webp", "w": 980, "h": 800, "kind": "wide", "cap": ("Mission: the bankroll over time, in the light theme.", "Missão: a banca ao longo do tempo, no tema claro.")},
            {"src": "mybets.webp", "w": 1180, "h": 900, "kind": "wide", "cap": ("My bets: profit over time and closing line value.", "As minhas apostas: lucro ao longo do tempo e closing line value.")},
        ],
    },

    # ------------------------------------------------------------------ Gatebreaker 3D
    "gatebreaker-3d": {
        "name": "Gatebreaker 3D",
        "section": "lab",
        "live": None,
        "lead": (
            "A one-lane roguelike runner for phones, made in Godot: slide, shoot gates to raise their numbers, run through the side you want and beat the boss, then spend what you earned building a village that moves through the ages.",
            "Um runner roguelike de uma faixa para telemóvel, feito em Godot: desliza, dispara contra portões para lhes subir o número, passa pelo lado que quiseres e vence o boss, depois gasta o que ganhaste a construir uma aldeia que avança pelas eras.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project: game design, code and economy", "Projeto pessoal: design do jogo, código e economia")),
            (("Engine", "Motor"), ("Godot 4.7, portrait, Android", "Godot 4.7, vertical, Android")),
            (("Status", "Estado"), ("Playable prototype with a signed Android build", "Protótipo jogável com build Android assinada")),
        ],
        "stack": ["Godot 4.7", "GDScript", "3D", "Android"],
        "cover": {"phones": [
            {"src": "title.webp", "alt": ("Gatebreaker title screen with the rules in four lines", "Ecrã inicial do Gatebreaker com as regras em quatro linhas")},
            {"src": "gameplay.webp", "alt": ("A run: two gates ahead, one with a number to raise", "Uma corrida: dois portões à frente, um com número para subir")},
            {"src": "boss.webp", "alt": ("The boss at the end of a stage", "O boss no fim de uma fase")},
        ], "w": 450, "h": 800},
        "sections": [
            (("The run", "A corrida"), [
                ("ul", [
                    ("Drag left or right anywhere on the screen; your hero shoots on their own.",
                     "Arrasta para a esquerda ou para a direita em qualquer sítio do ecrã; o herói dispara sozinho."),
                    ("Shoot a gate to raise its number, then run through the side you want.",
                     "Dispara contra um portão para lhe subir o número e passa pelo lado que quiseres."),
                    ("Grab weapons and pick powers along the way; some powers combine into combos.",
                     "Apanha armas e escolhe poderes pelo caminho; alguns poderes combinam-se em combos."),
                    ("Beat the boss at the end of each stage. New enemy types change the plan: shield bearers that shrug off plain shots, chargers, healers and splitters.",
                     "Vence o boss no fim de cada fase. Novos tipos de inimigos mudam a estratégia: escudeiros que aguentam tiros simples, investidores, curandeiros e inimigos que se dividem."),
                ]),
            ]),
            (("The village and the ages", "A aldeia e as eras"), [
                ("p", (
                    "Defeated enemies and animals drop food, wood, stone and gold, which you keep when the run ends and spend on buildings. Build enough and the Town Center takes the village into the next age, with new weapons, tougher enemies and a new boss.",
                    "Os inimigos e animais derrotados deixam comida, madeira, pedra e ouro, que guardas no fim da corrida e gastas em edifícios. Constrói o suficiente e o Centro da Vila leva a aldeia para a era seguinte, com armas novas, inimigos mais duros e um novo boss.",
                )),
                ("table", {
                    "head": [("Age", "Era"), ("Weapons", "Armas"), ("Boss", "Boss")],
                    "rows": [
                        [("Stone", "Pedra"), ("Stones, spear, throwing axe, bow", "Pedras, lança, machado de arremesso, arco"), ("Mammoth", "Mamute")],
                        [("Bronze", "Bronze"), ("Sling, javelin, bronze axe, composite bow", "Funda, dardo, machado de bronze, arco composto"), ("Bronze Champion", "Campeão de Bronze")],
                        [("Iron", "Ferro"), ("Throwing knives, iron javelin, iron axe, crossbow", "Facas de arremesso, dardo de ferro, machado de ferro, besta"), ("Iron Warlord", "Senhor da Guerra de Ferro")],
                        [("Medieval", "Medieval"), ("Steel knives, fire pots, battle axe, longbow", "Facas de aço, potes de fogo, machado de batalha, arco longo"), ("Black Knight", "Cavaleiro Negro")],
                        [("Gunpowder", "Pólvora"), ("Flintlock pistol, musket, blunderbuss, hand mortar", "Pistola de pederneira, mosquete, bacamarte, morteiro de mão"), ("Cannon General", "General dos Canhões")],
                    ],
                }),
            ]),
            (("Built to come back to", "Feito para voltar"), [
                ("ul", [
                    ("Building and age timers keep running while the game is closed, with one builder, so there's always a next thing to finish.",
                     "Os tempos de construção e de mudança de era continuam a contar com o jogo fechado, com um só construtor, por isso há sempre algo a terminar."),
                    ("A 28-day season pass with free and premium rewards, three daily quests and a 7-day login calendar.",
                     "Um passe de temporada de 28 dias com recompensas gratuitas e premium, três missões diárias e um calendário de 7 dias de entradas."),
                    ("'Close calls' on the run-over screen: how much health the boss had left, what's missing for the next upgrade, how far you were from your best.",
                     "«Por um triz» no ecrã de fim de corrida: quanta vida restava ao boss, o que falta para a próxima melhoria e quão perto ficaste do teu recorde."),
                    ("Optional rewarded ads (a revive, double the haul, free chests), capped at 15 a day. For now they're a stand-in screen, and purchases are test-only, until a real ad network and Google Play billing are connected.",
                     "Anúncios opcionais com recompensa (reviver, duplicar o saque, baús grátis), no máximo 15 por dia. Por agora são um ecrã de substituição, e as compras são só de teste, até ligar uma rede de anúncios real e a faturação do Google Play."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("Engine", "Motor"), ("Godot 4.7 with GDScript, laid out for phones held upright", "Godot 4.7 com GDScript, pensado para o telemóvel na vertical")),
                    (("Tuning", "Afinação"), ("Every number, from building costs and timers to drops and season rewards, lives in one data file, so balancing never touches game code", "Todos os números, dos custos e tempos de construção às recompensas da temporada, estão num único ficheiro de dados, por isso afinar nunca mexe no código do jogo")),
                    (("Build", "Build"), ("A signed Android APK, plus the store icon, feature graphic and listing text ready", "Um APK Android assinado, com o ícone, a imagem de destaque e o texto da loja prontos")),
                ]),
            ]),
        ],
        "gallery": [
            {"src": "village.webp", "w": 1600, "h": 700, "kind": "wide", "cap": ("The village: tap a building to upgrade it; the Town Center advances the age.", "A aldeia: toca num edifício para o melhorar; o Centro da Vila faz avançar a era.")},
            {"src": "first-run.webp", "w": 1600, "h": 700, "kind": "wide", "cap": ("The first ten minutes, from the first run to the first building.", "Os primeiros dez minutos, da primeira corrida ao primeiro edifício.")},
            {"src": "season.webp", "w": 1600, "h": 700, "kind": "wide", "cap": ("Ages, a run and the Season of the Sun pass.", "Eras, uma corrida e o passe Temporada do Sol.")},
            {"src": "outfits.webp", "w": 1370, "h": 1140, "kind": "wide", "cap": ("The Iron Age village and the hero's outfits.", "A aldeia na Idade do Ferro e as roupas do herói.")},
            {"src": "enemies.webp", "w": 450, "h": 800, "kind": "phone", "cap": ("Enemies closing in on the lane.", "Inimigos a aproximar-se na faixa.")},
            {"src": "railgun.webp", "w": 450, "h": 800, "kind": "phone", "cap": ("Choosing a gate, with the hint on screen.", "Escolher um portão, com a dica no ecrã.")},
        ],
    },

    # ------------------------------------------------------------------ HomeControl
    "homecontrol": {
        "name": "HomeControl",
        "section": "lab",
        "live": None,
        "lead": (
            "One control panel for the living room: the TV, the TV box, three air conditioners and the robot vacuum, on the PC and on our phones, with the same setup everywhere.",
            "Um único painel para a sala: a TV, a box, três ares condicionados e o robô aspirador, no PC e nos nossos telemóveis, com a mesma configuração em todo o lado.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project, used at home", "Projeto pessoal, usado em casa")),
            (("Runs", "Corre"), ("Windows app and Android app", "App para Windows e para Android")),
            (("Devices", "Dispositivos"), ("Five brands, five protocols", "Cinco marcas, cinco protocolos")),
        ],
        "stack": ["Python", "aiohttp", "Android", "Chaquopy", "MQTT over mTLS", "PyInstaller", "AES-GCM"],
        "cover": {"fragment": "devices"},
        "sections": [
            (("Why", "Porquê"), [
                ("p", (
                    "Five devices meant five apps, some of them only on one phone. I wanted one page that controls everything on the local network, works for both of us with our own layouts, and keeps working when the router gives a device a new address.",
                    "Cinco dispositivos eram cinco apps, algumas só num telemóvel. Queria uma página que controlasse tudo na rede de casa, servisse os dois com a disposição de cada um e continuasse a funcionar quando o router dá um endereço novo a um dispositivo.",
                )),
            ]),
            (("How each device is controlled", "Como cada dispositivo é controlado"), [
                ("table", {
                    "head": [("Device", "Dispositivo"), ("How", "Como")],
                    "rows": [
                        [("Hisense TV", "TV Hisense"), ("MQTT over mutual TLS with a paired client certificate; Wake-on-LAN to switch it on", "MQTT sobre TLS mútuo com um certificado emparelhado; Wake-on-LAN para a ligar")],
                        [("MEO TV box", "Box MEO"), ("Android TV Remote protocol v2, paired once", "Protocolo Android TV Remote v2, emparelhado uma vez")],
                        [("Two Midea ACs", "Dois AC Midea"), ("Local network on port 6444, with the device key fetched once from the cloud", "Rede local na porta 6444, com a chave do aparelho obtida uma vez na cloud")],
                        [("Samsung AC", "AC Samsung"), ("SmartThings API", "API SmartThings")],
                        [("Roomba", "Roomba"), ("iRobot cloud through its AWS IoT endpoint, since it refuses local control", "Cloud da iRobot através do endpoint AWS IoT, já que recusa controlo local")],
                    ],
                }),
            ]),
            (("What it does", "O que faz"), [
                ("ul", [
                    ("Two profiles, each with a PIN and its own card names, order and hidden cards.",
                     "Dois perfis, cada um com PIN e com os nomes, a ordem e os cartões escondidos que quiser."),
                    ("Every card has More options built from what the device itself reports: modes, sources, apps.",
                     "Cada cartão tem Mais opções construídas a partir do que o próprio aparelho indica: modos, fontes, apps."),
                    ("Finds devices again by MAC address when their IP changes.",
                     "Volta a encontrar os dispositivos pelo endereço MAC quando o IP muda."),
                    ("Sync between the PC and the phones: each setting remembers when it changed and the newest wins, encrypted with a shared passphrase (PBKDF2 and AES-GCM) before it leaves a device.",
                     "Sincronização entre o PC e os telemóveis: cada definição lembra quando mudou e ganha a mais recente, encriptada com uma frase-passe partilhada (PBKDF2 e AES-GCM) antes de sair do aparelho."),
                ]),
            ]),
            (("Under the hood", "Por dentro"), [
                ("specs", [
                    (("PC", "PC"), ("A Python aiohttp server on the machine and one HTML page in an Edge app window; a PyInstaller exe that stays in the tray while phones sync", "Um servidor Python aiohttp no computador e uma página HTML numa janela de app do Edge; um exe PyInstaller que fica no tabuleiro enquanto os telemóveis sincronizam")),
                    (("Android", "Android"), ("The same Python server running inside the phone with Chaquopy, shown in a WebView; a release-signed APK", "O mesmo servidor Python a correr dentro do telemóvel com o Chaquopy, mostrado numa WebView; um APK assinado")),
                    (("Secrets", "Segredos"), ("Windows Credential Manager on the PC, private app storage on Android; device keys are never written to the logs", "Gestor de credenciais do Windows no PC, armazenamento privado da app no Android; as chaves dos aparelhos nunca vão para os logs")),
                ]),
            ]),
        ],
        "gallery": [],
    },

    # ------------------------------------------------------------------ Hand Gestures
    "hand-gestures": {
        "name": "Hand Gestures",
        "section": "lab",
        "live": None,
        "lead": (
            "Control the PC with webcam hand gestures. Face recognition knows who is in front of the camera, switches to their gestures, and locks everything for anyone it doesn't know.",
            "Controla o PC com gestos à frente da webcam. O reconhecimento facial sabe quem está à frente da câmara, muda para os gestos dessa pessoa e bloqueia tudo para quem não conhece.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal project", "Projeto pessoal")),
            (("Runs", "Corre"), ("Windows app, configured with one JSON file", "App para Windows, configurada com um ficheiro JSON")),
            (("Privacy", "Privacidade"), ("No photos stored", "Não guarda fotografias")),
        ],
        "stack": ["Python", "OpenCV", "MediaPipe", "YuNet", "SFace", "Claude API", "PyInstaller"],
        "cover": {"fragment": "hand"},
        "sections": [
            (("How it works", "Como funciona"), [
                ("ul", [
                    ("Hold a pose for about half a second to fire it, sweep an open hand to switch windows, and chain quick poses into combos.",
                     "Mantém uma pose cerca de meio segundo para a ativar, varre a mão aberta para mudar de janela e encadeia poses rápidas em combos."),
                    ("A profile per person and sub-profiles per context, such as work, media and home, switched by holding an L shape.",
                     "Um perfil por pessoa e subperfis por contexto, como trabalho, multimédia e casa, trocados mantendo a forma de um L."),
                    ("Two-hand gestures, like pointing at your own wrist with the other hand.",
                     "Gestos com as duas mãos, como apontar para o próprio pulso com a outra mão."),
                    ("An on-screen keyboard, and a gesture list in the preview that lights up the pose you're holding.",
                     "Um teclado no ecrã e uma lista de gestos na pré-visualização que acende a pose que estás a fazer."),
                ]),
            ]),
            (("Gesture map", "Mapa de gestos"), [
                ("table", {
                    "head": [("Gesture", "Gesto"), ("Work", "Trabalho"), ("Media", "Multimédia")],
                    "rows": [
                        [("Thumbs up", "Polegar para cima"), ("Opens VS Code", "Abre o VS Code"), ("Volume up", "Aumenta o volume")],
                        [("Call (thumb and pinky)", "Telefone (polegar e mindinho)"), ("Opens SQL Server Management Studio", "Abre o SQL Server Management Studio"), ("Previous track", "Faixa anterior")],
                        [("Peace (index and middle)", "Paz (indicador e médio)"), ("Opens a terminal running Claude Code", "Abre um terminal com o Claude Code"), ("Next track", "Faixa seguinte")],
                        [("Fist", "Punho"), ("Opens the work tab group in Chrome", "Abre o grupo de separadores de trabalho no Chrome"), ("Play / pause", "Reproduzir / pausa")],
                        [("Point (index only)", "Apontar (só indicador)"), ("—", "—"), ("Mute", "Silenciar")],
                    ],
                }),
            ]),
            (("Faces and privacy", "Rostos e privacidade"), [
                ("ul", [
                    ("YuNet finds faces and SFace recognises them, twice a second in the background.",
                     "O YuNet encontra os rostos e o SFace reconhece-os, duas vezes por segundo em segundo plano."),
                    ("Only enrolled people can fire gestures, and with nobody in view for 10 seconds it pauses.",
                     "Só pessoas registadas podem ativar gestos, e se ninguém estiver à frente durante 10 segundos, pausa."),
                    ("No photos are stored: a face becomes a signature of 128 numbers that can't be turned back into a picture, kept outside the project folder.",
                     "Não guarda fotografias: um rosto passa a ser uma assinatura de 128 números que não se consegue voltar a transformar em imagem, guardada fora da pasta do projeto."),
                ]),
            ]),
            (("Canvas and Claude", "Tela e Claude"), [
                ("ul", [
                    ("Canvas mode: draw in the air, or hold an object up with both hands to scan it into a rough 3D model.",
                     "Modo tela: desenha no ar, ou segura um objeto com as duas mãos para o digitalizar num modelo 3D aproximado."),
                    ("Press I and the Claude API identifies the scanned object with web search, finds its manual and a matching 3D model on Sketchfab, Printables or 3dassets.dev, with the author's licence shown.",
                     "Carrega no I e a API do Claude identifica o objeto digitalizado com pesquisa na web, encontra o manual e um modelo 3D no Sketchfab, Printables ou 3dassets.dev, com a licença do autor visível."),
                ]),
            ]),
        ],
        "gallery": [],
    },

    # ------------------------------------------------------------------ Drive Helper
    "drive-helper": {
        "name": "Drive Helper",
        "section": "lab",
        "live": None,
        "lead": (
            "Talk to Alexa and let a Claude agent work with your Google Docs: find a file, read it aloud, summarise it or edit it, with every change waiting for a spoken yes.",
            "Fala com a Alexa e deixa um agente Claude trabalhar com os teus Google Docs: encontrar um ficheiro, lê-lo em voz alta, resumi-lo ou editá-lo, com cada alteração à espera de um «sim» dito em voz alta.",
        ),
        "facts": [
            (("Role", "Papel"), ("Personal prototype", "Protótipo pessoal")),
            (("Status", "Estado"), ("Tested live against Google Docs", "Testado ao vivo com Google Docs")),
            (("Limit", "Limite"), ("Answers inside Alexa's ~8 s window", "Responde dentro da janela de ~8 s da Alexa")),
        ],
        "stack": ["Alexa Skills Kit", "AWS Lambda", "Node.js", "Claude API", "Google Drive API", "Google Docs API"],
        "cover": {"fragment": "flow"},
        "sections": [
            (("How it flows", "Como funciona"), [
                ("flow", [
                    (("You speak", "Falas"), ("“Alexa, ask Drive Helper to read my meeting notes.”", "«Alexa, pede ao Drive Helper para ler as notas da reunião.»")),
                    (("Alexa skill", "Skill da Alexa"), ("Turns speech into text and back.", "Transforma a fala em texto e o texto em fala.")),
                    (("AWS Lambda", "AWS Lambda"), ("A Claude tool-use loop with four tools: search files, read a file, append to a doc, replace in a doc.", "Um ciclo de ferramentas do Claude com quatro ferramentas: pesquisar ficheiros, ler um ficheiro, acrescentar a um doc, substituir num doc.")),
                    (("Google Drive and Docs", "Google Drive e Docs"), ("Through a service account that only sees files you share with it.", "Através de uma conta de serviço que só vê os ficheiros partilhados com ela.")),
                    (("Spoken reply", "Resposta falada"), ("Long documents are read in about one-minute chunks; say “next” to continue.", "Documentos longos são lidos em blocos de cerca de um minuto; diz «seguinte» para continuar.")),
                ]),
            ]),
            (("What you can say", "O que podes dizer"), [
                ("table", {
                    "head": [("You say", "Dizes"), ("What happens", "O que acontece")],
                    "rows": [
                        [("“Find my invoice from March”", "«Encontra a minha fatura de março»"), ("Searches Drive by name and content", "Pesquisa no Drive por nome e conteúdo")],
                        [("“What does the contract say about payment terms?”", "«O que diz o contrato sobre prazos de pagamento?»"), ("Claude reads the file and answers", "O Claude lê o ficheiro e responde")],
                        [("“Summarise the project brief”", "«Resume o briefing do projeto»"), ("A spoken summary", "Um resumo falado")],
                        [("“Add buy milk to my shopping list”", "«Junta comprar leite à lista de compras»"), ("Stages the edit, asks “Should I go ahead?” and writes only after “yes”", "Prepara a alteração, pergunta «Posso avançar?» e só escreve depois do «sim»")],
                    ],
                }),
            ]),
            (("Safety", "Segurança"), [
                ("ul", [
                    ("The service account only sees files explicitly shared with it, only Google Docs can be edited, and there's an optional allow-list of users.",
                     "A conta de serviço só vê ficheiros partilhados explicitamente, só os Google Docs podem ser editados e há uma lista opcional de utilizadores autorizados."),
                    ("Every edit is staged and needs a spoken yes; Google Docs version history is the undo button.",
                     "Cada alteração fica preparada e precisa de um «sim» falado; o histórico de versões do Google Docs é o botão de desfazer."),
                    ("An offline test suite with mocked services, plus a live check against Google; runs on AWS Lambda or as an Alexa-hosted skill.",
                     "Uma suite de testes offline com serviços simulados, mais uma verificação ao vivo com a Google; corre em AWS Lambda ou como skill alojada pela Alexa."),
                ]),
            ]),
        ],
        "gallery": [],
    },
}
