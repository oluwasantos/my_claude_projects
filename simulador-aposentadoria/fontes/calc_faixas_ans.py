#!/usr/bin/env python3
"""
Degrau de preço por faixa etária de plano de saúde, apurado no microdado oficial da ANS.

É este script que sustenta o número do METODOLOGIA.md: o salto da mensalidade na faixa dos
59 anos tem mediana de +59,9%, não os +100% que a versão anterior da ferramenta usava.

FONTE
  Painel de Precificação — Portal de Dados Abertos da ANS (responsabilidade da DIPRO).
  https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip
  ~127 MB zipado, ~2,57 GB abertos. Série de dez/2013 em diante.
  Dicionário: .../dicionario-pda-031-painel_precificacao.ods

  Cada linha é o Valor Comercial da Mensalidade (VCM) de uma faixa etária de uma nota
  técnica de registro de produto, por mês. As dez faixas seguem o art. 2º da
  RN ANS nº 563/2022: (1) 0-18 … (9) 54-58 … (10) 59 ou mais.

MÉTODO, E POR QUE ASSIM
  A razão entre faixas é calculada DENTRO de cada nota técnica, nunca entre produtos
  diferentes. Comparar a média da faixa 10 com a média da faixa 9 no mercado inteiro
  mistura preço com composição de carteira: produtos caros e baratos não têm o mesmo
  peso nas duas faixas. Dentro da nota, a razão é a tabela de preços que a operadora
  de fato registrou na agência.

COMO RODAR
  curl -L -o pp.zip "https://dadosabertos.ans.gov.br/FTP/PDA/painel_precificacao-031/pda-031-painel_precificacao.zip"
  python3 -I calc_faixas_ans.py pp.zip 2026-06

  Não descompacte: o script lê de dentro do ZIP em streaming. Leva ~20 s e não guarda
  o CSV em disco.

RESULTADO ESPERADO em 2026-06 (se não bater, o METODOLOGIA.md está errado)
  n = 35.651 notas técnicas · degrau dos 59 = +59,9% de mediana · produto dos nove = 5,869x
"""
import sys
import zipfile
import statistics as st

FAIXAS = {1: '0-18', 2: '19-23', 3: '24-28', 4: '29-33', 5: '34-38',
          6: '39-43', 7: '44-48', 8: '49-53', 9: '54-58', 10: '59+'}


def ler(zip_path, mes):
    """Devolve [{faixa: VCM}], uma entrada por nota técnica ativa no mês."""
    notas = {}
    z = zipfile.ZipFile(zip_path)
    nome = next(n for n in z.namelist() if n.endswith('.csv'))
    with z.open(nome) as f:
        f.readline()                                   # ID_PLANO;CD_NOTA;NT_TIPO;CD_FAIXA_ETARIA;ANO_MES;VCM;...
        for raw in f:
            linha = raw.decode('latin-1')
            if mes not in linha:                       # filtro barato antes do split
                continue
            p = linha.rstrip('\n').split(';')
            if len(p) < 6 or p[4] != mes:
                continue
            try:
                vcm = float(p[5].replace(',', '.'))
            except ValueError:
                continue
            if vcm > 0:
                notas.setdefault((p[0], p[1]), {})[int(p[3])] = vcm
    return list(notas.values())


def pct(valores, p):
    v = sorted(valores)
    return v[min(len(v) - 1, int(p * len(v)))]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    zip_path = sys.argv[1]
    mes = sys.argv[2] if len(sys.argv) > 2 else '2026-06'

    rows = ler(zip_path, mes)
    print('Painel de Precificação da ANS — %s' % mes)
    print('notas técnicas ativas: %d\n' % len(rows))

    print('Degrau mediano de cada faixa para a seguinte:')
    produto = 1.0
    for a in range(1, 10):
        r = [d[a + 1] / d[a] for d in rows if a in d and a + 1 in d and d[a] > 0]
        if not r:
            continue
        m = st.median(r)
        produto *= m
        print('  %-14s %+6.1f%%   (n=%d)' % (FAIXAS[a] + '→' + FAIXAS[a + 1], (m - 1) * 100, len(r)))
    print('  %-14s %6.3fx   (teto legal: 6x)' % ('produto', produto))

    r59 = [d[10] / d[9] for d in rows if 9 in d and 10 in d and d[9] > 0]
    print('\nDegrau dos 59 anos, em detalhe (é o que o simulador usa):')
    print('  mediana %+.1f%%   média %+.1f%%' % ((st.median(r59) - 1) * 100, (st.mean(r59) - 1) * 100))
    print('  p10 %+.1f%%   p25 %+.1f%%   p75 %+.1f%%   p90 %+.1f%%' % tuple(
        (pct(r59, q) - 1) * 100 for q in (.10, .25, .75, .90)))

    # Os dois limites da norma, conferidos no próprio dado.
    r6 = [d[10] / d[1] for d in rows if 1 in d and 10 in d and d[1] > 0]
    acum = [d[10] / d[7] for d in rows if 7 in d and 10 in d and d[7] > 0]
    print('\nOs limites da RN 563/2022, vistos no dado:')
    print('  10ª/1ª faixa (teto 6x):        mediana %.3f · p90 %.3f · acima de 6: %.2f%%'
          % (st.median(r6), pct(r6, .90), 100 * sum(1 for x in r6 if x > 6.0001) / len(r6)))
    print('  acumulada 7ª→10ª (teto √6):    mediana %.3f · p90 %.3f   (√6 = 2.449)'
          % (st.median(acum), pct(acum, .90)))
    print('\n  O p90 colado em √6 é o achado: a restrição que de fato desenha as tabelas')
    print('  brasileiras é a do inciso II (a segunda metade não pode variar mais que a')
    print('  primeira), não o teto de 6x.')


if __name__ == '__main__':
    main()
