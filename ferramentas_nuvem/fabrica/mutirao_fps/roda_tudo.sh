#!/bin/bash
# FPS: refaz tudo (sem reextrair): prepara PDFs/extracao, zera o clone do banco e roda o lote.
# Uso: roda_tudo.sh [PIDs...]   (sem PID: todas as provas FPS do catalogo)
cd /home/user/extracaoquestoes
export ID_BASE=${ID_BASE:-2160000} PARTE=${PARTE:-1402} NAO_CASA_ENTRE_PROVAS=1 ID_FAIXA=1
PIDS="$@"; [ -z "$PIDS" ] && PIDS=$(python3 -c "
import sys;sys.path.insert(0,'ferramentas_nuvem/enem')
from catalogo import CAT
print(' '.join(k for k,c in CAT.items() if c.get('grupo')=='FPS' and c['papel']=='prova'))")
python3 ferramentas_nuvem/fabrica/mutirao_fps/01_prepara.py $PIDS > /dev/null
python3 ferramentas_nuvem/fabrica/mutirao_fps/05_textos_ingles.py
git -C /home/user/banco-de-questoes checkout -q -- final 2>/dev/null; git -C /home/user/banco-de-questoes clean -fdq final
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote fps --banco /home/user/banco-de-questoes --paralelo 3 $PIDS
