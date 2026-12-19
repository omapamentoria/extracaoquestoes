#!/bin/bash
# Uso: poliedro_ano.sh <ano> <parte> <id_base> PID...   -> reinicia o clone do banco na base atual, roda o lote, resolve o que e automatico, roda de novo (publica)
ANO=$1; PARTE=$2; IDB=$3; shift 3; PIDS="$@"; R=/home/user/extracaoquestoes; B=/home/user/banco-de-questoes; L=poliedro$ANO
cd $B && git checkout -q -- . 2>/dev/null; git clean -fdq; git fetch -q --depth 1 origin claude/busy-tesla-cibdm3 && git checkout -q -B claude/fabrica-simulado-poliedro-$ANO origin/claude/busy-tesla-cibdm3
cd $R && rm -rf _fabrica_tmp/$L/int_* 
export ID_FAIXA=1 ID_BASE=$IDB PARTE REFAZER=comentarios_a_refazer_2026-12_poliedro_$ANO.json
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote $L --banco $B --paralelo 3 $PIDS > /tmp/$L.1.log 2>&1
python3 ferramentas_nuvem/fabrica/poliedro_auto.py $L >> /tmp/$L.1.log 2>&1
cd $B && git checkout -q -- . ; git clean -fdq
cd $R && rm -rf _fabrica_tmp/$L/int_*
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote $L --banco $B --paralelo 3 $PIDS > /tmp/$L.2.log 2>&1
echo FIM >> /tmp/$L.2.log
