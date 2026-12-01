# UECE 1ª fase: o extrator liga cada texto-base só à PRIMEIRA questão ("TEXTO I" -> Q1) e cria "textos-base" de lixo com os títulos
# das disciplinas ("HISTÓRIA", "R A S C U N H O"). Este script (idempotente; rodar DEPOIS do 01_rascunho e ANTES do roda_lote, sem --reextrai):
#  1. tira os textos-base de lixo (só título de disciplina/rascunho); a tabela "DADOS QUE PODEM SER USADOS NESTA PROVA" vira texto-base
#     da Química inteira;
#  2. língua estrangeira: tira o aviso "Prezado(a) Candidato(a)..." e liga o texto às 8 questões (78-85) da mesma língua;
#  3. Português: liga "Texto I" às questões até o começo do "Texto II" (e este até o fim do bloco de Português).
# Mostra o que sobrou de estranho (texto-base curto que não é lixo) para conferência manual.
import json,glob,re,os,subprocess,sys
R='/home/user/extracaoquestoes'; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
from catalogo import CAT
TIT=r"R A S C U N H O|HISTÓRIA|GEOGRAFIA|FÍSICA|QUÍMICA|BIOLOGIA|EDUCAÇÃO FÍSICA|FILOSOFIA|SOCIOLOGIA|MATEMÁTICA|LÍNGUA PORTUGUESA|LÍNGUA ESTRANGEIRA"
def limpo(t): return re.sub(r"\s+"," ",re.sub(r"\{\{(img|fonte):\d+\}\}|\*|DADOS QUE PODEM SER USADOS NESTA PROVA|"+TIT," ",t)).strip()
def faixas(pid):
    c=subprocess.run(['pdftotext','-l','3',R+'/'+CAT[pid]['caminho'],'-'],capture_output=True,text=True).stdout
    f={}
    for m in re.finditer(r"(Língua Portuguesa|Matemática|História|Geografia|Física|Química|Biologia|Educação Física|Filosofia|Sociologia|Língua Estrangeira)\s*\(\s*\d+\s*quest\S*\s*:?\s*(\d+)\s*[-–a]+\s*(\d+)\)",c):
        f.setdefault(m.group(1),(int(m.group(2)),int(m.group(3))))
    return f
