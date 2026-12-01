#!/usr/bin/env python3
# Hifen de quebra de linha: decide pelo vocabulario do proprio banco (27 mil questoes). Junta "compro-vavam"->"comprovavam"
# quando a forma junta existe no banco e a hifenizada nao; mantem enclitico (tornou-se). Duvida = fica para leitura manual.
import json,glob,re,collections,os
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/uel.json'
V=collections.Counter()
for f in glob.glob('/home/user/banco-de-questoes/final/partes/*.json'):
    for q in json.load(open(f)):
        t=(q.get('statement') or '')+' '+' '.join(str(q.get(k) or '') for k in ('option_a','option_b','option_c','option_d','option_e'))
        for w in re.findall(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*",t): V[w.lower()]+=1
ENC={'se','lhe','lhes','o','a','os','as','lo','la','los','las','nos','vos','me','te','no','na','nas','nos','á','ás'}
c=json.load(open(CF)); ok=man=0; manual={}
for f in sorted(glob.glob(R+'/_banco/pendentes/uel/*.json')):
    d=json.load(open(f)); tipos=[m['tipo'] for m in d['motivos']]
    if 'hífen' not in tipos or d['origem'] in c: continue
    txt=d['statement']+' '+' '.join(a.get('texto','') if isinstance(a,dict) else str(a) for a in d['alternativas'])+' '+d.get('apos_alternativas','')
    toks=set(re.findall(r"[A-Za-zÀ-ÿ]+-[a-zà-ÿ]+",txt)); subs=[]; duv=[]
    for t in sorted(toks):
        t0=t; a,b=t.lower().split('-',1); j=a+b; t=t.lower()
        if b in ENC or V[t]>=2: continue          # enclitico ou composto conhecido: mantem
        PRE={'bio','neo','auto','micro','macro','anti','semi','super','hiper','hipo','infra','intra','extra','ultra','pseudo','poli','multi','pre','pro','re','co','contra','geo','eco','socio','psico','sub','inter','ante','arqui','mono','pan','retro','sobre','tele','trans','vice','agro','foto','termo','eletro','hidro','neuro','radio','zoo','supra','proto','paleo','meta','mini','mega','maxi','omni','des','tri','bi','uni','di','sin','sim','epi','endo','exo','para','peri','ana','cata'}
        if V[t]>=1 and V[j]==0 and not (V[a]<3 and V[b]<3): continue          # composto que existe com hifen no banco
        if V[j]>=1 or (V[a]<3 and V[b]<3) or (a in PRE and b[0] not in 'hrs'+a[-1]) : subs.append([r'(?<![A-Za-zÀ-ÿ])'+t0+r'(?![A-Za-zÀ-ÿ])',t0.replace('-','',1)])
        elif V[a]>=3 and V[b]>=3: continue          # dois vocabulos comuns: composto
        else: duv.append(t)
    if duv: manual[d['origem']]=duv; continue
    c[d['origem']]={'motivo':'hífen conferido pelo vocabulário do banco: '+(', '.join(a[1] for a in subs) if subs else 'nenhuma palavra quebrada (compostos/enclíticos)')}
    if subs: c[d['origem']]['texto_sub']=subs
    ok+=1
json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
json.dump(manual,open(R+'/_fabrica_tmp/uel_hifen_manual.json','w'),ensure_ascii=False,indent=1)
print('resolvidos',ok,'manuais',len(manual))
