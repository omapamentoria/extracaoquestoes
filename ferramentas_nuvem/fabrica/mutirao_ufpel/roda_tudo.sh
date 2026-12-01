#!/bin/bash
# UFPEL: refaz tudo depois da extracao (sem --reextrai). Ordem: limpeza global -> roda_lote (cria as pendentes) -> correcoes automaticas -> roda_lote de novo.
cd /home/user/extracaoquestoes
export NUM_SOZINHO=1 SEM_NUM_LINHA=1 ID_BASE=1150000 PARTE=87
M=ferramentas_nuvem/fabrica/mutirao_ufpel
PIDS="P8834 P8835 P8836 P8837 P8838 P8842 P8844 P8850 P8847 P8845 P8846 P8852"
rm -f /home/user/banco-de-questoes/final/partes/banco_parte_87.json /home/user/banco-de-questoes/imagens/115*.webp /home/user/banco-de-questoes/final/comentarios_a_refazer_*ufpel* /home/user/banco-de-questoes/final/notas_gabarito_ufpel.json
python3 $M/00_limpeza_global.py
cp ferramentas_nuvem/fabrica/correcoes/ufpel_manual.json /tmp/uf/ufpel_manual.json 2>/dev/null
echo '{}' > ferramentas_nuvem/fabrica/correcoes/ufpel.json
rm -rf _banco/pendentes/ufpel
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote ufpel --banco /home/user/banco-de-questoes --paralelo 3 $PIDS > /tmp/uf/passo1.log 2>&1
python3 $M/03_fora_frances.py; python3 $M/01_hifens.py
python3 $M/04_manual.py; python3 $M/06_valida.py $PIDS
rm -rf _banco/pendentes/ufpel
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote ufpel --banco /home/user/banco-de-questoes --paralelo 3 $PIDS > /tmp/uf/passo2.log 2>&1
grep -A14 "^| Prova" /tmp/uf/passo2.log | cut -c1-100; grep -A12 "Pendentes por tipo" /tmp/uf/passo2.log | head -12
