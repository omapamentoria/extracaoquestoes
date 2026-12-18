#!/bin/bash
# lote.sh <ano> <ID_BASE> <PARTE> : roda a fabrica para todas as provas Bernoulli (B/C, sem E) do ano, num ramo proprio do Banco
set -e
ANO=$1; export ID_BASE=$2 PARTE=$3 REFAZER=comentarios_a_refazer_2026-12_bernoulli.json
R=/home/user/extracaoquestoes; B=/home/user/banco-de-questoes
PIDS=$(python3 - <<EOF
import csv
rows=[x for x in csv.DictReader(open("$R/_banco/pesquisa_drive_antigo/provas_drive_antigo.csv",encoding="utf-8-sig")) if x["tipo"]=="simulado" and "ernoulli" in x["banca"]+x["inst"]+x["grupo"] and x["cat"] in "BC" and x["ano"]=="$ANO"]
print(" ".join(r["pid"] for r in rows))
EOF
)
cd $B; git checkout -q -f -B claude/fabrica-simulado-bernoulli-$ANO origin/claude/busy-tesla-cibdm3; git clean -fdxq -- final imagens; rm -f final/partes/banco_parte_138.json final/partes/banco_parte_139.json final/comentarios_a_refazer_2026-12_bernoulli.json
cd $R
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote bernoulli_$ANO --banco $B --paralelo 3 $PIDS > _fabrica_tmp/lote_$ANO.out 2>&1 || true
tail -5 _fabrica_tmp/lote_$ANO.out
cd $B
git add --sparse final; [ -d imagens ] && git add --sparse imagens || true
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Simulados Bernoulli $ANO: gabarito conferido pela folha oficial, rotulos e questoes (rodada automatica)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LaGmkUZ8VyArHK2ePinko4" && echo commitado
