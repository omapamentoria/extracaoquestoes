#!/usr/bin/env python3
# Texto-base compartilhado ("Leia ... e responda às questões de N a M"): o extrator só ligou à 1ª questão do grupo. Copia o texto-base
# (tudo antes do enunciado próprio da questão N) para as questões N+1..M que ainda não o têm. Roda depois do 04. Idempotente.
import json,re,glob,sys,os
B=(sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes'); P=B+'/final/partes/banco_parte_79.json'
raw=open(P).read(); compact=raw.count("\n")<=1; Q=json.load(open(P)); R='/home/user/extracaoquestoes'
by={q['origem_texto']:q for q in Q}
RX=re.compile(r'^\s*((?:Leia|Observe|Analise|Examine|Considere|Releia|Para responder)[^.]{0,300}?quest(?:ões|ão)\s+(?:de\s+)?(?:(\d{1,2})\s*)?(?:a|e)\s*(\d{1,2})\s*\.)',re.S)
norm=lambda s:re.sub(r'\s+',' ',s or '').strip()
def ext(pid,num):
    f=glob.glob(f'{R}/_banco/questoes/UEL/*/{pid}/questoes.json')[0]
    for x in json.load(open(f)):
        if x['numero']==num: return x['enunciado']
n=0; rel=[]
for o,q in sorted(by.items()):
    pid,num=o.split('-Q'); num=int(num); m=RX.match(q['statement'])
    if not m or (m.group(2) and int(m.group(2))!=num): continue
    a,b=num,int(m.group(3))
    if b<=a or b-a>9: continue
    lead=norm(m.group(1))[:30]
    e=norm(ext(pid,num) or ''); st=q['statement']
    # posição do enunciado próprio dentro do texto publicado (compara sem espaços)
    key=re.sub(r'\W+','',e)[:35]
    if len(key)<15: rel.append((o,'sem enunciado')); continue
    flat=''; idx=[]
    for i,ch in enumerate(st):
        if re.match(r'\w',ch): flat+=ch; idx.append(i)
    pos=flat.find(key)
    if pos<0: rel.append((o,'enunciado não achado')); continue
    base=st[:idx[pos]].strip()
    if len(base)<30: continue
    nimg=len(re.findall(r'\{\{img:\d+\}\}',base)); nf=len(re.findall(r'\{\{fonte:\d+\}\}',base))
    imgs=[i for k,i in enumerate(q.get('imagens') or [],1) if '{{img:%d}}'%k in base]; fts=[f for k,f in enumerate(q.get('fontes') or [],1) if '{{fonte:%d}}'%k in base]
    if len(imgs)!=nimg or len(fts)!=nf: rel.append((o,'imagens/fontes não casam')); continue
    for k in range(a+1,b+1):
        f=by.get(f'{pid}-Q{k:03d}')
        if not f or lead in norm(f['statement']): continue
        sh=lambda t,ni,nf_:re.sub(r'\{\{fonte:(\d+)\}\}',lambda x:'{{fonte:%d}}'%(int(x.group(1))+nf_),re.sub(r'\{\{img:(\d+)\}\}',lambda x:'{{img:%d}}'%(int(x.group(1))+ni),t))
        f['statement']=base+'\n\n'+sh(f['statement'],nimg,nf)
        for al in f['alternativas']: al['texto']=sh(al['texto'],nimg,nf)
        if f.get('apos_alternativas'): f['apos_alternativas']=sh(f['apos_alternativas'],nimg,nf)
        f['imagens']=imgs+list(f.get('imagens') or []); f['fontes']=fts+list(f.get('fontes') or [])
        if f['imagens']: f['tem_imagem']='sim'
        n+=1
json.dump(Q,open(P,'w'),ensure_ascii=False,**({'separators':(', ',': ')} if compact else {'indent':1}))
print('questões com texto-base copiado',n); print('não resolvidas:',rel)
