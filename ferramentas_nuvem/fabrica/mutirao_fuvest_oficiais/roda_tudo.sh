#!/bin/bash
# refaz o lote FUVEST oficiais: correcoes manuais -> roda_lote -> varredura de rotina -> correcoes de novo -> roda_lote
# uso: roda_tudo.sh PID...   (ID_BASE=2010000 PARTE=133)
cd /home/user/extracaoquestoes; export ID_BASE=2010000 PARTE=133
D=ferramentas_nuvem/fabrica/mutirao_fuvest_oficiais
rm -f $D/auto.json
limpa(){ (cd /home/user/banco-de-questoes && rm -f final/partes/banco_parte_133.json imagens/201[0-9][0-9][0-9][0-9]_*.webp imagens/202[0-9][0-9][0-9][0-9]_*.webp && git checkout -q final/partes/banco_parte_22.json final/partes/banco_parte_74.json); }
limpa
NOAUTO=1 python3 $D/01_correcoes.py
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote oficiais_fuvest --banco /home/user/banco-de-questoes --paralelo 3 "$@" > /tmp/claude-0/s/757469886465/scratchpad/lote_a.log 2>&1
python3 $D/02_gera_auto.py $(echo "$@" | tr ' ' ',')
python3 $D/01_correcoes.py
limpa
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote oficiais_fuvest --banco /home/user/banco-de-questoes --paralelo 3 "$@" > /tmp/claude-0/s/757469886465/scratchpad/lote_b.log 2>&1
grep -E "^\| P" /tmp/claude-0/s/757469886465/scratchpad/lote_b.log | cut -c1-200
