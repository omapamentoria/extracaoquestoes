#!/usr/bin/env python3
# FPS: conferencias do mutirao (recortes da pagina lidos). Idempotente: refaz correcoes/fps.json do zero (rode depois do roda_lote que gera os pendentes).
import sys,json,os
sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica"]
from mutirao_util import *
from mutirao_util import _pend,_carrega,_grava
L="fps"
J=f"{R}/ferramentas_nuvem/fabrica/correcoes/fps.json"
c0={k:v for k,v in (json.load(open(J)) if os.path.exists(J) else {}).items() if k.startswith("_") and k!="_fora"}
LISTA=os.environ.get("LISTA","conferidas_lista.py")
if LISTA=="conferidas_lista.py": json.dump(c0,open(J,"w"),ensure_ascii=False,indent=1)   # lista 1 refaz do zero; listas seguintes (LISTA=conferidas_lista2.py) acrescentam
def ok(*os_,motivo="conferido no recorte da página: figura/rótulo no lugar certo, nada a mudar"):
    for o in os_: marca(L,o,motivo)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),LISTA)).read())
