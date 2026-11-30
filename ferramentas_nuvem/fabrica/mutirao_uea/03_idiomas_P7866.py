# UEA 2022 (P7866): as questões 09–12 existem em INGLÊS e em ESPANHOL (o aluno escolhe uma). O extrator só viu o inglês e deixou o
# espanhol inteiro (texto + 4 questões) depois da alternativa E da questão 12. Este passo, antes do roda_lote:
#  - marca as de inglês (idioma "inglês", id ...-ING) e cria as de espanhol (idioma "espanhol", id ...-ESP), copiando o texto do PDF;
#  - o gabarito oficial é uma letra só por número (09–12): vale para as duas línguas (conferido pelo conteúdo: A, E, B, D).
import json,re,copy,sys
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
import mutirao_util as U
F='/home/user/extracaoquestoes/_banco/questoes/UEA/2022/P7866/questoes.json'
qs=json.load(open(F))
if any(q.get('idioma') for q in qs): print('já feito'); sys.exit()
by={q['numero']:q for q in qs}
q12=by[12]; apos=U.limpa_base(q12['apos_alternativas'])
E=q12['alternativas'][-1]['texto']; novoE=E.split(' Lee el siguiente')[0]
partes=re.split(r"\*\*Quest[ãa]o (\d\d)\*\*\s*",apos)
base=partes[0].strip(); cab="Lee el siguiente texto para responder a las cuestiones de **09** a **12**."
novas=[]
for i in range(1,len(partes),2):
    n=int(partes[i]); corpo=partes[i+1].strip()
    m=re.split(r"\n\n\(([A-E])\)\s*",corpo); stem=m[0].strip()
    alts=[{"letra":m[k],"texto":re.sub(r"\s*\n+\s*"," ",m[k+1]).strip()} for k in range(1,len(m),2)]
    assert [a['letra'] for a in alts]==list("ABCDE"),(n,alts)
    r=copy.deepcopy(by[n]); r.update(id=f"P7866-Q{n:03d}-ESP",cod=f"Q{n:03d}-ESP",idioma="espanhol",enunciado=cab+"\n\n"+base+"\n\n"+stem,alternativas=alts,apos_alternativas="",imagens=[],fontes=[],alertas=[],gabarito=by[n]['gabarito'],anulada=False)
    novas.append(r)
assert [r['numero'] for r in novas]==[9,10,11,12],[r['numero'] for r in novas]
for n in (9,10,11,12):
    q=by[n]; q['idioma']='inglês'; q['id']=f"P7866-Q{n:03d}-ING"; q['cod']=f"Q{n:03d}-ING"
q12['apos_alternativas']=''; q12['alternativas'][-1]['texto']=novoE
qs=qs+novas
qs.sort(key=lambda q:(q['numero'],q.get('idioma') or ''))
json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1); print('ok',len(qs))
