# Acha os textos-base de uma prova São Camilo pelo cabeçalho "Leia ... para responder às questões X a Y" e lê o texto na coluna.
# Uso: acha_tb.py PID...  -> grava _fabrica_tmp/sao_camilo_tb/<PID>.json  [{faixa, pagina, x, top, texto, fonte}]
import sys,re,json,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfplumber,sc
HDR=re.compile(r'^(Read|Leia|Considere|Observe|Para responder|Examine|Analise|Utilize|Com base)\b')
RNG=re.compile(r'(?:quest[õo]es|questions|n[úu]meros?|quest[ãa]o)\s*(?:de\s*)?(?:n[úu]meros?\s*)?(\d{1,2})\s*(a|e|to|and)\s*(\d{1,2})')
SRC=re.compile(r'^\(.{3,}\)\.?$|^\(.{3,}$')
LAB=re.compile(r'^Quest[ãa]o\s*\d+')
def faixa(h):
    m=RNG.search(h)
    if not m: return None
    a,op,b=int(m.group(1)),m.group(2),int(m.group(3)); return list(range(a,b+1)) if op in('a','to') else [a,b]
EXTRA={'P7111':[(r'Leia o poema de Florbela',[10])]}
def acha(pid):
    pdf=pdfplumber.open(sc.R+'/'+sc.CAT[pid]['caminho']); out=[]
    P=[]
    for n,p in enumerate(pdf.pages,1):
        mid=p.width/2; Ls=[]
        for col,(xa,xb) in enumerate(((0,mid),(mid,p.width))):
            for L in p.crop((xa,0,xb,p.height)).extract_text_lines():
                t=L['text'].strip()
                if not t or L['top']>p.height-40: continue
                Ls.append(dict(t=t,x0=L['x0'],top=L['top'],bot=L['bottom'],col=col,w=L['x1']-L['x0']))
        P.append(Ls)
    for n,Ls in enumerate(P,1):
        for i,L in enumerate(Ls):
            if not HDR.match(L['t']) and not any(re.match(rx,L['t']) for rx,_ in EXTRA.get(pid,[])): continue
            # o cabeçalho pode ocupar 2 linhas
            h=L['t']; j=i
            if not RNG.search(h) and i+1<len(Ls) and Ls[i+1]['col']==L['col']:
                h=(h[:-1] if h.endswith('-') else h+' ')+Ls[i+1]['t']; j=i+1
                if not RNG.search(h) and i+2<len(Ls) and Ls[i+2]['col']==L['col']: h=(h[:-1] if h.endswith('-') else h+' ')+Ls[i+2]['t']
            f=faixa(h)
            for rx,ff in EXTRA.get(pid,[]):
                if re.match(rx,L['t']): f=ff
            if not f: continue
            col=L['col']; seq=[(n,k) for k in range(i,len(Ls)) if Ls[k]['col']==col and Ls[k]['top']>=L['top']-1]
            # continua no topo da outra coluna / página seguinte
            corpo=[];fim=False
            for (pn,k) in seq:
                l=P[pn-1][k]
                if corpo and (LAB.match(l['t']) or (HDR.match(l['t']) and RNG.search(l['t']))): fim=True; break
                corpo.append((pn,l))
                if SRC.match(l['t']) and len(corpo)>2:
                    if not re.search(r'\)\.?$',l['t']) and P[pn-1][k+1:k+2] and P[pn-1][k+1]['col']==col and not LAB.match(P[pn-1][k+1]['t']) and P[pn-1][k+1]['top']-l['bot']<8: corpo.append((pn,P[pn-1][k+1]))
                    fim=True; break
            if not fim:   # segue para a outra coluna (se for a esquerda) ou página seguinte
                nxt=[(n,1)] if col==0 else ([(n+1,0)] if n<len(P) else [])
                for (pn,c) in nxt:
                    for l in P[pn-1]:
                        if l['col']!=c: continue
                        if LAB.match(l['t']) or (HDR.match(l['t']) and RNG.search(l['t'])): fim=True; break
                        corpo.append((pn,l))
                        if SRC.match(l['t']): fim=True; break
            out.append(dict(faixa=f,header=h,pagina=n,col=col,linhas=[(pn,round(l['x0']),round(l['top']),round(l['bot']),l['t']) for pn,l in corpo]))
    return out
if __name__=='__main__':
    os.makedirs(sc.R+'/_fabrica_tmp/sao_camilo_tb',exist_ok=True)
    for pid in sys.argv[1:]:
        r=acha(pid); json.dump(r,open(f'{sc.R}/_fabrica_tmp/sao_camilo_tb/{pid}.json','w'),ensure_ascii=False,indent=1)
        print('==',pid)
        for t in r: print('  ',t['faixa'][0],'-',t['faixa'][-1],'pg',t['pagina'],'col',t['col'],'linhas',len(t['linhas']),'|',t['header'][:60],'...',t['linhas'][-1][4][:50])
