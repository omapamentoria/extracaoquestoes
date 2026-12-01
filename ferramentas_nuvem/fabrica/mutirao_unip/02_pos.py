# Depois do roda_lote: (1) aplica correcoes/unip_classif.txt na parte 65 (o publica.py não regrava questões já publicadas);
# (2) nome da instituição/prova no padrão pedido: "UNIP 2024 regular - dia 1".
import json,glob,re
B='/home/user/banco-de-questoes/final/partes'; R='/home/user/extracaoquestoes'
mapa={}
for f in glob.glob(B+'/*.json'):
    for q in json.load(open(f)):
        s=q.get('subassunto_codigo')
        if s and s not in mapa: mapa[s]=(q['area_codigo'],q['materia_codigo'],q['assunto_codigo'])
fp=B+'/banco_parte_65.json'; qs=json.load(open(fp)); por={q['origem_texto']:q for q in qs}
n=0
for l in open(R+'/ferramentas_nuvem/fabrica/correcoes/unip_classif.txt'):
    if l.strip() and not l.startswith('#'):
        o,s=l.split(); q=por[o]
        if q['subassunto_codigo']!=s:
            q['area_codigo'],q['materia_codigo'],q['assunto_codigo']=mapa[s]; q['subassunto_codigo']=s; n+=1
for q in qs:
    q['exam']='UNIP'; q['vestibular']='UNIP'
    q['prova_completa']=q['prova_completa'].replace('UNIP - MEDICINA','UNIP')
json.dump(qs,open(fp,'w'),ensure_ascii=False,indent=1)
print('classif trocadas',n)

# (3) lacunas que o extrator perdeu (conferidas no recorte; o número de lacunas = partes das alternativas)
B_='______________'
LAC={
 'P7318-Q033':'O casal Clara e Henrique tiveram dois filhos. A testagem do tipo sanguíneo, referente ao sistema ABO, revelou que os dois filhos desse casal tinham fenótipos diferentes entre si; os pais de Clara são homozigotos dominantes e apresentam fenótipos sanguíneos diferentes e Henrique é homozigoto recessivo. Logo, conclui-se que os dois filhos do casal certamente são %s e que uma eventual transfusão sanguínea entre eles %s reação de aglutinação, pois as hemácias do doador %s que reagem com %s presentes no plasma do receptor.\n\nAs lacunas do texto são preenchidas, respectivamente, por:'%((B_,)*4),
 'P7318-Q036':'O mineral fluorita é formado pela união dos elementos cálcio e flúor. A fluorita é, portanto, um composto %s, de fórmula %s, no qual o %s é o elemento mais eletronegativo.\n\nAs lacunas do texto são preenchidas, respectivamente, por:'%((B_,)*3),
 'P7320-Q033':'A figura representa um importante fenômeno que ocorre em células eucarióticas.\n\n{{img:1}}\n\nO fenômeno apresentado na figura é denominado %s, em que a organela X é o %s, rico em enzimas que são sintetizadas no %s.\n\nAs lacunas do texto são preenchidas, respectivamente, por:'%((B_,)*3),
}
# (4) texto em prosa com linha partida em parágrafo novo ("podia me\n\nesclarecer." / "capi-\n\ntal"); poemas e letras de canção ficam como estão
POEMAS={'P7320-Q007','P7320-Q008','P7320-Q009','P7320-Q010','P7320-Q018','P7322-Q008','P7322-Q009','P7322-Q010','P7318-Q003','P7318-Q004','P7318-Q005'}
CL={'se','me','te','lhe','lhes','nos','vos','o','a','os','as','lo','la','los','las','no','na','nas'}
def prosa(t):
    t=re.sub(r'([A-Za-zÀ-ÿ]{2,})-\n\n([a-zà-ÿ]+)',lambda m:m.group(1)+'-'+m.group(2) if m.group(2) in CL else m.group(1)+m.group(2),t)
    return re.sub(r'(?<=[^\s.!?:;”"…)\]>])(  )?\n\n(?=[a-zà-ÿ])',' ',t)
qs=json.load(open(fp)); mud=[]
for q in qs:
    o=q['origem_texto']
    if o in LAC: q['statement']=LAC[o]; mud.append(o+'*')
    elif o not in POEMAS:
        n=prosa(q['statement'])
        if n!=q['statement']: q['statement']=n; mud.append(o)
json.dump(qs,open(fp,'w'),ensure_ascii=False,indent=1)
print('texto ajustado:',mud)

# (5) hífens de quebra de linha que sobraram nas questões "prontas" (conferidos no texto)
HIF=[('@tirinhadearman-dinho','@tirinhadearmandinho'),('legi-timador','legitimador'),('avil-tadas','aviltadas')]
qs=json.load(open(fp)); k=0
for q in qs:
    for a,b in HIF:
        if a in q['statement']: q['statement']=q['statement'].replace(a,b); k+=1
json.dump(qs,open(fp,'w'),ensure_ascii=False,indent=1); print('hifens',k)
