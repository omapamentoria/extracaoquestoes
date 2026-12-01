# UNIFACEF: hífens de quebra de linha e figuras conferidas (rodar ANTES de 02_formulas.py; recomeça correcoes/unifacef.json do zero)
import json,sys
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
from mutirao_util import *
R='/home/user/extracaoquestoes'; L='unifacef'; CF=f'{R}/ferramentas_nuvem/fabrica/correcoes/unifacef.json'
json.dump({},open(CF,'w'))
H='hífen de quebra de linha (junta a palavra, conferido no PDF)'
for o,ps in {'P7389-Q019':[('vas-cularizado','vascularizado')],'P7389-Q060':[('anes-tésicas','anestésicas')],
 'P7391-Q049':[('agra-vação','agravação')],'P7393-Q018':[('eclo-didos','eclodidos'),('ovovivi-paridade','ovoviviparidade')],
 'P7393-Q041':[('autorregu-lada','autorregulada')],'P7393-Q042':[('epigra-fia','epigrafia')],
 'P7395-Q019':[('neo-darwiniana','neodarwiniana')],'P7395-Q048':[('demi-tidas','demitidas')],
 'P7395-Q063':[('reinterpretan-do','reinterpretando')],'P7395-Q080':[('proibicio-nistas','proibicionistas')],
 'P7397-Q014':[('caça-vam','caçavam')],'P7397-Q019':[('metaboliza-rem','metabolizarem')],'P7397-Q036':[('super-zoom','superzoom')],
 'P7397-Q045':[('tra-tá-la','tratá-la')],'P7397-Q047':[('des-quite','desquite'),('desqui-te','desquite')],
 'P7397-Q053':[('carpe-tes','carpetes'),('polifluoroalquila-das','polifluoroalquiladas')],'P7397-Q056':[('ca-talíticas','catalíticas')]}.items():
    subs(L,o,ps,H)
