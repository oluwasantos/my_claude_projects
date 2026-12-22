# Custo das grandes metas de vida no Brasil (ordens de grandeza, com fonte e data)

> Nota de uso para o report-writer: tudo abaixo é material de **referência documentada**. Nenhum número aqui
> deve ser pré-preenchido em campo do simulador. Onde há faixa, a faixa é mais informativa que a média.
> Data da pesquisa: **22/12/2026**. Moeda: reais correntes, exceto onde indicado (US$ na conta de viagens).
> Onde só achei dado antigo, o ano está dito explicitamente e **não** foi corrigido por inflação.

---

## 1. MBA / pós-graduação executiva: preços publicados

### Takeaway
A dispersão é enorme e o preço depende muito mais da escola e da modalidade do que do "MBA" como categoria:
há programas online de escola pública-fundação na casa de **R$ 13–17 mil no total** e MBAs executivos
presenciais de escola privada de elite na casa de **R$ 85–105 mil no total**, uma razão de ~6x entre as pontas.
Não encontrei nenhuma pesquisa ou média setorial de preços de MBA no Brasil feita por entidade com
metodologia publicada — só tabelas de escolas e compilações de blogs/portais de bolsas.

### Cited Findings

**Insper — MBA Executivo (turmas com início em outubro de 2026)** — ⚠️ valores obtidos via resumo de busca
da própria página do Insper; **a verificação direta falhou** (o site devolve HTTP 403 a cliente não-navegador,
tanto por WebFetch quanto por curl com headers de browser), então trate como "página oficial, leitura indireta":
- À vista: **R$ 85.123,13** (desconto até 28/08/2026), **R$ 87.356,35** (desconto até 25/09/2026),
  **R$ 89.600,00** sem desconto — [Insper, MBA Executivo](https://www.insper.edu.br/pos-graduacao/mba/mba-executivo/)
- Parcelado em até **36x**: R$ 2.753,84 (total **R$ 99.138,13**), R$ 2.826,31 (total **R$ 101.747,03**),
  R$ 2.898,78 (total **R$ 104.355,93**), conforme a data de adesão —
  [Insper, MBA Executivo](https://www.insper.edu.br/pos-graduacao/mba/mba-executivo/)
- O MBA Executivo em Finanças tem estrutura de tabela semelhante, com prazos de desconto em 19/06/2026 e
  20/07/2026 — [Insper, MBA Executivo em Finanças](https://www.insper.edu.br/pos-graduacao/mba/mba-executivo-em-financas/)
- **Como citar:** preço **total do programa**, não mensalidade. O parcelado em 36x embute ~16% de juros/correção
  sobre o à vista (99.138/85.123 = 1,165).

**FGV Educação Executiva (MBA presencial)** — ⚠️ valor de um programa não identificado com segurança no
snippet de busca; as páginas da FGV são renderizadas por JavaScript e vieram **vazias** em WebFetch e em curl
(HTTP 200, zero ocorrências de "investimento"/"parcela"/"valor" no HTML):
- **R$ 49.918,16** à vista ou até **36x de R$ 1.641,58** (total R$ 59.096,88), **432 horas-aula**, **16 meses** —
  [FGV Educação Executiva](https://educacao-executiva.fgv.br/sp/sao-paulo/cursos/mba-pos-graduacao/mba-presencial/mba-em-gestao-estrategica-e-economica-de-negocios)
- A FGV lista MBAs com duração de **16 a 17 meses** nas modalidades presencial, blended e "Live", com preço
  próprio por turma e por unidade (ex.: "MBA em Gestão Estratégica e Econômica de Negócios", 480 horas-aula) —
  [FGV, catálogo de produtos](https://educacao-executiva.fgv.br/produto/mba-em-gestao-estrategica-e-economica-de-negocios-01tV200000Ij5xUIAR)

**MBA USP/Esalq (EAD)** — fonte oficial do programa:
- MBA em Cibersegurança, turma de **08/10/2026**: **22x de R$ 755,92**, total **R$ 16.630,32** (plano
  internacional) — [MBA USP/Esalq](https://mbauspesalq.com/en/courses/mba-in-cybersecurity)
- Outra página do mesmo site cita **R$ 13.134** de investimento no curso, sem detalhar o parcelamento —
  [MBA USP/Esalq](https://mbauspesalq.com/en/courses/mba-in-cybersecurity)
- Dados **de 2020** (dito explicitamente, não corrigidos): online de **18x R$ 390 a 18x R$ 590**;
  presencial de **18x R$ 800 a 24x R$ 1.200**; taxa de inscrição R$ 100 —
  [Quero Bolsa / revista](https://querobolsa.com.br/revista/mba-na-usp-esalq)

**MBA em IA e Big Data (USP), dado de 2025:** inscrição R$ 300, matrícula R$ 1.500 e **15 parcelas fixas de
R$ 1.449** (total das parcelas R$ 21.735) — [Agência FAPESP](https://agencia.fapesp.br/usp-recebe-inscricoes-para-mba-em-inteligencia-artificial-e-big-data/54666)

**PUC-SP (especialização/MBA, ingressantes 2º semestre de 2026)** — preços por curso, não há "preço de MBA":
- MBA em Engenharia de Software: **R$ 16.680,00** no total, em até 12 parcelas —
  [PUC-SP](https://www.pucsp.br/pos-graduacao/especializacao-mba/mba-em-engenharia-de-software)
- Direito Imobiliário: **R$ 23.400,00** no total, em até 12 parcelas —
  [PUC-SP](https://www.pucsp.br/pos-graduacao/especializacao-mba/direito-imobiliario)

**Fundação Dom Cabral** — não achei tabela oficial. O único valor público e datado que encontrei é de
contratação pública, de **programa de educação executiva (PGA), não um MBA**, e por isso **não serve de
referência**: **R$ 235.000** em 2026 —
[Senado, fase preparatória de licitação](https://www12.senado.leg.br/transparencia/licitacoes-e-contratos/sadcon/fase-preparatoria-56.pdf)

**Ibmec** — não achei preço oficial; só faixa de mensalidade em agregador (ver abaixo).

**Compilações de terceiros (baixa confiança, use só como contexto de ordem de grandeza):**
- Blog de 2026: investimento total de MBA online entre **R$ 4.500 e R$ 60.000**; "média das instituições
  tradicionais" entre **R$ 18.000 e R$ 30.000**; FDC online R$ 40.000–60.000 (mensalidade R$ 1.500–2.500);
  Ibmec online mensalidade R$ 700–1.500; USP/Esalq EAD total R$ 14.000–22.000 —
  [Freelas em Crise](https://www.freelasemcrise.com.br/blog/mba-online-2026)
- [Quero Bolsa, "quanto custa fazer um MBA no Brasil"](https://querobolsa.com.br/revista/quanto-custa-fazer-um-mba-no-brasil)
- [Forbes Brasil, 2021 (ano dito, valor antigo), "quanto custam alguns dos melhores MBAs do Brasil"](https://forbes.com.br/carreira/2021/02/quanto-custam-alguns-dos-melhores-mbas-do-brasil/)

### Inferences
- Para um simulador, a variável decisiva não é "quanto custa um MBA" e sim **que trilha** o usuário escolhe.
  Três patamares defensáveis, todos com fonte acima: **EAD de instituição pública/fundação ≈ R$ 13–22 mil
  total**, **especialização/MBA de universidade privada ≈ R$ 17–30 mil total**, **MBA executivo presencial de
  escola de elite ≈ R$ 85–105 mil total**.
- O preço quase sempre é anunciado como **mensalidade × número de parcelas**, e o parcelado longo embute
  correção: no caso do Insper, ~16% acima do à vista em 36 meses. Um simulador que modela a meta como
  "poupar até o à vista" e um que modela "pagar parcelado" chegam a números bem diferentes.
- A duração típica fica entre **12 e 22 meses** (PUC-SP 12 parcelas, FGV 16–17 meses, USP/Esalq 22 parcelas,
  Insper até 36 parcelas de pagamento, que não é a duração do curso).

### Gaps
- **Nenhuma pesquisa/survey setorial de preços de MBA no Brasil** com metodologia e amostra declaradas.
  Só achei tabelas de escola e compilações de portais de bolsa. Se existe algo da ANAMBA, ABMES ou similar,
  não apareceu nas buscas.
- **Insper e FGV não puderam ser verificados por leitura direta**: Insper devolve HTTP 403 a qualquer
  cliente não-navegador; FGV serve páginas vazias sem JavaScript. Os valores acima vieram do resumo do
  motor de busca sobre essas páginas. Precisariam de conferência manual no navegador antes de virarem
  número documentado.
- **Fundação Dom Cabral e Ibmec:** sem preço oficial de MBA.
- Não achei preço de **MBA executivo da FGV** especificamente (o valor de R$ 49.918,16 é de um MBA presencial
  cujo programa exato não ficou claro no snippet).

---

## 2. Casamento: custo médio e dispersão

### Takeaway
Duas pesquisas privadas dominam o noticiário e **discordam em ~38%**: Casar.com fala em ticket médio de
**R$ 69 mil por festa** (projeção 2026) e Casamentos.com.br em **R$ 50.073** (informe 2025, base 2024, sem
lua de mel e sem alianças). Nenhuma das duas publica amostra e metodologia junto do número de custo, e as
duas são de portais do próprio setor nupcial, com base em usuários cadastrados — não há amostra
probabilística nacional. A faixa útil é larga: **R$ 25–40 mil para 100 convidados** e **R$ 50–120 mil para
200 convidados**, pela mesma fonte.

### Cited Findings

**Casar.com (com Assessoria VIP), divulgada em 17/12/2025, projeção para 2026:**
- **Ticket médio de R$ 69 mil por festa**; mercado de **R$ 32 bilhões** em 2026; **472 mil cerimônias/ano** —
  [Tribuna do Sertão, 17/12/2025](https://www.tribunadosertao.com.br/geral/2025/12/17/833254-casamentos-devem-movimentar-r-32-bilhoes-no-pais-em-2026-segundo-casarcom)
- Composição do gasto: buffet **17,51%**, espaço da recepção **10,42%**, decoração **9,63%** —
  [mesma fonte](https://www.tribunadosertao.com.br/geral/2025/12/17/833254-casamentos-devem-movimentar-r-32-bilhoes-no-pais-em-2026-segundo-casarcom)
- A matéria **não informa** tamanho de amostra, metodologia, período de coleta nem recorte regional ou de
  faixa de preço; a projeção toma 2024 como base, sem dizer quando o dado de base foi coletado —
  [mesma fonte](https://www.tribunadosertao.com.br/geral/2025/12/17/833254-casamentos-devem-movimentar-r-32-bilhoes-no-pais-em-2026-segundo-casarcom)
- Cobertura paralela com quase 500 mil festas e valor bilionário —
  [Gazeta SP](https://www.gazetasp.com.br/economia/casamentos-devem-movimentar-valor-bilionario-com-quase-500-mil-festas/1168976/)

**Casamentos.com.br — Informe Nacional do Setor Nupcial 2025 Brasil (página atualizada em 10/07/2025):**
- **Média total: R$ 50.073,00**, **excluindo alianças e lua de mel**; a página diz ser 12% acima de 2024 —
  [Casamentos.com.br](https://www.casamentos.com.br/artigos/o-minimo-e-o-maximo-para-se-gastar-com-casamento--c5257)
- **Dispersão por número de convidados** (o dado mais útil da fonte):
  **100 convidados: R$ 25 mil a R$ 40 mil** · **200 convidados: R$ 50 mil a R$ 120 mil** —
  [mesma fonte](https://www.casamentos.com.br/artigos/o-minimo-e-o-maximo-para-se-gastar-com-casamento--c5257)
- **Itens individuais** (médias/faixas da mesma fonte): espaço da recepção/buffet **R$ 15.959**;
  espaço da cerimônia **R$ 20.393**; igreja/capela em data concorrida **R$ 1.500 a R$ 15.000**;
  catering **R$ 200 a R$ 300 por convidado**, com média de **124 convidados**; foto e vídeo **R$ 7–8 mil**;
  vestido ~**R$ 4 mil** (dado do informe de 2024); traje do noivo ~**R$ 2 mil**; alianças ~**R$ 2.500**;
  flores **R$ 3.200**; decoração **12% a 17% do orçamento**; música ~**R$ 3 mil**;
  lua de mel **R$ 7–8 mil** — [mesma fonte](https://www.casamentos.com.br/artigos/o-minimo-e-o-maximo-para-se-gastar-com-casamento--c5257)
- Também publicado: estimativa de **R$ 50.073 para 2025** com variação por capital, com **São Paulo em
  R$ 54.947** — [Casamentos.com.br, informe do setor nupcial](https://www.casamentos.com.br/artigos/como-sobreviver-organizacao-casamento-tradicoes-curiosidades-informe-setor-nupcial-brasil--c11071)

**Amostra do Casamentos.com.br — a própria página se contradiz:**
- Um trecho diz "mais de **7.000 casais** que se casaram em 2024"; a nota metodológica da mesma página diz
  **1.400 respostas** de casais brasileiros daquele ano. A diferença não é explicada. O contato foi feito
  **por e-mail** com usuários do portal —
  [Casamentos.com.br, informe do setor nupcial](https://www.casamentos.com.br/artigos/como-sobreviver-organizacao-casamento-tradicoes-curiosidades-informe-setor-nupcial-brasil--c11071)
- Outros estudos do mesmo portal, com amostras declaradas: "Livro Imprescindível dos Casamentos" (com ESADE)
  usou **4.250 casais e 2.501 empresas**; o Informe Global 2023 entrevistou **25 mil recém-casados** em
  15 países, Brasil incluído —
  [Casamentos.com.br](https://www.casamentos.com.br/artigos/o-livro-imprescindivel-dos-casamentos--c9996) ·
  [Global Wedding Report](https://www.casamentos.com.br/global-wedding-report)

**Outros números na imprensa (menor confiança, sem pesquisa nomeada por trás):**
- Projeção de **até R$ 170 mil** em 2027 para um casamento, com alta de ~25% no aluguel de espaços entre
  2025 e 2026, e fotografia subindo de R$ 47 para R$ 54 por convidado —
  [Gazeta SP](https://www.gazetasp.com.br/cotidiano/preco-de-um-casamento-em-2027-pode-custar-ate-r-170-mil-com-alta-de-25-no-aluguel-de-espacos-para-eventos/)
- "Cerimônias de casamento custam em média R$ 45 mil no Brasil" —
  [Mundo do Marketing](https://mundodomarketing.com.br/cerimonias-de-casamento-custam-em-media-r-45-mil-no-brasil)
- Para 150 convidados, faixa de **R$ 50.000 a R$ 180.000** conforme o padrão (publicado em maio de 2026) —
  [Plusdin](https://plusdin.com.br/quanto-custa-um-casamento-para-150-pessoas/)

### Inferences
- As duas pesquisas principais **não são comparáveis**: R$ 69 mil é "por festa" (Casar.com, projeção 2026) e
  R$ 50.073 é um total que **exclui alianças e lua de mel** (Casamentos.com.br, base 2024). Somar lua de mel
  (R$ 7–8 mil) e alianças (R$ 2.500) ao número do Casamentos.com.br já o leva a ~R$ 60 mil, o que encurta
  bastante a distância entre as duas.
- O driver dominante é o **número de convidados**, não "o casamento": pela própria tabela, dobrar de 100 para
  200 convidados mais que dobra a conta (R$ 25–40 mil → R$ 50–120 mil), porque os itens por convidado
  (catering R$ 200–300/pessoa) entram junto com um espaço maior.
- Viés de seleção provável para cima: as duas fontes são portais que vendem para o setor nupcial e coletam
  de casais que **contrataram fornecedores pela plataforma**. Casamentos que acontecem sem festa ou com
  festa caseira dificilmente entram na amostra. O "custo médio de um casamento no Brasil" dessas pesquisas
  é, na prática, "custo médio de uma festa de casamento contratada por usuários de portal de casamento".

### Gaps
- **Não encontrei pesquisa da ABRAFESTA nem da Zankyou** com número e amostra para 2025/2026.
- **Nenhuma das duas pesquisas principais publica amostra junto do número de custo.** Para o Casar.com
  (R$ 69 mil), não achei nenhuma menção de amostra, método ou período de coleta em nenhuma das matérias.
- **Sem recorte por faixa de renda** em nenhuma fonte. Não dá para dizer se R$ 69 mil é a mediana, a média
  aritmética (puxada por caudas) ou o ticket de quem contrata assessoria.
- **Sem desvio-padrão, mediana ou percentis** em nenhuma fonte — só médias e faixas qualitativas.
- Número de casamentos: as fontes do setor falam em **472 mil a ~500 mil cerimônias/ano**; não cruzei com o
  registro civil (ARPEN/IBGE) para validar.

---

## 3. Carro: tabela Fipe, dezembro de 2026

### Takeaway
Dados completos e de primeira mão: **tabela de referência "dezembro de 2026"**. Um hatch de entrada 0 km
está em **R$ 67,5 mil a R$ 90 mil**; um SUV compacto/intermediário em **R$ 138 mil a R$ 190 mil**. Um
exemplar de **3 a 5 anos de idade vale 63% a 71% do 0 km** do mesmo modelo, ou seja, comprar usado de
3–5 anos corta **29% a 37%** do preço — e essa razão é notavelmente estável entre marcas e faixas.

### Cited Findings

Fonte dos valores: API da tabela Fipe, campo `referenceMonth` = **"dezembro de 2026"** para todas as consultas.
⚠️ **Ressalva de proveniência importante:** o site oficial `veiculos.fipe.org.br` está atrás de Cloudflare e
**bloqueou todas as tentativas de consulta** deste ambiente (a página e a API oficial devolvem a tela
"Attention Required! | Cloudflare"). Os valores abaixo vieram de um **espelho público da API Fipe**
([fipe.parallelum.com.br/api/v2](https://fipe.parallelum.com.br/api/v2)), que devolve o código Fipe oficial de
cada versão. Recomendo reconferir dois ou três valores no site oficial antes de publicar.
Site oficial para conferência: [veiculos.fipe.org.br](https://veiculos.fipe.org.br).
"0 km" é o preço de referência de veículo novo que a Fipe publica no código de ano 32000, **não** o preço de rua.

**Entrada (hatch popular)** — todos em R$, tabela de dezembro/2026:

| Versão (código Fipe) | 0 km | 2027 | 2026 | 2023 | 2022 | 2021 |
|---|---|---|---|---|---|---|
| Fiat Mobi Trekking 1.0 Flex (001536-9) | 81.810 | 71.900 | 68.263 | 58.199 | 55.407 | 54.006 |
| Renault Kwid Zen 1.0 Flex (025266-2) | 67.516 | — | 62.630 | 46.346 | 44.086 | 39.244 |
| Renault Kwid Evolution 1.0 (025342-1) | 70.748 | 67.803 | — | — | — | — |
| Hyundai HB20 Comfort 1.0 Flex Mec. (015215-3) | 90.151 | 84.098 | 79.064 | 63.286 | — | — |

**Intermediário (SUV compacto e médio)** — todos em R$, tabela de dezembro/2026:

| Versão (código Fipe) | 0 km | 2027 | 2026 | 2023 | 2022 | 2021 |
|---|---|---|---|---|---|---|
| VW T-Cross 200 TSI 1.0 Aut. (005510-7) | 138.566 | 123.097 | 119.729 | 96.906 | 93.278 | 89.671 |
| VW T-Cross Comfortline 200 TSI (005509-3) | 152.910 | 142.865 | 132.129 | 104.103 | 98.415 | 95.129 |
| Jeep Renegade Longitude T270 1.3 híbrido (017108-5) | 154.470 | 133.306 | — | — | — | — |
| Jeep Renegade Sport T270 1.3 Flex (017085-2) | — | — | 104.370 | 92.674 | 89.346 | — |
| Toyota Corolla Cross XR 2.0 Flex Aut. (002201-2) | 189.851 | 173.195 | 152.106 | 124.035 | 119.261 | — |
| Toyota Corolla Cross XRE 2.0 Flex Aut. (002203-9) | 190.521 | 173.689 | 161.322 | 127.641 | 121.998 | — |

Todos consultados em 22/12/2026 via [espelho da API Fipe](https://fipe.parallelum.com.br/api/v2), referência
dezembro/2026; códigos Fipe conferíveis em [veiculos.fipe.org.br](https://veiculos.fipe.org.br).

### Inferences
- **Novo vs. usado de 3–5 anos**, calculado por mim a partir da tabela acima (ano-modelo 2022 e 2023 contra
  o preço 0 km do mesmo código Fipe em dezembro/2026):
  - ano 2023 (≈3–4 anos): Mobi **71%**, Kwid Zen **69%**, HB20 Comfort **70%**, T-Cross 200 TSI **70%**,
    T-Cross Comfortline **68%**, Corolla Cross XR **65%**, Corolla Cross XRE **67%** do valor de 0 km.
  - ano 2022 (≈4–5 anos): Mobi **68%**, Kwid Zen **65%**, T-Cross 200 TSI **67%**, T-Cross Comfortline **64%**,
    Corolla Cross XR **63%**, Corolla Cross XRE **64%** do valor de 0 km.
  - **Regra de bolso sustentada pelos dados: um carro de 3 a 5 anos custa ~2/3 do zero-quilômetro**, com
    desconto de 29–37%, e o desconto é maior nos modelos mais caros.
- O próprio ano-modelo corrente já é um degrau: o 2027 vale **87–92%** do preço 0 km (Mobi 88%, HB20 93%,
  T-Cross 89%, Corolla Cross XR 91%) — ou seja, boa parte da depreciação acontece na saída da loja e no
  primeiro ano.
- Faixas defensáveis para documentar no simulador, dezembro/2026: **entrada 0 km R$ 67–90 mil**;
  **entrada usado 3–5 anos R$ 39–63 mil**; **intermediário 0 km R$ 138–190 mil**;
  **intermediário usado 3–5 anos R$ 89–128 mil**.

### Gaps
- **O site oficial da Fipe não pôde ser consultado deste ambiente** (Cloudflare). Os números vêm de espelho
  da API. Precisam de uma conferência pontual no site oficial.
- **Preço de rua / transacionado:** a Fipe é referência de *usado*; para 0 km ela publica um valor de
  referência que não é a nota fiscal. Não busquei tabela de preço sugerido das montadoras nem dados de
  emplacamento (Fenabrave) para o ticket médio efetivo de carro novo.
- Não busquei **custo de manutenção, seguro, IPVA e combustível** — só o preço de aquisição.

---

## 4. Viagem internacional: gasto médio por brasileiro

### Takeaway
O **agregado** está sólido e é de primeira mão: pela conta de viagens do balanço de pagamentos, os brasileiros
gastaram **US$ 23,41 bilhões** no exterior de janeiro a novembro de 2026 (contra US$ 21,98 bi em todo o 2025 e
US$ 19,86 bi em 2024), sendo **US$ 16,9 bi** em viagens **pessoais** no mesmo período de 2026. O **gasto por
viagem**, porém, não existe publicado: depende de um denominador (número de viajantes) que as fontes
brasileiras medem de maneiras incompatíveis entre si, com diferença de mais de uma ordem de grandeza.

### Cited Findings

**Banco Central — conta de viagens, despesa (US$ milhões, consultado em 22/12/2026):**
- Série **SGS 22742** "Viagens – mensal – despesa" (gastos de residentes no exterior). Totais que somei a
  partir dos dados mensais: **2024 = US$ 19.861,7 mi** (12 meses); **2025 = US$ 21.984,1 mi** (12 meses);
  **2026 = US$ 23.411,7 mi** (janeiro a novembro, 11 meses) —
  [API BCB, série 22742](https://api.bcb.gov.br/dados/serie/bcdata.sgs.22742/dados?formato=json) ·
  [metadados](https://dadosabertos.bcb.gov.br/dataset/22742-viagens---mensal---despesa)
- Mensais de 2026 (US$ mi): jan 2.210,5 · fev 1.843,5 · mar 1.990,4 · abr 2.293,4 · mai 2.061,9 ·
  jun 2.217,4 · **jul 2.456,8 (pico)** · ago 1.906,9 · set 2.298,7 · out 2.358,5 · nov 1.773,7 —
  [API BCB, série 22742](https://api.bcb.gov.br/dados/serie/bcdata.sgs.22742/dados?formato=json)
- Série **SGS 22748** "Viagens – pessoais – mensal – despesa": **US$ 16.905,1 mi** de janeiro a novembro de
  2026 — [API BCB, série 22748](https://api.bcb.gov.br/dados/serie/bcdata.sgs.22748/dados?formato=json) ·
  [metadados](https://dadosabertos.bcb.gov.br/pt_BR/dataset/22748-sgs)
- Séries relacionadas: **22745** viagens a negócios, **22760** viagens com uso de cartões internacionais —
  [metadados 22745](https://dadosabertos.bcb.gov.br/dataset/22745-sgs) ·
  [metadados 22760](https://dadosabertos.bcb.gov.br/dataset/22760-sgs)
- Cobertura de imprensa consistente com a série: **US$ 12,6 bi no 1º semestre de 2026**, maior valor para o
  período desde o início da série em 1995, +22,5% sobre o 1º semestre de 2025 —
  [Jornal do Comércio, 07/2026](https://www.jornaldocomercio.com/economia/2026/07/1257837-gastos-de-brasileiros-com-viagens-ao-exterior-batem-recorde-no-1-semestre.html)
- **Alerta metodológico:** o BCB fez uma **revisão extraordinária** nas receitas de viagens que elevou os
  números de 2023 a 2026; comparações com séries antigas exigem cuidado —
  [Bloomberg Línea](https://www.bloomberglinea.com.br/brasil/gastos-de-brasileiros-com-viagens-internacionais-crescem-quase-28-em-marco-aponta-bc/)

**Denominadores candidatos (incompatíveis entre si):**
- **IBGE:** as viagens internacionais de moradores de domicílios brasileiros somaram **761 mil em 2025**
  (+10,6% sobre as 688 mil de 2024 e as 619 mil de 2023), equivalentes a **3,5% dos 21,5 milhões de viagens**
  totais dos brasileiros em 2025 —
  [O Liberal / IBGE](https://www.oliberal.com/economia/viagens-internacionais-de-brasileiros-crescem-10-6-e-chegam-a-761-mil-em-2025-aponta-ibge-1.1203115) ·
  [Times Brasil](https://timesbrasil.com.br/brasil/viagens-internacionais-de-brasileiros-aumentam-106-em-2025-aponta-ibge/)
- **Aeroportos (segmento internacional):** **28,4 milhões de passageiros** circularam pelos aeroportos
  brasileiros em rotas internacionais em 2025, +13,4% sobre 2024 — soma embarques e desembarques, de todas as
  nacionalidades — [Passageiro de Primeira](https://passageirodeprimeira.com/?p=502932)
- **ANAC:** movimentação Brasil–exterior de **25,8 milhões de viajantes** de janeiro a novembro (embarques +
  desembarques) — [Diário do Comércio](https://diariodocomercio.com.br/economia/aviacao-internacional-bate-recorde-2025-pais/)
- **Turistas estrangeiros chegando:** **6,1 milhões de visitantes internacionais por via aérea em 2025** e
  **9,2 milhões de turistas internacionais** no total do ano —
  [Agência Gov](https://agenciagov.ebc.com.br/noticias/202601/brasil-recebe-6-1-milhoes-de-visitantes-internacionais-por-transporte-aereo-em-2025) ·
  [Agência Gov](https://agenciagov.ebc.com.br/noticias/202601/brasil-bate-recorde-historico-e-fecha-o-ano-com-9-2-milhoes-de-turistas-internacionais)

### Inferences
- **O número do IBGE (761 mil viagens internacionais em 2025) é inconsistente com a conta de viagens do BCB
  e não deve ser usado como denominador.** Se fosse o universo, o gasto por viagem seria
  US$ 21,98 bi ÷ 761 mil ≈ **US$ 28.900 por viagem**, o que é absurdo. O IBGE provavelmente mede outra coisa
  (viagens de moradores de domicílios numa definição de pesquisa domiciliar, com período de referência e
  conceito de "viagem" próprios). Registro a contradição em vez de escolher um lado.
- **Estimativa de ordem de grandeza por aritmética minha, com incerteza larga.** Partindo dos 28,4 milhões de
  passageiros internacionais nos aeroportos em 2025: metade são embarques (~14,2 milhões de deslocamentos
  num sentido); descontando os ~6,1 milhões de visitantes estrangeiros que chegaram por via aérea (e que
  também partiram), sobram da ordem de **8 milhões de embarques de brasileiros ao exterior em 2025**.
  Com os US$ 21,98 bi da série 22742, isso dá cerca de **US$ 2,7 mil por viagem**; usando só viagens pessoais,
  algo em torno de **US$ 2 mil por viagem**. **Faixa honesta: US$ 2.000 a 3.000 por viagem internacional**,
  derivada por mim, não publicada por ninguém. Cada passo tem erro (nacionalidade dos passageiros, viagens
  por via terrestre e marítima, múltiplas conexões contadas como embarques), então trate como ordem de
  grandeza, não como estatística.
- Sazonalidade clara e relevante para um simulador de metas: julho é o pico (US$ 2.456,8 mi em julho de 2026,
  o maior mês da série) e novembro o vale recente (US$ 1.773,7 mi).

### Gaps
- **Não existe "gasto médio do brasileiro em uma viagem internacional" publicado** por BCB, Embratur ou
  Ministério do Turismo. O BCB publica só o agregado; não achei nenhuma divisão oficial por viajante.
- **Não achei contagem oficial de brasileiros que saíram do país**, nem do MTur nem da Polícia Federal.
  As fontes que encontrei contam passageiros em aeroportos (duas direções, todas as nacionalidades) ou
  viagens de moradores numa definição de pesquisa domiciliar.
- **Câmbio:** não consegui a taxa média do dólar para converter os US$ em reais. A API do BCB para as séries
  de câmbio (SGS 1 e 3698) devolveu **HTTP 503** em duas tentativas no momento da pesquisa (as séries da
  conta de viagens funcionaram normalmente). Fica como pendência: a conversão para reais precisa da taxa
  média do período, de [api.bcb.gov.br série 3698](https://api.bcb.gov.br/dados/serie/bcdata.sgs.3698/dados?formato=json).
  Reportagens citam recuo acumulado de **6,76%** do dólar em 2026, mas isso é variação, não nível —
  [Jornal do Comércio](https://www.jornaldocomercio.com/economia/2026/07/1257837-gastos-de-brasileiros-com-viagens-ao-exterior-batem-recorde-no-1-semestre.html)
- Não achei recorte de gasto **por destino** nem por **duração da viagem**.

---

## 5. Imóvel: FipeZap, preço do metro quadrado

### Takeaway
Dado de primeira mão, do informe oficial em PDF: em **novembro de 2026** (o mês mais recente disponível —
o informe de dezembro ainda não foi publicado), o preço médio de venda residencial foi de **R$ 10.100/m²**
nas 56 cidades acompanhadas. A dispersão entre capitais é de **2,6x**, de R$ 6.090/m² em Aracaju a
R$ 15.979/m² em Vitória — a dispersão geográfica importa muito mais que a média nacional.

### Cited Findings

Fonte primária: **Índice FipeZAP, Venda Residencial, Informe de Novembro de 2026** (PDF de 38 páginas, baixado
e lido em 22/12/2026) —
[downloads.fipe.org.br](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)

- **Preço médio nacional, novembro/2026: R$ 10.100/m²** (amostra de anúncios de venda em 56 cidades) —
  [Informe FipeZAP nov/2026](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Por tipologia:** 1 dormitório **R$ 12.366/m²** (o mais caro); 2 dormitórios **R$ 9.091/m²** (o mais
  barato) — [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Por capital, novembro/2026 (R$/m²):** Vitória **15.979** · Florianópolis **13.747** · São Paulo **12.290** ·
  Curitiba **11.671** · Rio de Janeiro **11.446** · Belo Horizonte **10.742** · Brasília **10.725** ·
  Maceió **10.007** · Fortaleza **9.804** · Recife **9.287** · São Luís **9.101** · Belém **8.703** ·
  Salvador **8.659** · Goiânia **8.521** · João Pessoa **8.459** · Manaus **7.888** · Porto Alegre **7.570** ·
  Cuiabá **7.239** · Campo Grande **6.449** · Natal **6.437** · Teresina **6.144** · Aracaju **6.090** —
  [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Variação:** +0,32% em novembro/2026 (desacelerando ante setembro +0,58% e outubro +0,48%);
  **+4,87% acumulado em 2026 até novembro**; **+5,17% em 12 meses**. No mesmo período, IPCA +4,33% no ano e
  +4,67% em 12 meses (com prévia do IPCA-15 de novembro); IGP-M +6,28% no ano —
  [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Abrangência:** a alta de novembro atingiu 34 das 56 cidades e 13 das 22 capitais; no acumulado de 2026,
  52 das 56 cidades e 20 das 22 capitais valorizaram. Campo Grande (-1,65%) e Curitiba (-0,45%) são as únicas
  capitais em queda no ano —
  [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Extremos de valorização em 2026 (acumulado até novembro):** Aracaju +13,07%, Vitória +12,55%,
  Brasília +9,52%; na outra ponta, Belo Horizonte +0,71% e Porto Alegre +0,82% —
  [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Metodologia declarada pelo próprio informe:** índice desenvolvido pela Fipe em parceria com o Grupo OLX
  (Zap, Viva Real e OLX), com base em **preços de anúncios veiculados na internet** em 56 cidades —
  [mesma fonte](https://downloads.fipe.org.br/indices/fipezap/fipezap-202611-residencial-venda.pdf)
- **Comparativo com 2025:** dezembro de 2025 fechou em **R$ 9.611/m²**, com alta de **6,52%** no ano, a
  segunda maior em 11 anos —
  [Informe FipeZAP dez/2025](https://downloads.fipe.org.br/indices/fipezap/fipezap-202512-residencial-venda-pub.pdf) ·
  [Money Times](https://www.moneytimes.com.br/precos-dos-imoveis-superam-inflacao-em-2025-e-tem-a-segunda-maior-alta-em-11-anos-igdl/)
- Confirmação independente da média de novembro/2026 de R$ 10.100/m² —
  [Forbes Brasil, dez/2026](https://forbes.com.br/forbes-money/forbes-real-estate/2026/12/oito-cidades-maior-valorizacao-metro-quadrado/) ·
  [Portas](https://portas.com.br/noticias/preco-de-imoveis-residenciais-volta-a-desacelerar-em-novembro-e-indica-alta-anual-menor-do-que-em-2025-diz-fipezap/)

### Inferences
- **Para converter em meta de compra:** um apartamento de 2 dormitórios de 60 m² sai, pelo preço médio de
  2 dormitórios (R$ 9.091/m²), em torno de **R$ 545 mil** na média nacional — mas de **R$ 366 mil** se o
  m² local for o de Aracaju e **R$ 959 mil** se for o de Vitória. A conta é minha; o índice publica R$/m²,
  não preço de unidade.
- **O índice é de preço pedido em anúncio, não de transação fechada.** O próprio informe diz que a base são
  anúncios na internet. Para uma meta de poupança isso tende a superestimar, já que não captura desconto na
  negociação. Vale documentar essa ressalva ao lado do número.
- O índice **superou o IPCA** em 2026 (+4,87% contra +4,33% no ano), e também em 2025 (+6,52%), o que importa
  para um simulador em termos reais: a meta "comprar imóvel" tem corrido um pouco acima da inflação geral,
  e portanto não é neutra se o usuário modela tudo em reais de hoje.

### Gaps
- **O informe de dezembro de 2026 ainda não existe.** A Fipe publica no início do mês seguinte; novembro é o
  mais recente. (Confirmei: a URL do informe de novembro responde 200; não há arquivo de dezembro.)
- O padrão de nome do arquivo mudou entre 2025 e 2026 (`...-venda-pub.pdf` virou `...-venda.pdf`), o que
  pode quebrar uma automação futura.
- Não consultei o **FipeZap de locação** nem o índice por bairro; só venda residencial agregada por cidade.
- Não busquei **custos de transação** (ITBI, escritura, registro, corretagem), que somam tipicamente alguns
  por cento sobre o preço e são relevantes para a meta "comprar imóvel".
