#!/bin/bash
# Roda o lote UEL inteiro e os passos de limpeza/propagação. Uso: 06_final.sh
cd /home/user/extracaoquestoes
export NAO_CASA_ENTRE_PROVAS=1 NUM_SOZINHO=1 ID_BASE=990000 PARTE=79
rm -rf _banco/pendentes/uel
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote uel --banco /home/user/banco-de-questoes --paralelo 3 P8104 P8108 P8113 P8118 P8122 P8126 P8128 P8133 P8149 P8165 P8180 P8182 P8186 P8213 P8227 P8240 P8241 P8253 > _fabrica_tmp/uel_final.log 2>&1
python3 ferramentas_nuvem/fabrica/mutirao_uel/04_limpa_banco.py | cut -c1-40
python3 ferramentas_nuvem/fabrica/mutirao_uel/05_propaga_base.py
