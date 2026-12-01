import json,glob,re,sys
R='/home/user/extracaoquestoes'
NOISE=re.compile(r"^\W*(?:\*\*)?(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–()0-9]+\(QUEST[ÕO]ES[^*]*|(?:LINGUAGENS|CIÊNCIAS|MATEMÁTICA E|MATEMÁTICA)[^*\n]*TECNOLOGIAS[^*\n]*|GABARITO RASCUNHO|ATENÇÃO!|ESTA PÁGINA[^*]*|NÃO CONTIVER[^*]*|COORDENADORIA[^*]*)(?:\*\*)?\W*$")
START=re.compile(r"^\*{0,2}(INSTRU|Instru|PASSAGE|TEXTO|Texto|Poema|Fragmento|Lira|LÍNGUA ESTRANGEIRA|LINGUAGENS|CIÊNCIAS|GABARITO|ATENÇÃO|[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–]+\(QUEST)")
def tail(q):
    last=q['alternativas'][-1]['texto'] if q['alternativas'] else ''
    last=re.sub(r"[ \t]+(?=\*\*(?:INSTRU|Instru|LÍNGUA ESTRANGEIRA|PASSAGE|TEXTO|GABARITO|[A-ZÁÉÍÓÚÂÊÔÃÕÇ/ ,\-–]+\(QUEST))",r"\n\n",last)
    ps=last.split('\n\n'); k=next((i for i in range(1,len(ps)) if START.match(ps[i])),None)
    inalt=ps if k is None else ps[:k]; tl=[] if k is None else ps[k:]
    return inalt,tl+[p for p in (q.get('apos_alternativas') or '').split('\n\n') if p.strip()]
if __name__=='__main__':
    for pid in sys.argv[1:]:
        D=glob.glob(f'{R}/_banco/questoes/UFLA/*/{pid}')[0]
        for i,q in enumerate(json.load(open(D+'/questoes.json'))):
            ia,tl=tail(q)
            if tl: print(pid,i,q['numero'],q.get('idioma') or '','\n   '+'\n   '.join(('X ' if NOISE.match(b) else '- ')+b[:90].replace('\n','/')+f' [{len(b)}]' for b in tl))
