# Lacunas ("______") que o extrator perdeu: acha os traços horizontais curtos (sublinhado de lacuna, sem palavra em cima) no PDF,
# vê a palavra antes e a depois na mesma linha e põe "______" nesse lugar do enunciado.  Uso: 08_lacunas.py [--aplica]
import json,re,sys,glob,collections,pdfplumber
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem']
from catalogo import CAT
R='/home/user/extracaoquestoes'; APLICA='--aplica' in sys.argv
new={q['origem_texto']:q for q in json.load(open('/home/user/banco-de-questoes/final/partes/banco_parte_39.json'))}
alvo=[o for o,q in new.items() if re.search(r"(?i)lacunas?\b",q['statement']) and '___' not in q['statement'] and not re.search(r"lacunas? (?:do|no|desse|de) (?:texto|exercício)\s*$",'')]
norm=lambda t:re.sub(r"[^a-z0-9à-ÿ]","",t.lower())
por=collections.defaultdict(list)
for o in alvo: por[o.split('-Q')[0]].append(o)
import os
def reg(o):
    pid=o.split('-Q')[0]; F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/questoes.json')[0]
    for q in json.load(open(F)):
        if q['id']==o: return q
def un(t): return norm(re.sub(r"<[^>]+>|\*\*|\{\{[^}]+\}\}","",t))
resultado={}
for pid,os_ in por.items():
    pdf=pdfplumber.open(R+'/'+CAT[pid]['caminho']); cache={}
    def gaps_pag(pn):
        if pn in cache: return cache[pn]
        pg=pdf.pages[pn-1]; ws=pg.extract_words(); out=[]
        segs=[(l['x0'],l['x1'],(l['top']+l['bottom'])/2) for l in pg.lines if abs(l['x1']-l['x0'])>=18 and abs(l['bottom']-l['top'])<1.5]
        segs+=[(r['x0'],r['x1'],(r['top']+r['bottom'])/2) for r in pg.rects if r['x1']-r['x0']>=18 and r['bottom']-r['top']<1.8]
        for x0,x1,y in segs:
            linha=[w for w in ws if w['top']-2<=y<=w['bottom']+4 and w['top']<y]
            if any(x0+3<(w['x0']+w['x1'])/2<x1-3 for w in linha): continue
            antes=[w for w in linha if w['x1']<=x0+4]; depois=[w for w in linha if w['x0']>=x1-4]
            a=max(antes,key=lambda w:w['x1']) if antes else None; d=min(depois,key=lambda w:w['x0']) if depois else None
            out.append((0 if x0<297 else 1,y,x0,a['text'] if a else None,d['text'] if d else None))
        cache[pn]=out; return out
    for o in os_:
        q=reg(o); st=q['enunciado']; toks=[(m.group(0),m.end()) for m in re.finditer(r"\S+",st)]
        gl=[]
        for pn,cx in (q.get('caixas') or {}).items():
            pn=int(pn)
            for col,y,x0,a,d in gaps_pag(pn):
                for b in cx:
                    if b[0]-6<=x0<=b[2]+6 and b[1]-6<=y<=b[3]+6: gl.append((pn,col,y,x0,a,d)); break
        gl=sorted(set(gl))
        cur=0; ins=[]
        for pn,col,y,x0,a,d in gl:
            if a is None: continue
            na=un(a); nd=un(d) if d else None
            for i in range(cur,len(toks)):
                t=un(toks[i][0])
                if t==na or (len(na)>2 and t.endswith(na)):
                    nx=un(toks[i+1][0]) if i+1<len(toks) else ''
                    if d is None or nd=='' or nx==nd or (len(nd)>2 and nx.startswith(nd)) or (nx=='' and nd!=''):
                        ins.append((toks[i][1],a,d)); cur=i+1; break
        resultado[o]=ins
for o,ins in resultado.items(): print(o,len(ins),[ (a,d) for e,a,d in ins])
json.dump({o:[(e,a,d) for e,a,d in ins] for o,ins in resultado.items()},open('/tmp/claude-0/lac_ins.json','w'))

if APLICA:
    n=0
    for o,ins in resultado.items():
        if not ins: continue
        q=reg(o)
        if '___' in q['enunciado']: continue
        t=q['enunciado']
        for e,a,d in sorted(ins,reverse=True):
            t=t[:e]+" ______"+t[e:]
        t=re.sub(r"______ ([,.;:])",r"______\1",t)
        pid=o.split('-Q')[0]; F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/questoes.json')[0]; qs=json.load(open(F))
        for x in qs:
            if x['id']==o: x['enunciado']=t
        json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1); n+=1
    print('questões com lacunas restauradas:',n)
