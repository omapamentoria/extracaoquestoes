# Testa o integra.py de cada prova; correcao manual cujo regex nao acha exatamente 1 trecho (texto ja mudou pela limpeza global) e retirada
# do correcoes/ufpel.json e listada em /tmp/uf/descartadas.json para revisao. Repete ate o integra passar.
import json,subprocess,re,sys
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/ufpel.json'; B='/home/user/banco-de-questoes'
import ast
desc=[]
for pid in sys.argv[1:]:
    for _ in range(80):
        r=subprocess.run(['python3',R+'/ferramentas_nuvem/enem/integra.py',B+'/final/partes',f'{R}/_banco/questoes/UFPEL/{ {"P8834":2019,"P8835":2019,"P8836":2019,"P8837":2021,"P8838":2021,"P8852":2023}.get(pid,2022)}/{pid}',f'/tmp/uf/int_{pid}.json',CF],capture_output=True,text=True,cwd=R)
        if r.returncode==0: break
        m=re.search(r'AssertionError: (\(.*\))\s*$',r.stderr.strip())
        if not m: print(pid,'erro',r.stderr[-300:]); break
        orig,rx=ast.literal_eval(m.group(1)); c=json.load(open(CF)); e=c.get(orig,{}); ok=False
        for k in ('statement_sub','texto_sub'):
            n=[p for p in e.get(k,[]) if p[0]!=rx]
            if len(n)!=len(e.get(k,[])): e[k]=n; ok=True
        for L,ps in list(e.get('alt_sub',{}).items()):
            if ps and isinstance(ps[0],list):
                n=[p for p in ps if p[0]!=rx]
                if len(n)!=len(ps): e['alt_sub'][L]=n; ok=True
            elif ps and ps[0]==rx: del e['alt_sub'][L]; ok=True
        if not ok: print(pid,'não achei',orig,rx); break
        desc.append((orig,rx)); json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
json.dump(desc,open('/tmp/uf/descartadas.json','w'),ensure_ascii=False,indent=1); print(len(desc),'correções descartadas')
