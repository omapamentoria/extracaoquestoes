# Francês não é aceito pela plataforma (decisão do Matheus, 01/12): as versões -FRA ficam FORA (a prova continua completa com espanhol e inglês,
# que têm o mesmo gabarito). Grava em correcoes/ufpel.json "_fora". Idempotente.
import json,glob,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fc import fora,R
for f in sorted(glob.glob(R+'/_banco/questoes/UFPEL/*/P*/questoes.json')):
    for q in json.load(open(f)):
        if q.get('idioma')=='francês': fora(q['id'],'francês: idioma não aceito pela plataforma (mesmo gabarito do espanhol e do inglês, que foram publicados)')
