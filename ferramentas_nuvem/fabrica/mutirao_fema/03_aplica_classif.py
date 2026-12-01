# Aplica correcoes/fema_classif.txt nas questões já publicadas da parte 66 (o roda_lote só classifica as sem classificação). Idempotente.
import json,subprocess
R='/home/user/extracaoquestoes'; P='/home/user/banco/final/partes/banco_parte_66.json'
por={q['origem_texto']:q['id'] for q in json.load(open(P))}
L=[f"{por[l.split()[0]]} {l.split()[1]}" for l in open(R+'/ferramentas_nuvem/fabrica/correcoes/fema_classif.txt') if l.strip() and not l.startswith('#')]
open('/tmp/fema/cl_aplica.txt','w').write('\n'.join(L)+'\n')
print(subprocess.run(['python3',R+'/ferramentas_nuvem/enem/grava_classif.py',P,'/tmp/fema/cl_aplica.txt','0'],capture_output=True,text=True,cwd=R).stdout)
