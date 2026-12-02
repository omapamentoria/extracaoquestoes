#!/usr/bin/env python3
# Anhembi Morumbi: (1) limpa hifens/soft-hyphen no extraido (antes do roda_lote, sem --reextrai);
# (2) grava em correcoes/anhembi.json o que o extrator perdeu no alto das paginas: textos-base das primeiras questoes,
#     tirinhas (imagens_extra) e cabecalhos "Leia ... para responder as questoes"; lacunas e formulas. Idempotente.
import json,re,subprocess,sys,glob,os
R='/home/user/extracaoquestoes'; sys.path.insert(0,R+'/ferramentas_nuvem/enem')
from catalogo import CAT
CF=R+'/ferramentas_nuvem/fabrica/correcoes/anhembi.json'; IMG=R+'/ferramentas_nuvem/fabrica/correcoes/anhembi_img/'
PIDS=['P6004','P6007','P6009','P6011','P6017','P6020','P6022','P6025','P7036','P6029','P6032']
# ---- 1. hifens
def limpa(t):
    if not isinstance(t,str): return t
    t=re.sub(r'­\s+','',t); t=re.sub(r'(?<=\w)­(?=\w)','-',t); t=t.replace('­','')
    t=re.sub(r'(?<=\w)- -(?=\w)','-',t)
    for a,b in (('rece-\n\nbo','recebo'),('lâm-\n\npada','lâmpada')): t=t.replace(a,b)
    return t
for pid in PIDS:
    D=os.path.dirname(glob.glob(f'{R}/_banco/questoes/*/*/{pid}/questoes.json')[0])
    qs=json.load(open(D+'/questoes.json'))
    for q in qs:
        for k in ('enunciado','apos_alternativas'): q[k]=limpa(q.get(k))
        for a in q['alternativas']: a['texto']=limpa(a['texto'])
    json.dump(qs,open(D+'/questoes.json','w'),ensure_ascii=False,indent=1)
    if os.path.exists(D+'/textos_base.json'):
        tb=json.load(open(D+'/textos_base.json'))
        for t in tb: t['texto']=limpa(t['texto'])
        json.dump(tb,open(D+'/textos_base.json','w'),ensure_ascii=False,indent=1)
# ---- 2. correcoes
C=json.load(open(CF))
def ent(o,motivo,**kw):
    x=C.setdefault(o,{}); x["motivo"]=(x["motivo"]+"; " if x.get("motivo") and motivo not in x["motivo"] else x.get("motivo",""))+(motivo if motivo not in x.get("motivo","") else "")
    for k,v in kw.items():
        if k=="statement_sub":
            L=x.setdefault("statement_sub",[])
            for s in v:
                if s not in L: L.append(s)
        else: x[k]=v
def raw(pid,pg,crop=None):
    c=['pdftotext','-f',str(pg),'-l',str(pg)]+(['-x',str(crop[0]),'-y',str(crop[1]),'-W',str(crop[2]),'-H',str(crop[3])] if crop else [])+[R+'/'+CAT[pid]['caminho'],'-']
    return subprocess.run(c,capture_output=True,text=True).stdout
def bloco(t,ini,fim,inicios,incl_fim=False):
    a=t.index(ini)+len(ini); b=t.index(fim,a); seg=t[a:b+(len(fim) if incl_fim else 0)].strip()
    lines=[l.strip() for l in seg.split('\n') if l.strip()]; paras=[]
    for l in lines:
        if any(l.startswith(s) for s in inicios) or not paras: paras.append(l)
        else: paras[-1]+=' '+l
    return [limpa(p) for p in paras]
def texto_base(pid,qs,cab,titulo,paras,fonte,extra=""):
    corpo=cab+"\n\n"+(("**"+titulo+"**\n\n") if titulo else "")+"\n\n".join(paras)+"\n\n"+fonte+(("\n\n"+extra) if extra else "")+"\n\n"
    for n in qs: ent(f'{pid}-Q{n:03d}',f'texto-base das questões {qs[0]} a {qs[-1]} (ficava no alto da página e o extrator não pegou), copiado do PDF',statement_sub=[[r"\A",corpo]])
