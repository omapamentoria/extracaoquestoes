#!/usr/bin/env python3
# UERJ, depois do roda_lote: tira o rodapé de disciplina/área que o extrator deixa colado no fim da última alternativa
# ("... LINGUAGENS", "... CIÊNCIAS DA NATUREZA", "... TEXTO BASE", "**biologia**"). Idempotente. Uso: uerj_pos.py <banco>
import json,glob,re,sys
B=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes'
CAPS=r'(?:LINGUAGENS(?:\s+(?:Espanhol|Franc[êe]s|Ingl[êe]s))?|MATEM[ÁA]TICA|CI[ÊE]NCIAS DA NATUREZA|CI[ÊE]NCIAS HUMANAS|TEXTO BASE|Texto Base|ESPANHOL|FRANC[ÊE]S|INGL[ÊE]S|L[ÍI]NGUAS ESTRANGEIRAS|L[ÍI]NGUA PORTUGUESA E LITERATURA)'
RE1=re.compile(r'(?:\s|\\n)*\**\s*'+CAPS+r'\s*\**\s*$')
RE2=re.compile(r'(?:\s)*\*\*\s*(?:biologia|f[ií]sica|qu[ií]mica|hist[óo]ria|geografia|matem[áa]tica|l[ií]ngua portuguesa e literatura|l[ií]nguas estrangeiras|espanhol|franc[êe]s|ingl[êe]s)\s*\*\*\s*$',re.I)
RE3=re.compile(r'^\s*\**\s*'+CAPS+r'\s*\**\s*(?=\{\{img:)')   # alternativa-figura: rótulo antes da imagem
n=0
for f in glob.glob(B+'/final/partes/*.json'):
    raw=open(f).read(); compacto=raw.startswith('[{'); d=json.loads(raw); ch=False
    for q in d:
        if q.get('exam')!='UERJ' or not q.get('alternativas'): continue
        a=q['alternativas'][-1]; t=a['texto']
        for _ in range(2):
            t2=RE3.sub('',RE2.sub('',RE1.sub('',t)))
            if t2==t: break
            t=t2
        t=t.rstrip()
        if t!=a['texto'] and t.strip(): a['texto']=t; ch=True; n+=1
    if ch:
        if compacto: json.dump(d,open(f,'w'),ensure_ascii=False)
        else: json.dump(d,open(f,'w'),ensure_ascii=False,indent=0)
print('alternativas limpas:',n)
