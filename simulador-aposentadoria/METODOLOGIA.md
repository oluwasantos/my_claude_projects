# Metodologia

Cada premissa, com a fórmula, a fonte e a confiança. É esta página que separa a ferramenta
de uma calculadora que mostra um número e esconde de onde ele veio.

Legenda de confiança: ✅ confirmado · ⚠️ estimativa · ❓ não achei fonte

> **Nota sobre as fontes.** A primeira versão foi construída sem acesso de rede: as fontes
> primárias estavam bloqueadas e a pesquisa veio de resumos de busca. Cinco números ficaram
> ⚠️/❓ e uma seção inteira (a 10, a forense contra a referência) foi escrita por dedução — e
> estava errada. A rede foi liberada depois, e **os números abaixo foram conferidos na fonte
> primária**, com a data em que foram lidos:
>
> | O quê | Fonte primária | Valor | Lido em |
> |---|---|---|---|
> | IPCA 12 meses | Banco Central, série SGS 13522 | 4,82% (nov/2026) | 22/dez/2026 |
> | IPCA esperado | Focus/BCB, API Olinda | 4,18% em 24 meses · 3,95% para 2030 | 18/dez/2026 |
> | Juro real contratado | Tesouro Transparente, arquivo oficial de taxas | IPCA+ 2055 a 7,18% | 21/dez/2026 |
> | Selic meta | Banco Central, série SGS 432 | 13,75% | 22/dez/2026 |
> | Salário mínimo / piso do INSS | Banco Central, série SGS 1619 | R$ 1.621,00 | dez/2026 |
> | Teto do INSS | Portaria Interministerial MPS/MF nº 13, de 9/1/2026 | R$ 8.475,55 | 22/dez/2026 |
> | Tabela do IRPF | Receita Federal, incidência mensal | 4 faixas + Lei 15.270/2025 | atualizada em 27/4/2026 |
> | Longevidade | IBGE, Tábuas Completas de Mortalidade 2024 | e(65) = 17,2 / 20,1 anos | 22/dez/2026 |
> | Reajuste de plano de saúde | ANS, nota técnica do IRPI 2026 | teto 5,11%; VDA 8,32% · VFE 2,04% · IVDA 5,34% | 22/dez/2026 |
> | Faixas etárias do plano | ANS, Painel de Precificação (dados abertos), 35.651 notas técnicas | degrau dos 59 = +59,9% (mediana) | 22/dez/2026 |
> | Parar antes do planejado | INSS, Boletim Estatístico da Previdência, concessões de 2024 | invalidez aos 53,56 contra 61,81 por idade | 22/dez/2026 |
> | Motor da referência | bundle `app.min.js` da própria página | lido e transcrito | 22/dez/2026 |
>
> O que **continua** sem fonte primária está marcado ❓ no texto: a inflação médica do plano
> **coletivo** (o individual tem teto e série; o coletivo, nenhum dos dois), o custo de cuidado
> de longa duração, e o texto literal da RN 563/2022. O custo das metas de vida virou **faixa
> documentada** na seção das metas, não número único — e continua fora dos campos, em branco, de propósito. O relatório completo, com ~200 citações, está em [`pesquisa.md`](pesquisa.md).

---

## 1. Tudo em reais de hoje

O motor roda inteiramente em **termos reais**: R$ 5.000 de gasto aos 70 anos são R$ 5.000 de
poder de compra de hoje. Não existe no código nenhum número "corrigido pela inflação até 2056" —
eles enganam, porque R$ 12 mil daqui a 30 anos parece muito e compra o mesmo que R$ 5 mil hoje.

Conversão de taxa anual para mensal:

```
r_m = (1 + r_a)^(1/12) − 1          ✅ juro composto efetivo
```

**Nunca `r_a / 12`.** A diferença não é acadêmica: a referência que motivou esta ferramenta usa
`(1+r)^(1/12)−1`, a mesma convenção daqui — conferido no código dela (seção 10). Onde ela
erra é no imposto, não na capitalização.

Deflação pela relação de Fisher, nunca subtração:

```
r_real = (1 + r_nominal) / (1 + IPCA) − 1       ✅
```

Com nominal 11,86% e IPCA 4,5%, Fisher dá 7,04% e a subtração dá 7,36% — 0,32 p.p. que em
30 anos viram cerca de 9% de patrimônio. (A referência também usa Fisher; esse não é o
ponto em que ela erra.)

---

## 2. A cascata do retorno — o retorno líquido é **saída**, não entrada

Esta é a decisão estrutural da ferramenta. A maioria das calculadoras pede "qual é o seu
retorno real líquido?" — o que transforma a parte difícil do problema num palpite do usuário
e deixa o controle de inflação sem efeito nenhum sobre o resultado.

Aqui os inputs primários são:

| # | Input | Padrão | Procedência |
|---|---|---|---|
| 1 | IPCA esperado | 4,50% | Teto da meta contínua do BC ✅. Realizado 12m em nov/2026: 4,82% ⚠️ (fonte secundária) |
| 2 | Juro real contratado (IPCA + X) | 7,18% | Tesouro IPCA+ 2055, taxa de compra de 21/dez/2026 ✅ |
| 3 | Custódia | 0,20% | Tarifa de custódia da B3 ✅. **Não é taxa de administração** — são campos separados |
| 4 | Taxa de administração | 0% | 0% no Tesouro direto. Média da previdência aberta: 1,2% ⚠️ |
| 5 | Prêmio de prudência | 2,00 p.p. | **Juízo, não conta.** Ver abaixo |

E a taxa que roda no motor é derivada:

```
nominal bruto      = (1 + IPCA) × (1 + spread) − 1
nominal após taxas = (1 + nominal bruto) × (1 − custódia − adm) − 1
real após taxas    = (1 + nominal após taxas) / (1 + IPCA) − 1
taxa de projeto    = real após taxas − prêmio de prudência        ← esta roda no loop
```

O prêmio de prudência é **subtração em pontos percentuais**, não um multiplicador: é um
desconto de juízo, não um custo. Com os padrões, ele vale **2,00 p.p.** — dez vezes o efeito
da custódia. Deixá-lo escondido dentro de um "4,0% real líquido" seria esconder a premissa
mais pesada da ferramenta. Por que ele existe:

