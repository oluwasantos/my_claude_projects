# Metodologia

Cada premissa, com a fórmula, a fonte e a confiança. É esta página que separa a ferramenta
de uma calculadora que mostra um número e esconde de onde ele veio.

Legenda de confiança: ✅ confirmado · ⚠️ estimativa · ❓ não achei fonte

> **Limitação declarada antes de tudo.** A rede do ambiente em que isto foi construído bloqueou
> quase todas as fontes primárias — `bcb.gov.br`, `ibge.gov.br`, `gov.br/receitafederal`,
> `investnews.com.br`, `w3.org`, `kitces.com`, `soa.org` não resolveram. A pesquisa veio de
> resumos de busca e de fontes secundárias. Onde isso importa, o item está marcado ⚠️ ou ❓.
> O relatório completo, com ~200 citações, está em [`pesquisa.md`](pesquisa.md).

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
`r/12` e, no mesmo caso, projeta **10,1% a mais** que a convenção correta — ou, do outro lado
da razão, a conta correta dá **9,2% menos** que a dela (seção 10). É o mesmo fato em duas
bases; a seção 10 mostra as duas, porque confundi-las é exatamente o erro que esta
ferramenta critica.

Deflação pela relação de Fisher, nunca subtração:

```
r_real = (1 + r_nominal) / (1 + IPCA) − 1       ✅
```

Com nominal 11,86% e IPCA 4,5%, Fisher dá 7,04% e a subtração dá 7,36% — 0,32 p.p. que em
30 anos viram cerca de 9% de patrimônio.

---

## 2. A cascata do retorno — o retorno líquido é **saída**, não entrada

Esta é a decisão estrutural da ferramenta. A maioria das calculadoras pede "qual é o seu
retorno real líquido?" — o que transforma a parte difícil do problema num palpite do usuário
e deixa o controle de inflação sem efeito nenhum sobre o resultado.

Aqui os inputs primários são:

| # | Input | Padrão | Procedência |
|---|---|---|---|
| 1 | IPCA esperado | 4,50% | Teto da meta contínua do BC ✅. Realizado 12m em nov/2026: 4,82% ⚠️ (fonte secundária) |
| 2 | Juro real contratado (IPCA + X) | 7,25% | NTN-B 2055, leilão de 1/dez/2026 ⚠️ |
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

- O juro real brasileiro está em terreno contracionista e a curva real está **invertida**
  (2029 a 7,20%, 2055 a 7,25% ⚠️): o mercado precifica queda.
- Travar IPCA+7,25% por 30 anos exige comprar título longo **e carregar até o vencimento**.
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
| Fundo com come-cotas | **15% por evento**, a cada seis meses ✅. Na vida real os eventos são o último dia útil de maio e de novembro; o motor usa a cadência semestral a partir do mês de início, sem calendário |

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
| Saúde | +3 p.p. | ❓ sem série recente de VCMH |
| Imóvel | 0 p.p. | ⚠️ o INCC e o IGMI-R divergem; a ferramenta não escolhe por você |

**Não há benchmark brasileiro confiável de custo de meta.** Por isso os atalhos (Viagem,
Carro, Casa, MBA, Casamento) abrem a folha com o valor **em branco**: inventar um número
redondo seria fabricar dado.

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

- **Teto:** R$ 8.475,55 em 2026 ⚠️ (dez/2026; os valores de 2027 saem em janeiro). Quem ganha
  acima do teto tem taxa de reposição muito menor — é o erro mais caro de quem tem renda
  média-alta, e por isso há um aviso fixo na tela.
- **Regras de transição:** quem já contribuía antes de 13/11/2019 **não cai na regra
  permanente 65/62**. Em 2026: idade progressiva 64 anos e 6 meses (homens) / 59 e 6
  (mulheres); pontos 103/93 ⚠️. O campo de idade de início aceita qualquer valor por isso.
- **Correção:** benefícios acima do piso são corrigidos pelo **INPC, não pelo IPCA** ⚠️. Daí
  o parâmetro de deriva real (padrão 0,0%).
- **IRPF sobre o benefício:** incide. No teto cai na faixa de 27,5% ✅. A isenção até
  R$ 5.000/mês da Lei 15.270/2025 ⚠️ está num campo editável, com data-stamp, porque para um
  alvo de renda de R$ 5.000 ela é justamente determinante.
- **Haircut de reforma:** 0–100% do benefício projetado. Não é previsão; é cenário.

### Plano de saúde — 3 parâmetros, não 10 faixas ❓

As 10 faixas da RN 63/2003 e a restrição do STJ são definidas **em relação à primeira faixa
(0–18 anos)**, que você nunca pagou e não conhece. E não existe média nacional por faixa
publicada para 2026. Pedir dez números que ninguém tem produz falsa precisão.

Então, três parâmetros:

| Parâmetro | Padrão | Confiança |
|---|---|---|
| Mensalidade de hoje | — | você sabe ✅ |
| Salto na faixa dos 59 anos | 2,0× | ❓ O **único** ponto de dado localizado é de uma autogestão paulista (2008–2015): de R$ 3.988 para R$ 8.036, pouco mais que o dobro. Não há média nacional |
| Inflação médica depois dos 60 | 3,0% acima do IPCA | ❓ não encontrei série oficial recente de VCMH |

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
curva real brasileira está invertida hoje, prazos curtos rendem *mais*.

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

## 10. Forense contra a referência (não é teste de regressão)

O simulador que motivou este projeto exibe, para idade 37, aplicação inicial R$ 50.000,
aporte R$ 799, aposentadoria aos 65 e gasto de R$ 5.000:

> *"você terá acumulado R$ 581.918,76, suficientes para uma renda mensal de R$ 5.000,00 até
> você chegar aos 77."*

Tentei reproduzir. Resultados, com IPCA 5%:

| Convenção | Patrimônio aos 65 |
|---|---|
| Juro real efetivo (o que esta ferramenta faz) | R$ 734.959,51 |
| Nominal efetivo, deflacionado no fim | R$ 526.977,11 |
| **Nominal com `r/12`, deflacionado por 1,05²⁸** | **R$ 580.438,21** |

A terceira linha fica 0,25% abaixo do número exibido; o valor exato exigiria aporte de
**R$ 802,17**, não R$ 799. Ou seja: **a replicação não existe** — por isso isto é forense e
não teste. Mas a convenção é identificável, e sob juro efetivo correto o mesmo caso dá
**9,2% menos**.

O R$ 581.918,76 a R$ 5.000/mês reais dura 155 meses, o que leva aos **77,92** anos; a tela
diz 77. Esse arredondamento é o único ponto em que as duas ferramentas concordam.

Este delta — 9,2% para baixo, 10,1% olhando da referência para cá — é o argumento da
ferramenta inteira. Duas calculadoras com os mesmos dados
divergem em até 85%, e a diferença quase sempre está em premissas que ninguém mostra.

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

## 12. Longevidade ⚠️

| Fonte | Expectativa aos 65 |
|---|---|
| IBGE (população geral) | +18,9 anos ⚠️ |
| BR-EMS 2021 (população segurada) | +20,5 homens / +24,5 mulheres ⚠️ |

BR-EMS aos 65 leva a **85,5 anos**, então o horizonte de 95 que vem como padrão é **escolha
de margem, não derivação** — metade das pessoas vive mais que a média, e o custo de errar
para baixo é não ter dinheiro aos 90. O campo é editável e a ajuda diz exatamente isto.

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
São **17** casos.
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
| 16 | O script roda em modo estrito | `this === undefined` num chamado simples |
| 17 | Declínio do gasto não cancela a saúde | As duas linhas são independentes |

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
