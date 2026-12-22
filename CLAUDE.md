# my_claude_projects

Repo com projetos pessoais. Responder sempre em **português (pt-BR)**.

## Projeto: oculos-de-sol/
Visagismo e escolha de 1 óculos de sol curinga (ou 2 complementares), até R$ 400 cada, sem grau, estilo clássico/discreto/versátil. **Ler `oculos-de-sol/README.md` primeiro.** Rosto retangular/oblongo e largo, ponte nasal baixa/média, pele de subtom quente. Alvo de medida: lente 54–56 / ponte 19–21 / haste 145–150. Candidatos atuais (v2): curinga Chilli Beans OC.CL.5317.0202 ou OC.CL.5127.0202 (marrom sólido) + aviador dourado OC.MT.4000.0221. Ele achou o Polaroid 4108/S feminino e a estampa tartaruga "too much". Só usar links do site oficial que abram o produto. Fotos do rosto **não** vão para o repo. Mesmas regras de confiança (✅/⚠️/❓) e auto-revisão do projeto da viagem.
Virou a skill `/visagismo-oculos` (`.claude/skills/visagismo-oculos/`): para outras pessoas, fotos e dados do cliente ficam fora do repo (pasta temporária + Artifact privado).

## Projeto: sistema-de-vida/
Sistema pessoal de vida/produtividade (sono, treino, alimentação), baseado em dados reais. **Ler `sistema-de-vida/README.md` e `sistema-de-vida/CLAUDE.md` primeiro.** Fase atual: Semana 0 (só observar, sem intervenções). Skills: `/checkin` (diário), `/revisao-semanal`, `/revisao-temporada`. **Nunca escrever em Todoist, Google Calendar ou Gmail sem pedido explícito** (propor em `sistema-de-vida/05-proposta-todoist.md`). Uma pergunta por vez (fila em `sistema-de-vida/04-perguntas.md`). Dados de saúde do log ficam no repo; não colar em serviços externos.

## Projeto: simulador-aposentadoria/ — **v1 PRONTA**
Simulador de aposentadoria + metas de vida (viagem, carro, casa, MBA, casamento) em **um HTML único, sem build, sem dependência, sem rede**. **Ler `simulador-aposentadoria/README.md` e `METODOLOGIA.md` primeiro**; `pesquisa.md` é o relatório de base (~17 mil palavras, ~200 citações), **com errata no topo**: a rodada de dez/2026 derrubou seis afirmações dele, e onde ele e a METODOLOGIA divergirem vale a METODOLOGIA. `fontes/` tem as notas da segunda rodada e o `calc_faixas_ans.py`, que refaz no microdado da ANS o degrau das faixas etárias (+59,9%) — se mudar a premissa de saúde, rodar ele antes.
Decisões do usuário: ferramenta pessoal · HTML no repo **+** Artifact publicado · determinístico com 3 cenários (sem Monte Carlo na v1) · IPCA/termos reais + IR e taxas + INSS + plano de saúde por faixa etária.
**Privacidade (regra dura):** o arquivo versionado leva **apenas** valores de exemplo, todos num único bloco `const EXEMPLO = {...}`. Os números reais do usuário ficam no `localStorage` dele e num JSON que ele exporta — **nada financeiro dele entra no repo**. Antes de commitar, conferir que o bloco `EXEMPLO` existe e que não há outro literal financeiro na seção de dados (um `grep` genérico não distingue).
Invariantes do motor que não se negociam: tudo em reais de hoje; `(1+r)^(1/12)`, nunca `r/12`; Fisher, nunca subtração; **IR na realização** (come-cotas no calendário real de maio/novembro, saque, resgate), nunca como taxa anual; IR também na decumulação; retorno líquido é **saída** da cascata, nunca input; saldo nunca negativo; os 3 cenários são **premissas**, não intervalo de confiança.
20 autotestes rodam a cada carregamento (`?teste=1` mostra o painel; o rodapé mostra o placar). Nunca commitar com teste reprovando.