- O juro real brasileiro está em terreno contracionista, com a Selic meta em 13,75% ✅ e o
  Focus projetando 10,0–10,5% para 2029–2031 ✅: o mercado precifica queda.
- A curva real **não está invertida** — isso estava errado aqui e foi corrigido com o arquivo
  oficial do Tesouro (base 21/dez/2026). Ela está **corcunda**: 2029 a 7,05%, pico em 2032 e
  2035 a 7,47%, e a ponta longa de volta a 7,18% (2045, 2050 e 2055). O vértice curto é o
  **mais baixo** da curva, não o mais alto.
- Travar IPCA+7,18% por 30 anos exige comprar título longo **e carregar até o vencimento** —
  e, para travar de verdade, um título **sem juros semestrais**. O 2055 só existe com cupom;
  cada semestre pago tem de ser reinvestido a uma taxa que ninguém conhece hoje. O mais longo
  sem cupom é o 2050, também a 7,18%.
  Quem vende antes está sujeito a marcação a mercado.
- Zere o campo para ver o mundo em que o IPCA+7% dura para sempre. A ferramenta deixa.

---

## 3. Imposto de renda: na **realização**, nunca como taxa anual

A tese da ferramenta. No Brasil o IR incide sobre o **rendimento nominal** — inclusive sobre a
parte do rendimento que é só reposição de inflação. Mas ele é cobrado em eventos: come-cotas,
saque, resgate. Tratá-lo como um corte anual na taxa é o erro mais caro que uma calculadora
brasileira pode cometer.

O motor guarda **base de cálculo** por carteira. Em termos reais, a base nominal decai:

```
a cada mês:   base_real = base_real / (1 + IPCA_m)
              saldo    *= (1 + r_m)
ganho tributável = saldo − base
```

| Envelope | Quando tributa |
|---|---|
| Título direto (Tesouro, CDB) | Só no saque. **15%** acima de 720 dias (tabela regressiva 22,5/20/17,5/15) ✅ |
| Isento (LCI, LCA, CRI, CRA, debênture incentivada) | Nunca ✅ |
| Fundo com come-cotas | **15% por evento**, no último dia útil de **maio e de novembro** ✅, com o calendário de verdade: o motor sabe em que mês do ano a simulação começa e põe o imposto nos meses certos. A versão anterior contava seis meses a partir de hoje, o que acertava o espaçamento e errava a fase — aberto em julho, o imposto caía em dezembro e junho |

Come-cotas, contabilidade correta:

```
ganho = max(0, saldo − base)
ir    = alíquota × ganho
saldo -= ir
base   = saldo          ← o ganho já tributado vira base; sem isto o mesmo ganho é
                          taxado de novo todo semestre
```

**Quanto custa**, no cenário padrão da ferramenta: o teste 13 mede e a cascata de premissas
mostra na tela. A ferramenta nunca cita "−23,5% em 30 anos" como se fosse constante — aquele
número do relatório vale a 10% nominal bruto, e cai para perto de 20% nos padrões daqui.

> ⚠️ **A MP 1.303/2025, que criaria alíquota única de 17,5%, foi rejeitada na Câmara por
> 251 × 193.** Em 2026 vale a tabela regressiva e LCI/LCA seguem isentas. Implementar 17,5%
> flat seria um erro grave. Todas as alíquotas são editáveis: a unificação já foi tentada
> duas vezes desde 2023 e pode voltar.

### Um único caminho de saque

Todo caminho que tira dinheiro da carteira — saque da aposentadoria, pagamento de meta,
prestação que excede o aporte, gasto durante o teste de renda interrompida — passa pela
**mesma função**, com o mesmo *gross-up* e a mesma baixa proporcional de base. Antes havia
três guardas de divisor diferentes e um caminho (a prestação) que não cobrava imposto nenhum.

### Imposto na aposentadoria

Faltava inteiro na primeira versão do plano. No caso-base, cerca de 70% do saldo é ganho
tributável: o saque bruto precisa ser **cerca de 12% maior** que o gasto desejado.

```
fração de ganho = 1 − base / saldo
saque bruto     = líquido desejado / (1 − alíquota × fração de ganho)
base           -= saque bruto × (base / saldo)        baixa proporcional
```

### Imposto ao pagar uma meta

Pagar uma meta também é evento de realização. Tirar R$ 157 mil de um Tesouro IPCA+ aos 47
anos para a entrada da casa paga IR sobre a parte do saque que é ganho, exatamente como um
saque de aposentadoria — e a base de cálculo cai proporcionalmente, para o mesmo ganho não
ser tributado outra vez no futuro:

```
custo bruto = valor da meta / (1 − alíquota × fração de ganho)
base       -= custo bruto × (base / saldo)
```

A meta só acontece se a carteira cobrir o **bruto**, não o valor de etiqueta. No exemplo que
vem na tela, o imposto pago ao longo da vida inteira — come-cotas não há, mas há saques para
as metas e para o gasto da aposentadoria — soma **R$ 421 mil**, e sobram **R$ 212 mil** de
imposto diferido no patrimônio dos 65. Todo saque da carteira passa pela mesma função, para
não restar nenhum caminho de realização sem imposto.

Na regra **reduzir**, a versão mais barata paga o **piso** (padrão 60% do custo), não tudo o
que existe na carteira: ninguém liquida o patrimônio inteiro para o casamento sair.

E o card de resultado mostra o **patrimônio líquido** aos 65, com o imposto diferido já
descontado, porque "você terá R$ 1,9 milhão" quando R$ 212 mil deles são da Receita é um
número que ninguém deveria usar para decidir nada.

---

## 4. Metas de vida — o que esta ferramenta tem e a referência não

Cada meta é digitada em **reais de hoje** e escala apenas pelo **spread real próprio**:

```
valor_real(t) = valorHoje × [ (1 + IPCA + spread_meta) / (1 + IPCA) ]^t
```

Com `spread = 0` a meta fica literalmente constante em reais de hoje — que é o certo para
viagem, carro e casamento, e está dito na tela. Padrões:

