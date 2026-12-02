import pandas as pd,re,numpy as np
S='/tmp/claude-0/-home-user-extracaoquestoes/da4e667d-1df9-5a76-89ca-14870495c933/scratchpad/'
R=pd.read_pickle(S+'R.pkl');b=pd.read_pickle(S+'banco.pkl'); b['ord']=pd.to_numeric(b.pco,errors='coerce')
def okf(h):
    o=sorted(h.ord.dropna().astype(int).unique()); return bool(o) and o==list(range(o[0],o[0]+len(o))) and o[0] in (1,91)
g=b[b.pc!=''].groupby('pc').agg(exam=('exam','first'),ano=('ano','first'),dia=('dia','first'),ed=('ed','first'),n=('id','size')).reset_index()
g['ok']=g.pc.map(lambda k: okf(b[b.pc==k])) if False else g.pc.map({k:okf(h) for k,h in b[b.pc!=''].groupby('pc')})
g.to_pickle(S+'grupos.pkl'); print('grupos',len(g),'ok',g.ok.sum())
g=g[g.ok].copy(); g['EX']=g.exam.str.upper(); g['cor']=g.pc.str.extract(r'caderno (\w+)')[0]
R['EX']=R.banca.str.upper().str.strip()
R['cat0']=R.cat; R['conf']=''; R['grupo_banco']=''
def nrm(e): return 'regular' if (pd.isna(e) or str(e).startswith('regular')) else ('ppl' if 'PPL' in str(e) else str(e))
for i,u in R.iterrows():
    if u.tipo=='simulado' or u['cat'] in('A','D'):
        if u['cat']=='D': R.at[i,'conf']='alta (PDF do drive novo ligado ao antigo)'
        continue
    if u['cat'] not in ('B','C','E'): continue
    c=g[(g.EX==u.EX)&(g.ano==str(u.ano))]
    if u.EX=='ENEM':
        c=c[c.pc.map(lambda s: ('PPL' in s)==(nrm(u.edicao)=='ppl'))]
    if pd.notna(u.dia) and len(c): c2=c[c.dia.astype(str)==str(u.dia)]; c=c2
    if len(c):
        R.at[i,'cat']='D'; R.at[i,'conf']='média (mesma banca+ano'+('+dia' if pd.notna(u.dia) else '')+(('; cor do banco: '+','.join(sorted(set(c.cor.dropna())))+' / PDF antigo: '+str(u.caderno)) if u.EX=='ENEM' else '')+')'; R.at[i,'grupo_banco']=' | '.join(sorted(c.pc)[:3]); R.at[i,'fonte_completa']='drive novo'; R.at[i,'falta']=0
R.to_pickle(S+'R2.pkl')
R.drop(columns=['EX']).to_csv('_banco/pesquisa_drive_antigo/provas_drive_antigo.csv',index=False,encoding='utf-8-sig')
print(R.cat.value_counts().to_dict()); print(R.groupby('cat').agg(p=('pid','size'),N=('N_catalogo','sum'),falta=('falta','sum'),Nd=('N_catalogo',lambda s:s.isna().sum())))
print(R.groupby(['tipo','cat']).size().unstack(fill_value=0))
