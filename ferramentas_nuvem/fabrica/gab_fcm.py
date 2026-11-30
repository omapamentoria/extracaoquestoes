# Leitor de gabarito da FCM-MG: tabelas "N. L" em colunas por matéria. Números repetidos (51–55: Inglês e Espanhol,
# o da esquerda é Inglês) saem como (n,'inglês') e (n,'espanhol'). "N"/"*"/"Anulada" = anulada.
import re,subprocess,sys
def le(pdf,cor=None):
    h=subprocess.run(["pdftotext","-bbox","-layout",pdf,"-"],capture_output=True,text=True).stdout
    pal=[(float(a),float(b),t) for a,b,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]*)</word>',h)]
    out=[]
    for i,(x,y,t) in enumerate(pal):
        m=re.fullmatch(r"(\d{1,3})\.?",t)
        if not m: continue
        for j in range(i+1,min(i+3,len(pal))):
            x2,y2,t2=pal[j]
            if abs(y2-y)<3 and re.fullmatch(r"[A-E]|N|\*|anulad[ao]|alterado",t2,re.I) and x2>x: out.append((int(m.group(1)),x,"alterado" if t2.lower().startswith("alter") else "anulada" if t2 in("N","*") or t2.lower().startswith("anul") else t2)); break
            if re.fullmatch(r"[A-E]",t) : break
    g={}
    por={}
    for n,x,l in out: por.setdefault(n,[]).append((x,l))
    for n,v in por.items():
        v.sort()
        if len(v)==1: g[(n,None)]=v[0][1]
        else:
            g[(n,"inglês")]=v[0][1]; g[(n,"espanhol")]=v[1][1]; g[(n,None)]=v[0][1]
    return g
if __name__=="__main__":
    g=le(sys.argv[1]); print(len(g),sorted(g.items(),key=str)[:12],[(k,v) for k,v in g.items() if k[1]])