| Meta | Spread | Confiança |
|---|---|---|
| Viagem, carro, casamento | 0 p.p. | ✅ por construção |
| Educação, MBA | +1 a 2 p.p. | ⚠️ estimativa |
| Saúde | +2 p.p. | ⚠️ ver a seção da saúde: a decomposição da ANS põe o número líquido em ~1,1% |
| Imóvel | 0 p.p. | ⚠️ o INCC e o IGMI-R divergem; a ferramenta não escolhe por você |

**Os atalhos (Viagem, Carro, Casa, MBA, Casamento) abrem a folha com o valor em branco**, e
continuam assim de propósito. A pesquisa desta rodada foi atrás dos benchmarks e **reforçou** a
decisão em vez de derrubá-la: o que existe são faixas largas, não um valor típico.

#### Ordens de grandeza, para você conferir o seu número

Isto é material de consulta, **não** entra em campo nenhum. A dispersão é o dado:

| Meta | Faixa | Fonte e ressalva |
|---|---|---|
| **Imóvel** | R$ 10.100/m² na média nacional, mas de **R$ 6.090** (Aracaju) a **R$ 15.979** (Vitória) por m² entre as 22 capitais | ⚠️ Índice FipeZAP, informe de nov/2026. A base são **preços de anúncio**, não escrituras — o próprio informe avisa. Não reconferido nesta sessão: o link do PDF devolveu HTML |
| **Carro** | 0 km de entrada R$ 68–90 mil; intermediário R$ 139–190 mil. Um exemplar de **3–5 anos vale 63–71%** do 0 km do mesmo código | ⚠️ Tabela Fipe de dez/2026, obtida num **espelho público da API**: a Fipe oficial bloqueia este ambiente (Cloudflare), e eu confirmei o bloqueio. Confira 2–3 valores no site oficial antes de usar |
| **MBA** | **R$ 13–22 mil** (EAD de fundação pública) · **R$ 17–30 mil** (especialização de privada) · **R$ 85–105 mil** (executivo presencial de elite) | ⚠️ Tabelas das próprias escolas, 2026. Dispersão legítima de ~6×. **Não existe** pesquisa de preços de MBA no Brasil com metodologia publicada ❓ |
| **Casamento** | Por convidados: **100 → R$ 25–40 mil**; **200 → R$ 50–120 mil**. Catering R$ 200–300 por convidado | ❓ As duas pesquisas do setor **discordam em 38%** (R$ 69 mil contra R$ 50 mil) e nenhuma publica amostra junto do número; uma delas se contradiz na própria página sobre o tamanho da amostra, e as duas são de portais que vendem ao setor nupcial. Use a faixa por convidado, não a média |
| **Viagem internacional** | ❓ **não existe publicado** | Nem BCB, nem Embratur, nem MTur publicam gasto médio por viagem — só o agregado (US$ 23,4 bi de jan a nov/2026). Dividir pelo número de viagens dá absurdo, porque as duas séries medem coisas diferentes |

O parcelado do MBA executivo embute cerca de **16%** sobre o à vista — se você for parcelar,
é um custo que a meta precisa carregar.

### Regra de insuficiência — o que faz a prioridade decidir algo

Sem isto, "as metas competem com a aposentadoria" seria só uma subtração num pote único.
Cada meta tem uma regra, padrão **adiar**:

- **adiar** — desliza mês a mês até o saldo cobrir, limitado ao teto de adiamento (padrão 60
  meses). Estourado o teto, a meta não acontece e entra no relatório.
- **reduzir** — faz a versão mais barata, pagando o **piso** (padrão 60% do custo), e não a
  carteira inteira. Se nem o piso cabe, a meta **não acontece** — esta regra não adia.
- **cancelar** — não acontece.

**O saldo nunca fica negativo.** Qualquer mês que tocaria zero fora da decumulação conta uma
insuficiência. Quando duas metas vencem no mesmo mês: essencial > importante > sonho,
desempate pela ordem de cadastro.

Os três cenários **podem divergir em quais metas acontecem**. No exemplo que vem na tela eles
não divergem (as cinco metas acontecem nos três; o que muda é até quando o dinheiro dura:
80, e além do horizonte nos outros dois). Quando divergirem, a nota embaixo do gráfico diz.

### Meta financiada

Entrada + custos de transação pagos à vista, e o saldo em **SAC** — a amortização dominante
no crédito imobiliário brasileiro ✅, não Price:

```
amortização = principal / n   (constante)
prestação_j = amortização + (principal − amortização × j) × juro_mensal
```

A série de prestações **só é escrita quando a entrada é efetivamente paga**: financiamento
não pode existir se a entrada nunca aconteceu. E se o prazo passar do seu horizonte, as
parcelas de fora **não somem do plano**: elas são somadas à parte, a meta não é dada por
quitada, e a lista diz quanto de prestação sobra depois do horizonte. (Sem isso, uma casa
financiada em 30 anos aos 68, com horizonte 80, escondia 49% da hipoteca e ainda aparecia
como "ok".) Durante a acumulação a prestação consome
capacidade de aporte; depois de parar de trabalhar, entra na linha de gasto.

**O imóvel não entra como patrimônio.** Esta ferramenta não compara comprar com alugar —
isso é um segundo motor (aluguel, valorização, custo de posse, patrimônio ilíquido) e está
na lista do que ela não modela.

---

## 5. Cascata de alocação (em vez de *funded ratio* por meta)

*Funded ratio* por meta é matematicamente indefinido quando há um pote único de poupança:
qualquer rateio dá o mesmo número para todas. A cascata resolve:

```
1. Recursos = patrimônio + PV(aportes futuros)        a UMA taxa: a do loop
2. Passivos ordenados: essencial → importante → sonho; dentro da camada, por data.
   A aposentadoria é um passivo essencial, não um caso à parte.
3. Em ordem: cada compromisso recebe min(PV, resto).
4. FR_total = Σ alocado / Σ PV        nunca a média dos FR
```

Invariantes testados: `0 ≤ FR ≤ 1` para todo compromisso; as somas fecham (teste 12).

