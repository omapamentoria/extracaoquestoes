# UNIMES: textos-base que o extrator perdeu ou deixou em apos_alternativas da questao anterior (com a fonte colada nela).
# Casos: P7284 Q1-4 (Senhora), P7288 Q1-3 (poema), P7316 Q1-2 (poema) = texto antes da 1a questao da pagina (lido do PDF);
#        P7299 Q6-8, P7303 Q4-7, P7316 Q3-9 = texto que ficou em apos_alternativas. Tambem completa cabecalhos cortados.
# Rodar ANTES do roda_lote.py (sem --reextrai). Idempotente (marca "m05").
import json,glob,os,re,sys
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/fabrica/mutirao_facisb']
from _extrai_coluna import extrai
def pdf(p): return f'/tmp/claude-0/u/{p}.pdf'
def carrega(p):
    D=glob.glob(f'{R}/_banco/questoes/UNIMES/*/{p}')[0]; return D,json.load(open(D+'/questoes.json')),json.load(open(D+'/textos_base.json'))
def salva(D,qs,tbs): json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
def liga(qs,tbs,p,tb,lo,hi):
    por={q['numero']:q for q in qs}; n=max([int(x['id'].split('-T')[1]) for x in tbs]+[0])+1; tb['id']=f'{p}-T{n}'
    tb.update(alertas=[],faixa_questoes=[lo,hi],questoes=[por[k]['id'] for k in range(lo,hi+1) if k in por],recortes=[],m05=True); tbs.append(tb)
    for k in range(lo,hi+1):
        if k in por: por[k]['textos_base_ids']=(por[k].get('textos_base_ids') or [])+[tb['id']]; por[k]['texto_base_id']=por[k].get('texto_base_id') or tb['id']
def novo(p,tag,header,corpo,fonte,lo,hi,pg=None):
    D,qs,tbs=carrega(p)
    if any(t.get('tag')==tag for t in tbs): return
    tb={'texto':header+'\n\n'+corpo+'\n\n{{fonte:1}}','fontes':[fonte],'imagens':[],'paginas':[pg or 0],'tag':tag}
    liga(qs,tbs,p,tb,lo,hi); salva(D,qs,tbs); print(p,tag,'-> questões',lo,'a',hi)
def tira_fonte(p,n):   # a fonte do texto foi colada no enunciado da questao anterior: sai
    D,qs,tbs=carrega(p); q=[x for x in qs if x['numero']==n][0]
    q['enunciado']=re.sub(r'\{\{fonte:\d+\}\}\s*','',q['enunciado']).strip(); q['fontes']=[]; salva(D,qs,tbs)
def limpa_apos(p,n):
    D,qs,tbs=carrega(p); q=[x for x in qs if x['numero']==n][0]; q['apos_alternativas']=''; salva(D,qs,tbs)
def troca_cab(p,tid,novo_inicio):   # tb que comeca em "para responder ..." ganha o inicio do cabecalho
    D,qs,tbs=carrega(p); t=[x for x in tbs if x['id']==tid][0]
    if t['texto'].startswith('para responder'): t['texto']=novo_inicio+' '+t['texto']; salva(D,qs,tbs); print(p,tid,'cabeçalho completado')
# --- antes da 1a questao (lidos do PDF)
c=extrai(pdf('P7284'),3,(34,25,291,800)).split('\n\n')[1:-1]
novo('P7284','m05_senhora','Leia o trecho de *Senhora*, de José de Alencar, para responder às questões de **01** a **04**.','\n\n'.join(c),'(*Senhora*, 1975. Adaptado.)',1,4,3)
c=extrai(pdf('P7288'),3,(34,25,291,800),'verso').split('\n\n')[1:-1]
novo('P7288','m05_sabias','Leia o poema de Fagundes Varela para responder às questões de **01** a **03**.','\n\n'.join(c),'(*Obras completas*, 1962.)',1,3,3)
c=extrai(pdf('P7316'),3,(34,25,291,245),'verso').split('\n\n')[1:-1]
novo('P7316','m05_teimosia','Leia o poema “Teimosia”, do autor Sérgio Vaz, para responder às questões **01** e **02**.','\n\n'.join(c),'(https://pensador.com)',1,2,3)
c=extrai('/home/user/extracaoquestoes/DRIVE NOVO/Privadas/UNIMES/2021/UNIMES_2021_prova_II.pdf',3,(34,25,291,800)).split('\n\n')[1:-1]
novo('P9886','m05_tempo','Leia o trecho inicial do ensaio “Tempo, tempo, tempo”, de Sergio Paulo Rouanet, para responder às questões de **01** a **04**.','\n\n'.join(c),'(https://artepensamento.com.br. Adaptado.)',1,4,3)
# --- apos_alternativas -> texto-base
def apos(p,n):
    D,qs,tbs=carrega(p); return [x for x in qs if x['numero']==n][0]['apos_alternativas'].strip()
a=apos('P7299',5)
if a:
    corpo=a.split('\n\n',1)[1]
    corpo=re.sub(r'\n\n(?=\S)',lambda m:'  \n' if False else '\n\n',corpo)
    novo('P7299','m05_soneto','Leia o soneto de Vinícius de Moraes para responder às questões de **06** a **08**.',corpo.replace('\n\nSoneto de Fidelidade','\n\n**Soneto de Fidelidade**',1) if False else corpo,'(*Livro de Sonetos*, 1991.)',6,8,5)
    tira_fonte('P7299',5); limpa_apos('P7299',5)
a=apos('P7303',3)
if a:
    h,corpo=a.split('\n\n',1)
    novo('P7303','m05_podcast',h,corpo,'(https://naoinviabilize.com.br/cuidado. Adaptado.)',4,7,3)
    tira_fonte('P7303',3); limpa_apos('P7303',3)
a=apos('P7316',2)
if a:
    novo('P7316','m05_quincas','Leia o capítulo XLI do romance “Quincas Borba”, de Machado de Assis (1839-1908), para responder às questões de **03** a **09**.',a,'(*Obra Completa*, 1994.)\n\n<sup>1</sup> Cruzeiro: constelação do Cruzeiro do Sul.\n\n<sup>2</sup> arrufada: corada.',3,9,3)
    D,qs,tbs=carrega('P7316'); q=[x for x in qs if x['numero']==2][0]
    q['alternativas'][-1]['texto']=re.sub(r'\s*Leia o capítulo XLI.*$','',q['alternativas'][-1]['texto']); salva(D,qs,tbs)
    tira_fonte('P7316',2); limpa_apos('P7316',2)
# --- cabecalhos cortados
troca_cab('P7284','P7284-T2','Leia o poema “Fim”, do poeta português Mário de Sá-Carneiro,')
troca_cab('P7303','P7303-T1','Leia o excerto da letra da canção “Vai, garota”, composta e produzida por Davi Marroquino, Tropkilloz e Mel Duarte e interpretada por um grupo de mulheres, Iza, Lellê e Mari Mello,')
troca_cab('P7303','P7303-T3','Leia o início do conto “Os obedientes”, de Clarice Lispector,')
troca_cab('P7312','P7312-T3','Leia o poema da escritora potiguar Auta de Souza (1876-1901)')
D,qs,tbs=carrega('P7284'); t=[x for x in tbs if x['id']=='P7284-T2'][0]
t['fontes']=[f.replace('espa- nhola','espanhola') for f in t['fontes']]; salva(D,qs,tbs)
