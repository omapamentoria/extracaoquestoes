# Einstein 2019-2022 (PDFs sem textos-base detectados): o texto compartilhado ("Leia ... para responder às questões X a Y")
# fica depois da última alternativa da questão anterior (campo apos_alternativas) e o cabeçalho às vezes gruda na alternativa E.
# Este script monta o texto-base de verdade (textos_base.json), liga às questões X..Y e limpa a questão de origem. Idempotente.
# CASOS: prova -> {questao_de_origem: move_fonte}  (move_fonte=True: a última fonte da questão de origem é a do texto-base)
import json,re,os,copy
R='/home/user/extracaoquestoes'
CASOS={'P6055':{1:True,5:True,8:True,10:True,44:False},'P6060':{42:False},'P6064':{1:True,3:True,7:True,10:True},'P6069':{1:True,7:True,10:True}}
HDR=re.compile(r'\s*((?:Leia|Read|Utilize|Para responder|Examine|Observe)[^\n]*\*\*\d+\*\*[^\n]*)$')
for pid,casos in CASOS.items():
    D=[p for p in os.popen(f"ls -d {R}/_banco/questoes/Einstein/*/{pid}").read().split()][0]
    qs=json.load(open(D+'/questoes.json')); tbf=D+'/textos_base.json'
    tbs=json.load(open(tbf)) if os.path.exists(tbf) else []
    por={q['numero']:q for q in qs}
    for n,mv in casos.items():
        q=por[n]; apos=(q.get('apos_alternativas') or '').strip()
        if not apos: continue    # já feito
        E=q['alternativas'][-1]; m=HDR.search(E['texto']); hdr=None
        if m: hdr=m.group(1).strip(); E['texto']=E['texto'][:m.start()].rstrip()
        else:
            l1=apos.split('\n',1)[0]
            if re.search(r'\*\*\d+\*\*',l1): hdr=l1.strip(); apos=apos.split('\n',1)[1].strip() if '\n' in apos else ''
        assert hdr,(pid,n)
        nums=[int(x) for x in re.findall(r"\*\*(\d+)\.?\*\*",hdr)]; lo,hi=nums[0],nums[-1]
        # imagens do texto
        imgs=[]; body=apos
        ids=sorted({int(x) for x in re.findall(r'\{\{img:(\d+)\}\}',apos)})
        keep=[i for i in q['imagens'] if i['id'] not in ids]; mov=[i for i in q['imagens'] if i['id'] in ids]
        mp={}
        for k,i in enumerate(mov,1): mp[i['id']]=k; j=copy.deepcopy(i); j['id']=k; imgs.append(j)
        body=re.sub(r'\{\{img:(\d+)\}\}',lambda m:'{{img:%d}}'%mp[int(m.group(1))],body)
        assert [i['id'] for i in keep]==list(range(1,len(keep)+1)),(pid,n,'renumerar imagens')
        q['imagens']=keep
        fontes=[]; txt=hdr+'\n\n'+body
        if mv:
            fo=q['fontes'].pop(); k=len(q['fontes'])+1
            q['enunciado']=re.sub(r'\{\{fonte:%d\}\}\s*'%k,'',q['enunciado']).strip()
            if '<sup>1</sup>' in fo:   # poema: notas de rodapé coladas na fonte
                fo,notas=fo.split(' <sup>1</sup>',1); notas='<sup>1</sup>'+notas
                txt+='\n\n'+re.sub(r' (<sup>\d</sup>)',r'\n\n\1',notas)
            fontes=[fo.strip()]; txt+='\n\n{{fonte:1}}'
        q['apos_alternativas']=''
        q['alertas']=[a for a in q.get('alertas',[]) if 'depois das alternativas' not in a]
        tid=f'{pid}-T{max([int(x["id"].split("-T")[1]) for x in tbs]+[0])+1}'
        covered=[x for x in range(lo,hi+1) if x in por]
        tbs.append({'id':tid,'texto':txt,'fontes':fontes,'imagens':imgs,'alertas':[],'paginas':q['paginas'],'faixa_questoes':[lo,hi],
                    'questoes':[por[x]['id'] for x in covered],'recortes':[]})
        for x in covered:
            por[x]['texto_base_id']=tid; por[x]['textos_base_ids']=(por[x].get('textos_base_ids') or [])+[tid]
        print(pid,'Q%d -> %s cobre %d-%d, imgs %d, fonte %s'%(n,tid,lo,hi,len(imgs),bool(fontes)))
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1)
