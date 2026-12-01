# Confere cada texto-base com a coluna do PDF: palavras do PDF que faltam no texto-base e palavras sobrando.
import json,re,sys,os,glob,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfplumber
R='/home/user/extracaoquestoes'
CAT={x['id']:x for x in json.load(open(R+'/_banco/catalogo_drive2/2030_unisa_ajustes.json'))}
ANO={"P7441":2020,"P7443":2023,"P7449":2023,"P7452":2024,"P7459":2024,"P7461":2025,"P7467":2026,"P7470":2026,"P7475":2027}
def norm(s):
    s=re.sub(r'<[^>]+>|\{\{[^}]+\}\}|[*_\\]','',s); s=s.replace('­','')
    return re.findall(r'[0-9A-Za-zÀ-ÿ]+',s.lower())
for pid in (sys.argv[1:] or ANO):
    D=f"{R}/_banco/questoes/Unisa (Santo Amaro)/{ANO[pid]}/{pid}/"; tbs=json.load(open(D+'textos_base.json')); pdf=pdfplumber.open(f"{R}/{CAT[pid]['caminho']}")
    for t in tbs:
        head=t['texto'].split('\n\n')[0]; hk=norm(head)[-3:]
        ok=False
        for pg in sorted(set((t.get('paginas') or [])+[p+1 for p in (t.get('paginas') or [])])):
            if pg<1 or pg>len(pdf.pages): continue
            for c,(x0,x1) in enumerate(((0,297),(298,595))):
                L=pdf.pages[pg-1].crop((x0,0,x1,841)).extract_text_lines()
                h=[i for i,l in enumerate(L) if norm(l['text'])[-3:]==hk or (hk and norm(' '.join(m['text'] for m in L[i:i+2]))[-3:]==hk and i+1<len(L) and False)]
                if not h: continue
                h=h[0]
                # fim: a próxima linha de "(fonte)" ou o cabeçalho de questão "01".."40" sozinho
                f=next((i for i in range(h+1,len(L)) if re.match(r'^\(.*\)$',L[i]['text'].strip()) or re.match(r'^\d\d$',L[i]['text'].strip())),len(L))
                pdft=collections.Counter(norm(' '.join(l['text'] for l in L[h+1:f+1]))); tt=collections.Counter(norm(t['texto'].split('\n\n',1)[1] if '\n\n' in t['texto'] else ''))
                falta=sum((pdft-tt).values()); sobra=sum((tt-pdft).values())
                print(f"{t['id']:12s} pág{pg} col{c} pdf={sum(pdft.values())} tb={sum(tt.values())} falta={falta} sobra={sobra}",'' if falta+sobra<4 else ' <<<', list((pdft-tt))[:8],list((tt-pdft))[:8] if falta+sobra>=4 else '')
                ok=True; break
            if ok: break
        if not ok: print(f"{t['id']:12s} cabeçalho não localizado:",head[-60:])
