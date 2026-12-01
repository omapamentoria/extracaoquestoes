# FCM-MG Medicina 2022 1º sem. (P6261). Ajustes na extração, lendo as páginas do PDF. Idempotente (rodar antes do roda_lote.py; não usar --reextrai).
# - textos-base: cabeçalhos de seção (QUÍMICA..., BIOLOGIA..., MATEMÁTICA..., FÍSICA..., INGLÊS...) saem; cabeçalho Q11-15 e texto de Inglês valem para todas as questões da faixa
# - Q32: as duas equações de cada alternativa (a segunda coluna tinha ido parar como "texto-base" da Q33)
# - caixas de texto curtas transcritas no lugar da imagem (Q2, Q10, Q11, Q12, Q15, Q24, Q26, Q35); Q47 ângulos; ℓ (Cℓ, (ℓ)); notas de URL
import json,re,os
R='/home/user/extracaoquestoes'; PID='P6261'
D=f'{R}/_banco/questoes/FCM-MG/2022/{PID}/'
qs=json.load(open(D+'questoes.json')); tbs=json.load(open(D+'textos_base.json'))
if any(q.get('_fcm_ajustado') for q in qs): print('já aplicado'); raise SystemExit
por={q['numero']:q for q in qs}; tb={t['id']:t for t in tbs}
def junta(t):
    ps=(t or '').split('\n\n'); out=[]
    for p in ps:
        if out and len(out[-1].split('\n')[-1])>=60 and not re.search(r'[.:;!?”")»…\]>}]$',out[-1].rstrip()) and re.match(r'[a-zà-ú(]',p) and not out[-1].rstrip().endswith('  '):
            out[-1]=out[-1].rstrip()+' '+p
        else: out.append(p)
    return '\n\n'.join(out)
def sub(n,a,b):
    q=por[n]; k=0
    for c in ('enunciado','apos_alternativas'):
        if a in q[c]: q[c]=q[c].replace(a,b); k+=1
    for al in q['alternativas']:
        if a in al['texto']: al['texto']=al['texto'].replace(a,b); k+=1
    for i,f in enumerate(q['fontes']):
        if a in f: q['fontes'][i]=f.replace(a,b); k+=1
    assert k==1,(n,a,k)
def sem_imagem(q):
    q['imagens']=[]; q['alertas']=[a for a in q['alertas'] if 'imagem' not in a]; q['status_revisao']='transcrita à mão'

# ---------- textos-base
for tid in ('P6261-T6','P6261-T7','P6261-T9','P6261-T10','P6261-T8'):
    for q in qs:
        if tid in q['textos_base_ids']:
            q['textos_base_ids']=[x for x in q['textos_base_ids'] if x!=tid]; q['texto_base_id']=q['textos_base_ids'][0] if q['textos_base_ids'] else None
tbs=[t for t in tbs if t['id'] not in ('P6261-T6','P6261-T7','P6261-T9','P6261-T10','P6261-T8')]; tb={t['id']:t for t in tbs}
tb['P6261-T5']['questoes']=[f'{PID}-Q0{i}' for i in range(11,16)]; tb['P6261-T5']['faixa_questoes']=[11,15]
for i in range(11,16): por[i]['texto_base_id']='P6261-T5'; por[i]['textos_base_ids']=['P6261-T5']
t=tb['P6261-T11']; assert t['texto'].startswith('**INGLÊS** - QUESTÕES DE 51 A 55\n\n')
t['texto']=junta(t['texto'].replace('**INGLÊS** - QUESTÕES DE 51 A 55\n\n','',1)); t['questoes']=[f'{PID}-Q0{i}' for i in range(51,56)]; t['faixa_questoes']=[51,55]
for i in range(51,56): por[i]['texto_base_id']='P6261-T11'; por[i]['textos_base_ids']=['P6261-T11']

# ---------- Português / Literatura
# Q4: cada alternativa traz o trecho original e, na linha de baixo, o trecho com o termo deslocado
for a in por[4]['alternativas']:
    a['texto']=re.sub(r'(”) (?=[A-ZÁ])',r'\1  \n',a['texto'],count=1)
