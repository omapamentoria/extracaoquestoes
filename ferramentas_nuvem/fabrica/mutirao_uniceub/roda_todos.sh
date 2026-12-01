#!/bin/bash
# UNICEUB: refaz tudo do zero. 1) roda sem correções (gera os pendentes), 2) aplica 01_correcoes.py, 3) roda de novo e publica.
cd /home/user/extracaoquestoes
B=/home/user/banco-de-questoes
export ID_BASE=870000 PARTE=73
echo '{}' > ferramentas_nuvem/fabrica/correcoes/uniceub.json
rm -f $B/final/partes/banco_parte_73.json
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote uniceub --banco $B --paralelo 3 P7380 P7382 P7384 P7386 P7388 > /tmp/claude-0/uniceub_a.log 2>&1
python3 ferramentas_nuvem/fabrica/mutirao_uniceub/01_correcoes.py || exit 1
rm -f $B/final/partes/banco_parte_73.json
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote uniceub --banco $B --paralelo 3 P7380 P7382 P7384 P7386 P7388 > /tmp/claude-0/uniceub_b.log 2>&1
python3 ferramentas_nuvem/fabrica/mutirao_uniceub/02_pos.py
