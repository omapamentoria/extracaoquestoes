# P6060 (2020), texto-base das questões 43-44: tabela e gráfico não foram extraídos; recortados da página 16 (200 dpi)
import sys,json,subprocess; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
import eins
D=eins.pasta('P6060'); tbf=D+'/textos_base.json'; qf=D+'/questoes.json'
tbs=json.load(open(tbf)); qs=json.load(open(qf)); t=[x for x in tbs if x['id']=='P6060-T7'][0]
if '{{img:1}}' not in t['texto']:
    pdf=eins.pdf('P6060')
    for n,(x0,y0,x1,y1) in enumerate([(34,128,300,212),(34,276,300,516)],1):
        k=200/72; subprocess.run(['pdftoppm','-r','200','-f','16','-l','16','-x',str(int(x0*k)),'-y',str(int(y0*k)),'-W',str(int((x1-x0)*k)),'-H',str(int((y1-y0)*k)),'-png','-singlefile',pdf,f'{D}/img/X_T6_{n}'],check=True)
        t['imagens'].append({'id':n,'arquivo':f'img/X_T6_{n}.png','pagina':16,'bbox':[x0,y0,x1,y1]})
    tx=t['texto']
    a="dosagem pediátrica (DP) correspondente será dada de acordo com a seguinte tabela:"
    b="Para o exemplo da tabela, o gráfico que indica valores iguais de DP nas duas fórmulas está representado pela linha vermelha a seguir, sendo P e i, respectivamente, o peso e a idade da criança:"
    assert a in tx and b in tx
    tx=tx.replace(a,a+"\n\n{{img:1}}\n\n{{fonte:1}}").replace(b,b+"\n\n{{img:2}}")
    t['texto']=tx; t['fontes']=['(www.toledo.pr.gov.br. Adaptado.)']
    q=[x for x in qs if x['numero']==42][0]; q['fontes']=[]; q['enunciado']=q['enunciado'].replace('{{fonte:1}}','').replace('\n\n\n\n','\n\n').strip()
    json.dump(tbs,open(tbf,'w'),ensure_ascii=False,indent=1); json.dump(qs,open(qf,'w'),ensure_ascii=False,indent=1)
    print('tb P6060-T7 completado')
# P6055 T5 (Hardy-Weinberg): a fonte do gráfico estava na questão 44
D5=eins.pasta('P6055'); tf=D5+'/textos_base.json'; qf5=D5+'/questoes.json'
T=json.load(open(tf)); t5=[x for x in T if x['id']=='P6055-T5'][0]
if not t5['fontes']:
    t5['fontes']=['(https://commons.wikimedia.org. Adaptado.)']; t5['texto']=t5['texto'].rstrip()+'\n\n{{fonte:1}}'
    Q=json.load(open(qf5)); q=[x for x in Q if x['numero']==44][0]; q['fontes']=[]; q['enunciado']=q['enunciado'].replace('{{fonte:1}}','').replace('\n\n\n\n','\n\n')
    json.dump(T,open(tf,'w'),ensure_ascii=False,indent=1); json.dump(Q,open(qf5,'w'),ensure_ascii=False,indent=1); print('P6055-T5 fonte ok')
