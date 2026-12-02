#!/bin/bash
# UESB: ordem completa (00 catalogo, extrai, 01 ajustes, roda_lote). Uso: roda_tudo.sh PID...   (PARTE=98 ID_BASE=1370000; sem --reextrai depois de editar)
cd /home/user/extracaoquestoes; export ID_BASE=1370000 PARTE=98
D=ferramentas_nuvem/fabrica/mutirao_uesb
for p in "$@"; do ls _banco/questoes/UESB/*/$p/questoes.json >/dev/null 2>&1 || python3 _banco/codigo/06_extrair.py $p > /tmp/ext_$p.log 2>&1; done
for p in P99506 P99503; do mkdir -p _banco/transcricoes; [ -f _banco/transcricoes/$p.json ] || echo '{"_idioma":{"16-25":{"None":"inglês"}}}' > _banco/transcricoes/$p.json; done
python3 $D/01_ajusta.py "$@" 2>&1 | grep -v "^Syntax\|Internal"
python3 ferramentas_nuvem/fabrica/roda_lote.py --lote uesb --banco /home/user/banco-de-questoes --paralelo 3 "$@" > /tmp/rl.log 2>&1
sed -n 5,14p _banco/fabrica/uesb/relatorio.md | cut -c1-170; grep -A12 "## Verificação" _banco/fabrica/uesb/relatorio.md | cut -c1-420
