#!/bin/bash
# UNEMAT: re-extrai a prova e refaz os ajustes de idioma/bases (idempotente). Uso: 00_prepara.sh PID...
cd /home/user/extracaoquestoes
for p in "$@"; do python3 _banco/codigo/06_extrair.py $p > /tmp/claude-0/ext_$p.log 2>&1 || echo "extrai falhou $p"; done
python3 ferramentas_nuvem/fabrica/mutirao_unemat/01_idioma.py "$@" | cut -c1-80
python3 ferramentas_nuvem/fabrica/mutirao_unemat/03_linguas_2022_2023.py
python3 ferramentas_nuvem/fabrica/mutirao_unemat/04_move_bases.py

python3 ferramentas_nuvem/fabrica/mutirao_unemat/05_linguas_2015_2016.py
