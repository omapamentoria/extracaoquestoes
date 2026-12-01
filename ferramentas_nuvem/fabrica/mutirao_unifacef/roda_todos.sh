#!/bin/bash
# UNIFACEF: refaz correcoes/unifacef.json do zero e roda o lote (ID_BASE=850000 PARTE=72; sem --reextrai)
cd /home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_unifacef
for s in 01_hifens_figuras 02_2022 03_textos_base 04_2023 05_2025 06_2026 07_2027 08_2025_q68_e_marcas 09_cabecalhos_e_hifens_prontas; do python3 $s.py || exit 1; done
cd /home/user/extracaoquestoes
ID_BASE=850000 PARTE=72 python3 ferramentas_nuvem/fabrica/roda_lote.py --lote unifacef --banco /home/user/banco-de-questoes --paralelo 3 P7389 P7391 P7393 P7395 P7397
