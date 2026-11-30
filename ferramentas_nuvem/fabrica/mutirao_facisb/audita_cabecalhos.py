# Para cada "Leia ... questões X a Y" do PDF, vê se o texto de cabeçalho aparece no enunciado de TODAS as questões X..Y
# publicadas (parte 48). Imprime as faixas com texto-base ausente.
import json,re,subprocess,sys,collections
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/enem')
from catalogo import CAT
B=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes/final/partes/banco_parte_48.json'
d=json.load(open(B)); d=d if isinstance(d,list) else d.get('questoes',d); by={q['origem_texto']:q for q in d}
RX=re.compile(r'(?:Leia|Considere|Observe|Examine|Analise|Com base|Para responder|Utilize|Use)[^\n]{0,160}?quest[õo]es?(?: de n[úu]meros| de| n[úu]meros)?\s*(\d+)\s*(?:(?:e|a|à|até|,)\s*(\d+))?',re.I)
for pid in sorted({k.split('-Q')[0] for k in by}):
    T=subprocess.run(['pdftotext','-raw',"/home/user/extracaoquestoes/"+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout
    for m in RX.finditer(T):
        lo=int(m.group(1)); hi=int(m.group(2) or lo)
        if hi<lo or hi-lo>12: continue
        key=re.sub(r'\W','',m.group(0))[:40].lower()
        falta=[k for k in range(lo,hi+1) if f'{pid}-Q{k:03d}' in by and key not in re.sub(r'\W','',by[f'{pid}-Q{k:03d}']['statement']).lower()]
        if falta: print(pid,f'{lo}-{hi}','sem o texto em',falta,'|',m.group(0)[:70].replace('\n',' '))
