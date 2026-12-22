# Fontes — notas de pesquisa e apuração

Material de trabalho da rodada de dez/2026, a que foi atrás de fonte primária para os quatro
pontos que estavam marcados ❓ no [`METODOLOGIA.md`](../METODOLOGIA.md). Fica aqui para que as
afirmações da metodologia possam ser conferidas, e refeitas, sem depender de mim.

**Como ler estes arquivos.** Cada nota foi produzida por um agente de pesquisa, com URL e data em
cada achado. São **material bruto**, não o documento final: onde a nota e o `METODOLOGIA.md`
divergirem, vale o `METODOLOGIA.md`, que é onde as decisões foram tomadas. As notas trazem também
o que a pesquisa **não** conseguiu, e isso é de propósito.

## O que tem aqui

| Arquivo | Assunto | Entrou na ferramenta como |
|---|---|---|
| [`rn63_faixas_etarias.md`](rn63_faixas_etarias.md) | Faixas etárias de plano de saúde: norma, limites e preço observado | Degrau dos 59 anos **2,0× → 1,6×**; fator por faixa **1,15× → 1,18×**; teto do campo em 2,45× |
| [`vcmh_inflacao_medica.md`](vcmh_inflacao_medica.md) | Inflação médica brasileira: VCMH/IESS e a decomposição do IRPI da ANS | Inflação médica depois dos 60 **3,0% → 2,0%** |
| [`aposentadoria_involuntaria.md`](aposentadoria_involuntaria.md) | Parar de trabalhar antes do planejado: há dado brasileiro? | Dado do EBRI **substituído** por idade média de concessão do INSS |
| [`custo_das_metas.md`](custo_das_metas.md) | Custo de casamento, MBA, carro, imóvel e viagem | **Nada** entrou em campo: virou tabela de faixas na metodologia, e os atalhos seguem em branco |
| [`calc_faixas_ans.py`](calc_faixas_ans.py) | Apuração do degrau das faixas no microdado da ANS | É o que sustenta o +59,9% |

## O que eu reconferi pessoalmente

Trabalho de agente é modelo gerando texto, e número que vai para a tela não entra por confiança.
Estes eu refiz na fonte, por conta própria:

- **A decomposição do IRPI 2026** — baixei a nota técnica da ANS e do Ministério da Fazenda e li a
  tabela: VDA 8,32% · FGE 0,83% · VFE 2,04% · IVDA 5,34% · IPCA expurgado 4,18% · IRPI 5,11%.
  Confirmei a definição do VFE na letra do documento e refiz a aritmética: `(1,0832/1,0204)−1`
  menos 0,83 p.p. dá o IVDA, e `0,8 × IVDA + 0,2 × IPCA` dá o IRPI.
- **O degrau das faixas etárias** — baixei os 2,57 GB do Painel de Precificação e **recalculei do
  zero**, com código meu, sem olhar o da pesquisa. Bateu até o último dígito: mediana +59,9%,
  n=35.651, produto 5,869×, p90 da acumulada 7ª→10ª em 2,449. É o `calc_faixas_ans.py`.
- **Os números do EBRI** — li as fichas técnicas de 2024, 2025 e 2026. Os 46% conferem; os "76% por
  motivo fora do controle" **não existem na fonte**, são 41% somados a 35% em pergunta de resposta
  múltipla, com a ressalva impressa na própria ficha.
- **A idade média na concessão do INSS** — conferi no Boletim Estatístico da Previdência:
  invalidez 53,56 · tempo de contribuição 56,30 · idade 61,81 (urbana 64,16) · auxílio-doença 44,05.
- **A RN 563/2022** — confirmei no dicionário de dados da própria ANS que as faixas seguem o art. 2º
  da RN 563, e não mais a RN 63/2003.

## O que NÃO reconferi, e fica com a procedência da pesquisa

Está marcado ⚠️ na metodologia, e é para ser lido como tal:

- **Tabela Fipe (carro)** — veio de um espelho público da API, não da Fipe oficial. Confirmei que o
  site oficial **bloqueia** este ambiente (Cloudflare), então não deu para reconferir daqui.
- **FipeZAP (imóvel)** — a pesquisa leu o informe de nov/2026; o link do PDF, quando tentei, devolveu
  HTML.
- **Preços de FGV e Insper (MBA)** — vieram de resumo de busca sobre as páginas oficiais: o Insper
  devolve 403 a cliente que não seja navegador e as páginas da FGV vêm vazias sem JavaScript.
- **Texto literal da RN 563/2022** — o portal de legislação da ANS devolve 403. A numeração exata
  dos incisos não foi confirmada; o conteúdo vem do dicionário de dados da agência.
- **Pesquisas de casamento** — as duas fontes do setor discordam em 38% e nenhuma publica amostra
  junto do número. Por isso viraram faixa por número de convidados, não média.

## Refazer a conta das faixas

```bash
curl -L -o pp.zip "https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip"
```

```bash
python3 -I calc_faixas_ans.py pp.zip 2026-06
```

Lê de dentro do ZIP, sem descompactar, em ~20 segundos. Se a mediana do degrau dos 59 não der
+59,9% com n=35.651, então o `METODOLOGIA.md` está errado e precisa ser corrigido.
