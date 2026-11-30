#!/bin/bash
# refaz correcoes/sao_camilo.json do zero (01 a 04, nessa ordem)
cd /home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_sao_camilo
python3 01_textos_base.py && python3 02_hifens.py >/dev/null && python3 03_figuras.py && python3 04_formulas.py && python3 05_lacunas_e_restos.py
