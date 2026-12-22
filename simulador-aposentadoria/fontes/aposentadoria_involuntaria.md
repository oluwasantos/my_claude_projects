# Aposentadoria involuntária / parar de trabalhar antes do planejado — existe evidência BRASILEIRA?

> Nota de escopo: a pergunta de origem é se existe um equivalente brasileiro para o número do EBRI
> ("46% dos aposentados pararam antes do planejado; 76% por razões fora do seu controle"), hoje exibido
> no simulador com aviso de que é americano. Resumo executivo: **não existe pesquisa brasileira
> equivalente** (ninguém pergunta ao aposentado se ele parou antes do que planejava), **mas existe um
> proxy administrativo brasileiro muito mais duro** — as concessões do INSS por incapacidade e as idades
> médias de concessão por espécie (INSS/Dataprev). E, importante: **o "76%" do EBRI não é um número
> publicado pelo EBRI** — é soma indevida de respostas múltiplas feita pela imprensa (ver última seção).

## 1. Alguma pesquisa brasileira pergunta ao aposentado se ele parou antes do planejado? (PNAD Contínua / IBGE)

### Takeaway
Não encontrei nenhuma pesquisa domiciliar brasileira — PNAD Contínua, seus suplementos anuais, PNS ou
Censo — que pergunte ao aposentado se ele parou de trabalhar **antes do que planejava** nem por qual
motivo. A PNAD Contínua capta "motivo de não procurar trabalho" e a condição de aposentado, mas não a
diferença entre plano e realidade. Esse é um vazio real, não falta de busca.