Isso permite a comunicação honesta *"financiado até a casa; o casamento é o resíduo"* em vez
de "tudo 82%".

> **Taxa de desconto por camada: cortada de propósito.** Descontar meta essencial a 3,0%
> quando a NTN-B que a quita paga ~5,3% real líquido significa dizer que a meta custa hoje
> **+54,6% mais** que o título que a liquida, num horizonte de 20 anos. O erro de nível
> (2,3 p.p.) é maior que o spread entre camadas (1,5–2,0 p.p.), e a fonte era um blog
> atuarial com números nominais americanos. Uma taxa só, e a camada vira ordem de
> prioridade.

---

## 6. Linhas brasileiras

### INSS ⚠️

A ferramenta pede **o valor que o Meu INSS projeta**, não a regra. Ninguém consegue responder
"60% da média de todas as contribuições desde julho de 1994", e exibir essa fórmula como campo
produziria lixo com cara de precisão.

- **Teto:** R$ 8.475,55 ✅ — Portaria Interministerial MPS/MF nº 13, de 9/1/2026, reajuste de
  3,9% pelo INPC sobre os R$ 8.157,41 de 2025. O piso é R$ 1.621,00 ✅, igual ao salário mínimo
  (confirmado também na série 1619 do Banco Central). Os valores de 2027 saem em janeiro. Quem
  ganha acima do teto tem taxa de reposição muito menor — é o erro mais caro de quem tem renda
  média-alta, e por isso há um aviso fixo na tela.
- **Regras de transição:** quem já contribuía antes de 13/11/2019 **não cai na regra
  permanente 65/62**. Em 2026: idade progressiva 64 anos e 6 meses (homens) / 59 e 6
  (mulheres); pontos 103/93 ⚠️. O campo de idade de início aceita qualquer valor por isso.
- **Correção:** benefícios acima do piso são corrigidos pelo **INPC, não pelo IPCA** ⚠️. Daí
  o parâmetro de deriva real (padrão 0,0%).
- **IRPF sobre o benefício:** incide, e a primeira versão modelava isso errado. Não é "isento
  até R$ 5.000, 27,5% acima". A tabela da Receita Federal vigente desde jan/2026 ✅ tem quatro
  alíquotas com parcela a deduzir, desconto simplificado de R$ 607,20, **parcela isenta de
  proventos de R$ 1.903,98 para quem tem 65 anos ou mais** — que o modelo antigo ignorava — e a
  tabela de redução da Lei 15.270/2025, em que a redução **decresce linearmente** entre
  R$ 5.000 e R$ 7.350 em vez de desligar de uma vez.

  A implementação está conferida contra a própria Receita nos dois extremos: a R$ 5.000 de
  rendimento tributável o imposto calculado dá **R$ 312,89**, exatamente a redução que a tabela
  publica para zerar a conta; a R$ 7.350 a fórmula `978,62 − 0,133145 × 7.350` dá 0,004, zerando.

  O efeito prático é grande justamente na faixa de quem planeja: no teto do INSS, R$ 8.475,55
  com 65 anos, o IRPF é de **R$ 627,82**. O modelo de degrau cobrava R$ 955,78 — **52% a mais**,
  e no lugar errado da escala.
- **Haircut de reforma:** 0–100% do benefício projetado. Não é previsão; é cenário.

### Plano de saúde — 3 parâmetros, não 10 faixas ❓

As 10 faixas da RN 63/2003 e a restrição do STJ são definidas **em relação à primeira faixa
(0–18 anos)**, que você nunca pagou e não conhece. Pedir dez números produz falsa precisão.

Então, três parâmetros:

| Parâmetro | Padrão | Confiança |
|---|---|---|
| Mensalidade de hoje | — | você sabe ✅ |
| Fator por faixa (as nove anteriores) | **1,18×** | ✅ dado oficial (abaixo) |
| Salto na faixa dos 59 anos | **1,6×** | ✅ dado oficial (abaixo) |
| Inflação médica depois dos 60 | **2,0%** acima do IPCA | ⚠️ escolha, mas agora com três âncoras oficiais (abaixo) |

#### A inflação médica, decomposta pela própria ANS

A nota técnica do **IRPI 2026** (ANS e Ministério da Fazenda) ✅ publica a conta inteira, e ela
responde a pergunta que importa aqui — quanto do aumento do plano é **custo** e quanto é só a
pessoa **mudando de faixa etária**:

| Componente | Valor | O que é |
|---|---|---|
| **VDA** | 8,32% | Despesa assistencial média por beneficiário. **Inclui** a migração de faixa |
| **FGE** | 0,83% | Fator de ganhos de eficiência, descontado |
| **VFE** | 2,04% | **A migração de faixa etária**, descontada |
| **IVDA** | 5,34% | O que sobra: custo sem faixa etária e sem ineficiência |
| IPCA expurgado | 4,18% | O IPCA usado na fórmula |
| **IRPI** | **5,11%** | O teto autorizado para planos individuais, 2026/27 |

A definição do VFE, na letra da nota: *"descontar, do cálculo das despesas assistenciais, o
aumento de despesa decorrente da simples mudança de faixa etária do beneficiário"*. A conta
fecha: `(1,0832 / 1,0204) − 1 = 6,15%`, menos os 0,83 p.p. do FGE dá 5,32% ≈ IVDA; e
`0,8 × 5,34% + 0,2 × 4,18% = 5,108%` ≈ IRPI.

Daí saem três spreads reais, e **qual deles usar depende de como o modelo trata a idade**:

| Âncora | Spread real | Quando usar |
|---|---|---|
| VDA bruta / IPCA | **+3,9%** | Só se o modelo **não** tiver faixas etárias |
| IVDA / IPCA expurgado | **+1,1%** | Modelo com faixas etárias à parte — **é o caso daqui** |
| IRPI / IPCA expurgado | **+0,9%** | O máximo que um plano **individual** pode subir |

