#!/bin/bash
# FPS: so a prova 2024.2 dia 1 (P13661) precisa de paginas de 2 colunas divididas; as demais o extrator le sozinho.
cd /home/user/extracaoquestoes && python3 ferramentas_nuvem/fabrica/mutirao_fps/divide_colunas_fps.py P13661 P13663 P13665 P13667 P13643 P13645 2>/dev/null
