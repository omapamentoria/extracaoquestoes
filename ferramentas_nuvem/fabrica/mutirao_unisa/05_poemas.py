# Poemas/letras: o extrator separa versos e estrofes errado (linhas soltas viram estrofes, estrofes viram versos).
# Relê o corpo do poema direto do PDF (por coluna, modo verso: estrofe = lacuna maior que 1,55 linha) e troca no texto-base.
# Idempotente (marca "m05"). Rodar depois do 01.
import json,re,sys,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _extrai_coluna import extrai
import pdfplumber
R='/home/user/extracaoquestoes'
CAT={x['id']:x for x in json.load(open(R+'/_banco/catalogo_drive2/2030_unisa_ajustes.json'))}
ANO={"P7441":2020,"P7443":2023,"P7449":2023,"P7452":2024,"P7459":2024,"P7461":2025,"P7467":2026,"P7470":2026,"P7475":2027}
def corpo(pid,pg,c,key,pitch=None):
    P=pdfplumber.open(f"{R}/{CAT[pid]['caminho']}").pages[pg-1]; x0,x1=((0,297),(298,595))[c]
    L=P.crop((x0,0,x1,841)).extract_text_lines()
    h=min(i for i,l in enumerate(L) if re.search(r'quest[õo]es',l['text']) and key in ' '.join(m['text'] for m in L[max(0,i-3):i+1]))
    if h+1<len(L) and re.match(r'^(de\s)?[\d\sae.]+$',L[h+1]['text'].strip()) : h+=1
    f=next(i for i in range(h+1,len(L)) if re.match(r'^\(.*\)$',L[i]['text'].strip()))
    bb=(x0+34-34 if c==0 else 304,L[h]['bottom']+0.5,x1-1 if c==0 else 561,L[f]['top']-0.5)
    return extrai(f"{R}/{CAT[pid]['caminho']}",pg,bb,'verso',bb[0],pitch)
def troca_tb(pid,tid,pg,c,key,pitch=None):
    D=f"{R}/_banco/questoes/Unisa (Santo Amaro)/{ANO[pid]}/{pid}/"; tbs=json.load(open(D+'textos_base.json'))
    t=[x for x in tbs if x['id']==f'{pid}-{tid}'][0]
    if t.get('m05'): return
    novo=corpo(pid,pg,c,key,pitch); head,_,rest=t['texto'].partition('\n\n')
    m=re.search(r'\n\n(\{\{fonte|\(|<sup>)',rest); tail=rest[m.start():] if m else ''
    for w,n in re.findall(r'([^\s<>]+)<sup>(\d)</sup>',head+rest[:m.start() if m else 0]): novo=re.sub(r'(?<![\w])'+re.escape(w)+n+r'(?!\d)',w+'<sup>'+n+'</sup>',novo)
    if (pid,tid)==('P7452','T3'): novo=novo.replace('Dizes-me coisas tão amargas  \ncomo os frutos…  \nKWANYAMA','*Dizes-me coisas tão amargas*  \n*como os frutos…*\n\nKWANYAMA')
    t['texto']=head+'\n\n'+novo+tail; t['m05']=True; json.dump(tbs,open(D+'textos_base.json','w'),ensure_ascii=False,indent=1)
    print('=====',pid,tid,'\n'+t['texto'][:1500])
for a in (('P7441','T2',4,0,'Bocage'),('P7443','T1',3,0,'e Ava Rocha'),('P7449','T1',3,0,'André Stolarski'),('P7452','T3',4,1,'Ana Paula'),
          ('P7459','T4',5,0,'de Andrade'),('P7470','T2',3,1,'em 1883',14.8),('P7475','T3',5,0,'Alberto de Oliveira'),('P7467','T2',3,0,'Auritha')):
    troca_tb(*a)