**Por isso o padrão caiu de 3,0% para 2,0%.** O motor já cobra os degraus de faixa etária até os
59 e só então liga a inflação médica, então empilhar os 3,9% brutos em cima dos degraus contaria
a migração de faixa duas vezes. O número honesto para esta estrutura é ~1,1%. Os 2,0% ficam
**acima** disso de propósito, e isso é juízo declarado, não dado: o teto do IRPI só protege plano
**individual**, e o coletivo por adesão — que é onde muita gente cai depois de sair da empresa —
não tem teto nem série pública ❓.

> O **VCMH/IESS**, que seria a série natural para isto, está **fechado atrás de paywall** desde
> julho/2025: o último valor público é **12,7%**, dos 12 meses até set/2023. A série pública
> (dez/2007 a set/2023) dá spread real médio de +8% a.a., mas é medida **sem estratificar por
> idade**, numa carteira de planos individuais em *run-off* que envelhece rápido — ou seja, ela
> também embute o efeito que aqui já está modelado à parte. Não serve de padrão para este motor.

#### As faixas etárias, calculadas no microdado da ANS

A versão anterior apoiava o salto dos 59 em **um** ponto de dado: uma autogestão paulista de
2008–2015, onde a mensalidade ia de R$ 3.988 para R$ 8.036 — pouco mais que o dobro, daí o padrão
de 2,0×. Era o que havia sem acesso à rede.

Com a rede liberada deu para ir à fonte: o **Painel de Precificação** da ANS, no Portal de Dados
Abertos ✅, publica o Valor Comercial da Mensalidade (VCM) de **cada nota técnica registrada na
agência**, por faixa etária e por mês. São 2,57 GB, série de dez/2013 a jun/2026. A razão entre
faixas foi calculada **dentro de cada nota técnica** — nunca entre produtos diferentes, o que
misturaria composição de carteira com preço:

| Degrau | Mediana | | Degrau | Mediana |
|---|---|---|---|---|
| 0-18 → 19-23 | +20,4% | | 39-43 → 44-48 | +21,8% |
| 19-23 → 24-28 | +19,0% | | 44-48 → 49-53 | +17,6% |
| 24-28 → 29-33 | +14,5% | | 49-53 → 54-58 | +24,5% |
| 29-33 → 34-38 | +9,1% | | **54-58 → 59+** | **+59,9%** |
| 34-38 → 39-43 | +15,0% | | **produto dos nove** | **5,869×** |

`n = 35.651` notas técnicas ativas em jun/2026. Para o degrau dos 59: média +52,7%, p10 +25,0%,
p25 +37,7%, p75 +68,4%, p90 +75,0%.

**Isto mudou dois padrões:**

- **Salto dos 59: 2,0× → 1,6×.** A mediana real é +59,9%, não +100%. De quebra, derruba também o
  número de **+43,6%** que circula na imprensa: ele vem do Painel de **2015**, e subestima o salto
  em 17 pontos.
- **Fator por faixa: 1,15× → 1,18×.** O produto dos oito degraus até os 58 é 3,670×, cuja média
  geométrica dá **+17,65%** por faixa.

**O teto do campo (2,45×) é derivado da lei, não escolhido.** A norma não limita degrau nenhum
isoladamente; limita dois acumulados. Chamando `A` a variação acumulada da 1ª à 7ª faixa e `B` a
da 7ª à 10ª: `A · B ≤ 6` (última faixa no máximo 6× a primeira) e `B ≤ A` (a segunda metade não
pode variar mais que a primeira). Das duas sai `B² ≤ A · B ≤ 6`, logo **`B ≤ √6 ≈ 2,4495`** — e
esse é o máximo matematicamente possível para o salto dos 59 isolado, com os degraus de 49 e 54
zerados. Com os degraus típicos, o máximo legal cai para +67,3%.

E o mercado opera **colado** nesse limite: a razão mediana entre a 10ª e a 1ª faixa é **5,990×**
contra um teto de 6×, com 69,6% das notas em 5,9 ou mais; e o p90 da acumulada 7ª→10ª é **2,449**,
que é exatamente √6. Ou seja, o inciso II é o que de fato desenha as tabelas brasileiras.

> **Norma vigente:** as faixas estão na **RN ANS nº 563, de 15/12/2022**, em vigor desde
> 01/02/2023 — o próprio dicionário de dados da ANS ✅ registra que "as faixas etárias da NTRP
> seguem o determinado pelo Art. 2º da Resolução Normativa ANS Nº 563". A **RN 63/2003**, citada
> na versão anterior deste documento, rege apenas os contratos de 01/01/2004 a 31/01/2023; a RN 563
> manteve as mesmas dez faixas e os mesmos dois limites. Depois dos 59 não há mais degrau por
> idade: **Estatuto da Pessoa Idosa** (Lei 10.741/2003, renomeada pela Lei 14.423/2022), art. 15, §3º.
> O texto literal da RN 563 ❓ não foi lido — o portal de legislação da ANS devolve 403 a qualquer
> cliente que não seja navegador; o conteúdo vem do dicionário de dados da própria agência.

#### Efeito das três mudanças no exemplo da tela

| Mudança | Sobra ao fim | Taxa de retirada |
|---|---|---|
| Antes | R$ 149 mil | 4,69% |
| Inflação médica 3,0% → 2,0% | R$ 187 mil | 4,60% |
| Faixas 1,15×/2,0× → 1,18×/1,6× | **R$ 209 mil** | **4,38%** |

As três empurram para o mesmo lado, e vale dizer por quê sem rodeios: **a versão anterior era
pessimista no plano de saúde**, porque empilhava um salto de faixa acima do mercado com uma
inflação médica que já continha o efeito da própria mudança de faixa.

Regra estrutural: até os 59 o custo sobe por degraus de faixa etária (RN 63) ✅; **a partir
dos 60 o reajuste por idade é proibido** (Estatuto do Idoso) ✅ e sobra a inflação médica.
A inflação médica no motor é aplicada **só a partir dos 60** — aplicá-la desde hoje *e* os
degraus é contar o mesmo repasse duas vezes, e inflava a mensalidade em 4,6× até os 65.

### Gasto em duas linhas ✅

Blanchett mede queda real de cerca de **1% ao ano** no consumo de aposentados. Aplicar isso ao
gasto **total** cancela a linha de saúde:

