# Mutirão São Camilo, passo 3: figuras conferidas no recorte da página (e as que precisaram de texto).
import sys,os;sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica'); import mutirao_util as U,json
L='sao_camilo'
import json as _j; U._pend=lambda lote,o:_j.load(open(f'/home/user/extracaoquestoes/_banco/pendentes/sao_camilo_base/{o}.json'))
for o,m in [('P7144-Q029','figura inteira (pilha de Edison); o "X" é a célula da tabela de potenciais'),('P7151-Q023','a tabela é uma imagem inteira e legível'),
  ('P7151-Q039','duas figuras inteiras; "fora de escala" é legenda'),('P7154-Q035','circuito inteiro'),('P7160-Q029','fórmula estrutural da efedrina inteira'),
  ('P7165-Q027','a tabela de frações é uma imagem inteira (não está cortada)'),('P7165-Q039','figura inteira; "fora de escala" é legenda')]:
    U.marca(L,o,'conferido no recorte da página: '+m)
U.full(L,'P7151-Q027','A homocisteína é um ______________ cuja molécula possui ______________ e ______________. A reação de condensação desse composto produz um ______________.\n\n{{img:1}}\n\nhomocisteína\n\nAs lacunas do texto são preenchidas, respectivamente, por:',motivo='lacunas (traços) que o extrator tinha perdido, restauradas lendo o recorte')
U.full(L,'P7146-Q039','No retângulo PQRS, o ponto L foi tomado sobre o lado \\(\\overline{PS}\\), o ponto M foi tomado sobre o lado \\(\\overline{PQ}\\) e o ponto N foi tomado sobre o lado \\(\\overline{RS}\\) de modo que os segmentos \\(\\overline{LM}\\) e \\(\\overline{MN}\\) sejam perpendiculares e os segmentos \\(\\overline{MN}\\) e \\(\\overline{NQ}\\) sejam perpendiculares, conforme a figura:\n\n{{img:1}}\n\nSabendo que PQ = 21 cm, QR = 8 cm e NR = 4 cm, a medida do segmento \\(\\overline{PL}\\) é',remove=[2],motivo='segmentos (traço em cima) que o extrator tinha perdido, transcritos do recorte')
c=json.load(open(U._arq(L))); c.setdefault('P7111-Q002',{}).update(remove_imagens=[1],motivo='imagem 1 era a tira do texto-base 03–04 (agora no começo das questões 03 e 04); sai desta questão'); json.dump(c,open(U._arq(L),'w'),ensure_ascii=False,indent=1)
# figuras com só a fonte (crédito) como texto curto junto da imagem: conferidas no recorte (todas inteiras)
import glob,re
for f in sorted(glob.glob('/home/user/extracaoquestoes/_banco/pendentes/sao_camilo_base/*.json')):
    p=json.load(open(f)); m=p['motivos']
    if m[0]['tipo']=='figura' and all('texto curto solto' in x['texto'] and re.search(r'“\(',x['texto']) for x in m):
        U.marca(L,p['origem'],'conferido no recorte da página: figura inteira; o texto curto é a fonte (crédito) da imagem')
U.marca(L,'P7108-Q050','conferido no recorte: a tabela de seno/cosseno/tangente é parte da figura e está inteira e legível')
