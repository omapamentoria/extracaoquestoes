#!/bin/bash
# Regera correcoes/santa_casa.json do zero, na ordem
cd /home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa
echo '{}' > ../correcoes/santa_casa.json
for f in [0-9][0-9]_*.py; do echo "== $f"; python3 $f || exit 1; done