```
0,8 × 0,99^30 + 0,2 × 1,03^30 = 1,077   →  o gasto real SOBE 7,7%, não cai 26%
```

Por isso são linhas separadas, e a queda **nunca** toca a saúde. A réplica de 2026 que diz que
a curva em "sorriso" não se distingue estatisticamente de uma queda linear é **preprint não
revisado** ⚠️ — a ferramenta usa a reta, que é a hipótese mais simples compatível com os dois.

### Reserva de emergência ✅

Carteira separada, com retorno próprio (padrão 0,8% real), **fora do cálculo de renda
sustentável**, consumida antes da carteira no teste de interrupção de renda. Somar a reserva
à "aplicação inicial" e fazê-la render 4% real superestima o patrimônio e torna o teste de
estresse uma mentira.

### FGTS ✅

Campo de saldo, rendendo perto de **0% real** (3% + TR, com piso de IPCA desde a decisão do
STF na ADI 5090 ✅). **Nunca somado à carteira**, e nunca usado para pagar meta nenhuma: a
tela calcula e mostra, abaixo do campo, quanto esse mesmo saldo valeria na sua carteira até a
aposentadoria e qual é a diferença. No exemplo: R$ 40 mil viram R$ 175 mil na carteira em 30
anos a 5,04% reais, contra R$ 40 mil de poder de compra no FGTS — **R$ 135 mil** de custo de
oportunidade.

### 13º e férias ✅

Aporte extra em dezembro, levando o ano de 12 para cerca de 13 aportes.

### Transição de taxa ⚠️

Acumulação → decumulação com queda de 0,5 p.p., interpolada linearmente nos **60 meses
anteriores** à aposentadoria. Sem a rampa, adiar a aposentadoria em um mês derrubaria a taxa
de uma vez e o controle de idade responderia de forma não-monotônica (teste 15 verifica que
não há degrau).

A justificativa é **risco de sequência e de reinvestimento**, não a inclinação da curva: a
curva real brasileira não é inclinada para cima no trecho que importa: o vértice 2029 paga
7,05% e a ponta longa paga 7,18%, com o pico de 7,47% no meio (2032/2035).

### Guardrails em reais ✅

Guyton-Klinger, gatilho de ±20% na taxa de retirada, ajuste de ±10% no gasto — expressos em
reais, não em probabilidade:

```
saque anual  = (gasto do 1º ano − INSS líquido − ... ) × 12     o que sai da CARTEIRA
taxa inicial = saque anual / patrimônio LÍQUIDO na aposentadoria
corte    em:  saque anual / (taxa inicial × 1,2)
aumento  em:  saque anual / (taxa inicial × 0,8)
```

Os dois denominadores importam. Usar o gasto **bruto** em vez do saque inflava a taxa em 78%
no caso-base (6,41% em vez de 4,63%), porque o INSS paga parte do gasto e não é retirada; e
usar o patrimônio bruto ignora o imposto diferido, que não é seu para gastar.

Com guarda de sanidade: taxa inicial fora de 0,5%–15% devolve nada em vez de "corte aos
203,67%". Probabilidade isolada não orienta ação; duas linhas em reais orientam.

---

## 7. Esgotamento: numérico, nunca fórmula fechada

Com metas, INSS, degraus de saúde, prestações e declínio de gasto, o saque **não é constante**
e não existe forma fechada. O loop é a autoridade: primeiro mês com saldo ≤ 0, **interpolado
linearmente dentro do mês** — o saldo não chega a zero no dia 1º. A tela arredonda para baixo
e mostra o ano.

Três estados na tela, nunca um corte binário:

- **esgota aos X**
- **não esgota até os N**
- **sustentável indefinidamente** — e só quando a retirada cabe no rendimento em **todos os
  meses do último ano** *e* a mesma simulação estendida por mais 30 anos continua sem esgotar.
  A janela de um ano sozinha não basta: com inflação médica de 6% real acima do IPCA, um plano
  passava no último ano antes dos 95 e esgotava aos 116. A R$ 1 milhão e 4%, saques de
  R$ 3.274 e R$ 3.300 por mês — 0,8% de diferença — dão "não esgota" e "esgota em 123 anos".
  O rótulo precisa de zona-tampão.

---

## 8. Dois modos e três inversores

A renda sustentável e o ponto de esgotamento são **mutuamente exclusivos**: um trata o gasto
como saída, o outro como entrada. Daí o par de botões, em vez de mostrar os dois.

