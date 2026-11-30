# Equações químicas em que o extrator perdeu a seta (reagentes e produtos em linhas separadas): põe "→" no lugar. Idempotente.
# TROCA: questões em que o PDF mostra reagentes -> produtos mas o extrator trouxe as linhas na ordem inversa.
import json,glob,re
R='/home/user/extracaoquestoes'
TROCA={'P7876-Q019','P7883-Q018'}
ST=r'\((?:\*?)(?:g|s|aq|l|ℓ)\*?\)'
def eq(l):
    t=re.sub(r'<[^>]+>|\\\(.*?\\\)',' ',l); t=re.sub(ST,'',t)
    return bool(re.search(ST,l)) and not re.search(r'[a-zà-ú]{4,}',t) and len(l)<140 and not re.search('[→⟶⇌=]',l)
n=0
for F in glob.glob(f'{R}/_banco/questoes/UEA/*/P*/questoes.json')+glob.glob(f'{R}/_banco/questoes/UEA/*/P*/textos_base.json'):
    d=json.load(open(F)); ch=False
    for t in d:
        for k in ('enunciado','texto'):
            s=t.get(k)
            if not s: continue
            L=s.split('\n'); out=[]; i=0
            while i<len(L):
                if eq(L[i]):
                    j=i+1
                    while j<len(L) and not L[j].strip(): j+=1
                    if j<len(L) and eq(L[j]):
                        a,b=L[i].strip(),L[j].strip()
                        if t.get('id') in TROCA: a,b=b,a
                        out.append(f"{a} → {b}"); i=j+1; n+=1; ch=True
                        print(F.split('/')[-2],t.get('numero'),out[-1][:110]); continue
                out.append(L[i]); i+=1
            if ch: t[k]='\n'.join(out)
    if ch: json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
print('equações com seta posta:',n)

# P7884-Q076: potenciais padrão lidos fora de ordem pelo extrator (conferido no PDF, p. 23)
F=glob.glob(f'{R}/_banco/questoes/UEA/*/P7884/questoes.json')[0]; d=json.load(open(F))
for t in d:
    if t['id']=='P7884-Q076' and '→ Cu (s)' not in t['enunciado']:
        a=t['enunciado'].index('Cu<sup>2+</sup> (aq) + 2e'); b=t['enunciado'].index('Ag (s)')+len('Ag (s)')
        novo=("Cu<sup>2+</sup> (aq) + 2e**<sup>–</sup>** → Cu (s)  \nE<sup>0</sup> = + 0,34 V\n\nAg<sup>+</sup> (aq) + 1e**<sup>–</sup>** → Ag (s)  \nE<sup>0</sup> = + 0,80 V")
        t['enunciado']=t['enunciado'][:a]+novo+t['enunciado'][b:]; print('P7884-Q076 refeita')
json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
# P7862-Q079: seta e ΔH grudados na linha seguinte
F=glob.glob(f'{R}/_banco/questoes/UEA/*/P7862/questoes.json')[0]; d=json.load(open(F))
for t in d:
    a="(ℓ)\n\nCaCℓ<sub>2</sub> (*aq*) ∆H = − 82,7 kJ/mol Nesse processo,"
    if t['id']=='P7862-Q079' and a in t['enunciado']:
        t['enunciado']=t['enunciado'].replace(a,"(ℓ) → CaCℓ<sub>2</sub> (*aq*)  ∆H = − 82,7 kJ/mol\n\nNesse processo,"); print('P7862-Q079 refeita')
json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
