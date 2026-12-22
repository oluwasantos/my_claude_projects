# Variação de preço de plano de saúde por faixa etária (RN ANS 63/2003 e sua sucessora RN 563/2022)

> Nota de leitura para o report-writer: ao longo do texto, **LEI** = limite normativo que precisa ser respeitado;
> **MERCADO** = dado observado, que é estimativa. Os dois nunca devem ser misturados no simulador.
> O achado mais forte desta pesquisa é um cálculo feito a partir do **microdado oficial da ANS**
> (Painel de Precificação, dados abertos, 35.651 notas técnicas ativas em jun/2026):
> a mediana do salto aos 59 anos é **+59,9%**, não os ~43% que a imprensa repete desde 2015.

---

## 1. Texto e regras da RN 63/2003: as 10 faixas e as duas restrições. A RN 63 ainda vigora em 2026?

### Takeaway
A RN 63/2003 **foi revogada pela RN ANS nº 563, de 15/12/2022** (em vigor desde 01/02/2023), que manteve
exatamente as mesmas 10 faixas e os mesmos limites — hoje a norma de regência é o **art. 2º da RN 563/2022**,
e a RN 63 continua regendo apenas os contratos firmados entre 01/01/2004 e 31/01/2023. As duas restrições
acumuladas (6x e 7ª→10ª ≤ 1ª→7ª) seguem idênticas, somadas à vedação de percentual negativo.

