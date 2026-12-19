exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
from show import load
IM=R+'/_banco/questoes/USS/2021/P1339/img/'
PUL=[r'UNIVERSIDADE DE VASSOURAS',r'^LINGUAGENS( ESPANHOL| INGLÊS)?$']
t=monta('P1339',r'^TEXTO 1\s*$',r'Folha de S\. Paulo',pars=['O grande avanço','“A raiva transmitida','Em 2020','“O fato de','Depois de sofrer','A vacina antirrábica também'],pula=PUL)
t=t.replace('RAIVA HUMANA É PROBLEMA DE SAÚDE PÚBLICA NO MUNDO A raiva','**RAIVA HUMANA É PROBLEMA DE SAÚDE PÚBLICA NO MUNDO**\n\nA raiva',1)
T1='**TEXTO 1**\n\n'+t+'\n\n**Folha de S. Paulo, 16 de maio de 2021.**'
limpa_quest('P1339-Q009')
subs(L,'P1339-Q009',[(' LINGUAGENS','')],'"LINGUAGENS" depois da D é cabeçalho de página')
prefixo('P1339-Q009',T1,'Texto 1 (Raiva humana), citado no enunciado ("sétimo parágrafo"), posto no começo da questão (o extrator não o trouxe)')
TIR='**TEXTO 2**\n\n{{imgx:1}}\n\n**bichosdejardim.com.**'
descarta_apos(L,'P1339-Q009','texto-base (Texto 2, a tirinha) que veio depois da alternativa D levado para as questões 10–12')
upd('P1339-Q009',remove_imagens=[1])
for k in (10,11,12):
    q=f'P1339-Q{k:03d}'; prefixo(q,TIR,'Texto 2 (tirinha, veio depois da D da Q09) posto no começo da questão',[IM+'Q009_img1.png'])
    if k!=12: limpa_quest(q)
limpa_quest('P1339-Q012')
st_sub('P1339-Q012',r'\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n','','as fontes 1–2 (OMS, autoria desconhecida) pertencem aos textos em espanhol')
f12=load('P1339')['P1339-Q012']['fontes']
upd('P1339-Q012',fontes=[],remove_imagens=[1])
subs(L,'P1339-Q012',[(' LINGUAGENS ESPANHOL','')],'cabeçalho da seção seguinte colado na D saiu')
b=base_de('P1339-Q012',corta=r'UN NUEVO ESTUDIO',fim=r'\n+2\s*\n+TEXTO\s*\n',fix=[('SU SALUD ACTUAL\n\nY FUTURA','SU SALUD ACTUAL Y FUTURA')])
b=b.replace('UN NUEVO ESTUDIO DIRIGIDO','**UN NUEVO ESTUDIO DIRIGIDO',1).replace('SU SALUD ACTUAL Y FUTURA','SU SALUD ACTUAL Y FUTURA**',1)
ESP='**TEXTO 1**\n\n'+b+'\n\n'+f12[0]+'\n\n**TEXTO 2**\n\n{{imgx:1}}\n\n'+f12[1]
for k in range(13,17):
    q=f'P1339-Q{k:03d}-ESP'; prefixo(q,ESP,'textos-base em espanhol (Texto 1 e tirinha) que vieram depois da D da Q12 postos no começo da questão',[IM+'Q012_img1.png']); limpa_quest(q)
descarta_apos(L,'P1339-Q012','textos em espanhol que vieram depois da D levados para Q13–Q16-ESP')
st_sub('P1339-Q016-ESP',r'\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n','','as fontes 1–2 pertencem aos textos em inglês')
f16=load('P1339')['P1339-Q016-ESP']['fontes']
upd('P1339-Q016-ESP',fontes=[],remove_imagens=[1])
limpa_quest('P1339-Q016-ESP')
subs(L,'P1339-Q016-ESP',[('  \nLINGUAGENS INGLÊS','')],'cabeçalho da seção seguinte colado na D saiu')
b=base_de('P1339-Q016-ESP',corta=r'FACTORS TO REMEMBER',fim=r'\n+2\s*\n+TEXTO\s*\n',fix=[('FACTORS TO REMEMBER WHILE CHOOSING  \nAN OPTIMAL TIME FOR EXERCISE','**FACTORS TO REMEMBER WHILE CHOOSING AN OPTIMAL TIME FOR EXERCISE**')])
ING='**TEXTO 1**\n\n'+b+'\n\n'+f16[0]+'\n\n**TEXTO 2**\n\n{{imgx:1}}\n\n'+f16[1]
for k in range(13,17):
    q=f'P1339-Q{k:03d}-ING'; prefixo(q,ING,'textos-base em inglês que vieram depois da D da Q16-ESP postos no começo da questão',[IM+'Q016-ESP_img1.png']); limpa_quest(q)
descarta_apos(L,'P1339-Q016-ESP','textos em inglês que vieram depois da D levados para Q13–Q16-ING')
limpa_quest('P1339-Q053')
full(L,'P1339-Q053','A equação termoquímica da dissolução do cloreto de cálcio em água é representada a seguir:\n\n\\(\\mathbf{CaC\\ell_{2}\\,(s)} \\rightarrow \\mathbf{Ca^{+2}\\,(aq) + 2\\,C\\ell^{-}\\,(aq)}\\qquad \\Delta H^{\\circ} = -83\\ \\mathrm{kJ/mol\\ de\\ CaC\\ell_{2}}\\)\n\nAo se dissolver uma determinada quantidade de CaCℓ<sub>2</sub> em água, com formação de 5 L de solução, verificou-se a liberação de 332 kJ.\n\nAdmitindo total dissociação do CaCℓ<sub>2</sub>, a concentração de íons cloreto nessa solução, em mol/L, é igual a:',motivo='equação e fórmulas lidas no recorte e transcritas; gabarito C (332/83=4 mol → 8 mol Cℓ⁻ em 5 L = 1,6) bate')
limpa_quest('P1339-Q056')
st_sub('P1339-Q056',r'inscrição“Como','inscrição “Como','espaço antes de “Como')
st_sub('P1339-Q056',r'Eleexpressaumaconcepçãoestadunidensedequeageopolíticasoviéticadoperíodotinhacomoobjetivoprioritárioa:','Ele expressa uma concepção estadunidense de que a geopolítica soviética do período tinha como objetivo prioritário a:','espaços da última frase restaurados conforme o recorte')
subs(L,'P1339-Q056',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção; pôster conferido no recorte')
limpa_quest('P1339-Q058')
subs(L,'P1339-Q058',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção; tela conferida no recorte')
limpa_quest('P1339-Q060')
subs(L,'P1339-Q060',[(' CLASSIFICAÇÃO PERIÓDICA DOS ELEMENTOS (Adaptado da IUPAC - 2018)','')],'título da tabela periódica colado na D saiu')
descarta_apos(L,'P1339-Q060','tabela periódica e ordem de energia dos subníveis depois das alternativas são o apêndice da prova')
upd('P1339-Q060',remove_imagens=[2],motivo='imagem 2 = tabela periódica (apêndice), removida; recortes do jornal conferidos')
