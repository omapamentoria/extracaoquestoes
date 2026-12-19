cd /home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras && echo '{}' > ../correcoes/oficiais_outras_a.json && for f in a_*.py; do python3 $f || echo FALHOU $f; done
