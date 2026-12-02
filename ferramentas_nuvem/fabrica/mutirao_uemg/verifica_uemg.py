#!/usr/bin/env python3
# verifica_lote.py com o leitor de gabarito da UEMG (leitura B, pdfplumber) no lugar dos genericos
import sys,runpy
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import gab_uemg,gab_upe,gab_enem,gab_generico
for m in (gab_upe,gab_enem,gab_generico):
    _o=m.le
    m.le=(lambda o: (lambda p,c=None,*a,**k: gab_uemg.le_b(p) if "/UEMG/" in p else o(p,c,*a,**k)))(_o)
sys.argv[0]=R+"/ferramentas_nuvem/fabrica/verifica_lote.py"
runpy.run_path(sys.argv[0],run_name="__main__")
