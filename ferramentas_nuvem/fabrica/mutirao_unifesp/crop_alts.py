# Recorta, de uma página do PDF, cada alternativa que é figura (imagem + legenda embaixo), sem a letra "(A)".
# Uso: crop_alts.py <pdf> <página> <PID> <questão> [A B C D E]   -> grava correcoes/unifesp_img/<PID>_Q<n>_<letra>.png (150 dpi)
import sys,re,subprocess,os,pdfplumber
R='/home/user/extracaoquestoes'; pdf,pg,pid,q=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); letras=sys.argv[5:] or list('ABCDE')
OUT=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp_img'
with pdfplumber.open(pdf) as P:
    page=P.pages[pg-1]; W=page.extract_words(); IM=page.images
    L={}
    for w in W:
        m=re.fullmatch(r'\(([A-E])\)',w['text'])
        if m and m.group(1) in letras: L.setdefault(m.group(1),[]).append(w)
    for l,ws in sorted(L.items()):
        for w in ws:
            c=[i for i in IM if abs(i["top"]-w["top"])<22 and abs(i["x0"]-w["x1"])<45]
            if c: break
        else: print('sem imagem para',l,[(round(w['x0']),round(w['top'])) for w in ws]); continue
        i=min(c,key=lambda i:abs(i['top']-w['top']))
        lim=min([j['top'] for j in IM if j['top']>i['bottom']+5 and abs(j['x0']-i['x0'])<45]+[x['top'] for x in W if re.fullmatch(r'\([A-E]\)',x['text']) and x['top']>i['bottom']+5 and abs(x['x0']-w['x0'])<60]+[page.height])
        cap=[]   # a legenda ja faz parte da imagem do PDF
        y1=max([x['bottom'] for x in cap]+[i['bottom']]); x1=max([x['x1'] for x in cap]+[i['x1']]); x0=min([x['x0'] for x in cap]+[i['x0']])
        base=f'{OUT}/{pid}_Q{q:03d}_{l}'
        subprocess.run(['pdftoppm','-r','150','-f',str(pg),'-l',str(pg),'-x',str(int((x0-3)*150/72)),'-y',str(int((i['top']-3)*150/72)),'-W',str(int((x1-x0+6)*150/72)),'-H',str(int((y1-i['top']+6)*150/72)),'-png','-singlefile',pdf,base])
        print(l,'ok',[round(v) for v in (x0,i['top'],x1,y1)],'legenda:',' '.join(x['text'] for x in cap)[:80])
