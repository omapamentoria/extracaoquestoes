# UNICAMP 2018 (P9578): o extrator nao achou o cabecalho das questoes 79, 80 e 84. Cria o registro vazio de cada uma em questoes.json
# (o texto vem de correcoes/unicamp.json, lido no PDF; o gabarito, do leitor oficial). Idempotente.
import json
p='/home/user/extracaoquestoes/_banco/questoes/UNICAMP/2018/P9578/questoes.json'
Q=json.load(open(p)); tem={x['numero'] for x in Q}; mod=[x for x in Q if x['numero']==78][0]
for n,pag in ((79,26),(80,26),(84,27)):
    if n in tem: continue
    x=json.loads(json.dumps(mod)); x.update(id=f'P9578-Q{n:03d}',numero=n,enunciado='',alternativas=[],apos_alternativas='',imagens=[],gabarito=None,anulada=False,paginas=[pag],caixas={},alertas=[],recortes=[],fontes=[])
    Q.append(x)
Q.sort(key=lambda x:x['numero']); json.dump(Q,open(p,'w'),ensure_ascii=False,indent=1); print(len(Q))
