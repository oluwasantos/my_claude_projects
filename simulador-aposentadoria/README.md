# Simulador de aposentadoria e metas de vida

Um arquivo HTML, sem build, sem dependência, sem rede. Abre no navegador e funciona.

Projeta patrimônio e renda **em reais de hoje**, com imposto de renda cobrado onde ele é
cobrado de verdade — na realização — e com **as metas da vida na mesma linha do tempo da
aposentadoria**: a viagem, o carro, a casa, o MBA, o casamento competem com a aposentadoria
pelo mesmo dinheiro, e a ferramenta mostra qual delas é adiada quando não dá.

```
simulador-aposentadoria/
├── index.html        a ferramenta inteira (~118 KB)
├── METODOLOGIA.md    cada premissa com fórmula, fonte e confiança ✅/⚠️/❓
├── pesquisa.md       o relatório da pesquisa de base (~17 mil palavras, ~200 citações)
└── README.md         este arquivo
```

## Como usar

Abra `index.html`. Os valores que aparecem são **de exemplo** — troque pelos seus.

- **Até quando dura** (padrão): você diz quanto quer gastar por mês, ela diz até que idade o
  dinheiro dura.
- **Quanto dá para gastar**: você diz até que idade quer que dure, ela diz quanto cabe por mês.

Quando o plano não fecha, o card não para no número ruim: mostra **o menor ajuste que fecha a
conta** — quanto a mais por mês, ou até que idade trabalhar, ou quanto a menos de lazer.

### Seus dados

Nada é salvo automaticamente e nada sai do navegador.

- **Exportar JSON** é a persistência de verdade. Guarde o arquivo.
- **Salvar neste navegador** usa `localStorage`, só se você clicar, e pode ser apagado pelo
  navegador a qualquer momento.
- Se você abriu o arquivo direto do disco (`file://`), a página avisa: nesse modo o Chrome
  compartilha armazenamento entre páginas locais. Prefira exportar.

O arquivo versionado aqui tem **apenas valores de exemplo**, num único bloco `const EXEMPLO`.
Nenhum número financeiro de ninguém entra no repositório.

### Autotestes

`index.html?teste=1` roda 20 casos e mostra aprovado/reprovado na tela. O rodapé exibe o
placar em toda visita — ele não é um texto fixo, é o resultado de rodar os testes no
carregamento.

## O que ela faz que as calculadoras comuns não fazem

| | Aqui |
|---|---|
| Inflação | Tudo em reais de hoje; Fisher, nunca subtração; `(1+r)^(1/12)`, nunca `r/12` |
| Retorno líquido | É **saída**, não input. Você informa IPCA, juro real contratado, custódia, taxa de administração e prêmio de prudência — a cascata mostra a conta |
| Imposto | Cobrado na **realização**: come-cotas semestral, saque da aposentadoria, saque para pagar meta, prestação que excede o aporte. Todo caminho que tira dinheiro da carteira passa pela mesma função; não sobra nenhum sem imposto |
| Imposto na aposentadoria | Existe. O saque bruto precisa ser ~12% maior que o gasto desejado |
| Patrimônio exibido | **Líquido**, com o imposto diferido descontado |
| Metas de vida | Na mesma linha do tempo, com regra do que acontece quando falta dinheiro: adiar, reduzir ou desistir |
| Prioridade | Essencial > importante > sonho decide de verdade quem passa na frente |
| Brasil | INSS com aviso de teto e regras de transição, IRPF sobre o benefício, plano de saúde por faixa etária da RN 63, FGTS fora da carteira com o custo de oportunidade calculado, 13º, reserva de emergência separada |
| Cenários | Três premissas, ditas como três premissas — **não** um intervalo de confiança |
| Guardrails | Em reais: "corte 10% se cair abaixo de X". A taxa de retirada é sobre o que sai da **carteira**, líquido do INSS, e sobre o patrimônio **líquido** |
| Premissas | Todas abertas, editáveis, com a procedência escrita ao lado |

## O que ela **não** faz

Está na tela, não só aqui: longevidade acima do horizonte escolhido, cuidado de longa duração,
viuvez, declínio cognitivo, apoio a familiares, ITCMD e sucessão, mudança de regime tributário,
preço de apólice de seguro, marcação a mercado, e **comprar versus alugar** — um imóvel entra
como gasto (entrada + prestação SAC), nunca como patrimônio.

Sem Monte Carlo nesta versão. O risco de sequência entra pelo teste de estresse de queda de
30% nos três primeiros anos de saque, que é a camada barata e obrigatória.

**Isto não é recomendação de investimento.** Serve para direção, não para precisão.

## Confiança dos dados

Todo número de contexto está marcado em `METODOLOGIA.md` com ✅ confirmado, ⚠️ estimativa ou
❓ não achei fonte. O que mais pesa e está em ⚠️/❓:

- Juro real contratado de 7,18% — Tesouro IPCA+ 2055, taxa de compra de 21/dez/2026, arquivo
  oficial do Tesouro Transparente ✅. A curva está **corcunda**, não invertida: 2029 a 7,05%,
  pico em 2032/2035 a 7,47%, ponta longa de volta a 7,18%
- Parar antes do planejado: agora é **dado brasileiro** ✅. Quem se aposenta por invalidez para
  em média aos **53,56 anos**, contra **61,81** de quem se aposenta por idade — 8 anos antes, 10
  no urbano (INSS, concessões de 2024). O número do EBRI que estava aqui **saiu**: os "76% por
  motivo fora do controle" não existem na fonte, são a soma de duas respostas que se sobrepõem
- Teto do INSS R$ 8.475,55 — dez/2026; os valores de 2027 saem em janeiro ⚠️
- Isenção de IRPF de R$ 5.000/mês — Lei 15.270/2025 ⚠️
- Salto do plano de saúde na faixa dos 59 anos — agora ✅: **+59,9%** de mediana, calculado nas
  35.651 notas técnicas ativas do Painel de Precificação da ANS (jun/2026). O padrão caiu de
  2,0× para 1,6×, e o campo trava em 2,45×, que é o máximo que a lei permite
- Inflação médica do plano **coletivo** — continua ❓, e a busca foi feita: o VCMH/IESS, que seria
  a série natural, está atrás de paywall desde jul/2025 (último valor público: 12,7%, até set/2023).
  A ANS limita só o individual (5,11% em 2026 ✅, cerca de 0,9% real). O padrão caiu de 3,0% para
  **2,0%**: os 3,9% brutos da ANS embutem a mudança de faixa etária, que aqui já é cobrada à parte
- Custo das metas — **não há benchmark brasileiro confiável**, por isso os atalhos abrem com o
  valor em branco ❓

As fontes primárias foram conferidas em 22/dez/2026, depois que a rede do ambiente foi
liberada: Banco Central (IPCA e Focus), Tesouro Transparente (curva real), Receita Federal
(IRPF), IBGE (tábua de mortalidade 2024), ANS (reajuste) e a Portaria MPS/MF nº 13 (teto do
INSS). A tabela com cada valor e a data de leitura está no topo do `METODOLOGIA.md`. O que
sobrou sem fonte está marcado ❓ e é o que você deve conferir antes de decidir algo grande.

## Estado

Versão 1, pronta para uso. Feita a partir de uma pesquisa de seis frentes, de um plano
revisado por dois críticos adversariais (que derrubaram a primeira versão inteira) e de
20 autotestes que rodam a cada carregamento.
