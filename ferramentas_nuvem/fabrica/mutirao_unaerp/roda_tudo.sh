#!/bin/bash
# UNAERP: roda o lote, aplica o pos-processamento de texto e confere (parte 116, ids 1730000+)
cd /home/user/extracaoquestoes && BQ=${1:-/home/user/banco-de-questoes}
(cd $BQ && git clean -fdq final imagens)
ID_BASE=1730000 PARTE=116 python3 ferramentas_nuvem/fabrica/roda_lote.py --lote unaerp --banco $BQ --paralelo 3 P7168 P7169 P7171 P7173 > /tmp/claude-0/unaerp_run.log 2>&1
python3 ferramentas_nuvem/fabrica/unaerp_pos.py $BQ/final/partes/banco_parte_116.json
