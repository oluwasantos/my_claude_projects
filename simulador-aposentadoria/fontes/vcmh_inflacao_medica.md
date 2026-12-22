# VCMH/IESS — inflação médica brasileira (índice, série histórica, spread sobre o IPCA e risco de dupla contagem com faixa etária)

> Pesquisa feita em 22/12/2026. Todos os valores do IPCA usados aqui vêm da série **SGS 13522 do Banco Central (IPCA acumulado em 12 meses)**, puxada via `https://api.bcb.gov.br/dados/serie/bcdata.sgs.13522/dados?formato=json` — [API BCB/SGS 13522](https://api.bcb.gov.br/dados/serie/bcdata.sgs.13522/dados?formato=json&dataInicial=01/01/2010&dataFinal=22/12/2026). Todos os spreads são calculados por Fisher, `(1+VCMH)/(1+IPCA)-1`, nunca por subtração; a coluna "dif. simples" aparece só para comparação com o que a imprensa costuma publicar.

## 1. Qual é o valor VCMH/IESS mais recente publicado e que período ele cobre?

### Takeaway
A edição mais recente é a de **outubro de 2026, com data-base março de 2026** (12 meses encerrados em mar/2026 contra os 12 meses anteriores), mas **o IESS parou de divulgar o valor gratuitamente**: desde a edição de julho de 2025 o relatório é vendido (R$ 100 nas edições de 2025/início de 2026, **R$ 380** na de outubro de 2026) e nem a página da edição nem o PDF público trazem o percentual. **O último valor VCMH oficialmente público é 12,7%, referente aos 12 meses encerrados em setembro de 2023** (edição de março/2024). Ou seja: existe edição de 2026, mas **não existe número de 2026 acessível em fonte primária gratuita**.

### Cited Findings
- A página oficial do índice lista 12 edições; a mais recente é "VCMH/IESS – Edição Outubro de 2026" (rótulo de data: Outubro 2026) — [IESS, VCMH/IESS](https://www.iess.org.br/vcmhiess)
- Edição outubro/2026: "são apresentados os resultados do custo médio por exposto nos **12 meses encerrados em março de 2026** em relação às despesas médias dos 12 meses imediatamente anteriores… Para contribuir com os custos de produção… o relatório está disponível para aquisição pelo valor simbólico de **R$ 380**." Nenhum percentual na página — [IESS, Edição Outubro de 2026](https://www.iess.org.br/vcmh/vcmhiess-edicao-outubro-de-2026)
- O único PDF público dessa edição é uma capa de 1 página com um link de venda: "CLIQUE NO LINK E ACESSE A ÍNTEGRA DO RELATÓRIO — https://iess.twygoead.com/e/934352-relatorio-da-vcmh-iess-base-marco-de-2026" — [capa_vcmh_out_26.pdf](https://www.iess.org.br/sites/default/files/2026-10/capa_vcmh_out_26.pdf)
- Mesma estrutura (capa + link de venda, sem número) nas edições anteriores: julho/2026 → base **dezembro de 2025** ([capa_vcmh_jul_26.pdf](https://www.iess.org.br/sites/default/files/2026-08/capa_vcmh_jul_26.pdf), [página](https://www.iess.org.br/vcmh/vcmhiess-edicao-julho-de-2026)); abril/2026 → base **setembro de 2025** ([capa_vcmh_abr_26.pdf](https://www.iess.org.br/sites/default/files/2026-04/capa_vcmh_abr_26.pdf)); janeiro/2026 → base **junho de 2025** ([capa_vcmh_jan_26.pdf](https://www.iess.org.br/sites/default/files/2026-02/capa_vcmh_jan_26.pdf)); outubro/2025 → base **março de 2025** ([capa_vcmh_mar_25.pdf](https://www.iess.org.br/sites/default/files/2025-11/capa_vcmh_mar_25.pdf)); julho/2025 → base **dezembro de 2024** ([capa](https://www.iess.org.br/sites/default/files/2025-08/capa_vcmh%20%281%29.pdf))
- Último valor público: "A Variação do Custo Médico Hospitalar - VCMH/IESS – para um conjunto de beneficiários de planos individuais foi de **12,7%** nos últimos 12 meses encerrados em **setembro de 2023**… A inflação de 12 meses em setembro/23 foi de 5,2%." — [VCMH_set2023.pdf, edição março/2024, 31º VCMH](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf)
- Penúltimo valor público: **15,1%** nos 12 meses encerrados em junho/2023, com IPCA de 3,2% no mesmo período — [VCMH_Dezembro2023_Final.pdf, edição dezembro/2023](https://iess.org.br/sites/default/files/2024-03/VCMH_Dezembro2023_Final.pdf)
- A tabela HTML de série por item de despesa na página oficial do índice **está congelada em set/23** (último mês da primeira tabela: set/23, Total 12,7%) — [IESS, VCMH/IESS](https://www.iess.org.br/vcmhiess)
- Também há um **hiato de publicação**: entre a edição de abril/2024 (base set/2023) e a de julho/2025 (base dez/2024) não há edição listada; as bases dez/2023, mar/2024, jun/2024 e set/2024 nunca foram publicadas como edição própria — [IESS, VCMH/IESS](https://www.iess.org.br/vcmhiess)

### Inferences
- Para um simulador que precisa de número **defensável e datado**, o valor citável hoje é **12,7% (12 meses até set/2023)**, explicitando que é de set/2023 e que edições posteriores existem mas são pagas. Apresentar "12,7%" como número corrente seria incorreto.
- Como as edições de 2025/2026 cobrem bases **defasadas em ~7 meses** (a edição de out/2026 fala de mar/2026), o VCMH nunca serve como indicador "do mês"; é sempre uma média móvel atrasada.

### Gaps
- **Não encontrei o valor do VCMH para nenhuma base posterior a set/2023 em fonte primária gratuita.** Os relatórios de base dez/2024, mar/2025, jun/2025, set/2025, dez/2025 e mar/2026 existem, mas estão atrás de paywall (plataforma `iess.twygoead.com`).
- Buscas em imprensa setorial retornaram números de VCMH sem data confiável (ex.: "VCMH atinge 19,4%", "Custos médico-hospitalares aumentaram 18,2% em 12 meses"). **18,2% é exatamente o valor de jun/2021 da série oficial e 19,4% coincide com set/2016**, então são quase certamente matérias antigas reindexadas, não dados novos. Não usei nenhum deles.
- Blogs de corretoras citam "projeções de VCMH entre 12% e 15% para 2026" — são estimativas comerciais de terceiros, sem metodologia publicada; não são fonte utilizável.

---

## 2. Série histórica do VCMH e spread real sobre o IPCA no mesmo período

### Takeaway
A série completa está publicada na própria página do IESS, por item de despesa e por mês de encerramento, de **dez/2007 a set/2023**. Nos 13 pontos de dezembro entre 2010 e 2022, o VCMH ficou, em média geométrica, **+8,2% ao ano acima do IPCA em termos reais** (+9,1% se excluirmos os anos distorcidos de 2020 e 2021). Os dois âncoras dados no briefing conferem: **17,3% em dez/2018** e **27,7% em set/2021**.

### Cited Findings
- Série mensal completa do "Total" e por item (Consulta, Exames, Terapia, OSA, Internação, Outros), de dez/07 a set/23, em tabelas na página do índice — [IESS, VCMH/IESS](https://www.iess.org.br/vcmhiess)
- Resumo por trimestre 2019–2023 publicado no próprio relatório: Março 16,5 / 12,5 / 0,7 / 23,0 / 14,9; Junho 16,8 / 2,1 / 18,2 / 14,4 / 15,1; Setembro 16,5 / −3,1 / 27,7 / 13,0 / 12,7; Dezembro 14,5 / −1,9 / 25,0 / 14,9 — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf)
- Âncoras do briefing confirmadas na fonte primária: **dez/18 = 17,3%** e **set/21 = 27,7%** (linhas "dez/18" e "set/21", coluna Total) — [IESS, VCMH/IESS](https://www.iess.org.br/vcmhiess)

**Tabela: VCMH × IPCA no mesmo período** (VCMH da página do IESS; IPCA = SGS 13522, acumulado 12 meses no mês de encerramento; spread real = `(1+VCMH)/(1+IPCA)-1`)

| Período (12m encerrados em) | VCMH/IESS | IPCA 12m | Spread real | Dif. simples (p.p.) |
|---|---|---|---|---|
| dez/2010 | 7,6% | 5,91% | **+1,60%** | +1,69 |
| dez/2011 | 12,9% | 6,50% | **+6,01%** | +6,40 |
| dez/2012 | 15,4% | 5,84% | **+9,03%** | +9,56 |
| dez/2013 | 16,0% | 5,91% | **+9,53%** | +10,09 |
| dez/2014 | 15,8% | 6,41% | **+8,82%** | +9,39 |
| dez/2015 | 19,3% | 10,67% | **+7,80%** | +8,63 |
| dez/2016 | 20,4% | 6,29% | **+13,28%** | +14,11 |
| dez/2017 | 16,5% | 2,95% | **+13,16%** | +13,55 |
| dez/2018 | 17,3% | 3,75% | **+13,06%** | +13,55 |
| mar/2019 | 16,5% | 4,58% | +11,40% | +11,92 |
| jun/2019 | 16,8% | 3,37% | +12,99% | +13,43 |
| set/2019 | 16,5% | 2,89% | +13,23% | +13,61 |
| dez/2019 | 14,5% | 4,31% | **+9,77%** | +10,19 |
| mar/2020 | 12,5% | 3,30% | +8,91% | +9,20 |
| jun/2020 | 2,1% | 2,13% | −0,03% | −0,03 |
| set/2020 | −3,1% | 3,14% | −6,05% | −6,24 |
| dez/2020 | −1,9% | 4,52% | **−6,14%** | −6,42 |
| mar/2021 | 0,7% | 6,10% | −5,09% | −5,40 |
| jun/2021 | 18,2% | 8,35% | +9,09% | +9,85 |
| set/2021 | 27,7% | 10,25% | +15,83% | +17,45 |
| dez/2021 | 25,0% | 10,06% | **+13,57%** | +14,94 |
| mar/2022 | 23,0% | 11,30% | +10,51% | +11,70 |
| jun/2022 | 14,4% | 11,89% | +2,24% | +2,51 |
| set/2022 | 13,0% | 7,17% | +5,44% | +5,83 |
| dez/2022 | 14,9% | 5,79% | **+8,61%** | +9,11 |
| mar/2023 | 14,9% | 4,65% | +9,79% | +10,25 |
| jun/2023 | 15,1% | 3,16% | +11,57% | +11,94 |
| **set/2023 (último público)** | **12,7%** | **5,19%** | **+7,14%** | +7,51 |

Agregados calculados por mim a partir dessa tabela:
- Média geométrica do spread real nos **dezembros de 2010 a 2022 (n=13): +8,18% a.a.**
- Mesma base **excluindo 2020 e 2021** (pandemia: queda e rebote artificiais): **+9,10% a.a.** (n=11)
- Todos os 28 pontos da tabela (dezembros + trimestres de 2019–2023): **+7,51% a.a.**
- Acumulado composto dez/2010→dez/2022: **VCMH +496,3%** contra **IPCA +114,6%**

### Inferences
- O spread real do VCMH é alto **e persistente**: em 11 dos 13 dezembros ele é positivo, e nos dois negativos (2020 e 2021) a explicação é a pandemia, seguida de rebote de +25,0% em dez/2021 que devolveu o terreno. Não é ruído: é tendência.
- Um spread de ~8–9% a.a. real é, porém, **insustentável como premissa vitalícia** num simulador: composto por 30 anos, significa o custo de saúde multiplicando por ~11x em termos reais. Isso é consistente com uma carteira individual em run-off (ver item 4), não com o custo de saúde de uma pessoa.
- Os dois valores do briefing batem com a fonte primária, então a série pode ser usada com confiança. Os valores de jun/23 e set/23 do IPCA citados pelo próprio IESS (3,2% e 5,2%) coincidem com a SGS 13522 ponto a ponto (3,16% e 5,19%), o que valida usar a 13522 para os demais períodos.

### Gaps
- **Advertência metodológica sobre o IPCA**: as notas de rodapé dos gráficos do IESS dizem que, para o gráfico comparativo, "a variação do IPCA é calculada utilizando o **índice médio de doze meses** relativamente ao índice médio dos doze meses anteriores" ([Entenda o VCMH, p.12 e p.15](https://iess.org.br/sites/default/files/2022-09/Entenda%20o%20VCMH.pdf)) — isto é, média de 12 meses, não ponto a ponto. Já os números citados no texto dos sumários executivos (3,2% em jun/23, 5,2% em set/23) são os da série ponto a ponto. **Minha tabela usa ponto a ponto (SGS 13522)**, que é a convenção do sumário executivo e a que o simulador usa; quem quisesse reproduzir exatamente os gráficos do IESS teria spreads ligeiramente diferentes.
- Não há série do VCMH antes de dez/2007 nas tabelas públicas.

---

## 3. O que exatamente o índice mede — e ele já inclui o envelhecimento da carteira?

### Takeaway
O VCMH mede **custo médico-hospitalar per capita (despesa total ÷ expostos)** de uma amostra de **planos individuais** (antigos e novos) de operadoras de abrangência nacional, ~**592–606 mil vidas**, ≈**10% dos beneficiários de planos individuais** do país. É **custo = preço × frequência**, não só preço. A **única padronização declarada é por padrão de plano** (básico/intermediário/superior/executivo). **Nenhum documento do IESS menciona ajuste por idade ou por faixa etária.** Portanto o índice **inclui o efeito do envelhecimento da carteira** — o que significa que, num simulador, **não se pode empilhar o VCMH cheio sobre um modelo separado de faixas etárias sem contar o mesmo custo duas vezes**.

### Cited Findings
- Definição: "A VCMH/IESS é uma medida da variação do custo médico-hospitalar **per capita** incorrido pelas operadoras… calculada considerando-se o **custo médio por exposto** em um período de 12 meses em relação às despesas médias dos doze meses imediatamente anteriores. Essa é uma **média móvel que expurga efeitos de sazonalidade**." — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf)
- Amostra: "O cálculo é feito para um conjunto de **planos individuais (antigos e novos)** de operadoras de **abrangência nacional**. A amostra utilizada no cálculo foi de **592 mil beneficiários** em setembro de 2023." (606 mil em junho de 2023) — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf); [VCMH_Dezembro2023_Final.pdf](https://iess.org.br/sites/default/files/2024-03/VCMH_Dezembro2023_Final.pdf)
- Tamanho relativo: "A amostra utilizada para o cálculo do índice VCMH representa **aproximadamente 10% do total de beneficiários de planos individuais** (antigos e novos) distribuídos em todas as regiões do país." — [Entenda o VCMH, p.13](https://iess.org.br/sites/default/files/2022-09/Entenda%20o%20VCMH.pdf)
- Exclui coletivos, dito explicitamente: "Importante destacar que o índice VCMH/IESS tem no seu cálculo **apenas planos individuais, não refletindo necessariamente a variação das despesas dos planos coletivos**." — [VCMH_Dezembro2023_Final.pdf](https://iess.org.br/sites/default/files/2024-03/VCMH_Dezembro2023_Final.pdf)
- Custo = preço × frequência: "O custo médico-hospitalar resulta do produto da **frequência de utilização pelo preço** dos serviços de saúde. Portanto, a variação do custo… é a soma das variações dos preços e das variações das frequências de utilização, **mais os efeitos cruzados**. Resulta, portanto, maior do que a soma das variações dos preços e das variações das quantidades." — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf)
- **Única padronização declarada**: "O índice VCMH/IESS é uma **média ponderada por padrão de plano** (básico, intermediário, superior e executivo)… Com isso, eliminam-se, em grande parte, as **variações que decorrem de mudanças na composição dos planos**, que nada teriam a ver com variação de despesas." — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf); idem [Entenda o VCMH, p.13](https://iess.org.br/sites/default/files/2022-09/Entenda%20o%20VCMH.pdf)
- Metodologia análoga à americana: "reconhecida internacionalmente e aplicada na construção de índices de variação de custo per capita em saúde nos Estados Unidos, como o **S&P Healthcare Economic Composite** e **Milliman Medical Index**" — [VCMH_set2023.pdf](https://www.iess.org.br/sites/default/files/2024-04/VCMH_set2023.pdf)
- Diferença declarada para o IPCA: o VCMH capta variação de preço **e** de frequência, e cobre **todos os itens de despesa** cobertos pelo plano, enquanto o IPCA é uma cesta de itens selecionados e só preço — [Entenda o VCMH, p.12](https://iess.org.br/sites/default/files/2022-09/Entenda%20o%20VCMH.pdf)
- Composição dos custos em jun/2023: internações 61% do custo assistencial dos planos individuais, terapias 14% — [VCMH_Dezembro2023_Final.pdf](https://iess.org.br/sites/default/files/2024-03/VCMH_Dezembro2023_Final.pdf)
- **Contraste direto com a ANS**: na metodologia do reajuste de individuais, a ANS inclui uma variável cujo "objetivo é **descontar, do cálculo das despesas assistenciais, o aumento de despesa decorrente da simples mudança de faixa etária do beneficiário**. Como o valor do prêmio pago pelos beneficiários é automaticamente atualizado quando da migração da faixa etária, o aumento de despesa decorrente da migração de faixa **deve ser descontado do índice para não elevar artificialmente a variação das referidas despesas assistenciais**." — [ANS/Min. Fazenda, Nota Técnica IRPI 2026, §16](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)

### Inferences
- **Resposta à pergunta crucial: sim, o VCMH contém o efeito do envelhecimento da carteira.** O raciocínio é por ausência deliberada + contraste: (i) o índice é despesa total ÷ expostos, sem estratificação etária; (ii) o IESS descreve **uma** correção de composição, e ela é por padrão de plano, não por idade — se houvesse padronização etária, estaria descrita no mesmo parágrafo; (iii) o regulador, ao construir um índice com propósito parecido, precisou criar uma variável explícita (VFE) justamente para retirar esse efeito, prova de que ele está presente em qualquer medida bruta de despesa per capita; (iv) uma carteira de **planos individuais antigos e novos** é, no Brasil, uma carteira em encolhimento/run-off (venda de individual praticamente parou), portanto com envelhecimento **mais rápido** que o da população — o que infla o VCMH relativamente ao custo de uma pessoa que simplesmente envelhece.
- **Consequência direta para o simulador**: as duas premissas — "inflação médica acima do IPCA" e "salto de custo por faixa etária" — **medem parcialmente a mesma coisa**. Empilhar VCMH cheio (≈8–9% real) sobre uma tabela de faixas etárias da ANS conta o envelhecimento duas vezes. O caminho correto é usar, para o parâmetro de inflação médica, um **spread já líquido de faixa etária**, e deixar o envelhecimento do usuário inteiramente a cargo do modelo de faixas. O número pronto para isso está no item 4 (ANS: VDA 8,32% → descontado o VFE de 2,04% e o FGE → IVDA 5,34%, ou ~1,1% real sobre o IPCA expurgado).
- Também importa que o VCMH é de **planos individuais** e o reajuste de **coletivos** (onde está a maioria dos beneficiários: 44,5 de 53,0 milhões, ver item 4) segue sinistralidade, não o VCMH. Se o usuário do simulador tiver plano coletivo, o VCMH não é o indicador do contrato dele.

### Gaps
- **Nenhum documento do IESS afirma nem nega explicitamente o tratamento do envelhecimento.** A conclusão acima é inferência fundamentada na ausência da variável na descrição metodológica e no contraste com a ANS — não é uma citação. A metodologia detalhada histórica estava num PDF antigo (`iess.org.br/html/VCMHIESSdbjun12.pdf`, citado em [Entenda o VCMH, p.5](https://iess.org.br/sites/default/files/2022-09/Entenda%20o%20VCMH.pdf)); esse link é antigo e não foi verificado nesta pesquisa. Caso o relatório pago traga uma decomposição por faixa etária, isso mudaria o quadro.
- Não encontrei decomposição pública do VCMH em preço / frequência / mix etário.
- A página de "temas relevantes" do IESS sobre VCMH não acrescenta nada sobre amostra nem sobre faixa etária — [IESS, Variação do Custo Médico-Hospitalar (VCMH)](https://www.iess.org.br/temas-relevantes/variacao-do-custo-medico-hospitalar-vcmh)

---

## 4. Existe equivalente oficial da ANS ou outra série brasileira de inflação de custos médicos?

### Takeaway
Sim, e são **melhores** que o VCMH para a finalidade do simulador, porque são oficiais, atualizadas em 2026 e **explicitamente separam o efeito de faixa etária**. A ANS publica anualmente a **VDA** (variação da despesa assistencial média por beneficiário de planos individuais) e o **VFE** (variação da receita por faixa etária), dentro da nota técnica do **IRPI**. Em 2026: **VDA 8,32%, FGE 0,83%, VFE 2,04%, IVDA 5,34%, IPCA expurgado 4,18%, IRPI 5,11%**. Há ainda um estudo do próprio IESS (jul/2026) com o gasto assistencial **real per capita de todo o mercado**, que cresceu apenas **+6,5% em 6 anos (≈1,1% a.a. real)** — uma ordem de grandeza abaixo do spread do VCMH, discrepância que precisa ser dita no relatório.

### Cited Findings — ANS / IRPI 2026
- Fórmula: o IRPI combina um **Índice de Valor das Despesas Assistenciais (IVDA)** com o **IPCA expurgado** (expurgando o subitem "plano de saúde" do grupo saúde e cuidados pessoais, "evitando-se a retroalimentação do índice"), conforme RN ANS nº 441/2018 — [Nota Técnica IRPI 2026, §§10, 19-20](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- Componentes do IVDA: "a Variação das Despesas Assistenciais (**VDA**), o Fator de Ganhos de Eficiência (**FGE**) e a Variação da Receita por Faixa Etária (**VFE**)" — [idem, §11](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- VDA: "expressa a variação da **despesa assistencial média por beneficiário** dos contratos dos **planos individuais** de cobertura médico-hospitalar regulamentados pela Lei nº 9.656/1998… considera as despesas assistenciais incorridas de **janeiro a dezembro** e a média de beneficiários ao longo dos meses de janeiro a dezembro nos **2 anos imediatamente anteriores** ao ano de divulgação". Fonte dos dados: DIOPS (despesas) e SIB (beneficiários) — [idem, §§12-14](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- **Tabela 3 — Composição do cálculo de reajuste para 2026/2027**: VDA **8,32%** · FGE **0,83%** · VFE **2,04%** · IVDA **5,34%** · IPCA EXPURGADO **4,18%** · IRPI **5,11%** (fonte: Nota Técnica nº 2/2026/COREF/GEFAP/GGREP/DIRAD-DIPRO/DIPRO, SEI 60928281) — [idem, §21](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- Série do IRPI 2012→2026 e do IPCA acumulado em 12 meses até março de cada ano, Tabela 4 da nota: IRPI 7,93 · 9,04 · 9,65 · 13,55 · 13,57 · 13,55 · 10,00 · 7,35 · 8,14 · −8,19 · 15,50 · 9,63 · 6,91 · 6,06 · 5,11; IPCA(março) 5,23 · 6,59 · 6,15 · 8,13 · 9,39 · 4,57 · 2,68 · 4,58 · 3,30 · 6,10 · 11,03 · 4,18 · 3,69 · 5,48 · 4,26 — [idem, §24, Tabela 4](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- Leitura da própria nota: "os reajustes máximos autorizados pela ANS situam-se, **em regra, acima do IPCA-Geral** acumulado no período, o que faz sentido, considerando o **envelhecimento da população segurada** e o crescimento do número e custo de tratamentos disponíveis" — [idem, §25](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- Sinistralidade do setor: 85,4% em 2022 → 77,8% em 2023 → 80,3% em 2024 → **83,1% em 2025** — [idem, §27](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)
- Tamanho relativo individual × coletivo: em março de 2026 havia **52.969.610 beneficiários** de planos médico-hospitalares (+790.287 em 12 meses) e, desses, **44.492.202 em planos coletivos** — [idem, §§8-9](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)

### Cited Findings — série alternativa do próprio IESS (todo o mercado, em termos reais)
- "Em 2025, as despesas assistenciais dos planos médico-hospitalares somaram **R$ 303,4 bilhões**, novo recorde da série histórica. Frente a 2019, o **crescimento real**, já corrigidos pela inflação (IPCA/IBGE), foi de **19,1%**, abaixo dos 23,2% de expansão no volume de procedimentos" — [IESS, Saúde Suplementar em movimento: evolução da produção e das despesas assistenciais entre 2019 e 2025 (jul/2026)](https://www.iess.org.br/sites/default/files/2026-07/ES%20-%20Sau%CC%81de%20Suplementar%20em%20movimento%20evoluc%CC%A7a%CC%83o%20da%20produc%CC%A7a%CC%83o%20e%20das%20despesas%20assistenciais%20entre%202019%20e%202025.pdf)
- "Do ponto de vista do beneficiário, o **gasto médio real cresceu 6,5% entre 2019 e 2025**, mas de forma concentrada no último ano: o avanço de **4,2% entre 2024 e 2025** foi mais de quatro vezes superior ao registrado entre **2023 e 2024 (0,9%)**" — [idem](https://www.iess.org.br/sites/default/files/2026-07/ES%20-%20Sau%CC%81de%20Suplementar%20em%20movimento%20evoluc%CC%A7a%CC%83o%20da%20produc%CC%A7a%CC%83o%20e%20das%20despesas%20assistenciais%20entre%202019%20e%202025.pdf)
- Participação das internações na despesa: 44,9% (2019) → 40,8% (2024) → 42,4% (2025); exames complementares passaram de 62,9% para 68,1% do volume de procedimentos entre 2019 e 2025 — [idem](https://www.iess.org.br/sites/default/files/2026-07/ES%20-%20Sau%CC%81de%20Suplementar%20em%20movimento%20evoluc%CC%A7a%CC%83o%20da%20produc%CC%A7a%CC%83o%20e%20das%20despesas%20assistenciais%20entre%202019%20e%202025.pdf)
- Metodologia do estudo: valores nominais convertidos para reais de dezembro de 2025 pela variação acumulada do IPCA, via Calculadora do Cidadão do BCB — [idem](https://www.iess.org.br/sites/default/files/2026-07/ES%20-%20Sau%CC%81de%20Suplementar%20em%20movimento%20evoluc%CC%A7a%CC%83o%20da%20produc%CC%A7a%CC%83o%20e%20das%20despesas%20assistenciais%20entre%202019%20e%202025.pdf)

### Inferences (contas minhas, a partir dos números acima)
Com base nos valores da Tabela 3 da nota da ANS, todos por Fisher:
- **VDA 2026 (bruta, sem desconto de faixa etária) × IPCA de dez/2025 (4,26%, SGS 13522): spread real = +3,89%.** Esta é a medida oficial mais próxima, em espírito, do VCMH: despesa assistencial por beneficiário de planos individuais, sem ajuste etário.
- **A própria ANS mostra quanto do custo vem da migração de faixa: VFE = 2,04% em 2026.** Descontando-o da VDA: `(1,0832/1,0204)−1 = 6,15%`; menos o FGE de 0,83 p.p. chega-se exatamente ao **IVDA publicado de 5,34%**. Ou seja, **a decomposição fecha** e o VFE é o tamanho do efeito faixa etária em 2026.
- **IVDA 5,34% × IPCA expurgado 4,18%: spread real = +1,11%.** Este é o número **já líquido de envelhecimento e de ganhos de eficiência** — o candidato natural para o parâmetro "inflação médica acima do IPCA" de um simulador que **já tem** um modelo próprio de faixas etárias.
- Conferência da fórmula do IRPI: `0,8 × 5,34% + 0,2 × 4,18% = 5,108% ≈ 5,11%` — bate com o IRPI publicado, confirmando a ponderação 80/20 entre IVDA e IPCA expurgado.
- **Spread real do IRPI sobre o IPCA de março, 2012–2026**: média geométrica **+2,57% a.a.** (n=15); **+3,80% a.a.** excluindo os dois anos distorcidos pela pandemia (2021, com IRPI negativo de −8,19%, e 2022, com o rebote de 15,50%). Anos recentes: 2024 +3,11%, 2025 +0,55%, 2026 +0,82%.
- **O gasto real per capita de todo o mercado cresceu só ≈1,06% a.a.** entre 2019 e 2025 (`1,065^(1/6)−1`), com +4,2% só no último ano. **Isso contradiz frontalmente o spread de ~8–9% a.a. do VCMH** para o mesmo tipo de grandeza. As explicações compatíveis: (a) o VCMH é de uma carteira **individual em run-off**, que envelhece muito mais rápido que o mercado todo, puxado por coletivos com entrada de vidas jovens; (b) o mercado todo ganhou 790 mil vidas em 12 meses, diluindo o custo per capita; (c) o VCMH é bruto e o estudo do IESS é deflacionado. **A reportagem deve apresentar as duas séries lado a lado, não escolher uma em silêncio.**
- **Recomendação de premissa para o simulador**, triangulando as três fontes: um spread real de **1% a 4% a.a.** acima do IPCA é o intervalo defensável quando o envelhecimento é modelado à parte (IVDA/IPCA expurgado 2026: +1,1%; per capita real de mercado 2019–2025: +1,1% a.a.; IRPI × IPCA ex-pandemia: +3,8% a.a.; VDA bruta × IPCA 2026: +3,9%). O spread do VCMH (+8–9%) **só seria apropriado se o simulador não tivesse nenhum modelo de faixa etária** — e, mesmo então, seria agressivo, por conter o envelhecimento acelerado de uma carteira em run-off, que não é o de uma pessoa.

### Gaps
- Não encontrei série histórica pública dos componentes **VDA e VFE ano a ano**; a nota de 2026 só traz os valores do próprio ano. Haveria que abrir as notas técnicas de cada ano em `gov.br/ans/.../reajuste-anual-de-planos-individuais-familiares-1/` para montar a série de VFE, o que não fiz.
- Não há índice oficial da ANS de "inflação médica" como tal; o que existe é a VDA/IVDA dentro da metodologia de reajuste e o **Painel de Precificação**, citado na nota como fonte dos fatores médios de reajuste por faixa etária ([Nota Técnica IRPI 2026, §17-II](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-anual-de-planos-individuais-familiares-1/IRPI2026_NT_MinFazenda.pdf)) — esse painel não foi consultado nesta pesquisa e é a fonte natural para o parâmetro de faixas etárias do simulador.
- O reajuste **médio aplicado a planos coletivos** (10,76% em 2025 e 9,9% nos dois primeiros meses de 2026, segundo boletim da ANS de junho/2026) apareceu apenas em **fonte secundária** (blog de corretagem, via busca); **não confirmei no boletim original da ANS** e por isso não deve ser citado como dado verificado.
- Não investiguei a existência de índices privados (ex.: Aon, Mercer Marsh "Medical Trend Rate" para o Brasil), que seriam outra referência, porém proprietária e não brasileira na metodologia.
