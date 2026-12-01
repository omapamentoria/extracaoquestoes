# Moinhos de Vento: o soneto "O nosso mundo" (Florbela Espanca, Q07-10 de P6377) ficou colado depois da alternativa E da Q06.
# Vira texto-base das questoes 7 a 10. Rodar ANTES do roda_lote.py (sem --reextrai). Idempotente.
import json,glob
D=glob.glob('/home/user/extracaoquestoes/_banco/questoes/MOINHOS DE VENTO/2026/P6377')[0]
qs=json.load(open(D+'/questoes.json')); tbs=json.load(open(D+'/textos_base.json'))
if not any(t.get('m05') for t in tbs):
    por={q['numero']:q for q in qs}
    soneto=por[6]['apos_alternativas'].strip().replace('<sup>1</sup>','<sup>1</sup>')
    tid='P6377-T3'
    tbs.append({'id':tid,'texto':'Leia o soneto “O nosso mundo”, da poeta portuguesa Florbela Espanca (1894-1930), para responder às questões de **07** a **10**.\n\n'+soneto+'\n\n{{fonte:1}}',
      'fontes':['(Florbela Espanca. *Sonetos*, 2025.) 1 Falerno: antigo território da Campânia, na Itália, famoso por seus vinhos. 2 pressago: que contém presságio.'],
      'imagens':[],'alertas':[],'paginas':[4],'faixa_questoes':[7,10],'questoes':[por[k]['id'] for k in range(7,11)],'recortes':[],'m05':True})
    for k in range(7,11): por[k]['textos_base_ids']=[tid]; por[k]['texto_base_id']=tid
    por[6]['apos_alternativas']=''; por[6]['fontes']=[]
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1); print('T3 criado')