### Cited Findings
- A PNAD Contínua, nas análises do IBGE sobre inatividade, trata "dedicação aos estudos ou pela saída da força de trabalho/aposentadoria" como razão de inatividade, mas o questionário não registra um plano prévio de idade de parada — [IBGE, PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/9173-pnad-continua.html)
- Os suplementos anuais da PNAD Contínua divulgados até 2026 cobrem temas como Trabalho de Crianças e Adolescentes, Teletrabalho e Trabalho por Plataformas Digitais, Outras Formas de Trabalho e Educação — não há suplemento sobre aposentadoria ou sobre o motivo de saída definitiva do trabalho — [IBGE, PNAD Contínua / Pesquisas Suplementares](https://www.ibge.gov.br/estatisticas/sociais/trabalho/17270-pnad-continua.html)
- Para condições de saúde de quem saiu do mercado, o próprio IPEA teve de recorrer aos **suplementos de saúde das PNADs de 1998, 2003 e 2008 e à Pesquisa Nacional de Saúde (PNS) 2013** — ou seja, a informação de saúde ligada à saída do trabalho não está na PNAD Contínua corrente — [IPEA, Boletim Mercado de Trabalho nº 66, abr/2019, nota "Saída Precoce do Mercado de Trabalho: aposentadoria ou discriminação?"](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)

### Inferences
- Como o conceito "antes do planejado" exige perguntar sobre uma expectativa anterior, e nenhuma pesquisa oficial brasileira faz essa pergunta retrospectiva, **não é possível produzir um número brasileiro diretamente comparável ao do EBRI**. A substituição honesta é trocar a métrica, não a fonte: usar idade efetiva de concessão e participação de concessões por incapacidade.

### Gaps
- Não consegui abrir o PDF do IBGE com a lista consolidada de pesquisas suplementares (FTP retornou 404 na URL indexada pela busca). A conclusão de ausência vem do portal de temas do IBGE e da ausência do tema em toda a literatura consultada, não de leitura direta dessa lista.
- Não verifiquei o dicionário de variáveis dos microdados da PNAD Contínua 1ª/5ª visita variável por variável; é possível (mas improvável) que exista uma pergunta não destacada nas publicações.

## 2. Dados administrativos INSS/Previdência: idade média de concessão por espécie e peso da incapacidade

### Takeaway
Este é o achado forte e substituível no simulador. O INSS publica, no **Boletim Estatístico da Previdência
Social (BEPS)**, a idade média na concessão por espécie: em 2024, **aposentadoria por invalidez aos 53,56
anos**, **por tempo de contribuição aos 56,30**, **por idade aos 61,81** — e o **auxílio-doença aos 44,05**.
E, em 2024, o INSS concedeu **3.827.196 benefícios por incapacidade**, equivalentes a cerca de **55% de
todos os benefícios concedidos no ano** (6,938 milhões).

### Cited Findings — idades médias na concessão (2024, Brasil, INSS/Dataprev-SÍNTESE)
Tabela "Idades Médias na Concessão de Benefícios, por Clientela e Sexo – 2024", Tabelas Especiais do BEPS vol. 30 nº 01 (jan/2025). Desvio-padrão entre parênteses.
- **Aposentadoria por Invalidez (incapacidade permanente): 53,56 anos** no total (homens 53,32; mulheres 53,86); urbano 54,06; rural 50,01. Desvio-padrão alto: 9,50 anos — [BEPS jan/2025, Tabelas Especiais](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- **Aposentadoria por Tempo de Contribuição: 56,30 anos** (homens 56,48; mulheres 56,02); só B-42: 56,75 — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- **Aposentadoria por Idade: 61,81 anos** no total (homens 63,43; mulheres 60,58); urbano 64,16; rural 58,58 — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- **Aposentadoria por Tempo de Serviço Especial (B-46): 49,34 anos** — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- **Auxílio-Doença: 44,05 anos** (desvio-padrão 11,62) — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- **Aposentadoria por Invalidez por Acidente do Trabalho: 50,65 anos**; **Amparo Assistencial ao Idoso (BPC/LOAS, B-88): 66,72 anos** — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- Agregado "Aposentadorias por Idade e Tempo de Contribuição" juntas: **60,77 anos** em 2024 — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)

### Cited Findings — quantidade de concessões por incapacidade
Fonte primária: Boletim Estatístico Mensal de Benefícios por Incapacidade (BEMBI) vol. 03 nº 01, jan/2025, Tabela 01 (série dos últimos 24 meses), INSS/Síntese, elaboração CGMBI/DPSSO/SRGPS-MPS.
- **2024 inteiro (soma dos 12 meses da Tabela 01 do BEMBI): 3.827.196 benefícios por incapacidade concedidos**, dos quais **3.599.987 previdenciários** e **227.209 acidentários** — [BEMBI jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf)
- Dentro disso, em 2024: **3.402.044 auxílios por incapacidade temporária** (ex-auxílio-doença, previdenciário) e **150.829 aposentadorias por incapacidade permanente previdenciárias**; somando as acidentárias (5.885), **≈156.714 aposentadorias por incapacidade permanente concedidas em 2024** — [BEMBI jan/2025, Tabela 01](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf) (soma feita por mim a partir dos 12 valores mensais publicados)
- **Total de benefícios concedidos pelo INSS em 2024: 6,938 milhões** (série anual 2006–2025 do BEPS) — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- Mês isolado como referência de composição das aposentadorias (jan/2025): das **90.856 aposentadorias concedidas**, **61.115 por idade (67,3%)**, **16.758 por invalidez (18,4%)** e **12.983 por tempo de contribuição (14,3%)** — [BEPS jan/2025, Tabela 04](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)

### Inferences
- Dividindo 3.827.196 por 6.938.000, **cerca de 55% de tudo que o INSS concedeu em 2024 foi benefício por incapacidade**. É o proxy brasileiro mais duro para "parou de trabalhar por razão fora do seu controle" — e é ordem de grandeza maior que qualquer survey.
- A diferença entre a idade média de concessão da aposentadoria por invalidez (53,56) e a da aposentadoria por idade (61,81) é de **mais de 8 anos**. Para o simulador, isso significa que quem sai por incapacidade sai cerca de 8 anos antes de quem sai pela porta "normal" — e, no caso da aposentadoria por idade urbana (64,16), quase 11 anos antes.
- O desvio-padrão de 9,50 anos na invalidez mostra que não se trata de um evento concentrado perto da idade de aposentadoria: acontece ao longo de toda a vida laboral.

### Gaps
- Não consegui o total anual de 2024 de aposentadorias **por idade** e **por tempo de contribuição** em fonte primária (as páginas do AEPS 2024 no gov.br são índices de tabelas; os arquivos das tabelas não abriram pela ferramenta de fetch). Por isso a participação da invalidez **dentro do total de aposentadorias** está reportada apenas como um recorte mensal (jan/2025, 18,4%), não anual.
- O AEPS 2024 tem as tabelas 1.7, 1.9, 1.10 e A.5 com concessões por **grupos de idade na DIB** por espécie, que dariam a distribuição etária anual completa; não consegui abri-las (as URLs retornam o índice do capítulo). Índice confirmado em [AEPS 2024, Seção I, Subseção A, Capítulo 1](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/aeps-2024/secao-i-beneficios/subsecao-a-beneficios-concedidos/capitulo-1-aposentadorias-1).

## 3. Que fatia das concessões por incapacidade atinge gente nos 50 e começo dos 60?

### Takeaway
Pela única tabela etária primária que consegui abrir (BEMBI, concessões de jan/2025), **cerca de 64% das
aposentadorias por incapacidade permanente concedidas vão para pessoas de 50 a 64 anos** — exatamente a
faixa em que a pessoa ainda estaria acumulando. E **35% dos auxílios por incapacidade temporária** também
caem nessa faixa.

### Cited Findings
Tabela 05 do BEMBI jan/2025, "Concessão de Benefícios por Incapacidade por Espécie de Benefício Segundo Faixa Etária" (mês de janeiro de 2025; INSS/Síntese):
- **Aposentadoria por incapacidade permanente previdenciária, total do mês: 16.758.** Por faixa: 50–54 anos 3.057; 55–59 anos 4.096; 60–64 anos 3.563; 45–49 anos 1.922; 65–69 anos 918; 70+ 416 — [BEMBI jan/2025, Tabela 05](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf)
- **Auxílio por incapacidade temporária previdenciário, total do mês: 213.923.** Por faixa: 50–54 anos 31.870; 55–59 anos 28.247; 60–64 anos 15.301; 45–49 anos 32.177; 40–44 anos 30.438 — [BEMBI jan/2025, Tabela 05](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf)
- A faixa com maior número de **aposentadorias por incapacidade permanente** concedidas é 55–59 anos (4.096), seguida de 60–64 (3.563) e 50–54 (3.057) — o pico está nos anos imediatamente anteriores à aposentadoria "normal" — [BEMBI jan/2025, Tabela 05](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf)

### Inferences
- Cálculos meus sobre a tabela acima: **50–64 anos = 10.716 de 16.758 = 63,9%** das aposentadorias por incapacidade permanente previdenciárias concedidas no mês; **45–64 anos = 12.638 = 75,4%**.
- Para o auxílio por incapacidade temporária: **50–64 anos = 75.418 de 213.923 = 35,3%**; **45–64 = 107.595 = 50,3%**.
- Um dado de um único mês não é um dado anual. Mas a série mensal de 2024 do mesmo boletim mostra concessões de aposentadoria por incapacidade permanente variando entre 6.932 (jul/24) e 22.287 (out/24), sem sinal de que janeiro seja atípico na composição etária.

### Gaps
- A distribuição etária é de **um mês** (jan/2025). O AEPS 2024 traria a distribuição anual (tabela 1.10, grupos de idade na DIB), que não consegui abrir. Reportar o percentual como "em janeiro de 2025" e não como "em 2024".

## 4. Literatura acadêmica brasileira sobre aposentadoria involuntária / saída precoce

### Takeaway
Existe literatura brasileira sobre **saída precoce e involuntária do mercado de trabalho depois dos 50**,
sobretudo do IPEA, mas ela mede o fenômeno pelo lado do mercado de trabalho (quem não trabalha e não é
aposentado — os "nem-nem"), não por autorrelato de plano frustrado. A causa dominante identificada é a
combinação de baixa escolaridade, saúde ruim e discriminação etária na recontratação.

### Cited Findings
- IPEA, nota técnica "Saída Precoce do Mercado de Trabalho: aposentadoria ou discriminação?", Boletim Mercado de Trabalho nº 66, abril de 2019: em 2017, **10,5% dos homens de 50 a 64 anos estavam na categoria "nem-nem"** (não trabalham e não são aposentados), proporção que **mais que dobrou** no período analisado (PNADs 1992–2017); em 1992 o pico era no grupo 60–64 anos (5,4%), em 2017 passou para 55–59 anos — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- Na mesma nota: em 2017, **15,8% dos homens de 50–64 anos eram "apenas aposentados"** (aposentados que não trabalham), e essa proporção **caiu** entre 50–59 anos — o que os autores leem como adiamento da saída e/ou dificuldade de se aposentar, parte do crescimento dos "nem-nem" — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- Resultados do modelo logístico da mesma nota: **não ter boa saúde aumenta em 1,3 vez** a chance de um homem de 50+ ser "nem-nem"; **ser pardo ou preto aumenta em 1,3 vez** frente a brancos; **ter superior completo reduz em 53%** essa chance. O perfil de maior risco é "escolaridade baixa, pardo ou negro, saúde regular ou ruim e morar com parentes" — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- A nota cita OECD (2016): **a probabilidade de se contratar um trabalhador com 50 anos ou mais é menos da metade da observada para trabalhadores de 25–49 anos**, e "em todos os países pesquisados, a saída tende a ser definitiva, ou seja, poucos trabalhadores retornam à atividade econômica" — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- Ainda na nota, indicadores dos suplementos de saúde (PNADs 1998/2003/2008 e PNS 2013) mostram que **os "nem-nem" têm condições de saúde piores que o restante da população em todas as faixas etárias e em todos os anos**, e que não houve melhora no período — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- Castro et al. (2018), citado pela nota do IPEA: em amostra brasileira de 50 anos ou mais, apenas **49,4% dos homens e 48,6% das mulheres reportaram boa capacidade para o trabalho**, com associação negativa com idade, depressão e doença crônica — [IPEA/BMT 66](https://repositorio.ipea.gov.br/bitstream/11058/10274/5/bmt_66_saida_precoce.pdf)
- Camarano e colaboradores, em artigo correlato em Ciência & Saúde Coletiva (2019): o número de homens de 50–64 anos que não trabalhavam e não eram aposentados subiu de **3,5% para 8,2%** do total masculino nessa faixa entre **1984 e 2015**, associado a possível preconceito contra trabalhadores mais velhos — [SciELO Ciência & Saúde Coletiva, v.24 n.9](https://www.scielo.br/j/csc/a/FFBwPvSdNNpRQVv7g9CgkGM/?lang=en)

### Inferences
- A literatura brasileira enquadra o problema como **desemprego de longa duração / desalento depois dos 50**, não como "aposentadoria antecipada". Em termos do simulador, o risco brasileiro de "parar antes do planejado" tem duas portas: a porta da saúde (INSS, incapacidade) e a porta do mercado de trabalho (perder o emprego aos 50+ e não voltar). A segunda não aparece em nenhuma estatística de aposentadoria.
- O número do IPEA (10,5% dos homens de 50–64 fora do trabalho e sem aposentadoria, 2017) é conceitualmente o mais próximo de "parou de trabalhar antes do planejado por motivo fora do controle" com fonte brasileira oficial, mas é um estoque, não uma taxa de ocorrência ao longo da vida, e cobre só homens.

### Gaps
- Não li o artigo completo da Ciência & Saúde Coletiva (2019); os números 3,5%→8,2% vêm de trecho indexado, não de leitura do PDF. Confirmar antes de citar como ✅.
- Há um artigo de 2021 na Revista de Terapia Ocupacional da USP que fez revisão com os descritores "aposentadoria involuntária" e "aposentadoria compulsória", mas trata de aposentadoria **compulsória** (servidores) e de efeitos psicossociais, não de prevalência — [Rev. Ter. Ocup. USP](https://journals.usp.br/rto/article/download/204821/189633/596268). Não verifiquei o conteúdo.
- Não encontrei nenhuma série brasileira que meça diretamente a **probabilidade** de um trabalhador de 50 anos sair involuntariamente antes de se aposentar.

## 5. Pesquisas de fundos de pensão, seguradoras e bancos (Abrapp, Icatu, Bradesco, XP)

### Takeaway
**Nenhuma pesquisa de mercado brasileira encontrada faz a pergunta do EBRI.** As pesquisas de seguradoras
e corretoras medem expectativa e intenção ("com que idade quero parar", "quanto quero de renda"), nunca
o retrospecto do aposentado. Além disso, as amostras são pequenas, de internautas ou de base de clientes
— não são comparáveis a IBGE ou INSS e **não devem ser apresentadas como equivalentes**.

### Cited Findings
- **Icatu Seguros com a Conversion (maio/2026, 500 respondentes conectados à internet — pesquisa de empresa, não probabilística):** 62% não têm previdência privada; a grande maioria desconfia que o INSS garanta estabilidade financeira; 58% não sabem quanto vão gastar por mês depois de aposentados — [Revista Apólice](https://revistaapolice.com.br/2026/10/aposentadoria-preocupa-mas-62-nao-tem-previdencia-privada/)
- **XP (levantamento sobre ~180 mil clientes — base de clientes de corretora, não amostra da população):** investidores querem se aposentar **antes** da idade mínima do INSS, com meta de renda mensal elevada (reportagens citam "até 62 anos" e "R$ 22 mil/mês") — [InfoMoney](https://www.infomoney.com.br/advisor/brasileiro-quer-se-aposentar-com-ate-62-anos-e-ter-renda-mensal-de-r-22-mil/)
- **Bradesco Seguros, Indicador de Longevidade Pessoal (com a Edelman):** 84% dizem se importar muito com longevidade — não traz nada sobre aposentadoria antecipada — [Revista Apólice](https://revistaapolice.com.br/?p=143227)
- **Aegon Retirement Readiness Survey 2016** (internacional, inclui Brasil): reportado que 49% dos trabalhadores não teriam alternativa caso precisassem sair do trabalho antes do previsto — a referência aparece em blog de seguradora, sem link para o relatório original — [blog MAG Seguros](https://blog.mag.com.br/?p=353)

### Inferences
- A pergunta que o EBRI faz ("você se aposentou antes, depois ou quando planejava?") exige uma amostra de **aposentados**. As pesquisas brasileiras de mercado entrevistam sobretudo trabalhadores e clientes de produto financeiro, o que explica estruturalmente a ausência do número.
- Se o simulador quiser manter uma frase sobre "plano vs. realidade" com fonte brasileira, a frase honesta é comparativa: brasileiros dizem querer parar aos ~60–62, e a idade média efetiva de concessão da aposentadoria por idade urbana é 64,16 e a de invalidez é 53,56 — mas essas são populações diferentes e a comparação é ilustrativa, não uma medição.

### Gaps
- Não localizei fonte primária (relatório ou release) de nenhuma dessas pesquisas; todos os números vêm de cobertura de imprensa setorial. Não consegui verificar amostra, método, margem de erro nem quem pagou, além do que a própria imprensa informa.
- Não encontrei nada da **Abrapp, Previ ou Petros** perguntando sobre aposentadoria antes do planejado.
- O número Aegon de 49% é de 2016, chega por blog de seguradora e não foi confirmado no relatório original. **Não usar.**

## 6. Verificação do número do EBRI — e o problema sério com o "76%"

### Takeaway
Verifiquei nas fichas técnicas oficiais do EBRI. **O 46% é real (RCS 2026).** Mas **o "76% por razões fora
do controle" NÃO é um número publicado pelo EBRI**: é a soma de duas respostas de uma pergunta de resposta
múltipla (41% saúde/incapacidade + 35% mudanças na empresa = 76%), somatório que o próprio EBRI invalida
em nota de rodapé — e que ignora que **36% dos mesmos aposentados disseram que puderam se aposentar mais
cedo**, ou seja, por escolha. O número que o simulador exibe está, na prática, errado.

### Cited Findings
- **RCS 2026** (36ª edição, EBRI + Greenwald Research, coletada online de 2 a 28 de janeiro de 2026; 2.544 americanos de 25+, sendo amostra geral de 2.052 — 1.007 trabalhadores e 1.045 aposentados — mais oversample de 492 cuidadores): **"46 percent" dos aposentados deixaram a força de trabalho antes do planejado** (n=1.045 aposentados). Motivos citados: **41% por dificuldade como problema de saúde ou incapacidade; 35% por mudanças na empresa; 36% disseram que puderam se aposentar mais cedo** — [EBRI/Greenwald, RCS 2026 Fact Sheet #2 (PDF)](https://www.ebri.org/docs/default-source/rcs/2026-rcs/rcs_26-fs-2.pdf)
- **Nota de rodapé 1 da mesma ficha, literal: "Retirees could have retired for more than one reason."** — ou seja, as opções não são mutuamente exclusivas e **não podem ser somadas** — [EBRI/Greenwald, RCS 2026 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2026-rcs/rcs_26-fs-2.pdf)
- O **release oficial do EBRI de 21/04/2026 não traz nem "46%" nem "76%"**: diz apenas que os aposentados "most retired before age 65, with a median retirement age of 62, and nearly half said they retired earlier than planned" — [EBRI, release de 21/04/2026](https://www.ebri.org/content/2026-retirement-confidence-survey-finds-americans-less-confident-about-retirement-as-worries-grow-over-social-security--medicare-and-rising-costs)
- **A série do EBRI oscila muito ano a ano**, o que derruba o uso do número como constante: **RCS 2024: 49%** antes do planejado (n=1.266 aposentados), com 31% saúde/incapacidade, 32% mudanças na empresa e **39% "puderam se aposentar mais cedo"** — [EBRI/Greenwald, RCS 2024 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2024-rcs/rcs_24-fs-2.pdf)
- **RCS 2025: 40%** antes do planejado (n=1.005), com 31% saúde/incapacidade, 31% mudanças na empresa e **44% "puderam se aposentar mais cedo"** — [EBRI/Greenwald, RCS 2025 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2025-rcs/rcs_25-fs-2.pdf)
- A série histórica da Figura 2 das fichas (1991–2026) mostra a resposta "earlier than planned" variando entre **36% e 54%** ao longo de 23 edições — [EBRI/Greenwald, RCS 2026 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2026-rcs/rcs_26-fs-2.pdf)
- Para contexto de idade: no RCS 2026, a **mediana de idade esperada de aposentadoria dos trabalhadores é 65 e a mediana efetiva dos aposentados é 62**; 18% dos trabalhadores planejam parar entre 60 e 64 anos, mas 31% dos aposentados pararam nessa faixa — [EBRI/Greenwald, RCS 2026 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2026-rcs/rcs_26-fs-2.pdf)
- Coberturas secundárias citando 58% ou 60% aparecem na busca (ex.: matéria AOL/Benzinga "EBRI Study Reveals 58% Of Retirees Retire Earlier Than Expected") e **não batem com nenhuma ficha oficial que li** — [AOL/Benzinga](https://www.aol.com/ebri-study-reveals-58-retirees-223016769.html); contradito por [EBRI RCS 2026 Fact Sheet #2](https://www.ebri.org/docs/default-source/rcs/2026-rcs/rcs_26-fs-2.pdf)

### Inferences
- **41% + 35% = 76%.** A coincidência exata com o número veiculado confirma que o "76% por razões fora do seu controle" foi fabricado por soma de respostas múltiplas em cobertura de imprensa. Com a nota de rodapé do EBRI, essa soma é inválida: as mesmas pessoas podem ter marcado as duas, e 36% marcaram justamente a alternativa voluntária.
- O que o EBRI efetivamente sustenta é mais modesto: **em 2026, 41% de quem parou antes do planejado citou problema de saúde ou incapacidade** — e esse subconjunto corresponde a **41% de 46% ≈ 19% de todos os aposentados americanos** da amostra.
- Como a série vai de 36% a 54% e caiu para 40% em 2025 antes de subir para 46% em 2026, tratar qualquer edição isolada como "o número" é frágil; o padrão estável é o **gap de 3 anos entre a mediana esperada (65) e a efetiva (62)**.

### Gaps
- Não encontrei o relatório completo do RCS 2026 (apenas o release e as fichas técnicas), então não sei se em algum lugar o EBRI publica uma categoria consolidada "reasons outside their control". Pelas fichas, não publica.
- Não identifiquei a reportagem específica que originou o par "46%/76%" — PlanAdviser e PlanSponsor aparecem na busca com o 46%, mas não consegui abrir as páginas para ver se são elas que somam para 76%.

## 7. Recomendação direta para o simulador (síntese)

### Takeaway
Trocar o número americano por dois números brasileiros de dados administrativos, e abandonar de vez o
"76%", que não existe na fonte.

### Cited Findings
- Substituto 1, idade efetiva de saída: **no Brasil, em 2024, a aposentadoria por invalidez foi concedida em média aos 53,56 anos e a aposentadoria por tempo de contribuição aos 56,30, contra 61,81 da aposentadoria por idade** (INSS/Dataprev, Tabelas Especiais do BEPS, universo = todas as concessões do ano, não amostra) — [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)
- Substituto 2, frequência do evento fora do controle: **em 2024 o INSS concedeu 3.827.196 benefícios por incapacidade**, de um total de **6,938 milhões de benefícios concedidos no ano**; e **~64% das aposentadorias por incapacidade permanente concedidas em janeiro de 2025 foram para pessoas de 50 a 64 anos** — [BEMBI jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/saude-e-seguranca-do-trabalhador/acidente_trabalho_incapacidade/bembi-2501.pdf); [BEPS jan/2025](https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/arquivos/beps012025_final.pdf)

### Inferences
- Rótulos sugeridos: ✅ para INSS/BEPS/BEMBI (registro administrativo, universo completo, ano fechado 2024, com a ressalva de que a distribuição etária é de um mês); ⚠️ para IPEA/PNAD (estoque de "nem-nem", só homens, 2017); ❌ para as pesquisas de seguradora; e remover o "76%".
- Uma formulação defensável em português, sem inventar nada: "No Brasil ninguém pergunta ao aposentado se ele parou antes do que planejava. Mas o INSS registra que, em 2024, 3,8 milhões de benefícios concedidos foram por incapacidade, e que quem se aposenta por invalidez para, em média, aos 53,6 anos — mais de 8 anos antes de quem se aposenta por idade."

### Gaps
- Falta o denominador anual correto para dizer "X% das aposentadorias concedidas no Brasil são por incapacidade" (ver Gaps da seção 2). Com o AEPS 2024 aberto, esse número sai em uma linha.