# P6004: Q3-5 (texto da Revista de Saude Publica) e Q1-2 (tira)
t=raw('P6004',3)
ps=bloco(t,'Para responder às questões de números 03 a 05, leia o texto publicado em 1995, na Revista de Saúde Pública.','(www.scielo.br. Adaptado.)',["A história mostra-nos","No Brasil, muito se recebeu","Em um país como o nosso","Curandeiros, médiuns","Atualmente, as forças religiosas"])
texto_base('P6004',[3,4,5],"Para responder às questões de números **03** a **05**, leia o texto publicado em 1995, na Revista de Saúde Pública.",None,ps,"(www.scielo.br. Adaptado.)")
tira4="Leia a tira para responder às questões de números **01** e **02**.\n\n{{imgx:1}}\n\n"
ent('P6004-Q001','tira que o extrator não pegou (alto da página 3), extraída do PDF; cabeçalho do texto-base posto',imagens_extra=[IMG+'P6004_tirinha.png'],statement_sub=[[r"\A",tira4+"(www.tirinhasdoze.com)\n\n"]])
ent('P6004-Q002','mesma tira (extraída do PDF) e cabeçalho do texto-base',imagens_extra=[IMG+'P6004_tirinha.png'],statement_sub=[[r"\A",tira4]])
# P6007: Q1-3 (Helio Schwartsman)
t=raw('P6007',3,(0,0,300,842))
ps=bloco(t,'Origens do pensamento','(Folha de S.Paulo, 10.08.2014. Adaptado.)',["O título ambicioso","Nesse contexto, o livro","Tentando resolver uma questão","Não é que os grandes macacos"])
ps=[p.replace('acachapantes*','acachapantes<sup>*</sup>') for p in ps]
texto_base('P6007',[1,2,3],"Leia o texto de Hélio Schwartsman para responder às questões de números **01** a **03**.","Origens do pensamento",ps,"(Folha de S.Paulo, 10.08.2014. Adaptado.)","<sup>*</sup> acachapante: irrefutável, indiscutível.")
# P6022: Q1-6 (JINPA)
t=raw('P6022',1)
ps=bloco(t,'TEXTO:','JINPA, Thupten.',["De acordo com os pesquisadores","À medida que vamos crescendo","Se nossas primeiras experiências"])
fonte=re.search(r'JINPA, Thupten\.[^\n]*',t).group(0).strip()
texto_base('P6022',[1,2,3,4,5,6],"**Questões de 1 a 6**\n\nTEXTO:",None,ps,fonte)
ent('P6022-Q035','2p com o expoente 6 solto na linha de cima no PDF',statement_sub=[[r"configuração\n\n6  \neletrônica 1s², 2s², 2p , 3s², 3p¹\.","configuração eletrônica 1s², 2s², 2p⁶, 3s², 3p¹."]])
# cabecalhos que perderam o inicio ("Leia o conto ...")
for pid,qs,orig,novo in (('P6009',[6,7],"para responder às questões de **06** a **08**.","Leia o trecho do conto “O homem alto”, de Aníbal Machado,\npara responder às questões de **06** a **08**."),
                        ('P7036',[3,4,5,6,7],"para responder às questões de **03** a **07**.","Leia o conto “A beleza total”, de Carlos Drummond de Andrade,\npara responder às questões de **03** a **07**."),
                        ('P6032',[3,4,5,6],"para responder às questões de **03** a **06**.","Leia o poema “Mar”, de Sophia de Mello Breyner Andresen,\npara responder às questões de **03** a **06**.")):
    for n in qs: ent(f'{pid}-Q{n:03d}','cabeçalho do texto-base cortado no começo; completado conforme o PDF',statement_sub=[[r"\A"+re.escape(orig),novo.replace("\n"," ")]])
# tirinhas P7036 e P6032
ent('P7036-Q001','tirinha de André Dahmer (alto da página 2), extraída do PDF; cabeçalho posto',imagens_extra=[IMG+'P7036_tirinha.png'],statement_sub=[[r"\A","Examine a tirinha de André Dahmer, publicada em sua conta no Instagram em 23.11.2023, para responder às questões **01** e **02**.\n\n{{imgx:1}}\n\n"]])
ent('P7036-Q002','mesma tirinha e cabeçalho',imagens_extra=[IMG+'P7036_tirinha.png'],statement_sub=[[r"\A","Examine a tirinha de André Dahmer, publicada em sua conta no Instagram em 23.11.2023, para responder às questões **01** e **02**.\n\n{{imgx:1}}\n\n"]])
h32="Examine a tirinha de André Dahmer, publicada no perfil @andredahmer do Instagram em 10.04.2026, para responder às questões **01** e **02**.\n\n{{imgx:1}}\n\n"
ent('P6032-Q001','tirinha recortada da página 3 (o extrator não pegou); cabeçalho posto',imagens_extra=[IMG+'P6032_tirinha.png'],statement_sub=[[r"\A",h32]])
ent('P6032-Q002','mesma tirinha e cabeçalho',imagens_extra=[IMG+'P6032_tirinha.png'],statement_sub=[[r"\A",h32]])
# P6011: lacunas e formula
ent('P6011-Q003','lacunas perdidas pelo extrator (quatro, conforme o PDF)',statement_sub=[[r"(?s)\AOs debates\n\ndo uso do conceito biológico de raça em pesquisas genéticas\n\nocorrendo mais de um século, e hoje ainda se\n\nas ideias","Os debates ______ do uso do conceito biológico de raça em pesquisas genéticas ______ ocorrendo ______ mais de um século, e hoje ainda se ______ as ideias"]])
ent('P6011-Q046','lacunas perdidas pelo extrator (três, conforme o PDF)',statement_sub=[[r"(?s)\AA combustão do GLP \(gás liquefeito de petróleo\) apresenta chama de cor  \nquando há\n\nde oxigênio, possibilitando assim a queima\n\ndesse combustível\.","A combustão do GLP (gás liquefeito de petróleo) apresenta chama de cor ______ quando há ______ de oxigênio, possibilitando assim a queima ______ desse combustível."]])
ent('P6011-Q058','enunciado desordenado e frações perdidas; refeito conforme o PDF (p. 17)',statement_sub=[[r"(?s)\A.*\Z","Num plano cartesiano, dados dois pontos R(x<sub>R</sub>, y<sub>R</sub>) e S(x<sub>S</sub>, y<sub>S</sub>), o ponto médio do segmento RS é o ponto P\\(\\left(\\frac{x_R+x_S}{2},\\frac{y_R+y_S}{2}\\right)\\). Seja P(a, b) o ponto médio do segmento RS, com R\\(\\left(-\\frac{5}{2},\\frac{5}{3}\\right)\\) e S\\(\\left(1,\\frac{7}{3}\\right)\\). A reta de equação reduzida y = mx + n, em que m = a<sup>b</sup> e n = ab, tem inclinação entre"]],remove_imagens=[1])
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
print('ok',len(C))
