#!/usr/bin/env python3
# UERJ: junta em correcoes/uerj.json (1) as correções manuais de ferramentas_nuvem/fabrica/correcoes_parciais_uerj/*.json
# ({origem_texto: {...motivo...}}), (2) "_casa" automático: questão extraída que casa (semelhança <0.97) com a MESMA questão
# (mesmo número) do banco antigo, (3) a Q60 de cada prova: a Tabela Periódica da última página (imagens + título) sai da questão.
# Idempotente; rodar depois do roda_lote (usa _fabrica_tmp/uerj/int_*.json) e rodar o roda_lote de novo.
import json,glob,re,os,sys
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/uerj.json'; C=json.load(open(CF))
PARC=R+'/ferramentas_nuvem/fabrica/correcoes_parciais_uerj'
manual={}
for f in sorted(glob.glob(PARC+'/*.json')): manual.update(json.load(open(f)))
casa=C.setdefault('_casa',{})
for f in glob.glob(R+'/_fabrica_tmp/uerj/int_P*.json'):
    d=json.load(open(f))
    for c in d['casadas']:
        if float(c['sim'])<0.97 and str(c['numero'])==str(c['num_banco']): casa[c['origem_texto']]=[int(c['id_banco']),'mesma questão do banco antigo (mesmo número, semelhança %s), conferida'%c['sim']]
TAB=r'(?is)\s*\**cla\w*ca\w*\s+peri\w+\s+dos\s+elem\w+\**\s*\(Adaptado da IUPAC\s*-\s*20\d\d\)(\s*\{\{img:\d+\}\})*'
for f in glob.glob(R+'/_banco/questoes/UERJ/*/P*/questoes.json'):
    pid=f.split('/')[-2]
    if pid in ('P8590','P8625'): continue
    qs=json.load(open(f)); mx=max([i['pagina'] for q in qs for i in q['imagens']]+[0])
    q=[x for x in qs if x['numero']==60 and not x.get('idioma')][0]; oid=q['id']
    if oid in manual: continue
    rem=[k for k,i in enumerate(q['imagens'],1) if i['pagina']==mx]
    C[oid]={'motivo':'Tabela Periódica (última página) e o título dela saem da Q60: não fazem parte da questão','texto_sub':[[TAB,'']],'remove_imagens':rem}
C.update(manual)
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print(len(casa),'casas;',len(manual),'manuais')
