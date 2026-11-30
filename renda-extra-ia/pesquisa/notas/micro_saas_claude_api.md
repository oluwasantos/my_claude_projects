# Micro-produto pago com a Claude API como renda extra solo e de baixo esforço (pesquisa feita em 30/11/2026)

Legenda: ✅ confirmado em fonte primária ou oficial · ⚠️ fonte secundária, autodeclarada ou estimativa · ❓ não encontrei.
Observação de ambiente: a rede desta sessão bloqueou bigideasdb.com, venturebeat.com, polar.sh e docs.stripe.com. Os dados dessas fontes vieram só de trechos de busca e precisam ser conferidos depois.

## 1. Claude API: modelos, preços, descontos, custo por usuário e regras de uso comercial

### Takeaway
Para geração de texto, o custo de token por usuário é pequeno: centavos por mês no Haiku 5.5, de US$ 0,30 a US$ 8 no Sonnet 5.5, dependendo do uso. Por isso a API raramente é o que impede o lucro. O risco real é um usuário pesado ou um abusador sem limite. Os Commercial Terms permitem usar a API dentro de um produto. Já as assinaturas Free/Pro/Max/Ultra são proibidas de forma explícita para atender usuários de um produto: é obrigatório usar chave de API.

### Cited Findings
- ✅ Preços por MTok (entrada/saída), página oficial lida em 30/11/2026:
  - Claude Fable 5.2: US$ 8/40.
  - Opus 5.5: US$ 4/20.
  - Opus 5 e 4.8: US$ 5/25.
  - Sonnet 5.5: US$ 2/10.
  - Sonnet 5: US$ 2/10. O preço "introdutório" virou o preço padrão, e o aumento para 3/15 previsto para 1/9/2026 não vai acontecer.
  - Sonnet 4.6: US$ 3/15.
  - Haiku 5.5: US$ 0,10/0,50 para prompts de até 100 mil tokens e US$ 0,50/2,50 acima disso.
  - Haiku 4.5: US$ 1/5.
  - Fonte: [Anthropic Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ Prompt caching:
  - Escrita custa 1,25x a entrada base (TTL de 5 min) ou 2x (TTL de 1 h).
  - Leitura custa 0,1x na maioria dos modelos, 0,05x no Opus 5.5 e no Sonnet 5.5 (US$ 0,20 e US$ 0,10/MTok) e 0,025x no Fable 5.1/5.2.
  - O cache de 5 min já compensa na primeira leitura.
  - Fonte: [Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ Batch API dá 50% de desconto em entrada e saída e se soma ao desconto de caching. Exemplos: Sonnet 5.5 em batch sai por US$ 1/5 e Haiku 5.5 por US$ 0,05/0,25. Fonte: [Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ Do Claude 4.7 em diante, o tokenizador gera cerca de 30% mais tokens para o mesmo texto. Fonte: [Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ Outros itens de preço:
  - Busca na web: US$ 10 por mil buscas.
  - Web fetch: sem custo além dos tokens.
  - Managed Agents: US$ 0,08 por hora de sessão, mais os tokens.
  - Contas novas ganham créditos grátis; o valor não é informado.
  - Fonte: [Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ No Opus 5.5 não dá para desligar o thinking; o esforço padrão é `medium`. No Sonnet 5.5, `disabled` dá erro 400 e o jeito de desligar é `between_tools`. Os tokens de thinking são cobrados como saída. Fonte: tabela de modelos de 03/11/2026 e guia de migração da skill oficial `claude-api` (local), coerente com a [página de preços](https://platform.claude.com/docs/en/about-claude/pricing).
- ✅ Os Commercial Terms dão ao cliente permissão para usar os serviços "to power products and services Customer makes available to its own customers and end users". Também dizem:
  - o cliente e seus usuários precisam cumprir a Usage Policy;
  - é proibido "build a competing product… or resell the Services except as expressly approved";
  - o cliente é dono dos outputs;
  - o cliente deve avisar os usuários de que afirmações factuais precisam ser verificadas.
  - Fonte: [Commercial Terms](https://www.anthropic.com/legal/commercial-terms) (trechos de busca; uma versão tem vigência a partir de 17/06/2025).
- ✅ Página oficial do Claude Code, lida em 30/11/2026: o OAuth das assinaturas "is intended exclusively for purchasers of Claude Free, Pro, Max, Ultra… to support ordinary use of Claude Code and other native Anthropic applications". O texto continua: "Developers building products or services… including those using the Agent SDK, should use API key authentication… Anthropic does not permit third-party developers… to route requests through Free, Pro, Max, or Ultra plan credentials on behalf of their users." E acrescenta que a Anthropic pode aplicar essa regra "without prior notice". Fonte: [Claude Code – Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance).
- ✅ Na mesma página, sobre produtos que embutem o Claude Code: "Customers may not pay for, resell, or intermediate Claude usage on their end users' behalf". Cada usuário final precisa usar a própria chave ou assinatura. Fonte: [Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance).
- ⚠️ Linha do tempo da aplicação da regra:
  - 9/1/2026: começam os bloqueios.
  - 19/2/2026: a documentação é atualizada.
  - 4/4/2026: a regra passa a valer contra o OpenClaw e ferramentas parecidas.
  - Fontes: [The Register](https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access), [Winbuzzer](https://winbuzzer.com/2026/02/19/anthropic-bans-claude-subscription-oauth-in-third-party-apps-xcxwbn/), [AlternativeTo](https://alternativeto.net/news/2026/4/anthropic-ends-free-claude-access-for-third-party-tools-like-openclaw/).
  - Uma matéria da [VentureBeat](https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/), sem data e que não consegui abrir, fala em reliberação "com uma pegadinha". A página oficial atual continua exigindo chave de API para produtos.

### Inferences
- ⚠️ Custo de API por usuário por mês (cálculo meu, preço de lista, sem cache):
  - Usuário leve (30 gerações de 2 mil tokens de entrada e 800 de saída): Haiku 5.5 ≈ US$ 0,02; Sonnet 5.5 ≈ US$ 0,36; Opus 5.5 ≈ US$ 0,72.
  - Usuário pesado (300 gerações de 5 mil de entrada e 1.500 de saída): Haiku ≈ US$ 0,38; Sonnet 5.5 ≈ US$ 7,50; Opus 5.5 ≈ US$ 15.
  - Se o thinking dobrar os tokens de saída, Sonnet e Opus no uso pesado sobem para cerca de US$ 12 e US$ 24.
  - Conclusão: em plano de US$ 9–19 é obrigatório ter limite de uso ou créditos.
- Separação que importa: o fundador pode usar a própria assinatura Max no Claude Code para construir e manter o produto, porque isso é uso individual comum. Mas as chamadas que o produto faz em produção têm de usar chave de API paga e cobrada no Console.
- Revender acesso "puro" à API, como um proxy, exige aprovação. Um produto com valor próprio (fluxo, nicho, integração) está dentro das regras.

### Gaps
- Não li a Usage Policy (AUP) inteira em busca de restrições por vertical, por exemplo jurídico, saúde ou decisões automatizadas sobre pessoas.
- Data e termos exatos da "reliberação" citada pela VentureBeat.
- Valor dos créditos iniciais e limites do tier "Start" da API.
- Quantos tokens a mais um texto em português gera em comparação com inglês.

## 2. Canais de distribuição para quem não tem audiência

### Takeaway
Só os marketplaces de plataforma têm descoberta embutida: Shopify App Store, Chrome Web Store, WordPress.org e marketplaces de MCP/Apify. Dentre eles, o Shopify tem a melhor combinação de intenção de compra e taxa (0% no primeiro US$ 1 milhão). A Chrome Web Store dá descoberta, mas não processa pagamentos. Os marketplaces de MCP pagos existem, mas são pequenos e imaturos.

### Cited Findings
- ✅ Shopify: 0% de repasse sobre o primeiro US$ 1 milhão e 15% acima disso, para quem faturou menos de US$ 20 milhões na App Store no ano anterior e tem receita total abaixo de US$ 100 milhões. O limite agora vale pela vida toda, e só conta receita a partir de 1/1/2025. Fontes: [Shopify revenue share](https://shopify.dev/docs/apps/launch/distribution/revenue-share), [changelog](https://shopify.dev/changelog/update-to-shopifys-app-developer-revenue-share).
- ⚠️ Shopify funciona como canal (relatos autodeclarados):
  - Zigpoll, de um fundador solo com US$ 125 mil de MRR: cerca de um terço das novas contas vem da App Store ([Indie Hackers](https://www.indiehackers.com/post/c4o2Tfs6mjdpip5yZhaO)).
  - Kaching Appz: cerca de 15 mil instalações por mês, metade por busca pelo nome e uns 40% por palavras-chave orgânicas ([Indie Hackers](https://www.indiehackers.com/post/qdReVAgLjz6EpW4OrJSI)).
  - Contraexemplo: um app de IA para suporte a pedidos lançado a US$ 119/mês ficou 3 semanas com 0 avaliações e virou gratuito ([Indie Hackers](https://www.indiehackers.com/post/my-shopify-app-sat-at-0-reviews-for-3-weeks-at-119-mo-i-just-made-it-free-heres-the-honest-math-92c5164580)).
- ✅ Chrome Web Store: os pagamentos foram descontinuados (anúncio em set/2020, desligamento a partir de fev/2021). Cobrança por terceiros é permitida, desde que o paywall apareça na descrição da extensão. Fontes: [Chrome for Developers](https://developer.chrome.com/webstore/cws-payments-deprecation), [Chromium Extensions group](https://groups.google.com/a/chromium.org/g/chromium-extensions/c/LUeUGdbQVHk).
- ⚠️ O ExtensionPay (Stripe) é a solução comum para cobrar em extensões. Um fórum diz que exige empresa nos EUA, o que não verifiquei ([Chromium group](https://groups.google.com/a/chromium.org/g/chromium-extensions/c/3sqVhXcvx5g), [GitHub ExtPay](https://github.com/Glench/ExtPay/)).
- ✅ RapidAPI: a Nokia comprou a Rapid em nov/2024 e disse que o marketplace público "will continue… as it does today". Não achei notícia de fechamento em 2026. A página sem data cita mais de 40 mil APIs e mais de 12 mil publishers. Fontes: [Nokia](https://www.nokia.com/newsroom/nokia-acquires-rapid-technology-and-rd-unit-to-strengthen-development-of-network-api-solutions-and-ecosystem/), [RapidAPI blog](https://rapidapi.com/blog/nokia-acquires-the-rapid-public-api-marketplace/), [TechCrunch](https://techcrunch.com/2024/11/13/nokia-acquires-rapid-the-api-company-once-valued-at-1b/).
- ⚠️ Marketplaces de MCP pagos:
  - MCPize: repasse de 80–85% ao desenvolvedor, com hospedagem e Stripe incluídos.
  - Apify: comissão de cerca de 20%, cobrança por evento. O próprio Apify diz pagar "US$ 1 milhão por mês" à comunidade (marketing).
  - Agent Bazaar: taxa de 18%.
  - Uma análise de meados de 2026 diz que só 3–6% dos mais de 17 mil servidores MCP cobram algo.
  - Fontes: [dev.to – state of MCP monetization](https://dev.to/nicolas_fainstein/the-state-of-mcp-monetization-in-2026-28i4), [Apify MCP developers](https://apify.com/mcp/developers), [signalcensus](https://signalcensus.pages.dev/articles/mcp-server-marketplace-economics-2026) (baixa confiabilidade).
- ⚠️ Exemplo de SEO como canal: a extensão Math AI informa "100% traffic from SEO" e tem US$ 1.037 de MRR ([TrustMRR](https://trustmrr.com/startup/math-ai-solve-math-by-screenshot)).

### Inferences
- Para um negócio que roda com quase nenhuma hora humana, o melhor encaixe é um marketplace com intenção de compra e cobrança integrada. Na ordem: app Shopify (Billing API da Shopify, 0%), extensão Chrome com MoR externo, e depois MCP/Apify.
- Product Hunt, Reddit e "build in public" no X dependem de tempo humano e de presença pessoal. Isso contradiz a premissa de baixo esforço.
- Em todo marketplace a avaliação inicial é o gargalo: um app novo sem reviews converte mal, como mostra o caso de US$ 119 com 0 reviews.

### Gaps
- ❓ Não pesquisei estes canais: diretórios de plugins do WordPress.org (freemium), Zapier/Make, Product Hunt em 2026, dados de programmatic SEO pós-IA (efeito das AI Overviews) e conversão em Reddit e X.
- ❓ Taxa de comissão e volume de tráfego do RapidAPI em 2026.
- ❓ Diretórios oficiais de conectores ou MCP da Anthropic e se aceitam produtos pagos.

## 3. Hospedagem e cobrança baratas, com operação a partir do Brasil

### Takeaway
A hospedagem pode ficar quase de graça (Cloudflare Workers no plano free, Supabase), mas o Vercel Hobby proíbe uso comercial. A cobrança é o ponto crítico: o Lemon Squeezy está fechando, o Stripe Managed Payments (MoR) aparentemente não aceita vendedor no Brasil, e o Stripe Brasil comum aceita pessoa física com CPF, mas sem resolver VAT e sales tax globais.

### Cited Findings
- ✅ Vercel Hobby: "restricted to non-commercial personal use only. All commercial usage… requires either a Pro or Enterprise plan". Fontes: [Vercel fair use](https://vercel.com/docs/limits/fair-use-guidelines), [Vercel Terms](https://vercel.com/terms).
- ✅ Cloudflare Workers Free: 100 mil requisições por dia, zeradas à meia-noite UTC; acima disso retorna o erro 1027. As Pages Functions consomem a mesma cota. Fontes: [CF Workers limits](https://developers.cloudflare.com/workers/platform/limits), [Pages Functions pricing](https://developers.cloudflare.com/pages/functions/pricing).
- ✅ Supabase Free: o projeto é pausado após 1 semana de baixa atividade, e o limite é de 2 projetos ativos. O prazo para restaurar diverge entre as páginas da documentação (90 dias numa, 1 ano noutra). Fontes: [Supabase pausing](https://supabase.com/docs/guides/platform/free-project-pausing), [Supabase pricing](https://supabase.com/pricing.md).
- ✅ Lemon Squeezy está encerrando:
  - Anunciou o encerramento em 16/11/2026 e fechou novos cadastros no mesmo dia.
  - Para de processar pagamentos, inclusive renovações, em 31/03/2027.
  - A ferramenta de migração para o Stripe Managed Payments sai em 02/12/2026.
  - O Managed Payments não está disponível em alguns países que o LS atendia.
  - Fontes: [Lemon Squeezy 2026 update](https://www.lemonsqueezy.com/blog/2026-update), [mjtsai](https://mjtsai.com/blog/2026/11/19/lemon-squeezy-shutting-down/), [TechStartups](https://techstartups.com/?p=140481).
- ⚠️ Stripe Managed Payments: taxa do meio de pagamento mais 3,5% sobre o total com impostos. Ficou disponível para todos em abr/2026, segundo a PayPro. Duas fontes de terceiros listam o Brasil como país de vendedor não suportado. Fontes: [Stripe support – MP pricing](https://support.stripe.com/questions/managed-payments-pricing), [Paddle](https://www.paddle.com/resources/stripe-managed-payments), [PayPro Global](https://payproglobal.com/?p=23022). Não consegui confirmar na documentação oficial de elegibilidade.
- ✅ Stripe Brasil comum:
  - Aceita conta de pessoa física com CPF; o CNPJ é opcional para essa categoria.
  - O repasse vai para conta em reais no mesmo CPF.
  - A Stripe verifica a situação do CPF na Receita, e não dá para mudar CPF/CNPJ nem o tipo de conta depois da verificação.
  - Fontes: [Stripe – Brazil account info](https://support.stripe.com/questions/brazil-specific-information-to-open-a-stripe-account), [Stripe – 2026 BR verification](https://support.stripe.com/questions/2026-updates-to-brazil-verification-requirements).
- ⚠️ Polar (MoR): os pagamentos aos vendedores saem via Stripe Connect Express, só para países da lista, e a conta bancária precisa estar no país do vendedor e na moeda local. Não consegui confirmar se o Brasil está na lista. Fonte: [Polar docs – supported countries](https://polar.sh/docs/merchant-of-record/supported-countries) (trecho de busca).
- ✅ Paddle (MoR): aceita Pix (2025) e Pix Automático para assinaturas (2026) de compradores brasileiros em reais e recolhe CBS/IBS. Fontes: [Paddle changelog Pix](https://developer.paddle.com/changelog/2025/pix-brazil-payment-method), [Pix Automático](https://developer.paddle.com/changelog/2026/pix-automatico), [Paddle Brazil](https://www.paddle.com/billing/brazil).
- ⚠️ Taxa do Paddle: 5% + US$ 0,50 por transação (fonte de terceiros: [learnwithhasan](https://learnwithhasan.com/payment-gateways/country/brazil/)).

### Inferences
- Caminhos que parecem viáveis para um fundador no Brasil, a confirmar:
  - Paddle como MoR, se ele faz pagamentos a vendedores no Brasil (não confirmado).
  - Polar, se o Brasil estiver na lista do Stripe Connect Express.
  - App Shopify, que cobra pela Billing API da Shopify e dispensa MoR para o app.
  - Stripe BR como pessoa física, para vender a clientes brasileiros em reais com Pix.
- Vender globalmente via Stripe BR comum deixa VAT e sales tax por conta do fundador, o que aumenta o trabalho humano.
- ⚠️ Custo fixo mínimo estimado, sem fonte de preço: US$ 0–25 por mês se usar Cloudflare mais Supabase, ou Vercel Pro se precisar de Vercel; mais domínio e e-mail.

### Gaps
- ❓ Se Paddle e Polar pagam a vendedores no Brasil (pessoa física ou MEI), e com que moeda e taxa.
- ❓ Taxas atuais do Polar e do Dodo Payments.
- ❓ Tributação no Brasil: se software ou SaaS cabe no MEI, carnê-leão para receita do exterior, câmbio e IOF. Isso muda muito o valor "líquido".
- ❓ Se o ExtensionPay funciona com conta Stripe BR.

## 4. Taxas-base: quantos chegam a US$ 1 mil de MRR, em quanto tempo, e churn de "wrappers" de IA

### Takeaway
Chegar a US$ 1 mil de MRR é um marco que a maioria das tentativas não alcança. Mesmo entre fundadores que já se identificam como "SaaS independente", 28% estão abaixo de US$ 1 mil. Entre lançamentos de 2025 com receita verificada, só cerca de 23,5% passam desse valor. Quando chegam, levam em média de 6 a 9 meses. Apps de IA convertem melhor em pagamento, mas retêm pior.

### Cited Findings
- ✅ MicroConf, relatório "State of Independent SaaS" de 2024 (dados do fim de 2023, 469 respondentes; a Freemius fala em cerca de 700): 28% faturam menos de US$ 1 mil de MRR, a maior faixa da pesquisa. Fontes: [MicroConf](https://microconf.com/saas-this-year), [Freemius](https://freemius.com/blog/?p=25532). ⚠️ Dado antigo e amostra autosselecionada de fundadores que já estão no mercado.
- ⚠️ Base TrustMRR, receita verificada, 3.787 SaaS (análise da bigideasdb, 2026): empresas fundadas em 2020–2022 têm mediana perto de US$ 1.200 de MRR e cerca de metade passa de US$ 1 mil. Entre lançamentos de 2025, só 23,5% passam. A base tem viés de sobrevivência. Fonte: [bigideasdb](https://bigideasdb.com/state-of-indie-saas-revenue-2026) (só trecho de busca; o site foi bloqueado).
- ⚠️ Tempo até US$ 1 mil de MRR:
  - Cerca de 9 meses em média, com casos fora da curva em 5 meses, segundo uma análise sem amostra declarada ([Indie Hackers](https://www.indiehackers.com/post/it-takes-5-months-to-reach-1k-in-mrr-491742f806)).
  - Relatos individuais vão de 3 a 13 meses ([IH thread](https://www.indiehackers.com/post/how-long-did-it-take-you-to-go-to-1-000-mrr-3c908ef9da)).
  - Habit Pixel, de dev solo, levou 8 meses ([IH](https://www.indiehackers.com/post/from-0-to-1k-mrr-in-8-months-bootstrapping-habit-pixel-as-a-solo-dev-53d8687d15)).
- ✅ RevenueCat, "State of Subscription Apps 2026" (apps móveis):
  - Apps de IA perdem assinantes anuais cerca de 30% mais rápido.
  - Retenção anual de 21,1% contra 30,7% nos apps sem IA; nos planos mensais, 6,1% contra 9,5%.
  - Apps de IA convertem trial em pagamento 52% melhor (8,5% contra 5,6%).
  - Num estudo de 3.519 apps de IA, os de alta retenção mantêm 13,9% das assinaturas após 1 ano, os de retenção média 5,3% e os de baixa 1,4%.
  - Fontes: [TechCrunch 10/03/2026](https://techcrunch.com/2026/03/10/ai-powered-apps-struggle-with-long-term-retention-new-report-shows), [RevenueCat](https://www.revenuecat.com/state-of-subscription-apps-2026/), [RevenueCat AI retention study](https://www.revenuecat.com/blog/growth/ai-app-retention-study).
  - Há conflito no dado de retenção semanal: [PPC Land](https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/) diverge do TechCrunch.

### Inferences
- ⚠️ Para ter cerca de US$ 1 mil líquidos (MoR a 5% + US$ 0,50, API média de US$ 0,50 por usuário e uns US$ 50 de custo fixo), seriam necessários aproximadamente:
  - ~140 assinantes a US$ 9;
  - ~62 a US$ 19;
  - ~40 a US$ 29.
  - Isso antes dos impostos brasileiros.
- Com churn mensal alto, típico de ferramenta de IA voltada a consumidor ou prosumer (o RevenueCat indica retenção ruim), o produto precisa de um fluxo constante de clientes novos só para manter o MRR. Isso favorece B2B de nicho com preço de US$ 19–49.
- Os dados de mobile (RevenueCat) são o melhor indicador público de churn em IA, mas não são SaaS B2B web. Eles servem como direção, não como número a aplicar.
- ⚠️ Estimativa realista: a probabilidade de um produto feito por agente atingir US$ 1 mil líquidos em 12 meses está bem abaixo de 50%, provavelmente entre 10% e 25% por tentativa. A base vem dos 23,5% da coorte de 2025, que já têm viés favorável, e não há fonte direta para esse número.

### Gaps
- ❓ Mediana rigorosa de tempo até US$ 1 mil (ChartMogul e Baremetrics só publicam marcos maiores).
- ❓ Relatório MicroConf de 2025/2026.
- ❓ Churn mensal específico de SaaS B2B pequeno com IA.

## 5. Estudos de caso verificados (US$ 1–5 mil de MRR, solo, 2024–2026)

### Takeaway
Existem casos com receita verificada na faixa de US$ 1–5 mil de MRR (TrustMRR via Stripe ou Lemon Squeezy), quase sempre extensões ou ferramentas de nicho com um canal claro: SEO ou loja. Os casos famosos de 5 dígitos (Superpower ChatGPT, Zigpoll) contaram com audiência própria ou anos de trabalho humano.

### Cited Findings
- ⚠️ Math AI (extensão Chrome que resolve matemática por captura de tela): US$ 1.037 de MRR, 143 assinaturas ativas, 100% do tráfego por SEO, verificado no TrustMRR ([TrustMRR](https://trustmrr.com/startup/math-ai-solve-math-by-screenshot)).
- ⚠️ HumanPost (extensão de IA para crescer no X): US$ 3,9 mil de MRR e US$ 58 mil no total. A página misturava textos de outros produtos, então a confiança é baixa ([TrustMRR](https://trustmrr.com/startup/humanpost?metric=mrr)).
- ⚠️ Prophet (extensão para o Claude, fundada em jan/2026, fundador solo): US$ 30 de MRR e 1 assinatura. É um exemplo da cauda longa ([TrustMRR](https://trustmrr.com/startup/prophet)).
- ⚠️ Superpower ChatGPT: MRR de 5 dígitos, fundador solo, apoiado numa newsletter com mais de 350 mil assinantes ([Indie Hackers](https://www.indiehackers.com/post/building-a-free-chrome-extension-in-3-days-and-turning-it-into-a-5-figure-mrr-ecosystem-3rIbjigZxiFsrgqJjJYp)).
- ⚠️ Zigpoll: US$ 125 mil de MRR, solo, com cerca de 1/3 dos cadastros vindo da Shopify App Store. É um caso extremo e de longo prazo ([IH](https://www.indiehackers.com/post/c4o2Tfs6mjdpip5yZhaO)).
- ✅ Método do TrustMRR: a receita é verificada com chave da Stripe, Lemon Squeezy ou Dodo Payments ([TrustMRR](https://trustmrr.com/startup/prophet)).

### Inferences
- O padrão dos casos de US$ 1–5 mil é uma tarefa estreita e muito buscada ("resolver X por screenshot") mais um canal com descoberta (SEO ou loja). Não aparece um produto "genérico de IA".
- Existe viés de sobrevivência: o TrustMRR lista quem decidiu se expor.

### Gaps
- ❓ Casos verificados de plugin WordPress ou servidor MCP pago na faixa de US$ 1–5 mil.
- ❓ Casos de fundadores brasileiros com receita verificada.
- ❓ Relatos detalhados da Starter Story (não pesquisei).

## 6. Quanto trabalho humano continua necessário

### Takeaway
O trabalho humano nunca chega a zero. As frentes que sobram são:
- suporte e reembolsos;
- disputas de chargeback;
- abuso do plano gratuito, que queima tokens;
- revisão de marketplace;
- mudanças de plataforma.

2026 trouxe dois exemplos concretos de risco de plataforma: o fechamento do Lemon Squeezy e as mudanças de política do WhatsApp e da Anthropic.

### Cited Findings
- ✅ Risco de plataforma real em 2026:
  - Lemon Squeezy encerra em 31/03/2027 e obriga migração ([LS](https://www.lemonsqueezy.com/blog/2026-update)).
  - A Anthropic aplica as regras de autenticação "without prior notice" ([Claude Code legal](https://code.claude.com/docs/en/legal-and-compliance)).
  - Mudanças de modelo trazem quebras de API. Exemplo: no Opus 5.5, `thinking: disabled` e `tool_choice` forçado retornam erro 400 (skill oficial `claude-api`, cache de 03/11/2026).
- ⚠️ A Chrome Web Store citou fraude como um dos motivos para desligar seus pagamentos ([BGR](https://bgr.com/2020/09/23/google-chrome-browser-extensions-payments-support-deprecated/)).
- ✅ Busca na web a US$ 10 por mil e o thinking cobrado como saída aumentam o custo variável por requisição ([Pricing](https://platform.claude.com/docs/en/about-claude/pricing)).

### Inferences
- ⚠️ Estimativa: com MoR (que cuida de reembolsos e impostos), limite de uso por usuário, teto de gasto no Console da Anthropic e suporte por e-mail triado por IA, o tempo humano fica em torno de 1–3 h por semana. Sem MoR, ou com marketplace exigindo revisão, passa disso.
- É obrigatório ter limite de gasto por usuário e na conta da API, porque um único usuário pesado no Opus pode custar US$ 15–24 por mês num plano de US$ 9.

### Gaps
- ❓ Taxas de chargeback e reembolso de SaaS pequeno.
- ❓ Dados sobre abuso de plano gratuito em ferramentas de IA.
- ❓ Frequência de rejeição ou revisão na Chrome Web Store e na Shopify em 2026.

## 7. Ideias com vantagem estrutural: B2B de nicho e Brasil/PT contra o mercado global em inglês

### Takeaway
O Brasil tem uma brecha regulatória concreta no WhatsApp. O CADE suspendeu no país a proibição da Meta a chatbots de IA de terceiros, mas a Meta passou a cobrar US$ 0,0625 por mensagem fora de template. O B2B de nicho para PMEs brasileiras tem menos concorrência em inglês, mas o pagamento local exige Stripe BR/Pix e cuidado fiscal. Não pesquisei Mercado Livre nem nota fiscal.

### Cited Findings
- ✅ Política da Meta e decisões no Brasil:
  - A Meta mudou os termos da WhatsApp Business API em out/2025 para proibir chatbots de IA de terceiros, com vigência global a partir de 15/01/2026.
  - O CADE abriu investigação e suspendeu esses termos no Brasil em jan/2026, e a medida foi mantida por unanimidade em 04/03/2026.
  - A exigência não se aplica a mensagens para números com DDI +55.
  - A Meta passou a cobrar US$ 0,0625 por "non-template message" no Brasil desde 11/03.
  - Em abr/2026 o CADE manteve multa diária por descumprimento.
  - Fontes: [TechCrunch 13/01/2026](https://techcrunch.com/2026/01/13/brazil-orders-meta-to-suspend-policy-banning-third-party-ai-chatbots-from-whatsapp), [TechCrunch 15/01/2026](https://techcrunch.com/2026/01/15/after-italy-whatsapp-excludes-brazil-from-rival-chatbot-ban), [CADE](https://www.gov.br/cade/en/matters/news/cade-upholds-interim-measure-against-whatsapp), [CADE multa](https://www.gov.br/cade/en/matters/news/cade-upholds-daily-fine-against-meta-and-whatsapp-for-failure-to-comply-with-interim-measure).
- ✅ Paddle aceita Pix e Pix Automático e recolhe CBS/IBS no Brasil, o que facilita cobrar recorrência de PMEs brasileiras ([Paddle Brazil](https://www.paddle.com/billing/brazil), [Pix Automático](https://developer.paddle.com/changelog/2026/pix-automatico)).
- ✅ Stripe BR aceita pessoa física com CPF, com repasse em reais ([Stripe](https://support.stripe.com/questions/brazil-specific-information-to-open-a-stripe-account)).

### Inferences
- Um produto de WhatsApp com IA para PMEs no Brasil está legalmente possível hoje por causa da medida do CADE, mas carrega risco regulatório: o processo não terminou e a Meta já cobra US$ 0,0625 por mensagem. Isso pesa nas margens e na estabilidade.
- ⚠️ Um bot de atendimento específico de uma empresa parece ser diferente de um "chatbot de IA genérico", mas não confirmei o texto da política da Meta.
- B2B de nicho, para os dois mercados: menos usuários, preço maior (US$ 19–49) e churn menor que ferramentas de consumidor. Isso reduz o volume necessário (~40–60 clientes) e o suporte por cliente.
- Em português, a concorrência é menor, mas o tíquete é menor em reais e a cobrança local exige Pix e nota fiscal. Em inglês global, o mercado é maior, a comoditização é intensa e há dependência de um MoR que talvez não pague a vendedores no Brasil.

### Gaps
- ❓ Não pesquisei:
  - ferramentas para vendedores do Mercado Livre (API, apps homologados, concorrência);
  - automação de nota fiscal (NFS-e nacional, reforma tributária com CBS/IBS) e quais APIs existem;
  - tamanho de mercado e disposição a pagar de PMEs brasileiras por ferramentas de IA;
  - se SaaS cabe no MEI (CNAE) e qual a carga para LTDA no Simples (Anexo III ou V) com receita de exportação.
- ❓ Texto exato da política da Meta sobre bots de atendimento de uma empresa específica.