## Projeto: viagem-miami-toronto-nov-2026/ — **EM ANDAMENTO**
Viagem solo de 19/11 a 04/12/2026 (Confins → Miami → Wellington, casamento da Bianca em 22/11 → Fort Lauderdale → Toronto → Miami → Confins). **Ler `viagem-miami-toronto-nov-2026/README.md` primeiro.** Mesmo método e preferências da viagem de Ouro Preto (✅/⚠️/❓, somas conferidas, auto-revisão + revisão de um agente de viagens antes de entregar). Trabalho remoto 10h–18h **hora local**. Branch `viagem-miami-toronto-nov-2026` (commit + push por etapa; sem PR). Fonte anterior: doc do Claude Docs "Viagem Miami e Toronto · 19/11 a 03/12/2026" (out/2026, valores defasados); o repo é a fonte da verdade. **Privacidade:** sem números de documentos, localizadores, cartões, endereços de casas ou sobrenomes. Gmail só leitura.

## Projeto: viagem-1-ano-namoro/ — **CONCLUÍDO**
Viagem de casal para comemorar 1 ano de namoro, **sex 6/11 a dom 8/11/2026**, saindo de BH. Planejamento ponta a ponta, decisão por decisão. **Ler `viagem-1-ano-namoro/README.md` primeiro** (andamento + decisões).

**A viagem já aconteceu (6–8/11/2026) e foi incrível.** Não continuar planejando essas datas; o que está abaixo é histórico. Use a pasta como **referência/modelo** para uma próxima viagem do casal: método (destino → faixas de preço → requisitos/filtros → roteiro → financeiro) e critérios.

### Preferências do usuário
- Não entregar a primeira versão: fazer **auto-revisão** (somas, datas, o que é verificado vs. estimado) antes de mostrar.
- Marcar confiança nos dados (✅ confirmado / ⚠️ estimativa / ❓ não achei). Não inventar preço, nota ou horário.
- Perguntar quando houver dúvida real.
- **Estadia: definir requisitos mínimos e filtros ANTES de procurar.** O processo antigo (montar lista no Airbnb e ir excluindo) é ineficiente; aplicar os cortes eliminatórios primeiro e só então listar 2–3 finalistas, em vez de só listar opções.
- Preço sempre **total e por pessoa**; mostrar low cost / intermediário / mais caro e o que cada faixa compra antes de escolher.
- Não inferir pronomes de ninguém.
- Commit + push na branch `viagem-ouro-preto-nov-2026` ao fim de cada etapa. Não abrir PR sem pedir.

### Gostos do casal (para escolher destino e roteiro numa próxima viagem)
- Saem de **BH**; querem cidade próxima, **~2h de ônibus**.
- **Centrinho histórico**, paisagens bonitas **sem aventura pesada** (nada de trilha difícil), vibe tipo Tiradentes.
- Um **almoço legal**, um **jantar romântico** (ele paga) e **um mínimo de vida noturna** (gostam de bares).
- Gostam de **cozinhar em casa/mercado** alternando com comer fora (mínimo fora: 1 café, 1 almoço, 1 jantar).
- Têm o **Passaporte da Estrada Real** e gostam de carimbar cidade nova.
- Já conhecem Tiradentes, São João del-Rei e agora Ouro Preto (não repetir sem querer).
- Estadia: **cozinha e cama de casal indispensáveis**, mercado a pé desejável.

### Decisões já tomadas
- **Destino: Ouro Preto** (ônibus Pássaro Verde, ~R$ 61–65/trecho). Tiradentes e São João del-Rei estão fora (já conhecem). Ela conhece OP mas não carimbou o Passaporte Estrada Real; ele não conhece nenhuma cidade da região.
- Sexta: saem de BH de manhã e **trabalham até 18h/19h** (café/padaria para trabalhar até o check-in; guardar mala). Sábado e domingo livres.
- Orçamento por pessoa: ela ~R$ 500, ele ~R$ 800 (divisão não precisa ser igual) = ~R$ 1.300 para os dois. **Jantar romântico (ele paga, sábado) fica fora** desses tetos.
- Mínimo fora de casa: 1 café da manhã, 1 almoço, 1 jantar; o resto mercado/cozinha. Gostam de bares. Uber/transfer ok. Paisagem leve, sem trilha difícil.
- **Teto atualizado (decidido):** ela R$ 500 + ele R$ 600, só para **estadia + passagens ida e volta** (≈ R$ 125–130/pessoa de passagem) → estadia até ≈ R$ 840 no total (≈ R$ 740 se meio a meio). Substitui os tetos de R$ 500/R$ 800 acima para esses itens; comida e passeios ficam à parte (confirmar com o usuário o teto deles).
- **Estadia (Airbnb): R$ 200–300/noite** (total 2 noites ≤ R$ 600 com taxas). **Indispensáveis: cozinha e cama de casal.** Desejável: mercado a pé. Critérios completos em `03-estadia-requisitos.md`.

