import pandas as pd,json,glob,re,numpy as np
S='/tmp/claude-0/-home-user-extracaoquestoes/da4e667d-1df9-5a76-89ca-14870495c933/scratchpad/'
b=pd.read_pickle(S+'banco.pkl'); b['pid']=b.orig.str.extract(r'^(P\d+)')
b['num']=pd.to_numeric(b.number.astype(str).str.extract(r'^(\d+)')[0],errors='coerce')
b['ord']=pd.to_numeric(b.pco,errors='coerce')
c=pd.read_csv('_banco/catalogo.csv',sep=';',encoding='utf-8-sig',dtype=str)
c['N']=pd.to_numeric(c.questoes_estimadas,errors='coerce')
# drive2 -> antigo
d2={}
for f in glob.glob('_banco/catalogo_drive2/*.json'):
    try: L=json.load(open(f))
    except: continue
    if not isinstance(L,list): continue
    for r in L:
        if isinstance(r,dict) and r.get('ja_no_drive_antigo') and r.get('id'):
            for o in str(r['ja_no_drive_antigo']).replace(',',' ').split(): d2.setdefault(o,set()).add(r['id'])
print('drive2 ligados ao antigo',len(d2))
dup=c[c.duplicata_de.notna()].set_index('id').duplicata_de.to_dict()
units=c[(c.papel=='prova')&(c.status=='a extrair')].copy()
bypid={k:g for k,g in b[b.pid.notna()].groupby('pid')}
out=[]
for _,u in units.iterrows():
    pids={u.id}|{k for k,v in dup.items() if v==u.id}|d2.get(u.id,set())
    g=pd.concat([bypid[p] for p in pids if p in bypid]) if any(p in bypid for p in pids) else b.iloc[0:0]
    nrow=len(g); nnum=g.num.nunique(); npc=(g.pc!='').sum()
    ordens_ok=False;M=0;fonte=''
    if npc:
        gg=g[g.pc!='']
        ok=True
        for k,h in gg.groupby('pc'):
            o=sorted(h.ord.dropna().astype(int).unique())
            if not o or o!=list(range(o[0],o[0]+len(o))) or o[0] not in (1,91): ok=False
            M+=len(o)
        ordens_ok=ok
        fonte='drive novo' if gg.pid.map(lambda p:int(p[1:])>=4238).any() else 'drive antigo'
    N=u.N
    gabr=pd.notna(u.gabarito_ids) or pd.notna(u.resolucao_ids) or pd.notna(u.padrao_ids)
    txt=u.texto
    disc='discursiv' in (str(u.arquivo)+str(u.caminho)).lower() or 'redação' in str(u.arquivo).lower() or 'redacao' in str(u.arquivo).lower()
    if nrow and npc==nrow and ordens_ok: cat='A' if fonte=='drive antigo' else 'D'
    elif nrow: cat='B'
    else: cat='C'
    motivoE=[]
    if not gabr: motivoE.append('sem gabarito')
    if txt!='ok': motivoE.append('escaneada/sem texto' if 'sem_texto' in str(txt) else 'texto '+str(txt))
    if disc: motivoE.append('discursiva/redação')
    if cat=='C' and motivoE: cat='E'
    falta = (max(int(N)-nnum,0) if pd.notna(N) else np.nan) if cat in 'BCE' else 0
    if cat in 'BCE' and pd.isna(N): falta=np.nan
    out.append(dict(pid=u.id,cat=cat,tipo=u.tipo_fonte,grupo=u.grupo,banca=u.vestibular,inst=u.instituicao,ano=u.ano,edicao=u.edicao,dia=u.dia,caderno=u.caderno,simulado_n=u.simulado_n,
      N_catalogo=N,q_banco=nrow,numeros_distintos=nnum,q_com_prova_completa=npc,M_completa=M,fonte_completa=fonte,falta=falta,tem_gabarito_cat=gabr,motivoE='; '.join(motivoE),arquivo=u.arquivo,caminho=u.caminho))
R=pd.DataFrame(out);R.to_pickle(S+'R.pkl');
import os;os.makedirs('_banco/pesquisa_drive_antigo',exist_ok=True)
R.to_csv('_banco/pesquisa_drive_antigo/provas_drive_antigo.csv',index=False,encoding='utf-8-sig')
print(R.cat.value_counts())
print(R.groupby('cat').agg(provas=('pid','size'),N=('N_catalogo','sum'),qb=('q_banco','sum'),falta=('falta','sum'),Ndesc=('N_catalogo',lambda s:s.isna().sum())))
