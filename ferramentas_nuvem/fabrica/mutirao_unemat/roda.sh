#!/bin/bash
# UNEMAT: limpa o que o lote anterior deixou no clone (só arquivos NÃO versionados da faixa 78 e as partes alteradas) e roda de novo. Uso: roda.sh PID...
B=/home/user/banco-de-questoes; cd /home/user/extracaoquestoes
rm -rf _banco/pendentes/unemat
(cd $B && git checkout -q -- final && git clean -fq final/partes/banco_parte_78.json && git clean -fq imagens)
ID_BASE=970000 PARTE=78 python3 ferramentas_nuvem/fabrica/roda_lote.py --lote unemat --banco $B --paralelo 3 "$@" > /tmp/claude-0/roda.log 2>&1
grep "^| P9" _banco/fabrica/unemat/relatorio.md | cut -c1-210
sed -n '/^## Verifica/,$p' _banco/fabrica/unemat/relatorio.md | grep -v '^```' | cut -c1-420
ls _banco/pendentes/unemat 2>/dev/null | grep json | sed 's/.json//' | tr '\n' ' '
