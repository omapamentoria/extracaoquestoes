# gera os textos-base novos (lidos na coluna do PDF) -> _fabrica_tmp/sao_camilo_tb/novos.json {PID: {primeira_questao: {faixa, bloco, fonte, header}}}
import json,re,sys;sys.path.insert(0,'.'); import sc
POEMA={('P7111',7),('P7111',10),('P7115',1),('P7130',5),('P7130',9)}
NOVOS={'P7108':[1,5,8,11,27,31,34],'P7111':[1,3,5,7,8,10,11,28,32],'P7115':[1],'P7130':[1,5,9],'P7139':[2,6,9]}
AJ={ # (pid,1ª questão): {sub:[(regex,novo)], figura:arquivo, cabecalho:texto, tira_linhas:[regex]}
 ('P7108',27):{'figura':'tb_P7108_27.png','sub':[(r'\n\ncastanha-do-brasil\n\nteor de Se: 474 µg/100g\n\npeso médio da castanha: 4 g','')]},
 ('P7108',31):{'sub':[(r'Al\(OH\)3 \.','Al(OH)<sub>3</sub>.'),('antiá cida','antiácida')]},
 ('P7108',34):{'figura':'tb_P7108_34.png'},
 ('P7111',5):{'cabecalho':'Para responder às questões de números **05** e **06**, leia o trecho da entrevista de Moacyr Scliar ao Jornal da Unicamp.','tira_inicio':1},
 ('P7111',11):{'sub':[('disorder\n\nof people','disorder of people')]},
 ('P7111',28):{'figura':'tb_P7111_28.png','depois':1},
 ('P7111',3):{'figura':('tb_P7111_3.png','P7111',3,(300,52,565,350)),'sem_corpo':True},
 ('P7111',10):{'cabecalho':'Leia o poema de Florbela Espanca.','nh':1},
 ('P7139',6):{'sub':[('declined\\n\\nsteadily','declined steadily')],'figura':('tb_P7139_6.png','P7139',4,(300,82,565,232)),'depois':1},
 ('P7139',9):{'figura':('tb_P7139_9.png','P7139',5,(30,262,290,440)),'depois':1},
 ('P7130',1):{'sub':[('deve riam','deveriam')]},
 ('P7111',32):{'sub':[('C6H8O6','C<sub>6</sub>H<sub>8</sub>O<sub>6</sub>')]},
}
def bold(h): return re.sub(r'\b(\d{2})\b',r'**\1**',h)
out={}
for pid,lst in NOVOS.items():
    T={t['faixa'][0]:t for t in json.load(open(f'{sc.R}/_fabrica_tmp/sao_camilo_tb/{pid}.json'))}
    for a in lst:
        t=T[a]; L=sc.regiao(pid,t['linhas'])
        # cabeçalho = linhas até achar o intervalo
        h=[];k=0
        nh=AJ.get((pid,a),{}).get('nh')
        while k<len(L) and (len(h)<nh if nh else not re.search(r'\d\d\s*(a|e|to|and)\s*\d\d|\d{2}\.?$',' '.join(h))): h.append(L[k].strip()); k+=1
        hdr=h[0]
        for x in h[1:]: hdr=(hdr[:-1]+x) if hdr.endswith('-') and x[:1].islower() else hdr+' '+x
        hdr=hdr.replace('\xad','')
        rest=L[k:]; fonte=None
        for j in range(max(0,len(rest)-3),len(rest)):
            if rest[j].strip().startswith('(') and rest[j].strip()[:2]!='(A' : fonte=' '.join(x.strip() for x in rest[j:]); rest=rest[:j]; break
        aj=AJ.get((pid,a),{})
        if aj.get('cabecalho'): hdr=aj['cabecalho']; rest=rest[aj.get('tira_inicio',0)+1:] if False else rest
        corpo=sc.formata(pid,rest,poema=(pid,a) in POEMA)
        if aj.get('tira_inicio'): corpo=corpo.split('\n\n',aj['tira_inicio'])[-1]
        for x,y in aj.get('sub',[]):
            n=re.subn(x,lambda m:y,corpo); assert n[1]>=1,(pid,a,x); corpo=n[0]
        if aj.get('figura'):
            f_=aj['figura']
            if isinstance(f_,tuple):
                import recorta; recorta.recorta(f_[1],f_[2],*f_[3],f_[0]); aj['figura']=f_[0]
            if aj.get('sem_corpo'): corpo='{{imgx:1}}'
            else:
                ps=corpo.split('\n\n'); k_=aj.get('depois',len(ps)); corpo='\n\n'.join(ps[:k_]+['{{imgx:1}}']+ps[k_:])
        out.setdefault(pid,{})[a]=dict(faixa=t['faixa'],header=hdr if aj.get('cabecalho') else bold(hdr),corpo=corpo,fonte=fonte,figura=aj.get('figura'))
json.dump(out,open(sc.R+'/_fabrica_tmp/sao_camilo_tb/novos.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for pid,d in out.items():
        for a,b in d.items():
            print('==',pid,a,b['faixa'][0],b['faixa'][-1],'|',b['header']); print(b['corpo'][:3000]); print('  FONTE:',b['fonte']); print('  suspeitas:',sc.suspeitas(b['corpo']),'| pares fora:',sc.pares_fora(pid,b['corpo']))
