# P7443 e P7449: o extrator não achou o cabeçalho "03" (coluna da direita): a Q3 ficou colada na alternativa E da Q2.
# Aqui a Q3 é separada (texto lido da página 3 do PDF; gabarito oficial: P7443 "3 - B", P7449 "3 - A"). Idempotente.
import json,copy,re
R='/home/user/extracaoquestoes/_banco/questoes/Unisa (Santo Amaro)/2023/'
CASOS={
 'P7443':dict(corte=r' Em <u>“até que</u>',enun='Em <u>“até que</u> o coração pare / todo corpo é um vale” (18<sup>o</sup> e 19<sup>o</sup> versos), a locução sublinhada indica',
              alt={'A':'dúvida.','B':'tempo.','C':'afirmação.','D':'finalidade.','E':'intensidade.'},g='B',e2='“dar” (8<u><sup>o</sup></u> verso) e “beira-mar” (10<u><sup>o</sup></u> verso).'),
 'P7449':dict(corte=r' Assim como nas palavras',enun='Assim como nas palavras “indizível”, “invisível”, “impossível” e “indivisível”, presentes na letra da canção, há um prefixo que apresenta ideia de negação em',
              alt={'A':'desorientado.','B':'proativo.','C':'hiperativo.','D':'tridimensional.','E':'semicircular.'},g='A',e2='ironia e paradoxo.'),
}
for pid,c in CASOS.items():
    D=R+pid+'/'; qs=json.load(open(D+'questoes.json')); tbs=json.load(open(D+'textos_base.json'))
    if any(q['numero']==3 for q in qs): continue
    q2=[q for q in qs if q['numero']==2][0]; assert c['corte'].strip() in q2['alternativas'][-1]['texto']
    q2['alternativas'][-1]['texto']=c['e2']; q2['caixas']={}
    q3=copy.deepcopy(q2); q3.update(id=f'{pid}-Q003',numero=3,enunciado=c['enun'],alternativas=[{'letra':k,'texto':v} for k,v in c['alt'].items()],
        gabarito=c['g'],anulada=False,alertas=[],imagens=[],fontes=[],apos_alternativas='',caixas={},itens=[],recortes=[],status_revisao=q2.get('status_revisao'))
    qs.append(q3); qs.sort(key=lambda q:q['numero'])
    t1=[t for t in tbs if t['id']==f'{pid}-T1'][0]
    if q3['id'] not in t1['questoes']: t1['questoes'].append(q3['id'])
    q3['textos_base_ids']=[t1['id']]; q3['texto_base_id']=t1['id']
    json.dump(qs,open(D+'questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'textos_base.json','w'),ensure_ascii=False,indent=1); print(pid,'Q3 inserida')