### Cited Findings
- RN 63/2003 é datada de **22/12/2003**, aprovada em reunião da Diretoria Colegiada de 11/12/2003, e passou a vigorar em **1º/01/2004**; seu art. 1º fixa as regras de variação de preço por mudança de faixa etária para contratos celebrados a partir de 1º/01/2004 — [Resolução Normativa DC/ANS nº 63 de 22/12/2003, NormasBrasil](https://www.normasbrasil.com.br/norma/?id=99235)
- **Art. 2º da RN 63/2003 — as dez faixas**: I 0–18; II 19–23; III 24–28; IV 29–33; V 34–38; VI 39–43; VII 44–48; VIII 49–53; IX 54–58; X 59 anos ou mais — [NormasBrasil](https://www.normasbrasil.com.br/norma/?id=99235); mesma lista reproduzida literalmente, com os ordinais romanos, no parecer técnico da própria ANS — [ANS, "Formação de preços e aumentos por mudança de faixa etária" (2014), p. 3-4](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- **Art. 3º, caput e incisos (texto literal)**: cabe à operadora fixar os percentuais de variação em cada mudança de faixa, observadas as condições: *"I - o valor fixado para a última faixa etária não poderá ser superior a seis vezes o valor da primeira faixa etária; II - a variação acumulada entre a sétima e a décima faixas não poderá ser superior à variação acumulada entre a primeira e a sétima faixas."* — [NormasBrasil](https://www.normasbrasil.com.br/norma/?id=99235); citação idêntica confirmada em busca independente da página de legislação da ANS
- **Inciso III (acrescentado pela RN 254, de 05/05/2011)**: *"as variações por mudança de faixa etária não podem apresentar percentuais negativos"*, com efeitos 90 dias após a publicação — [NormasBrasil](https://www.normasbrasil.com.br/norma/?id=99235); [RN 254/2011, BVS/Ministério da Saúde](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2011/res0254_05_05_2011.html)
- Art. 4º: os percentuais passam a constar da Nota Técnica de Registro de Produto (NTRP); enquanto a NTRP não é atualizada, a operadora informa os percentuais à ANS em até 15 dias da primeira venda. Art. 5º: vigência em 1º/01/2004 — [NormasBrasil](https://www.normasbrasil.com.br/norma/?id=99235)
- **Revogação**: "A RN 63/2003 foi revogada pela RN nº 563, de 15/12/2022"; a RN 563 **entrou em vigor em 01/02/2023**, e a RN 63 segue como norma de regência dos contratos firmados entre 01/01/2004 e 31/01/2023 — [página de legislação da ANS (componente legado)](https://www.ans.gov.br/component/legislacao/?view=legislacao&task=TextoLei&format=raw&id=NzQ4), confirmado por busca nas fontes agregadoras
- **Confirmação oficial de que a norma vigente é a RN 563/2022**: o dicionário de dados do Painel de Precificação da ANS registra, sobre o campo CD_FAIXA_ETARIA, a nota *"As faixas etárias da NTRP seguem o determinado pelo Art. 2º da Resolução Normativa ANS Nº 563, de 15 de dezembro de 2022"*, e lista as mesmas dez faixas (01) 0–18 … (10) 59 anos ou mais — [ANS, dicionário PDA-031 Painel de Precificação, área DIPRO, data 14/03/2023](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/dicionario-pda-031-painel_precificacao.ods)
- **Conteúdo da RN 563/2022**: dez faixas, de 0–18 até 59 anos ou mais; última faixa no máximo seis vezes a primeira; variação acumulada da 7ª à 10ª não superior à acumulada da 1ª à 7ª; vedados percentuais negativos; a variação só incide quando o beneficiário completa a idade-limite, no mês seguinte ao aniversário; alcança contratos a partir de 1º/01/2004 (contratos de 1999–2003 permanecem sob a CONSU 06/98) — [RN ANS nº 563, de 15/12/2022, BVS/Ministério da Saúde](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2022/res0563_30_12_2022.html)
- A RN 563/22 "sucedeu a RN 63/03 mantendo substancialmente o regramento": dez faixas, último reajuste aos 59 anos, teto de seis vezes, limite da acumulada 7ª–10ª e vedação de percentual negativo — [Walter Landio Santos, "Reajuste por idade em plano de saúde: validades e cream skimming", Migalhas de Peso, 18/06/2026](https://www.migalhas.com.br/depeso/457714/reajuste-por-idade-em-plano-de-saude-validades-e-cream-skimming)
- A página do consumidor da ANS ainda descreve as regras sob o rótulo "RN 63/2003" e repete os dois limites (seis vezes a primeira faixa; acumulada 7ª–10ª ≤ acumulada 1ª–7ª); publicada em 16/03/2021, atualizada em 23/04/2021 — [ANS, "Reajuste por mudança de faixa etária"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-por-mudanca-de-faixa-etaria); a página-mãe foi atualizada em **21/10/2026** — [ANS, "Reajuste/Variação de mensalidade"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade)
- Base legal acima da resolução: a Lei 9.656/98 exige que o contrato indique com clareza as faixas e os percentuais (art. 16, IV); sem essa previsão, o reajuste não pode ocorrer (art. 15); e veda reajuste por faixa etária a beneficiário com mais de 60 anos que participe do plano há mais de dez anos (art. 15, parágrafo único) — [ANS, parecer técnico 2014, p. 2-3](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- Contratos de 02/01/1999 a 01/01/2004 seguem a **CONSU nº 06/1998**, com sete faixas (0–17, 18–29, 30–39, 40–49, 50–59, 60–69, 70+) e o mesmo teto de seis vezes entre a última (70+) e a primeira (0–17) — [ANS, parecer técnico 2014, p. 3](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf); [ANS, "Reajuste por mudança de faixa etária"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-por-mudanca-de-faixa-etaria). Contratos anteriores a 02/01/1999: vale o que estiver escrito no contrato.
- Racional declarado da ANS para o teto de 6x: "solidariedade intergeracional" — os mais jovens subsidiam os mais velhos, cujo gasto real, "em regra, supera essa relação de 6 (seis) vezes"; e o limite da acumulada 7ª–10ª existe "com vistas a impedir que os aumentos em função da idade se concentrem nas últimas faixas etárias" — [ANS, parecer técnico 2014, p. 3-4](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- A ANS descreve a própria metodologia de precificação como **repartição simples (pay as you go) aplicada dentro de cada faixa**: "quando um beneficiário muda de faixa, o valor de sua contraprestação pecuniária é ajustado à sua nova faixa de risco" — ou seja, não há capitalização/reserva individual que suavize o envelhecimento — [ANS, parecer técnico 2014, p. 2](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- Exemplo numérico oficial do teto: "se a mensalidade para pessoas de até 18 anos for 100 reais, quem tem 59 anos ou mais não pode ter uma mensalidade maior que 600 reais" — [ANS, Cartilha de reajuste de mensalidade 2025](https://www.gov.br/ans/pt-br/arquivos/assuntos/consumidor/caminho-do-consumidor/cartilha_reajuste_de_mensalidade_2025.pdf)

### Inferences
- Para o simulador, a formulação segura em 2026 é: **"faixas e limites da RN 63/2003, hoje reproduzidos pela RN 563/2022 (art. 2º e art. 3º)"**. Citar só "RN 63/2003" não está errado para contratos antigos, mas está desatualizado como norma vigente; citar só a RN 563 perde o contrato típico de quem hoje tem 40–55 anos.
- O teto de 6x é uma **razão entre duas linhas da tabela de preços**, não um reajuste: é o produto acumulado dos nove degraus. Logo, o parâmetro natural do simulador é um vetor de nove multiplicadores cujo produto ≤ 6.
- Como a precificação é repartição simples por faixa, o custo do plano de saúde no simulador **não deve** ser tratado como despesa que cresce só pela inflação médica: ele tem dois componentes multiplicativos independentes (VCMH anual + degrau de faixa etária).

### Gaps
- Não consegui recuperar o **texto integral e verbatim da RN 563/2022** com numeração de artigos: o servidor da BVS/Ministério da Saúde devolveu HTTP 403 tanto para o WebFetch quanto para curl com user-agent de navegador, e o portal de legislação da ANS (ans.gov.br/component/legislacao) hoje redireciona para um componente Mendix que não devolve texto. O conteúdo da RN 563 aqui descrito vem de (a) snippet de busca sobre a página oficial da BVS, (b) dicionário de dados oficial da ANS que cita o art. 2º, e (c) artigo doutrinário de 2026. A numeração exata dos incisos da RN 563 (se o teto de 6x é art. 3º, I, como na RN 63) **não foi confirmada**.
- Não localizei a data exata de publicação no DOU da RN 63/2003 (as fontes dão a data da resolução, 22/12/2003). Há divergência menor entre fontes secundárias (alguns blogs dizem 20/12/2003); a data oficial é 22/12/2003.
- Fontes divergem sobre se a vedação de percentual negativo é novidade da RN 563/22 ou herança da RN 254/2011 na RN 63. A evidência mais forte (RN 254/2011 na BVS e o texto consolidado da RN 63) indica que a vedação **já existia desde 2011**; o artigo de 2026 que a apresenta como traço da RN 563 não diz o contrário, só não distingue.

---

## 2. Confirmação das dez faixas e qual é a faixa que começa aos 59 e a que a antecede

### Takeaway
Confirmado em três fontes oficiais independentes: as faixas são 0-18, 19-23, 24-28, 29-33, 34-38, 39-43,
44-48, 49-53, 54-58 e 59+. A faixa de **59 anos ou mais é a 10ª (última)** e é antecedida pela **9ª faixa,
54-58 anos**. O "degrau dos 59" é, portanto, a nona e última transição, e incide no mês seguinte ao
aniversário de 59 anos.

### Cited Findings
- Lista oficial com os ordinais, na página do consumidor da ANS: 0–18, 19–23, 24–28, 29–33, 34–38, 39–43, 44–48, 49–53, 54–58, 59 ou mais — [ANS, "Reajuste por mudança de faixa etária"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-por-mudanca-de-faixa-etaria)
- Mesma lista no dicionário de dados abertos, com os códigos (01) a (10), sendo (09) 54 a 58 anos e **(10) 59 anos ou mais** — [ANS, dicionário PDA-031](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/dicionario-pda-031-painel_precificacao.ods)
- Mesma lista, em romanos (I a X), no parecer técnico da ANS — [ANS, parecer técnico 2014, p. 3-4](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- As idades em que o reajuste incide são, portanto, **19, 24, 29, 34, 39, 44, 49, 54 e 59 anos** — nove transições — [Migalhas de Peso, 2026](https://www.migalhas.com.br/depeso/457714/reajuste-por-idade-em-plano-de-saude-validades-e-cream-skimming)
- A variação por mudança de faixa só se aplica quando o beneficiário completa a idade-limite, e **no mês seguinte ao aniversário** — [RN 563/2022, BVS](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2022/res0563_30_12_2022.html)
- Atenção a uma confusão comum em fontes secundárias: documentos que falam em **sete faixas terminando em 70+** estão descrevendo a CONSU 06/98 (contratos 1999–2003), não a RN 63 — [ANS, parecer técnico 2014, p. 3](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)

### Inferences
- No simulador, o degrau dos 59 é o **último evento de faixa etária da vida do beneficiário**: depois dele, a mensalidade só sofre o reajuste anual (VCMH/variação de custos). Isso simplifica a modelagem da aposentadoria: a partir dos 59 o custo do plano cresce apenas em termos reais pela inflação médica, sem mais saltos de idade.
- Como a maioria das pessoas se aposenta depois dos 59, o degrau dos 59 cai tipicamente **antes** da aposentadoria, mas o patamar que ele cria é o que a pessoa carrega pelo resto da vida — é esse patamar, e não o degrau em si, que domina o custo no horizonte de 30 anos.

### Gaps
- Nenhum. As dez faixas e a posição da 9ª e da 10ª estão confirmadas por fonte primária oficial.

---

## 3. ANS ou IESS publicam MENSALIDADE MÉDIA POR FAIXA ETÁRIA para o Brasil? Qual a razão 59+ / 54-58?

### Takeaway
**Sim, e com microdado.** A ANS publica no Portal de Dados Abertos o conjunto **"Painel de Precificação"
(PDA-031/053)**, com o Valor Comercial da Mensalidade (VCM) de **cada nota técnica de produto, por faixa
etária e por mês**. Baixei o arquivo (2,57 GB, atualizado em 24/08/2026) e calculei: no mês mais recente
disponível (**jun/2026, 35.651 notas técnicas ativas**), a razão mediana entre a 10ª faixa (59+) e a 9ª
(54-58) é **1,599 — ou seja, +59,9%**; a média das razões é 1,527 (+52,7%). O VCM médio vai de **R$ 490,99
na faixa 0-18 a R$ 2.844,56 na faixa 59+**. O que a ANS **não** publica é uma série pronta de "mensalidade
média por faixa" em TABNET/Mapa Assistencial — isso tem de ser calculado do microdado, como fiz aqui.

### Cited Findings
- Existe o conjunto de dados "Painel de Precificação" no Portal de Dados Abertos da ANS, responsabilidade da DIPRO, com os campos ID_PLANO, CD_NOTA, NT_TIPO, **CD_FAIXA_ETARIA, ANO_MES, VCM** e os carregamentos — [ANS, diretório de dados abertos PDA](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/); [dicionário PDA-031, 14/03/2023](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/dicionario-pda-031-painel_precificacao.ods)
- Arquivo usado: `pda-031-painel_precificacao.zip` → `pda-053-painel_precificacao.csv`, 2.568.690.538 bytes, carimbo de modificação **24/08/2026**, série de dez/2013 a **jun/2026** (último ANO_MES presente) — [ANS, dados abertos](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Cálculo próprio sobre esse microdado, mês 2026-06, 35.651 notas técnicas** (VCM médio e mediano por faixa, em R$):

  | Faixa | VCM médio | VCM mediano |
  |---|---|---|
  | 1 · 0-18 | 490,99 | 371,10 |
  | 2 · 19-23 | 598,75 | 444,01 |
  | 3 · 24-28 | 704,51 | 514,60 |
  | 4 · 29-33 | 803,60 | 582,77 |
  | 5 · 34-38 | 880,38 | 650,61 |
  | 6 · 39-43 | 988,78 | 738,82 |
  | 7 · 44-48 | 1.210,15 | 912,98 |
  | 8 · 49-53 | 1.461,02 | 1.111,85 |
  | 9 · 54-58 | 1.851,11 | 1.407,31 |
  | 10 · 59+ | **2.844,56** | **2.142,05** |

  — calculado de [ANS, Painel de Precificação, dados abertos (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Razão 59+ / 54-58, calculada dentro de cada nota técnica** (jun/2026, n=35.651): média 1,5274; **mediana 1,5992 (+59,9%)**; p10 = 1,250; p90 = 1,750. Pela razão entre as médias simples de VCM, 2.844,56 / 1.851,11 = **1,537 (+53,7%)** — mesmo achado por dois caminhos — [cálculo próprio sobre ANS, Painel de Precificação (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Razão 59+ / 0-18** (teste do teto legal de 6x), jun/2026: média 5,7294; **mediana 5,9901**; p90 = 6,000. **69,6% das notas têm razão ≥ 5,9** e apenas 0,25% aparecem acima de 6,0 (provável arredondamento/erro de informação) — [cálculo próprio sobre ANS, Painel de Precificação (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Razão acumulada 7ª→10ª**: média 2,3276, mediana 2,3800, **p90 = 2,449** — exatamente √6 ≈ 2,4495, o máximo matematicamente possível. A razão acumulada 1ª→7ª tem mediana 2,4628. Ou seja, **a restrição do inciso II é a que efetivamente amarra o desenho das tabelas**, e um nono das notas opera colada nela — [cálculo próprio sobre ANS, Painel de Precificação (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Curva completa dos nove degraus** (variação percentual por transição, jun/2026, n=35.651 notas):

  | Virada de idade | Transição | Média | **Mediana** | p25 | p75 |
  |---|---|---|---|---|---|
  | 19 | 0-18 → 19-23 | 20,6% | **20,4%** | 15,0% | 25,0% |
  | 24 | 19-23 → 24-28 | 17,3% | **19,0%** | 12,0% | 23,0% |
  | 29 | 24-28 → 29-33 | 13,8% | **14,5%** | 11,0% | 18,7% |
  | 34 | 29-33 → 34-38 | 10,1% | **9,1%** | 7,0% | 14,0% |
  | 39 | 34-38 → 39-43 | 12,9% | **15,0%** | 10,0% | 16,0% |
  | 44 | 39-43 → 44-48 | 23,8% | **21,8%** | 19,5% | 25,0% |
  | 49 | 44-48 → 49-53 | 21,1% | **17,6%** | 17,2% | 25,5% |
  | 54 | 49-53 → 54-58 | 27,5% | **24,5%** | 19,0% | 31,8% |
  | **59** | **54-58 → 59+** | **52,7%** | **59,9%** | **37,7%** | **68,4%** |

  O produto das nove medianas dá **5,869x** — praticamente o teto de 6x. Degraus de 0% existem mas são raros (0,4% a 2,4% das notas, conforme a transição) — [cálculo próprio sobre ANS, Painel de Precificação (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- Quebra por tipo de nota técnica (jun/2026): notas **"Múltipla"** (20.232) têm degrau mediano aos 59 de **+68,4%** e razão 10/1 mediana de 5,9988 (86% delas ≥ 5,9); notas **"Única"** (15.419) têm degrau mediano aos 59 de **+39,2%** e razão 10/1 mediana de 5,8472 — [cálculo próprio sobre ANS, Painel de Precificação (jun/2026)](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- **Ressalva metodológica declarada pela própria ANS**: o VCM "é um valor de referência e pode apresentar diferenças em relação aos preços de comercialização praticados"; os preços praticados devem ficar entre **+30% acima** do VCM e o maior valor entre a despesa assistencial estimada e **30% abaixo** do VCM — [dicionário PDA-031](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/dicionario-pda-031-painel_precificacao.ods)
- Carregamento (despesas não assistenciais embutidas no preço): média de **35,25%** na edição do Painel com dados de 2017 — [Agência Brasil, 06/07/2018](https://agenciabrasil.ebc.com.br/geral/noticia/2018-07/ans-publica-painel-com-formacao-de-preco-dos-planos-de-saude-0)
- Dados divulgados pela ANS em nota de imprensa (base dez/2023, todos os tipos de contratação): VCM médio de **R$ 345 na faixa 0-18** (+11,9% em um ano) e **R$ 1.973 na faixa mais alta** (+11,7%) — razão 5,72x — [Agência Gov, "ANS atualiza painéis de reajuste de planos coletivos e de precificação", 23/02/2024](https://agenciagov.ebc.com.br/noticias/202402/ans-atualiza-paineis-de-reajuste-de-planos-coletivos-e-de-precificacao)
- Edição do Painel com dados de 2017 (6ª edição): VCM médio da faixa 44-48 de **R$ 808,27** em planos individuais/familiares e **R$ 559,71** em coletivos; evolução de custos 2013–2017 nessa faixa: consultas +49,67%, exames +54,73%, terapias +88,14%, internações +61,27% — [Agência Brasil, 06/07/2018](https://agenciabrasil.ebc.com.br/geral/noticia/2018-07/ans-publica-painel-com-formacao-de-preco-dos-planos-de-saude-0)
- A ANS também mantém o conjunto **"Valor Comercial da Mensalidade pela Faixa Etária"**, cuja periodicidade passou de mensal para semanal — [Legismap (fonte secundária), "ANS atualiza dois conjuntos de dados abertos"](https://legismap.com.br/conteudos/artigos-e-noticias/ans-atualiza-dois-conjuntos-de-dados-abertos); no diretório oficial consta também `valor_comercial_medio_por_municipio_NTRP-054`, com arquivos semestrais de 201406 a **202606** — [ANS, dados abertos PDA](https://dadosabertos.ans.gov.br/FTP/PDA/)

### Inferences
- **Para o simulador, o número a usar como "degrau dos 59" é +60% (mediana) ou +53% (média), e não os ~43% que circulam na imprensa.** A faixa plausível para cenários é p25–p75 = **+38% a +68%**, com p10–p90 = **+25% a +75%**.
- Os três últimos degraus (49, 54, 59) somam, na mediana, 1,176 × 1,245 × 1,599 ≈ **2,34x**, ou seja, **a mensalidade mais que dobra entre os 44-48 e os 59+ em termos reais**. Esse é o efeito que domina o custo de saúde na véspera da aposentadoria.
- A diferença entre notas "Única" (+39,2%) e "Múltipla" (+68,4%) sugere que produtos com tabela de preço diferenciada (por região/rede) concentram mais o aumento na última faixa. Para um usuário que não sabe qual é o seu caso, a mediana geral (+59,9%) é a escolha honesta.
- Como 69,6% das notas já operam com razão 10/1 ≥ 5,9 e o p90 da acumulada 7ª→10ª é exatamente √6, **o mercado opera colado nos dois tetos legais**. Consequência prática: o teto de 6x não é um limite teórico distante — é o desenho efetivo da tabela. Um simulador pode razoavelmente assumir que a tabela de um plano típico leva a última faixa a ~6x a primeira.
- O VCM é preço de referência da NTRP e **não é ponderado por número de beneficiários**: cada nota técnica pesa igual, inclusive produtos com pouca venda. O número deve ser apresentado como "mediana entre produtos registrados", não "o que o brasileiro médio paga".

### Gaps
- **O IESS**: encontrei publicações do IESS sobre o tema (p. ex. "Importância de uma precificação estável dos planos de saúde: uma análise da RN ANS nº 63/03 à luz da justiça distributiva", e o estudo especial ES29 sobre reajuste de coletivos por faixa etária), mas **não abri nenhuma delas** nem extraí número de mensalidade média por faixa. Não posso afirmar que o IESS publique média de prêmio por faixa etária para o Brasil. Links para quem for conferir: [IESS, RN 63/03 e justiça distributiva](https://iess.org.br/sites/default/files/2021-05/Import%C3%A2ncia%20de%20uma%20precifica%C3%A7%C3%A3o%20est%C3%A1vel%20dos%20planos%20de%20sa%C3%BAde%20uma%20an%C3%A1lise%20da%20Resolu%C3%A7%C3%A3o%20Normativa%20da%20ANS%20n%206303%20%C3%A0%20luz%20da%20justi%C3%A7a%20distributiva.pdf); [IESS, ES29 – Reajuste de mensalidade de planos coletivos por mudança de faixa etária](https://iess.org.br/sites/default/files/2021-04/ES29-REAJUSTE%20DE%20MENSALIDADE%20DE%20PLANOS%20COLETIVOS%20POR%20MUDAN%C3%87A%20DE%20FAIXA%20ET%C3%81RIA%20LEGALIDADE%20E%20ECONOMICIDADE.pdf); [IESS, TD-108 (dez/2024)](https://iess.org.br/sites/default/files/2024-12/TD%20-%20108.pdf)
- **Mapa Assistencial, Sala de Situação e TABNET**: não verifiquei diretamente. O Mapa Assistencial e o TABNET da ANS são, pelo que se sabe, orientados a beneficiários/eventos/receita, não a preço por faixa; não encontrei evidência de série de mensalidade média por faixa nesses produtos. Trate como não verificado, e não como ausência confirmada.
- Não computei a série histórica: o cálculo acima é só de jun/2026. O microdado permite refazer para qualquer mês de dez/2013 a jun/2026, se o report-writer quiser tendência.
- O recorte individual/familiar vs. coletivo não está no microdado PDA-053 (o campo NT_TIPO é "Única"/"Múltipla", que é o tipo de nota técnica, não o tipo de contratação). Para separar individual de coletivo seria preciso cruzar ID_PLANO com o conjunto "Características dos Produtos da Saúde Suplementar". Não fiz esse cruzamento.

---

## 4. Qual a razão típica na prática entre a faixa 59+ e a anterior (tabelas, Procon/Idec, decisões, academia)?

### Takeaway
As estimativas públicas convergem para um salto grande e isolado aos 59 anos, mas **divergem na magnitude e
estão defasadas**: 43,6% (Painel ANS, dados de 2015, via imprensa), 43,1% (levantamento de 3,5 mil planos de
468 operadoras, 2022), 44,7% (média de coletivos usada como parâmetro pelo TJSP). O cálculo direto do
microdado da ANS para jun/2026 dá **+59,9% de mediana**, bem acima desses números — provavelmente porque as
cifras de ~43% são médias simples de anos anteriores e/ou de recortes diferentes.

### Cited Findings
- **Painel de Precificação, dados de 2015**: o reajuste médio ao completar 34 anos é a **menor** variação média (**10,5%**) e o reajuste aos 59 anos é a **maior** (**43,6%**) — [Monitor Mercantil, "Preços de planos de saúde variam até 450% no país"](https://monitormercantil.com.br/precos-de-planos-de-saude-variam-ate-450-no-pais/) *(fonte secundária; a tentativa de abrir a página devolveu HTTP 403, o número vem do snippet de busca — pedir confirmação antes de citar como oficial)*
- **Levantamento de 3,5 mil planos de 468 operadoras** (reportagem de 2022): alta de **43,1%** para quem passa à faixa de 59 anos ou mais — [Band/BandNews, reportagem de João Ker](https://www.bandab.com.br/?p=1066742) *(não consegui abrir — HTTP 403; número vem do snippet de busca; metodologia e autoria do estudo não confirmadas)*
- **Uso judicial de média de mercado**: acórdão do TJSP reduziu reajuste por faixa etária aplicando **44,7%**, percentual equivalente à média dos planos coletivos — [Cálculo Jurídico, "TJ/SP reduz reajuste por faixa etária de plano de saúde para 42,4%"](https://calculojuridico.com.br/tj-sp-reduz-reajuste-faixa-etaria-plano-saude/) *(secundária)*; a prática de usar o **Painel de Precificação da ANS como referência de média de mercado aos 59 anos** é descrita em doutrina — [Migalhas de Peso, 18/06/2026](https://www.migalhas.com.br/depeso/457714/reajuste-por-idade-em-plano-de-saude-validades-e-cream-skimming)
- **Cálculo próprio, dado oficial mais recente (jun/2026, 35.651 notas)**: mediana **+59,9%**, média **+52,7%**, p25 **+37,7%**, p75 **+68,4%** — [ANS, Painel de Precificação, dados abertos](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)
- O **Idec** sustenta que o reajuste por faixa etária "fere, acima de tudo" o Estatuto do Idoso e é abusivo e nulo pelo CDC (arts. 6º III e IV, 46 e 51), e descreve o limite da RN 63 como um **teto de aumento total de 500%** (equivalente ao 6x) — [Idec, "Reajustes de planos de saúde por faixa etária: saiba seus direitos", publicado em 27/04/2011, atualizado em 25/07/2011](https://idec.org.br/consultas/dicas-e-direitos/reajustes-de-planos-de-saude-por-faixa-etaria-saiba-seus-direitos)
- Reportagem de 2026 sobre o degrau dos 59 **não traz nenhum percentual médio** e alerta que o teto de 6x "compara dois valores da tabela, não significa que a cobrança possa simplesmente sextuplicar aos 59"; registra ainda que "um aumento expressivo merece análise", mas que o tamanho sozinho não decide a abusividade — [Correio Braziliense, 20/11/2026](https://www.correiobraziliense.com.br/cbradar/plano-saude-reajuste-59-anos-faixa-etaria/)

### Inferences
- A diferença entre ~43% (fontes de 2015/2022) e ~60% (microdado de jun/2026) é grande demais para ser ruído. Duas explicações compatíveis com os dados: (a) as fontes antigas reportam **média simples**, e a média de jun/2026 (52,7%) é mesmo menor que a mediana (59,9%); (b) houve **deslocamento real do aumento para a última faixa** ao longo da década. Não consigo decidir entre as duas sem rodar a série histórica — mas isso é fácil com o microdado já baixado.
- Para o simulador, usar "+43%" seria subestimar o degrau em cerca de 17 pontos percentuais. Recomendo **+60% como cenário base**, com **+38% (otimista)** e **+68% ou +75% (pessimista)** como alternativas, todas ancoradas em percentis do dado oficial — nenhuma inventada.
- O Idec e a maioria das fontes de defesa do consumidor **não produzem número médio**; elas discutem licitude. Não há, pelo que achei, estudo de Procon com tabela de percentuais por faixa.

### Gaps
- Não consegui abrir nem o Monitor Mercantil nem a reportagem da Band (ambas HTTP 403), então os números 43,6% e 43,1% ficam **sem verificação em fonte primária**. Devem aparecer no relatório marcados como estimativa de imprensa, não como dado oficial.
- Não localizei nenhum **estudo de Procon** com percentuais por faixa etária.
- Não busquei tabelas de preço de operadoras específicas, por decisão explícita do escopo: uma tabela isolada (Unimed, SulAmérica etc.) não representa o país e a instrução era não apresentá-la como número nacional. O microdado da ANS torna isso desnecessário.
- A autoria e a metodologia do "levantamento de 3,5 mil planos de 468 operadoras" não foram identificadas.

---

## 5. Estatuto do Idoso (Lei 10.741/2003): o artigo e como ele interage com a faixa 59+

### Takeaway
É o **art. 15, §3º** da Lei 10.741/2003 — hoje **Estatuto da Pessoa Idosa**, após a Lei 14.423/2022 — que veda
a cobrança de valores diferenciados em razão da idade nos planos de saúde a partir dos 60 anos. Foi
exatamente por causa dele que a ANS editou a RN 63/2003: a última faixa foi puxada de 70+ (CONSU 06/98) para
**59+**, de modo que o último reajuste etário caia **um ano antes** da proteção legal começar.

### Cited Findings
- **Art. 15, §3º (texto literal)**: *"É vedada a discriminação da pessoa idosa nos planos de saúde pela cobrança de valores diferenciados em razão da idade."* — [Lei nº 10.741, de 1º/10/2003, Planalto](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.741.htm)
- A **Lei nº 14.423/2022** reescreveu a lei para substituir "idoso" por "pessoa idosa", inclusive no art. 15, e renomeou o diploma para **Estatuto da Pessoa Idosa**; a página do Planalto registra ainda alterações pelas Leis nº 15.163/2025 e nº 15.582/2026 (em outros dispositivos) — [Planalto](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.741.htm)
- **Nexo causal explícito, pela própria ANS**: *"Em decorrência do advento do Estatuto do Idoso - Lei 10.741, de 2003 -, que vedou a discriminação do idoso (indivíduo com idade igual ou superior a sessenta anos) nos planos de saúde pela cobrança de valores diferenciados em razão da idade, editou-se a Resolução Normativa nº 63, de 2003, que estabelece outras faixas, não se possibilitando mais reajustes por faixa etária para beneficiários com 60 anos ou mais, em contratos firmados a partir de 01/01/2004"* — [ANS, parecer técnico 2014, p. 3](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- Proteção paralela e **anterior**, da Lei 9.656/98 (art. 15, parágrafo único): não pode haver reajuste por faixa etária para beneficiário com mais de 60 anos que participe do plano, ou seus sucessores, **há mais de dez anos** — [ANS, parecer técnico 2014, p. 2-3](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf); aplicada aos contratos de 1999–2003 — [ANS, "Reajuste por mudança de faixa etária"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-por-mudanca-de-faixa-etaria)
- **Irretroatividade**: a ANS adota o entendimento de que o Estatuto do Idoso **não retroage** (Informação nº 31/2008/PROGE/GECON, de 28/04/2008), de modo que é admitida a aplicação de reajuste por faixa etária a beneficiários com 60 anos ou mais em contratos anteriores a 2004, ressalvado o art. 15, parágrafo único, da Lei 9.656/98 — [ANS, parecer técnico 2014, p. 6](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- O Idec cita o mesmo art. 15, §3º como fundamento central de sua tese de abusividade de todo reajuste etário — [Idec, 2011](https://idec.org.br/consultas/dicas-e-direitos/reajustes-de-planos-de-saude-por-faixa-etaria-saiba-seus-direitos)
- Doutrina que trata a antecipação da última faixa para os 59 anos como forma de contornar a proteção legal fala em **"exclusão velada do idoso"** e em *cream skimming* — [Migalhas de Peso, 18/06/2026](https://www.migalhas.com.br/depeso/457714/reajuste-por-idade-em-plano-de-saude-validades-e-cream-skimming); [Migalhas de Peso, "A exclusão velada do idoso no reajuste por faixa etária"](https://www.migalhas.com.br/depeso/455021/a-exclusao-velada-do-idoso-no-reajuste-por-faixa-etaria)

### Inferences
- A interação é deliberada e assimétrica: o §3º proíbe diferenciar preço **a partir dos 60**, e a regulação respondeu colocando o último — e de longe o maior — degrau **aos 59**. O simulador deve modelar exatamente isso: um salto de ~60% no ano em que a pessoa faz 59, e **zero degraus etários** depois disso.
- Uma afirmação que apareceu em uma fonte de baixa qualidade (tupi.fm) de que "o STF proibiu reajuste por idade após os 60 anos" é imprecisa: a proibição vem do Estatuto (lei), não de decisão do STF. Não usar.

### Gaps
- Não verifiquei se há, em 2026, projeto de lei ou decisão vinculante alterando o desenho "último degrau aos 59". O artigo de doutrina de jun/2026 discute o tema como controvérsia viva, mas sem mudança normativa.

---

## 6. Existe regra da ANS limitando o salto entre duas faixas CONSECUTIVAS, ou só as duas restrições acumuladas?

### Takeaway
**Não existe teto por degrau na norma.** O art. 3º traz apenas três condições: o teto acumulado de 6x
(última/primeira), o limite da acumulada 7ª→10ª ≤ acumulada 1ª→7ª, e a vedação de percentual negativo.
Nenhuma delas limita um degrau isolado. **Porém**, os dois limites acumulados, combinados com a vedação de
percentual negativo, implicam matematicamente um **teto de +144,9% para o degrau dos 59** — e, além da norma,
o STJ (Tema 952) exige que o percentual não seja "desarrazoado", o que funciona como limite jurídico sem
número fixo.

### Cited Findings
- O art. 3º da RN 63/2003 lista **somente** os incisos I (6x), II (acumulada 7ª–10ª ≤ 1ª–7ª) e III (vedação de percentual negativo). Não há inciso sobre variação entre duas faixas consecutivas — [NormasBrasil, RN 63/2003](https://www.normasbrasil.com.br/norma/?id=99235)
- A RN 563/2022 reproduz os mesmos três limites, sem acrescentar teto por degrau — [RN 563/2022, BVS](https://bvsms.saude.gov.br/bvs/saudelegis/ans/2022/res0563_30_12_2022.html); [Migalhas de Peso, 18/06/2026](https://www.migalhas.com.br/depeso/457714/reajuste-por-idade-em-plano-de-saude-validades-e-cream-skimming)
- A ANS, ao explicar a regra ao consumidor, descreve apenas os dois limites acumulados — [ANS, "Reajuste por mudança de faixa etária"](https://www.gov.br/ans/pt-br/assuntos/consumidor/reajuste-variacao-de-mensalidade/reajuste-por-mudanca-de-faixa-etaria)
- Reportagem de 2026 registra expressamente que não há limite da ANS para o salto entre duas faixas consecutivas: os únicos limites descritos são os acumulados — [Correio Braziliense, 20/11/2026](https://www.correiobraziliense.com.br/cbradar/plano-saude-reajuste-59-anos-faixa-etaria/)
- A finalidade declarada do inciso II é justamente "impedir que os aumentos em função da idade se concentrem nas últimas faixas etárias" — isto é, a ANS escolheu conter a **concentração** em vez de tetar cada degrau — [ANS, parecer técnico 2014, p. 4](https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/transparencia-institucional/pareceres-tecnicos-da-ans/pareceres-economico-financeiros/2014-formacao-de-precos-e-faixa-etaria.pdf)
- **Limite jurisprudencial (não normativo) — STJ, Tema 952 (REsp 1.568.244/RJ)**: o reajuste por mudança de faixa etária em plano individual/familiar é válido desde que (i) haja previsão contratual, (ii) sejam observadas as normas dos órgãos reguladores e (iii) **não sejam aplicados percentuais desarrazoados ou aleatórios** que configurem discriminação ou "exclusão velada" do idoso — [STJ, notícia oficial de 01/03/2017: "Reajuste de plano de saúde por idade é válido desde que previsto em contrato e em percentual razoável"](https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias-antigas/2017/2017-03-01_08-12_Reajuste-de-plano-de-saude-por-idade-e-valido-desde-que-previsto-em-contrato-e-em-percentual-razoavel.aspx); [Migalhas de Peso, análise do Tema 952](https://www.migalhas.com.br/depeso/286628/reajuste-por-faixa-etaria-nos-contratos-de-plano-de-saude-analise-do-recurso-repetitivo-tema-952-do-stj)
- O STJ estendeu aos **planos coletivos** os mesmos parâmetros de legalidade e abusividade do Tema 952 (Tema repetitivo nº 1.016) — [Migalhas, "STJ valida reajuste por faixa etária de planos de saúde coletivos"](https://www.migalhas.com.br/quentes/362588/stj-valida-reajuste-por-faixa-etaria-de-planos-de-saude-coletivos)
- O TJSP tem reconhecido abusividade **mesmo havendo previsão contratual e observância da RN 63/03**, quando o percentual é excessivo, substituindo-o por uma média de mercado (em um caso, 44,7%) — [Cálculo Jurídico](https://calculojuridico.com.br/tj-sp-reduz-reajuste-faixa-etaria-plano-saude/); compilação de jurisprudência em [TJDFT, "Reajuste de mensalidade – mudança de faixa etária – idoso"](https://www.tjdft.jus.br/consultas/jurisprudencia/jurisprudencia-em-temas/saude-e-justica/plano-de-saude/reajuste-de-mensalidade-2013-mudanca-de-faixa-etaria-2013-idoso)
- **Confirmação empírica de que não há teto por degrau**: no dado de jun/2026, 10% das notas aplicam aos 59 anos um aumento **acima de 75%**, e o p90 chega a 1,750 — todos dentro da lei — [cálculo próprio sobre ANS, Painel de Precificação](https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip)

### Inferences
- **Teto matemático derivável (relevante para o simulador).** Sejam A = variação acumulada da 1ª à 7ª faixa e B = da 7ª à 10ª. O inciso I diz A·B ≤ 6; o inciso II diz B ≤ A. Logo **B ≤ √6 ≈ 2,4495**. Como o inciso III proíbe degrau negativo (mas permite 0%), o degrau isolado dos 59 anos é, no limite, todo o B: **no máximo +144,9%**. Esse é um teto **derivado da lei**, não observado — e é o número certo para o simulador usar como validação de input ("nenhum valor acima de +145% é legalmente possível"). O p90 observado da acumulada 7ª→10ª ser exatamente 2,449 confirma que a conta está certa e que o mercado toca esse limite.
- Portanto, um simulador **pode** impor um teto duro a um parâmetro de degrau único — desde que o apresente corretamente: +144,9% é o máximo legal para o degrau dos 59 **se** os degraus dos 49 e 54 forem zero; com degraus típicos de +17,6% e +24,5%, o máximo legal cai para 2,4495 / (1,176 × 1,245) ≈ **+67,3%**. Isso explica, de forma elegante, por que o p75 observado é +68,4%: **a maior parte do mercado já está no limite legal do que pode cobrar aos 59.**
- A consequência de modelagem é forte: como o mercado opera colado nos tetos, **o degrau dos 59 é essencialmente determinado pela regulação, não pela operadora**. Um cenário "pessimista" acima de +75% é quase impossível juridicamente para um contrato típico; o risco de cauda do usuário está no **reajuste anual (VCMH)**, não em mais saltos etários.
- Para a seção de metodologia do simulador: a restrição do inciso II é o que impede o desenho "mensalidade baixa até os 54 e explosão aos 59". Vale dizer isso explicitamente, porque é contraintuitivo — o leitor espera que o limite relevante seja o de 6x.

### Gaps
- Não li o acórdão do REsp 1.568.244/RJ na íntegra (apenas a notícia oficial do STJ e análises doutrinárias); a tese está parafraseada em múltiplas fontes convergentes, mas a redação literal dos três requisitos não foi transcrita de fonte primária.
- Não verifiquei se existe **Súmula Normativa da ANS** ou nota técnica da DIPRO estabelecendo parâmetro numérico de razoabilidade por degrau. A doutrina indica que o parâmetro usado na prática é a média do Painel de Precificação, não uma norma.

---

## Apêndice — reprodutibilidade do cálculo próprio

O cálculo central desta nota (tabelas das seções 3 e 4) foi feito sobre o arquivo oficial da ANS, em 22/12/2026:

- Fonte: `https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip`
  (127.082.746 bytes compactado → `pda-053-painel_precificacao.csv`, 2.568.690.538 bytes, modificado em 24/08/2026)
- Dicionário: `https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/dicionario-pda-031-painel_precificacao.ods`
- Recorte: `ANO_MES = 2026-06` (último mês da série), VCM > 0, agrupado por (ID_PLANO, CD_NOTA) → 35.651 notas técnicas com as dez faixas preenchidas
- Razões calculadas **dentro de cada nota técnica** (e não entre médias de faixas), que é a medida correta do "degrau" que um beneficiário efetivamente sofre
- Scripts usados: `/tmp/claude-0/s/773897131189/scratchpad/calc_faixas.py` e `/tmp/claude-0/s/773897131189/scratchpad/calc_steps.py`
- Limitações declaradas pela própria ANS: o VCM é valor de **referência** da nota técnica (preço praticado pode variar de −30% a +30%), e cada nota pesa igual, sem ponderação por beneficiários.
