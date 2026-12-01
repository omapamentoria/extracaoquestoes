# Confere, no banco publicado, se cada grupo "Leia ... para responder às questões de N a M" está no começo de TODAS as questões do grupo
import json,glob,re,subprocess,sys
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
B=sys.argv[1] if len(sys.argv)>1 else '/home/user/bq'
Q={}
for f in glob.glob(B+'/final/partes/*.json'):
    for q in json.load(open(f)):
        o=q.get('origem_texto') or ''
        if re.match(r'P(8104|8108|8118|8122|8126|8128|8133|8165|8180|8182|8240|8241|8253)-Q',o): Q[o]=q
PIDS=sorted({o.split('-Q')[0] for o in Q})
RX=re.compile(r'((?:Leia|Examine|Observe|Considere|Analise|Releia|Para responder)[^.]{0,330}?quest(?:ões|ão)\s+(?:de\s+)?(\d{1,2})\s*(?:a|e)\s*(\d{1,2}))',re.S)
for p in PIDS:
    t=subprocess.run(['pdftotext','-raw',R+'/'+CAT[p]['caminho'],'-'],capture_output=True,text=True).stdout.replace('\xad','')
    t=t.replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff'); t=re.sub(r'-\n(?=[a-zà-ú])','',t); t=re.sub(r'\s+',' ',t)
    vistos=set(); print('==',p,len(PIDS))
    for m in RX.finditer(t):
        a,b=int(m.group(2)),int(m.group(3)); 
        if (a,b) in vistos or b<a or b-a>12: continue
        vistos.add((a,b)); ini=re.sub(r'\*|\s+',' ',m.group(1))[:30]
        falta=[]
        for k in range(a,b+1):
            q=Q.get(f'{p}-Q{k:03d}')
            if q is None: continue
            s=re.sub(r'\*|\s+',' ',q['statement'])
            if ini[:22] not in s: falta.append(k)
        print(f'  {a}-{b} "{ini}" falta em {falta}' if falta else f'  {a}-{b} ok')
