# UFPEL/PAVE: limpeza de tudo que o extrator deixa em TODAS as questoes (rodar ANTES do roda_lote, sem --reextrai; idempotente):
#  - ponto do numero de questao ("25.") que sobra no inicio do enunciado sai;
#  - "(f) I.R." (alternativa "Ignoro a resposta": nao faz parte da questao) sai de enunciado, alternativas, apos_alternativas e textos-base;
#  - hifen suave do PDF: "a\xad b" (quebra de linha) junta, "a\xadb" (hifen de palavra/endereco) vira "-".
import json,glob,re,sys
R='/home/user/extracaoquestoes'
IR=re.compile(r'[ \t]*\(f\)\s*I\.?\s*R\.?(?=\s|$|\*)')
def lim(t):
    if not isinstance(t,str): return t
    t=IR.sub('',t); t=re.sub(r'\xad[ \t]+','',t); t=t.replace('\xad','-'); return t.rstrip() if t.strip()=='' else re.sub(r'[ \t]+\n','\n',t)
n=0
for f in glob.glob(R+'/_banco/questoes/UFPEL/*/P*/questoes.json'):
    qs=json.load(open(f)); mud=False
    for q in qs:
        for k in ('enunciado','apos_alternativas'):
            v=lim(q.get(k))
            if k=='enunciado' and v: v=re.sub(r'\A\s*\.[ \t]*(\n+|(?=\S))','',v)   # "25." (numero com ponto, provas de dez/2022 e 2023): o ponto do numero sobrou no inicio
            if v!=q.get(k): q[k]=v; mud=True
        for a in q['alternativas']:
            v=lim(a['texto']).strip()
            if v!=a['texto']: a['texto']=v; mud=True
    if mud: json.dump(qs,open(f,'w'),ensure_ascii=False,indent=1); n+=1
    tf=f.replace('questoes.json','textos_base.json'); tb=json.load(open(tf)); m2=False
    for t in tb:
        v=lim(t.get('texto'))
        if v!=t.get('texto'): t['texto']=v; m2=True
    if m2: json.dump(tb,open(tf,'w'),ensure_ascii=False,indent=1)
print('provas alteradas:',n)
