import sys,re;sys.path.insert(0,'.')
import pdfplumber,sc
pid=sys.argv[1]; pdf=pdfplumber.open(sc.R+'/'+sc.CAT[pid]['caminho'])
for n,p in enumerate(pdf.pages,1):
    w=p.width; ev=[]
    for L in p.extract_text_lines():
        t=L['text']
        if re.match(r'^(Quest[ãa]o\s*\d+|QUEST[ÃA]O)',t.strip()) or re.search(r'(Leia|Considere|Observe|Para responder|Examine|Analise)[^.]*(quest|n[uú]mero)',t) or re.match(r'^\(.*(Adaptado|\d{4}\.?\)?)\)?\.?$',t.strip()) and len(t)<90:
            ev.append(f"{'L' if L['x0']<w/2-20 else 'R' if L['x0']>w/2-20 else '?'}{L['x0']:.0f}/{L['top']:.0f}:{t[:60]}")
    print(n,' | '.join(ev))