A frase de déficit ("faltam 27 anos — investir R$ 2.145 a mais por mês, ou trabalhar até os
79,6") sai de três inversores por **bissecção sobre o próprio motor**, 60 iterações, tolerância
de R$ 0,50 ou meio mês. Guarda obrigatória: se os extremos têm o mesmo sinal, não há raiz na
faixa e a função devolve sentinela em vez de um número inventado — e a frase muda.

Custo medido no Chromium: **~0,4 ms por simulação**, 5 ms para o recálculo inteiro (5
simulações), 11 ms no modo "quanto dá para gastar" (33 simulações, com a varredura e a
bissecção). O orçamento de um frame é 16,7 ms, então **o cálculo principal não tem debounce**:
você arrasta o controle e o número acompanha. O único passe adiado em 160 ms é o custo de
oportunidade por meta, que roda uma simulação extra por meta.

**O inversor do gasto varre antes de bisseccionar.** `saldoFinal` **não é monotônico** em
relação ao gasto quando há meta com regra *adiar* ou *reduzir*: gastar mais pode deixar mais
dinheiro, porque a meta deixa de ser paga. Uma bissecção ingênua devolve a primeira troca de
sinal, que não é o maior gasto sustentável — em casos construídos, 20% a 60% abaixo dele. A
função varre 48 pontos e bissecciona na **última** troca de sinal. E quando a resposta só
fecha porque alguma meta foi abandonada, o próprio card-herói diz isso, em vez de deixar o
usuário descobrir na lista lá embaixo.

---

## 9. Taxa real líquida efetiva

Não é input e não é a cascata: é **saída da simulação**. O motor roda duas vezes, com e sem
imposto, e devolve a taxa equivalente que produziria o mesmo patrimônio líquido sem imposto
nenhum:

```
razão = patrimônio líquido com IR / patrimônio bruto sem IR
taxa efetiva = (1 + r_acumulação) × razão^(1/anos) − 1
```

É este número que aparece no resumo das premissas, e a distância dele para a taxa de projeto
é o preço do imposto no **seu** horizonte, não numa tabela genérica.

---

## 10. Forense contra a referência — refeita com o código dela na mão

**Esta seção estava errada na primeira versão.** Eu a escrevi sem acesso de rede, deduzindo o
motor da referência a partir de um screenshot, e concluí três coisas que o código dela desmente:
que ela usava `r/12`, que errava ~9% para cima, e que não havia replicação possível. Baixei o
bundle (`app.min.js`) e li o motor. O que segue é o que ele faz.

### O motor da referência, transcrito

```js
// taxa real anual
X = ({rentabilidadeAnual: n, inflacaoAnual: o, aliquotaIr: i}) =>
      (1 + n*(1 - i)) / (1 + o) - 1;

// taxa mensal
f = Math.pow(1 + X, 1/12) - 1;

// acumulação: aporte no fim do mês, reajuste a cada 12 meses
for (S = 1; S <= meses; S++) { h = Math.max(0, h + h*f) + aporte; }
```

Duas coisas que eu atribuí a ela e são falsas: **ela usa `(1+r)^(1/12)−1`**, a convenção
correta, e **usa Fisher por divisão**, não subtração. Nesses dois pontos ela está certa.

### A replicação existe, e fecha ao centavo

Invertendo o motor dela para os valores da tela (37 anos, R$ 50.000, R$ 799/mês, parar aos 65),
a taxa real implícita é **exatamente 3,5000% a.a.** e o patrimônio sai em **R$ 581.918,76** — o
número exibido, ao centavo. Não há mistério e não falta aporte nenhum: a tela foi gerada com
3,5% reais.

### Onde ela realmente erra

Na linha `(1 + n·(1−i))`: o imposto entra como **corte anual sobre o retorno nominal inteiro**,
cobrado todo ano, inclusive sobre ganho que ninguém realizou. É a premissa que este projeto
existe para contestar — e agora dá para medir o tamanho dela, com as mesmas entradas e o mesmo
par (nominal 10,21%, IPCA 5,0%) que reproduz a tela:

| | Patrimônio aos 65 | vs. a referência |
|---|---|---|
| **Referência** (IR de 15% a.a. sobre o nominal) | R$ 582.271,87 | — |
| Este motor — fundo com **come-cotas** semestral, líquido | R$ 579.064,05 | **−0,6%** |
| Este motor — **Tesouro IPCA+ carregado**, líquido do IR diferido | **R$ 672.617,11** | **+15,5%** |
| Este motor — **LCI/LCA isenta** | R$ 763.178,17 | +31,1% |

A conclusão é mais interessante do que a que eu tinha escrito: **o modelo da referência é uma
boa aproximação de um fundo com come-cotas — erra 0,6% — e subestima em 15,5% quem compra
Tesouro IPCA+ e carrega até o vencimento.** Os R$ 90 mil de diferença são o valor do
diferimento: 28 anos compondo sobre o retorno cheio, com o imposto pago só no fim.

Ela também não cobra IR nenhum na decumulação — coerente, já que descontou todo ano — e não
tem metas, INSS nem plano de saúde. O horizonte dela é fixo em 100 anos.

O R$ 581.918,76 a R$ 5.000/mês reais dura 155 meses, o que leva aos **77,92** anos; a tela diz
77, arredondando para baixo, como esta aqui também faz.

### O que fica de lição

Não é que a referência use convenções erradas de capitalização — não usa. É que **o tratamento
do imposto é uma premissa escondida que vale 15% do patrimônio**, e ela não aparece em lugar
nenhum da tela: você digita uma alíquota e não há como saber que ela será cobrada todo ano
sobre ganho não realizado. É por isso que aqui a cascata do retorno é visível e o IR é cobrado
na realização.

E fica uma lição sobre esta ferramenta: a primeira versão desta seção foi escrita por dedução,
com confiança alta e três afirmações falsas. Dedução sobre caixa-preta não é fonte. Está aqui
com o erro à mostra em vez de apagado.

---

## 11. Taxa de retirada segura — por que não há "regra dos 4%" aqui

Resumo do que a pesquisa encontrou, e por que a ferramenta não embute nenhum número:

- Bengen (1994) encontrou SAFEMAX de **4,0%**, depois revisado para **4,5%** com mais classes
  de ativos ⚠️. O Trinity Study é **outro estudo**, com método diferente — tratá-los como
  sinônimos é erro corrente.
- Pfau testou 17 países: 4% foi seguro em **apenas 4 deles**. No Japão, ~0,25% ⚠️.
- Morningstar publicou **3,9%** em dezembro de 2025 ⚠️.
- O múltiplo "25×" é `1/4%` e só vale em **perpetuidade**. Para horizonte finito:
  `SWR(N,r) = r / (1 − (1+r)^−N)`.

Nenhum desses números é americano por acaso: todos vêm de séries de um mercado que teve o
melhor século de ações da história. A ferramenta não oferece "a regra dos 4%" — ela roda o
seu caso mês a mês, com o seu imposto, as suas metas e o seu plano de saúde, e mostra os
guardrails em reais.

---

## 12. Longevidade ✅

Agora direto da fonte: **Tábuas Completas de Mortalidade do IBGE, ano de referência 2024**
(arquivos oficiais `homens.xlsx`, `mulheres.xlsx`, `ambos_os_sexos.xlsx`). O que elas dizem
para quem chega aos 65:

| | Expectativa aos 65 | Vive em média até | Mediana | Vivos aos 85 |
|---|---|---|---|---|
| Homens | +17,2 anos | 82,2 | 82,5 | 39,9% |
| Mulheres | +20,1 anos | 85,1 | 85,6 | 52,7% |
| Ambos | +18,8 anos | 83,8 | 84,2 | 46,8% |

Dois fatos que a média esconde e que decidem o horizonte:

1. **A mediana é maior que a média** (82,5 contra 82,2 nos homens): planejar pela expectativa
   de vida deixa mais da metade das pessoas descoberta.
2. **A tábua do IBGE termina aos 90, e ainda há gente viva lá.** Dos homens que chegam aos 65,
   **20,5%** estão vivos aos 90; das mulheres, **34,5%** ainda estão vivas aos 89, onde a tábua
   delas acaba. Um em cada cinco homens e uma em cada três mulheres passa do fim da tábua.

Por isso o horizonte padrão de 95 continua sendo **escolha de margem, não derivação** — mas
agora é uma escolha com tamanho conhecido: cobre uma cauda que o IBGE nem chega a tabular.

A BR-EMS 2021 (população **segurada**, que vive mais que a geral) dá +20,5 homens / +24,5
mulheres ⚠️, de fonte secundária. Fica aqui como contraste: quem tem plano de previdência e
plano de saúde está mais perto dela do que da tábua geral — ou seja, o horizonte de 95 é ainda
menos exagerado do que a tábua do IBGE sugere.

A ferramenta **não modela** longevidade acima do horizonte escolhido, cuidado de longa duração
(não há custo mensal brasileiro publicado ❓), viuvez, declínio cognitivo, apoio a familiares,
ITCMD ou sucessão. O painel "o que este simulador não modela" está na tela, não só aqui.

---

## 13. PGBL e VGBL — tabela estática, de propósito

Comparador de produto é outro projeto: a dedução de 12% exige renda tributável que a
ferramenta não coleta, e o resultado depende de restituição reinvestida ou não, do regime
regressivo e do prazo. Os múltiplos de conversão em renda vitalícia levantados na pesquisa,
para referência ⚠️:

| Conversão | Múltiplo |
|---|---|
| Renda vitalícia simples | 21,66× |
| Renda vitalícia com reversão | 15,80× |
| Renda por prazo certo | 15,70× |

Taxa de administração média da previdência aberta: **1,2%** ⚠️ — em 30 anos, cerca de 19% do
patrimônio final. É por isso que taxa de administração é campo separado da custódia.

---

## 14. Autotestes

`?teste=1` renderiza um painel de aprovado/reprovado — não `console.log`, que ninguém abre.
São **20** casos.
O rodapé mostra o placar permanentemente, e ele é calculado rodando os testes de verdade a
cada carregamento.

| # | Caso | O que prova |
|---|---|---|
| 1–3 | Loop × fórmula fechada **mensal**, com aporte crescendo a 0%, 2% e 5,04% | Erro relativo < 1e-9. A fórmula **anual** falharia por construção (−1,79% e −2,67%): é anuidade anual contra loop mensal |
| 4 | Decumulação zera exatamente no horizonte | Identidade de anuidade, saldo final R$ 0,00 |
| 5 | Retorno 0% = soma simples | R$ 22.000,00 exatos |
| 6 | Aporte 0 = juros compostos puros | |
| 7 | Patrimônio inicial 0 | Não quebra |
| 8 | Perpetuidade | Não esgota; o inversor devolve número ou sentinela, sem divisão por zero nem laço infinito |
| 9 | Aposentadoria = idade atual | Sem NaN |
| 10 | Horizonte < aposentadoria | É **coagido**, não vira NaN |
| 11 | Meta impagável | Insuficiência dispara e o saldo **nunca** fica negativo |
| 12 | Cascata | `0 ≤ FR ≤ 1` **e `alocado + sobra = recursos`**. A versão anterior deste teste comparava `somaAlocado` consigo mesmo e passava com qualquer código de alocação |
| 13 | Come-cotas < título direto ≤ isento | Com o custo medido nos seus parâmetros |
| 14 | Import de JSON | 6 formatos malformados recusados, válido aceito |
| 15 | Monotonicidade na idade de aposentadoria | 181 passos mensais, zero degraus — a rampa de transição funciona |
| 16 | **Come-cotas cai em maio e novembro** | Roda os 12 meses de partida. Detecta o imposto pelo comportamento da série de saldo — sem aporte nem gasto, o mês que cresce menos é o mês em que o imposto saiu — e compara com um oráculo escrito à mão a partir do calendário. Não espelha a fórmula do motor |
| 17 | **IRPF bate com a Receita** | A R$ 5.000 o imposto é R$ 312,89 e a redução publicada é exatamente R$ 312,89; a R$ 7.350 a redução zerou; no teto do INSS aos 65 o imposto é R$ 627,82 |
| 18 | **A transição do IRPF é contínua** | Varre R$ 4.900–7.500 de R$ 10 em R$ 10 e exige que nenhum passo salte mais que R$ 5. Um modelo de degrau saltaria R$ 1.375 |
| 19 | O script roda em modo estrito | `this === undefined` num chamado simples |
| 20 | Declínio do gasto não cancela a saúde | As duas linhas são independentes |

---

## 15. Privacidade

O arquivo versionado neste repositório contém **apenas valores de exemplo**, todos num único
bloco `const EXEMPLO = {...}` — números redondos de demonstração, de ninguém.

Os seus números ficam:

1. No **JSON que você exporta** — a persistência canônica, e a única cópia de confiança.
2. Opcionalmente no `localStorage` do navegador, sob a chave `simap:v1:perfil`, e **só se você
   clicar em "Salvar neste navegador"**. Nada é salvo automaticamente.

Dois riscos reais, declarados na própria tela:

- Em contexto de artifact o acesso ao armazenamento pode lançar `SecurityError`. Todo acesso
  está em `try/catch` com sonda no boot; a página não quebra, só avisa.
- Em `file://` o Chrome **compartilha armazenamento entre todas as páginas locais** —
  qualquer outro HTML aberto do disco conseguiria ler a chave. A página detecta o protocolo
  e recomenda exportar em vez de salvar.

O import é validado contra o schema do `EXEMPLO`: tipo errado reprova, campo desconhecido é
descartado, camada ou tipo de meta fora do vocabulário reprova, mais de 12 metas reprova.

Não há rede: nenhuma requisição, nenhuma fonte externa, nenhum analytics. O arquivo funciona
offline, de dentro de um zip, sem build.