q=por[2]; sem_imagem(q)
q['enunciado']='Segundo o dicionário Michaelis, paradoxo é:\n\n“Opinião ou proposição contrária ao senso comum; contrassenso, disparate; falta de coerência ou de lógica; pensamento ou argumento que contraria os princípios que costumam nortear o pensamento humano ou desafia o conhecimento e a crença da maioria dos seres humanos.”\n\n{{fonte:1}}\n\nAssinale o trecho transcrito da primeira parte do texto que apresenta um paradoxo.'
q=por[10]; sem_imagem(q)
q['enunciado']='Leia a anedota a seguir.\n\nO médico telefona a Jacó, furioso:\n\n– Seu cheque acaba de voltar!\n\n– Ora, meu reumatismo também.\n\n(ZYLBERSZTAJN, Abram. *As melhores piadas do humor judaico*. Rio de Janeiro: Garamond, 2001, p. 84.)\n\nSobre a anedota acima, assinale a alternativa **CORRETA**.'
q=por[11]; sem_imagem(q)
q['enunciado']='Leia o seguinte comentário crítico sobre *Macunaíma*, de Mário de Andrade.\n\n“As palavras representam para Macunaíma verdadeiros brinquedos, instrumentos de troca que são manipulados conforme os interesses, signos vicários que preenchem os vazios e os brancos da linguagem. […]\n\nMacunaíma, revelando-se sempre forte em palavras e fraco em ações, ataca o gigante com injúrias, tomando as palavras ao pé da letra, como se essas fossem pedras.”\n\n(SOUZA, Eneida Maria de. *A pedra mágica do discurso*. Belo Horizonte: UFMG, 1988, p. 21; p. 102.)\n\nAssinale a alternativa em que a passagem exemplifica **CORRETAMENTE** o texto da ensaísta.'
q=por[12]; sem_imagem(q)
q['enunciado']=('O médico e escritor Pedro Nava fez as seguintes observações sobre Mário de Andrade e sua obra:\n\n'
 '“Importante é conceber essa obra rabelaisiana […] incrustada dos cancioneiros portugueses, da poesia popular brasileira, das lendas da península, de gíria porca e neologismos límpidos, do folclore ameríndio brasileiro, de pureza e sacanagem, de Camões e de Machado de Assis, das duas Arcádias e do Bocage erótico e putanheiro. Importante é esse caldo de cultura onde fermentaria aquela anedota imensa e prodigiosa que será sempre rapsódia hino nacional desse Brasil que se congrega e separa, se junta e se despedaça como no complexo de depeçagem de seu autor. Lembram? dele mandando jogar mãos desvivas prum lado, sexo pro outro, dividir-se na sua cidade saudade ubiquar-se em trezentos trezentos e cinquenta e atoa atoa, no meio dum período, anunciar-se em pedaços sessoltandosse, EU CAIO. Então cai! E o poeta? O cronista? O contista?\n\n'
 '(NAVA, Pedro. *Beira-Mar. Memórias 4*. 2ª edição. Rio de Janeiro: José Olympio, 1979, p. 193.)\n\n'
 'Em síntese, com base no texto de Pedro Nava e na obra de Mário de Andrade, depreende-se que *Macunaíma* caracteriza-se por ser uma narrativa:')
q=por[15]; sem_imagem(q)
q['enunciado']=('Leia o trecho de *Vila dos Confins*.\n\n“Comuniquei também esses graves incidentes da Vila dos Confins aos líderes do meu partido na Assembleia Legislativa e nas duas Casas do Congresso Nacional. Mas deixo principalmente nas mãos honradas dos senhores autoridades que são de Santa Rita, as efetivas providências para o esclarecimento do atentado contra a minha vida…”\n\n'
 '(PALMÉRIO, Mário. *Vila dos confins*. 17ª edição. Rio de Janeiro: José Olympio, 1976, p. 222.)\n\nAssinale a alternativa **CORRETA** em que fica explicitado o incidente mencionado no texto.')
