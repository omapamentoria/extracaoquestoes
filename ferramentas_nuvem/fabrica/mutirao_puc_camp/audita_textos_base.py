# Auditoria do banco publicado (parte 45): sobras de cabeçalho nas alternativas, faixas sem texto, referências a texto/figura sem nada.
import json,re,collections,sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes/final/partes/banco_parte_45.json'
d=json.load(open(f)); d=d if isinstance(d,list) else d.get('questoes',d); by={q['origem_texto']:q for q in d}
for q in d:
    for a in q['alternativas']:
        if re.search(r'(Leia|Considere|Examine|Observe|Aten[cç][aã]o|Instru[cç][õo]es)[^\n]{0,120}quest[õo]es|^\*\*REDA',a['texto']): print('ALT-SOBRA',q['origem_texto'],a['letra'],a['texto'][-90:].replace('\n',' '))
    if (q.get('apos_alternativas') or '').strip(): print('APOS',q['origem_texto'],q['apos_alternativas'][:80].replace('\n',' '))
hdr=re.compile(r'quest[õo]es(?: de números)? \**(\d+)\**(?:\s*(?:e|a|à)\s*\**(\d+)\**)?')
for q in d:
    m=hdr.search(q['statement'][:1500])
    if m and re.match(r'(Leia|Considere|Examine|Observe|Read|(<u>)?(Aten[cç][aã]o|Instru[cç][õo]es))',q['statement'][:14]):
        pid,n0=q['origem_texto'].split('-Q'); lo=int(m.group(1)); hi=int(m.group(2) or lo)
        for k in range(lo,hi+1):
            o=f"{pid}-Q{k:03d}"
            if o in by and k!=int(n0) and m.group(0) not in by[o]['statement'][:1500]: print('FAIXA',q['origem_texto'],'cobre',lo,hi,'mas',o,'não tem o texto')
ref=re.compile(r'\b(a|na|da|esta|nesta) (tira|tirinha|charge|figura|imagem|gr[aá]fico|tabela|foto|cartaz|mapa|quadro|esquema|ilustra[cç][aã]o)\b|\b(o|no|do|esse|este|desse|deste) (texto|trecho|poema|soneto|excerto|fragmento|documento)\b',re.I)
n=0
for q in d:
    st=q['statement']; tem_img='{{img' in st or any('{{img' in a['texto'] for a in q['alternativas'])
    if ref.search(st[-500:]) and not tem_img and len(st)<260 and '|' not in st: n+=1; print('REF?',q['origem_texto'],len(st),st[-100:].replace('\n',' '))
print('REF? total',n)
