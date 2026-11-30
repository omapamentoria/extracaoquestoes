# Monta os pacotes de conferência (texto publicado x recorte da página) para o mutirão: _banco/pendentes/uece/revisao/lote_NN.md
# Uso: pacote.py <tam> PID...      (lê o Banco-de-questoes/final/partes/banco_parte_55.json)
import json,glob,os,sys,re
R='/home/user/extracaoquestoes'; B='/home/user/banco-de-questoes/final/partes/banco_parte_55.json'
tam=int(sys.argv[1]); pids=sys.argv[2:]
Q=[q for q in json.load(open(B)) if q['origem_texto'].split('-Q')[0] in pids]
OUT=R+'/_banco/pendentes/uece/revisao'; os.makedirs(OUT,exist_ok=True)
for f in glob.glob(OUT+'/lote_*.md'): os.remove(f)
rec={}; own={}
for pid in pids:
    for qf in glob.glob(f'{R}/_banco/questoes/UECE/*/{pid}/questoes.json'):
        D=os.path.dirname(qf)
        for q in json.load(open(qf)): rec[q['id']]=[D+'/'+r for r in q.get('recortes',[])]; own[q['id']]=re.sub(r'\s+',' ',q['enunciado'])[:35]
def corpo(q):
    s=q['statement']; alts=q['alternativas']
    if isinstance(alts,str): alts=json.loads(alts.replace("'",'"')) if False else eval(alts)
    if len(s)>1500:
        o=own.get(q['origem_texto'],''); i=-1
        if o:
            flat=re.sub(r'\s+',' ',s); j=flat.rfind(o)
            if j>=0:
                # posicao correspondente no texto original: conta caracteres nao-espaco
                k=len(re.sub(r'\s','',flat[:j])); c=0
                for i,ch in enumerate(s):
                    if not ch.isspace():
                        if c==k: break
                        c+=1
        s='[... texto-base omitido ...] '+(s[i:] if i>0 else s[-1200:])
    return s+'\n'+'\n'.join(f"  {a['letra']}) {a['texto']}" for a in alts)
INSTR="""# Conferência UECE — lote %s (%d questões)
Para CADA questão abaixo: abra o(s) recorte(s) (imagem da página) e compare com o texto publicado. Procure: fórmula/símbolo/fração/raiz/expoente errado ou
faltando, linha de sistema/equação faltando, alternativa errada/trocada/misturada com outro texto (nota, quadro), texto sobrando (RASCUNHO, título de
outra disciplina), figura/tabela/gráfico que deveria estar e não está ({{img:N}}), palavra cortada com hífen (kantia- nas), lacuna sem traços.
O texto-base compartilhado (Texto I/II, textos de língua) está fora deste exame: ignore-o.
Escreva `_banco/pendentes/uece/revisao/resp_%s.json` com UM objeto: {"ok":["origem",...], "corrigir":{"origem":{"motivo":"o que está errado e como conferiu no recorte", ...}}}.
Toda questão deve estar em "ok" OU em "corrigir". Campos de correção (formato do corr.py): "statement_sub":[["regex que casa EXATAMENTE 1 vez","texto certo"]],
"alt_sub":{"B":["regex","texto"]}, "alternativas":{"C":"texto inteiro"}, "texto_sub":[["regex","texto"]] (troca em tudo), "remove_imagens":[N].
Fórmulas em KaTeX entre \\\\( \\\\) (como já está no texto). NÃO use \\A no começo do enunciado (o texto-base vem antes). Cópia fiel, nada inventado: na dúvida, ponha
a questão em "duvida":{"origem":"o que não deu para ler"}. Nunca mude gabarito. Resposta final: só diga quantas ok/corrigir/dúvida.
"""
for i in range(0,len(Q),tam):
    L=Q[i:i+tam]; n=i//tam+1
    t=INSTR%(f'{n:02d}',len(L),f'{n:02d}')
    for q in L:
        t+=f"\n---\n## {q['origem_texto']} (gabarito {q['gabarito']})\nrecortes: {', '.join(rec.get(q['origem_texto'],[]))}\n```\n{corpo(q)}\n```\n"
    open(f'{OUT}/lote_{n:02d}.md','w').write(t)
print(len(Q),'questões em',(len(Q)+tam-1)//tam,'lotes')