def salva(D,qs,tbs): json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1); json.dump(tbs,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
estranhos=[]
for qf in sorted(glob.glob(f'{R}/_banco/questoes/UECE/*/P*/questoes.json')):
    D=os.path.dirname(qf); pid=os.path.basename(D)
    if CAT[pid].get('papel')!='prova' or not os.path.exists(D+'/textos_base.json'): continue
    qs=json.load(open(qf)); tbs=json.load(open(D+'/textos_base.json')); F=faixas(pid)
    if not F and max(q['numero'] for q in qs)==85:    # capa sem a lista de disciplinas (2026.2): mesma divisao das provas de 85 questoes
        F={'Língua Portuguesa':(1,12),'Matemática':(13,22),'História':(23,30),'Geografia':(31,38),'Física':(39,46),'Química':(47,54),'Biologia':(55,62),'Educação Física':(63,67),'Filosofia':(68,72),'Sociologia':(73,77),'Língua Estrangeira':(78,85)}
    if not F or 'Língua Portuguesa' not in F: print(pid,'sem faixas na capa:',F); continue
    por={(q['numero'],q.get('idioma')):q for q in qs}
    def primeiro(t): return next((q for q in qs if t['id'] in (q.get('textos_base_ids') or [])),None)
    def desliga(t):
        for q in qs:
            if t['id'] in (q.get('textos_base_ids') or []):
                q['textos_base_ids']=[b for b in q['textos_base_ids'] if b!=t['id']]; q['texto_base_id']=(q['textos_base_ids'] or [None])[0]
        t['questoes']=[]
    def liga(t,qlist):
        for q in qlist:
            if t['id'] not in (q.get('textos_base_ids') or []): q['textos_base_ids']=(q.get('textos_base_ids') or [])+[t['id']]
            q['texto_base_id']=q['textos_base_ids'][0]
        t['questoes']=[q['id'] for q in qlist]
    q_ini,q_fim=F['Língua Portuguesa']; port=[]
    for t in tbs:
        q0=primeiro(t)
        if q0 is None: continue
        n0=q0['numero']; cl=limpo(t['texto'])
        if not cl:      # lixo de título
            if t.get('imagens') and 'DADOS QUE PODEM' in t['texto'] and 'Química' in F:
                a,b=F['Química']; t['texto']='**DADOS QUE PODEM SER USADOS NESTA PROVA**\n\n{{img:1}}'
                liga(t,[q for q in qs if a<=q['numero']<=b])
            else: desliga(t)
            continue
        if q0.get('idioma'):      # língua estrangeira
            t['texto']=re.sub(r"(?s)^\s*\**LÍNGUA ESTRANGEIRA\**.*?(inscrição\.\**)\s*",'',t['texto'],count=1) if 'Prezado' in t['texto'][:200] else t['texto']
            liga(t,[q for q in qs if q.get('idioma')==q0['idioma'] and F['Língua Estrangeira'][0]<=q['numero']<=F['Língua Estrangeira'][1]]); continue
        if q_ini<=n0<=q_fim and len(cl)>300: port.append((n0,t)); continue
        if len(cl)<60: estranhos.append((pid,t['id'],n0,t['texto'][:80])); desliga(t)   # fragmento solto: sai da questao (a conferencia confere o recorte)
    port.sort(key=lambda x:x[0])
    for i,(n0,t) in enumerate(port):
        fim=(port[i+1][0]-1) if i+1<len(port) else q_fim
        liga(t,[q for q in qs if n0<=q['numero']<=fim and not q.get('idioma')])
        print(pid,t['id'],'-> Português',n0,'a',fim)
    salva(D,qs,tbs)
print('ESTRANHOS (conferir):'); [print(' ',e) for e in estranhos]

# 4. texto com numeração de linhas (01, 02, ... ao lado de cada linha, as questões citam "linhas 23-24"): o extrator colou algumas linhas
#    numa só ("... mais do que 02 um fenômeno"). Recoloca a quebra antes de cada número de linha, em sequência (1,2,3,...).
def reflow(t):
    out=t; marcas=0; pos=0
    m0=re.search(r'(?m)^\s*0*(\d{1,3})\s+[^\d\s]',t[t.find('\n\n')+2 if '\n\n' in t else 0:])
    k=int(m0.group(1)) if m0 and int(m0.group(1))<100 else 1
    if m0: pos=(t.find('\n\n')+2 if '\n\n' in t else 0)
    while True:
        rx=re.compile(r"(?:(?<=\n)|(?<=\s)|(?<=^))0*%d(?=\s+\S)"%k)
        m=rx.search(out,pos)
        if not m:        # numero de linha que nao existe/foi lido errado: tenta pular ate 3
            for pul in (1,2,3):
                rx=re.compile(r"(?:(?<=\n)|(?<=\s)|(?<=^))0*%d(?=\s+\S)"%(k+pul)); m=rx.search(out,pos)
                if m: k+=pul; break
            if not m: break
        pre=out[:m.start()]
        if pre and not pre.endswith("\n"):
            pre=pre.rstrip(" ")+"  \n"
            out=pre+out[m.start():]; m_start=len(pre)
        else: m_start=m.start()
        pos=m_start+len(m.group(0)); k+=1; marcas+=1
    out=re.sub(r'(?m)^(\d{2,3})[ ]*\n{1,2}(?=[A-ZÀ-Úa-zà-ú“"(\[«])',r'\1 ',out)    # numero de linha sozinho (linha de recuo)
    return out,marcas
tot=0
for qf in sorted(glob.glob(f'{R}/_banco/questoes/UECE/*/P*/textos_base.json')):
    tbs=json.load(open(qf)); mud=False
    for t in tbs:
        if len(t['texto'])<800: continue
        t.pop('reflow_ok',None)
        novo,n=reflow(t['texto'])
        if n>=20: t['texto']=novo; t['reflow_ok']=n; mud=True; tot+=1; print(os.path.basename(os.path.dirname(qf)),t['id'],'linhas numeradas:',n)
    if mud: json.dump(tbs,open(qf,'w'),ensure_ascii=False,indent=1)

# 5. Tabela "DADOS QUE PODEM SER USADOS NESTA PROVA" (massas atômicas) que o extrator colou no fim da última questão de Física: vira texto-base
#    das questões de Química (recorte da página pelo bbox da tabela). Idempotente (marca "dados_uece").
import pdfplumber
for qf in sorted(glob.glob(f'{R}/_banco/questoes/UECE/*/P*/questoes.json')):
    D=os.path.dirname(qf); pid=os.path.basename(D)
    if CAT[pid].get('papel')!='prova' or not os.path.exists(D+'/textos_base.json'): continue
    qs=json.load(open(qf)); tbs=json.load(open(D+'/textos_base.json'))
    if any(t.get('dados_uece') or ('DADOS QUE PODEM' in t['texto'] and t.get('imagens')) for t in tbs): continue
    F=faixas(pid) or ({'Química':(47,54)} if max(q['numero'] for q in qs)==85 else {})
    if 'Química' not in F: continue
    pdf=pdfplumber.open(R+'/'+CAT[pid]['caminho']); achou=None
    for i,pg in enumerate(pdf.pages,1):
        for w in pg.extract_words():
            if w['text']=='DADOS' and 'QUE PODEM' in (pg.extract_text() or ''): achou=(i,pg,w); break
        if achou: break
    if not achou: print(pid,'sem tabela DADOS'); continue
    i,pg,w=achou; tabs=[t for t in pg.find_tables() if t.bbox[1]>=w['top']-4]
    if not tabs: print(pid,'tabela DADOS não achada'); continue
    tb=min(tabs,key=lambda t:t.bbox[1]); x0,y0,x1,y1=min(tb.bbox[0],w['x0'])-3,w['top']-4,tb.bbox[2]+3,tb.bbox[3]+3
    os.makedirs(D+'/img',exist_ok=True)
    s=150/72; subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-r','150','-x',str(int(x0*s)),'-y',str(int(y0*s)),'-W',str(int((x1-x0)*s)),'-H',str(int((y1-y0)*s)),'-png','-singlefile',R+'/'+CAT[pid]['caminho'],D+'/img/T_dados'],check=True)
    nid=max([int(t['id'].split('-T')[1]) for t in tbs]+[0])+1; tid=f'{pid}-T{nid}'
    a,b=F['Química']; ql=[q for q in qs if a<=q['numero']<=b]
    tbs.append({'id':tid,'texto':'**DADOS QUE PODEM SER USADOS NESTA PROVA**\n\n{{img:1}}','fontes':[],'imagens':[{'id':1,'arquivo':'img/T_dados.png','pagina':i,'bbox':[x0,y0,x1,y1]}],'alertas':[],'paginas':[i],'faixa_questoes':None,'questoes':[q['id'] for q in ql],'recortes':[],'dados_uece':True})
    for q in ql: q['textos_base_ids']=(q.get('textos_base_ids') or [])+[tid]; q['texto_base_id']=q['textos_base_ids'][0]
    for q in qs:      # tira o resto colado no fim da alternativa
        if q['numero']<a and q['alternativas'] and '{{img:' in q['alternativas'][-1]['texto'] and q['numero']>=a-3:
            q['alternativas'][-1]['texto']=re.sub(r'\s*\{\{img:\d+\}\}\s*$','',q['alternativas'][-1]['texto']); q['imagens']=[x for x in q['imagens'] if x['id']!=1] if False else q['imagens']
            print(pid,'Q',q['numero'],'imagem da tabela tirada da alternativa')
    salva(D,qs,tbs); print(pid,'tabela DADOS -> Química',a,'a',b)
