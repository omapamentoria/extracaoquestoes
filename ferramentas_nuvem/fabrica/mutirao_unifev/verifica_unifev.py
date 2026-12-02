#!/usr/bin/env python3
# verifica_lote.py com o leitor de gabarito da UNIFEV ligado (o verifica_lote.py usa os leitores genericos, que nao leem a imagem de 2021/2022).
# Uso: python3 verifica_uems.py <args do verifica_lote.py>
import sys,runpy
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_unifev,gab_enem,gab_generico
_a=gab_enem.le; _b=gab_generico.le
gab_enem.le=lambda p,c=None,*a,**k: gab_unifev.le(p) if "/Unifev/" in p else _a(p,c,*a,**k)
gab_generico.le=lambda p,c=None,*a,**k: gab_unifev.le_b(p) if "/Unifev/" in p else _b(p,c,*a,**k)
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/verifica_lote.py"
runpy.run_path(sys.argv[0],run_name="__main__")
