# Poemas dentro do enunciado (sem texto-base): relê os versos do PDF como no 05. Idempotente (marca no alertas "m07").
import json,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _extrai_coluna import extrai
import pdfplumber
R='/home/user/extracaoquestoes'
CAT={x['id']:x for x in json.load(open(R+'/_banco/catalogo_drive2/2030_unisa_ajustes.json'))}
ANO={"P7443":2023,"P7452":2024,"P7467":2026}
def faz(pid,n,pg,c,key,fim_re):
    D=f"{R}/_banco/questoes/Unisa (Santo Amaro)/{ANO[pid]}/{pid}/"; qs=json.load(open(D+'questoes.json')); q=[x for x in qs if x['numero']==n][0]
    if 'm07' in q.get('alertas',[]): return
    P=pdfplumber.open(f"{R}/{CAT[pid]['caminho']}").pages[pg-1]; x0,x1=((34,297),(304,561))[c]
    L=P.crop(((0,298)[c],0,(297,595)[c],841)).extract_text_lines()
    h=next(i for i,l in enumerate(L) if key in l['text']); f=next(i for i in range(h+1,len(L)) if re.search(fim_re,L[i]['text']))
    bb=(x0,L[h]['bottom']+0.5,x1,L[f]['top']-0.5); novo=extrai(f"{R}/{CAT[pid]['caminho']}",pg,bb,'verso',x0)
    e=q['enunciado']; head,_,rest=e.partition('\n\n'); m=re.search(r'(?:\n\n|  \n)(\{\{fonte|\(www|\(\*|\(Marquesa|\(Manuel)',rest)
    for w,s in re.findall(r'([^\s<>]+)<sup>(\d)</sup>',rest[:m.start()]): novo=re.sub(r'(?<![\w])'+re.escape(w)+s+r'(?!\d)',w+'<sup>'+s+'</sup>',novo)
    q['enunciado']=head+'\n\n'+novo+rest[m.start():]; q['alertas']=q.get('alertas',[])+['m07']
    json.dump(qs,open(D+'questoes.json','w'),ensure_ascii=False,indent=1); print('=====',pid,n,'\n'+q['enunciado'][:900])
# P7467 Q34: texto fixado à mão (verso a verso, lido da página 11)
faz('P7452',10,5,0,'Leia o poema “Estrada”',r'^\(.*Bandeira|^\(Manuel')
faz('P7443',4,3,1,'Marquesa de Alorna',r'^\(Marquesa')
