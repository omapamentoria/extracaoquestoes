# Correções das pendentes da P9712 (URCA 2020.2 dia 2), lidas nos recortes. Idempotente. Não mexe em texto-base compartilhado.
import os,sys,json,re
R='/home/user/extracaoquestoes'
OUT=R+'/ferramentas_nuvem/fabrica/correcoes_parciais_urca/P9712.json'
json.dump({},open(OUT,'w'))
c={}
def ts(o,motivo,*pares,**extra):
    e=c.setdefault(o,{}); e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    e.setdefault('texto_sub',[]).extend([[re.escape(a),b] for a,b in pares]); e.update(extra)
# ---- pendentes ----
ts('P9712-Q017',"conferido no recorte: foto e fonte ok; linhas partidas no meio das frases dos itens III e IV juntadas e 'Estão CORRETAS apenas:' separado do item IV",
   ("foi\n\nconsiderado","foi considerado"),("governo\n\nautônomo","governo autônomo"),("(Generalidade da Catalunha). **Estão","(Generalidade da Catalunha).\n\n**Estão"))
ts('P9712-Q030',"alternativas D e E estavam coladas e o cabeçalho 'PROVA DE PORTUGUÊS/LITERATURA LUSÓFONA (QUESTÕES - 31 A 45)' (da seção seguinte) veio junto: separados/tirado",
   alternativas={"D":"As imagens captadas por satélites produzem mapas apenas com dados meteorológicos.","E":"As anamorfoses são formas de representação espacial que gera deformidades volumétricas proporcional ao dado representado."})
for q,t in (('Q033',"quadrinho completo na imagem 1; legenda '(@leandro_assis_ilustra, Instagram)' é a fonte da figura"),('Q037',"quadrinho completo na imagem 1; legenda é a fonte da figura"),('Q041',"post completo na imagem 1; legenda '(@JosuePatriota, Instagram)' é a fonte da figura")):
    c['P9712-'+q]={'motivo':'conferido no recorte, nada a mudar: '+t}
ts('P9712-Q044',"conferido no recorte; endereço da fonte tinha espaço no meio (quebra de linha do PDF): '1540 287712' -> '1540287712'; imagem 1 ok",("1540 287712","1540287712"))
# ---- conferências gerais (não pendentes) ----
ts('P9712-Q025',"alternativas D e E estavam coladas (a E é 'A relação paradoxal sociedade-natureza...'); endereço partido '04 /27' unido",
   ("04 /27","04/27"),alternativas={"D":"O efeito bumerangue expresso nos dois textos representa a impossibilidade de resiliência dos ecossistemas.","E":"A relação paradoxal sociedade-natureza expressa a partir da destruição dos habitats selvagens pelas atividades humanas."})
ts('P9712-Q028',"alternativas D e E estavam coladas ('V, V, V, V E)F, V, F, F'); item 3 e 4 do V/F estavam juntos na mesma linha; linhas partidas juntadas",
   ("erosão\n\ndecorrente","erosão decorrente"),("dentre eles, a\n\nChapada","dentre eles, a Chapada"),("relevo\n\nexibem","relevo exibem"),
   ("remotos. ( ) As depressões","remotos.\n\n( ) As depressões"),("correspondem às\n\nsuperfícies","correspondem às superfícies"),("e/ou\n\nembutidos","e/ou embutidos"),
   alternativas={"D":"V, V, V, V","E":"F, V, F, F"})
ts('P9712-Q029',"linhas partidas no meio das frases dos itens III, IV e V juntadas",
   ("ocupação\n\nhumana","ocupação humana"),("serviços\n\nno CRAJUBAR","serviços no CRAJUBAR"),("Crato e\n\nJuazeiro","Crato e Juazeiro"))
ts('P9712-Q035',"endereço da fonte com espaço no meio (quebra de linha): 'bv 000068' -> 'bv000068'",("bv 000068","bv000068"))
json.dump(c,open(OUT,'w'),ensure_ascii=False,indent=1)
