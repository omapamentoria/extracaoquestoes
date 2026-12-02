#!/bin/sh
# UNIMONTES: refaz tudo do zero no clone do Banco (so os arquivos desta frente) e roda o lote. Uso: 05_roda.sh
set -e
R=/home/user/extracaoquestoes; B=/home/user/banco-de-questoes
cd $B
if [ -f final/partes/banco_parte_94.json ]; then
  python3 - <<'P'
import json,os
B="/home/user/banco-de-questoes"
for q in json.load(open(B+"/final/partes/banco_parte_94.json")):
    for im in q.get("imagens",[]):
        f=B+"/imagens/"+im
        if os.path.exists(f) and im.startswith("129"): os.remove(f)
os.remove(B+"/final/partes/banco_parte_94.json")
P
fi
git checkout -- final/comentarios_a_refazer_2026-11.json 2>/dev/null || true
cd $R
python3 ferramentas_nuvem/fabrica/mutirao_unimontes/01_prepara.py > /tmp/prep.log 2>&1
python3 ferramentas_nuvem/fabrica/mutirao_unimontes/02_correcoes.py
NAO_CASA_ENTRE_PROVAS=1 ID_BASE=1290000 PARTE=94 python3 ferramentas_nuvem/fabrica/roda_lote.py --lote unimontes --banco $B --paralelo 3 P9608 P9609 P9610 P9611 P9612 P9613 P9614 P9615 P9618 P9619 P9622 > /tmp/lote_final.log 2>&1
grep -c "^OK" /tmp/lote_final.log; grep -c FALHA /tmp/lote_final.log || true
python3 ferramentas_nuvem/fabrica/mutirao_unimontes/04_checagem_final.py $B | tail -3
cd $B; git status --short | grep -v "^?? imagens/129" || true