# ---------- Biologia
sub(22,'Interpreta%C3%A%C3%A3 o%20de','Interpreta%C3%A%C3%A3o%20de')
sub(22,'nucleada*.*','nucleada.')
sub(29,'XXI*.*','XXI.')
q=por[24]; sem_imagem(q)
q['enunciado']='Leia o texto a seguir.\n\n“Quando certos fagos infectam uma bactéria, eles integram seus genomas aos dela.”\n\n(*Scientific American*, ano 20, n.26, 2021.)\n\nEm relação aos fagos, é **CORRETO** afirmar que:'
q=por[26]; sem_imagem(q)
q['enunciado']='Leia o texto abaixo:\n\nAl e Bo são gêmeos monozigóticos. Al era um típico jovem do sexo masculino e Bo parecia mais um pré-adolescente com músculos pouco desenvolvidos, sem um fio de barba e de voz fina.\n\n{{fonte:1}}\n\nSabendo-se que as diferenças entre os dois são de natureza epigenética, é **CORRETO** afirmar que:'
# ---------- Química
sub(31,'NaCl aquoso','NaCℓ aquoso')
L32=[('K(s) + H<sub>2</sub>O(ℓ) → KOH(aq) + 1/2H<sub>2</sub>(g)','H<sub>2</sub>(g) + 1/2O<sub>2</sub>(g) → H<sub>2</sub>O(g).'),
     ('K(s) + H<sub>2</sub>O(ℓ) → KH(aq) + OH (aq)','H<sub>2</sub>(g) + O<sub>2</sub>(g) → H<sub>2</sub>O<sub>2</sub>(ℓ).'),
     ('K(s) + H<sub>2</sub>O(ℓ) → KOH(aq) + H<sup>+</sup> (g)','2H<sup>+</sup>(g) + 1/2O<sub>2</sub>(g) → H<sub>2</sub>O(g).'),
     ('K(s) + H<sub>2</sub>O(ℓ) → K<sub>2</sub>O(aq) + H<sub>2</sub> (g)','H<sub>2</sub>(g) + 1/2O<sub>2</sub>(g) → H<sub>2</sub>O(g).')]
for a,(x,y) in zip(por[32]['alternativas'],L32): a['texto']=x+'  -  '+y
q=por[34]
q['alternativas'][0]['texto']='Cℓ<sub>2</sub>(g) – Cℓ<sub>2</sub>O – Cℓ<sub>2</sub>O<sub>3</sub> – HCℓO<sub>2</sub>(ℓ).'
q['alternativas'][1]['texto']='N<sub>2</sub>(g) – NO(g) – NO<sub>2</sub>(g) – HNO<sub>3</sub>(ℓ).'
q=por[35]; sem_imagem(q)
q['enunciado']=q['enunciado'].replace('{{img:1}}','(Calor específico da água = 1,0 cal/g.ºC; ∆H<sub>combustão</sub> do Etanol = 1367 kJ/mol; Volume molar 25L)')
sub(35,'6,02 x 1023','6,02 x 10<sup>23</sup>')
# ---------- Matemática: ângulos da Q47 (o PDF não traduz o chapéu do ângulo)
q=por[47]
q['enunciado']=('Para melhorar a logística de repasse de vacinas, foram criados postos de distribuição de agentes imunizadores em três localidades diferentes: *A*, *B*, *C*. Posicionando simbolicamente essas localidades nos vértices de um triângulo, de forma que o ângulo *AB̂C* = 60° e o ângulo *AĈB* = 45°, sabendo-se que a distância entre as localidades *A* e *C* é igual a 8 km, é **CORRETO** afirmar que a distância entre *B* e *C* é de:')
q['alertas']=[a for a in q['alertas'] if 'PENDENTE' not in a and 'cid' not in a]
# ---------- linhas partidas no meio da frase
for q in qs:
    if q['numero'] in (2,10,11,12,15,24,26): continue
    q['enunciado']=junta(q['enunciado']); q['apos_alternativas']=junta(q['apos_alternativas'])
    for a in q['alternativas']: a['texto']=junta(a['texto'])
por[1]['_fcm_ajustado']=True
for q in qs: q['_fcm_ajustado']=True
json.dump(qs,open(D+'questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'textos_base.json','w'),ensure_ascii=False,indent=1)
print('P6261 ajustado')