### Andamento
- Feito e no GitHub: 01 destino, 02 faixas de preço, 03 requisitos + triagem dos 8 anúncios (seção 5). Finalistas: #8 Cantinho do Céu (R$ 590), #1 (R$ 597), #5 Loft Trenzin (R$ 510, confirmar cama de casal); #3 sem disponibilidade na busca.
- **Estadia FECHADA:** Casa no centro histórico, Rua dos Paulistas, 205, Ouro Preto – MG, 35400-000 (ID 825956212858015940), R$ 597 ✅ pago; cancelamento: grátis até 5 dias antes, reembolso parcial até o check-in de 6/nov (15h), depois não reembolsável. Jantar romântico só dele, orçamento R$ 500 (a confirmar).
- **Financeiro decidido** (`05-financeiro-cenarios.md`): **estadia e passagens meio a meio** (cada um R$ 423,58; Airbnb R$ 597 confirmado). Ele pagou tudo; ela mandou R$ 125,08 + R$ 300 (R$ 1,50 a mais que a metade): acertado, ele deve R$ 1,50. B era só referência, resto 65% ele / 35% ela, jantar só dele com orçamento R$ 500 (ele escreveu "50"; confirmar).
- **04 roteiro:** rascunho em `04-roteiro.md`. **Passagens compradas (5/nov): ida sexta 11h, volta domingo 16h** (valores reais: ida R$ 65,48 + volta R$ 59,60 por pessoa = R$ 125,08; 05 atualizado), carimbo no sábado à tarde. Café sábado simples em casa (mercado na sexta); café domingo fora: **Chocolates Ouro Preto** ✅ (endereço Praça Tiradentes, 111 ou R. Conde de Bobadela, 67 e horário de domingo ❓; plano B Café Geraes). Domingo pós-almoço (13h–15h): gelato na **Giuseppe** ✅ (endereço/horário ❓). Jantar sábado: **O Passo Pizzajazz confirmado por ela** (Bené da Flauta só plano B). Pedidos dela: torresmo (**Bar do Glácio** ✅, endereço/horário ❓, falta escolher o dia), Parque das Andorinhas (talvez domingo), jardineira (em aberto, ver 04). Carimbo decidido: Mocotó Galeria/Jacubas, Praça Tiradentes, 4 (todos os dias 10h–19h; carimbar antes das 19h, na volta a pé no fim da tarde de sábado); já têm passaporte físico e app. Plano B: Aqui Di Minas, R. Conde de Bobadela, 65A. Anfitrião respondeu (4/nov): malas desde 12h30, check-in 15h (antecipado só se não houver reserva no dia anterior), check-out 12h, SEM toalhas (levar). Não salvar senhas da porta/Wi-Fi no repo. **O Passo não aceita reserva** (site oficial: ordem de chegada; abre ter–dom 12h–23h30), então chegar cedo no sábado. Apresentação para ela pronta em `apresentacao.html` (14 slides, sem valores, com fotos embutidas, inclusive selfie do casal na capa). Falta: perguntar guarda de mala no domingo (check-out 12h, ônibus 16h)/mercado a pé

### Ferramentas / ambiente
- Se `www.airbnb.com.br` não abrir, a rede do ambiente precisa estar em "Full" (vale só para sessões **novas**); alternativa: o usuário cola os dados do anúncio.
