# Pacotes de conferência da CLASSIFICAÇÃO: _banco/pendentes/uece/classif/lote_NN.md (fim do enunciado + alternativas + sugestão do vizinho).
# Uso: pacote_classif.py <tam> PID...   (lê banco_parte_55.json e _banco/fabrica/uece/classificacao.json)
import json,os,re,sys,glob
R='/home/user/extracaoquestoes'; B='/home/user/banco-de-questoes/final/partes/banco_parte_55.json'
tam=int(sys.argv[1]); pids=sys.argv[2:]
Q=[q for q in json.load(open(B)) if q['origem_texto'].split('-Q')[0] in pids]
cl=json.load(open(R+'/_banco/fabrica/uece/classificacao.json'))
OUT=R+'/_banco/pendentes/uece/classif'; os.makedirs(OUT,exist_ok=True)
for f in glob.glob(OUT+'/lote_*.md'): os.remove(f)
tax=open(R+'/unificacao/classif/taxonomia.txt').read()
INSTR="""# Conferência da classificação — UECE, lote %s (%d questões)
Para CADA questão: leia o fim do enunciado e as alternativas e decida o subassunto certo da TAXONOMIA (no fim deste arquivo). O vizinho mais parecido erra
cerca de 1 em cada 3: não confie na sugestão. Escolha o código mais específico que descreve o que a questão realmente cobra (conteúdo exigido, não o tema do
texto-base); para as de língua estrangeira (inglês/espanhol/francês) e Português, use o subassunto da habilidade pedida (interpretação, gramática, vocabulário...).
Grave `_banco/pendentes/uece/classif/resp_%s.txt` com UMA linha por questão: `origem CODIGO` (ex.: `P8083-Q001 A098-01`), TODAS as questões do lote (mesmo as que mantém).
Só use códigos que existem na taxonomia. Resposta final: só o número de linhas gravadas e quantas trocou em relação à sugestão.
"""
for i in range(0,len(Q),tam):
    L=Q[i:i+tam]; n=i//tam+1; t=INSTR%(f'{n:02d}',len(L),f'{n:02d}')
    for q in L:
        al=eval(q['alternativas']) if isinstance(q['alternativas'],str) else q['alternativas']
        st=re.sub(r'\{\{[^}]+\}\}','[figura]',q['statement'])[-700:]
        t+=f"\n---\n{q['origem_texto']} | sugestão: {cl.get(q['origem_texto'],{}).get('subassunto')}\n{st}\n"+' | '.join(f"{a['letra']}) {a['texto'][:120]}" for a in al)+'\n'
    t+="\n\n# TAXONOMIA\n"+tax
    open(f'{OUT}/lote_{n:02d}.md','w').write(t)
print(len(Q),'questões em',(len(Q)+tam-1)//tam,'lotes')
