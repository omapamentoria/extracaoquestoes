#!/bin/bash
cd /home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/
echo '{}' > ../correcoes/oficiais_outras_uss.json
for f in u_0*.py u_1*.py; do [ -f "$f" ] && { python3 "$f" || { echo "ERRO em $f"; exit 1; }; }; done
echo ok
