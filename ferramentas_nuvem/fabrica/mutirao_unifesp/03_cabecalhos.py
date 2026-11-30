# Mutirão Unifesp, passo 3 (rodar depois do 01 e do 02): (a) primeira linha do cabeçalho do soneto "Luva abandonada" (2025, Q12–15),
# que o extrator perdeu; (b) palavra partida no meio com hífen + quebra de parágrafo ("dis-⏎⏎se" = disse), que o extrator não sinalizou;
# (c) lacunas do texto da Q18 de 2019 (o PDF desenha o traço da lacuna; o extrator o perdeu).
import json,glob,re
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/unifesp.json'
C=json.load(open(CF)); CAS={}
for f in glob.glob(R+'/_fabrica_tmp/unifesp_snap/int_P*.json'):
    d=json.load(open(f)); CAS.update({x['origem_texto']:x['id_banco'] for x in d['casadas']})
for o in [o for o in C if isinstance(C[o],dict) and C[o].get('_script')=='03_cabecalhos']: del C[o]
C.setdefault('_casa',{})
def entrada(o,motivo):
    e=C.get(o) or {'_script':'03_cabecalhos'}
    e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    if o in CAS: e['atualiza_texto']=True
    C[o]=e; return e
for n in (12,13,14,15):
    e=entrada(f'P9876-Q{n:03d}','cabeçalho conferido no texto do PDF: a primeira linha ("Leia o soneto “Luva abandonada”, de Alberto de Oliveira,") ficou fora e o enunciado começava em "para responder…"; reposta')
    e.setdefault('statement_sub',[]).append(['\\Apara responder às questões','Leia o soneto “Luva abandonada”, de Alberto de Oliveira, para responder às questões'])
# (b) hífen + quebra de parágrafo no meio da palavra (todas conferidas à mão: nenhuma é ênclise)
PALAVRAS={'Belisá-rio':'Belisário','bisca-tes':'biscates','cai-xeiros':'caixeiros','con-cluir':'concluir','dis-se':'disse','insa-tisfeito':'insatisfeito','pri-meiro':'primeiro','sar-rafo':'sarrafo','ter-ceiro':'terceiro'}
for f in sorted(glob.glob(R+'/_fabrica_tmp/unifesp_snap/int_P*.json')):
    d=json.load(open(f))
    for r in d['novas']+[x['registro'] for x in d['casadas']]:
        o=r['origem_texto']; tudo=[r['statement'],r['apos_alternativas'] or '']+[a['texto'] for a in r['alternativas']]+r['fontes']; ach=set()
        for s in tudo:
            for m in re.finditer(r'([A-Za-zÀ-ÿ]+)-[ \t]*\n+[ \t]*([a-zà-ÿ]+)',s): ach.add(m.group(1)+'-'+m.group(2))
        if ach:
            assert ach<=set(PALAVRAS),(o,ach)
            e=entrada(o,'palavra partida no meio (hífen + quebra de parágrafo) juntada: '+', '.join(PALAVRAS[a] for a in sorted(ach)))
            e.setdefault('texto_sub',[]).extend([[re.escape(a.split('-')[0])+r'-[ \t]*\n+[ \t]*'+re.escape(a.split('-')[1]),PALAVRAS[a]] for a in sorted(ach)])
e=entrada('P9842-Q018','lacunas conferidas no recorte do PDF: são traços (linhas) no texto e o extrator os perdeu; postas como ______')
e.setdefault('texto_sub',[]).extend([[r'Os\s*\n\n\s*haviam','Os ______ haviam'],[r'Os\s*\n\n\s*,\s*ao contrário','Os ______, ao contrário']])
for o,e in C.items():
    if isinstance(e,dict) and e.get('atualiza_texto') and o in CAS: C['_casa'].setdefault(o,[CAS[o],'mesma questão; só o texto foi corrigido'])
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1); print('ok')
