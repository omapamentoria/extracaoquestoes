exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
from show import load
# ---------- P1337 ----------
IM=R+'/_banco/questoes/USS/2020/P1337/img/'
PUL=[r'UNIVERSIDADE DE VASSOURAS',r'^LINGUAGENS( ESPANHOL| INGLÊS)?$']
t=monta('P1337',r'^\s+TEXTO 1\s*$',r'MILLÔR FERNANDES',pars=['Aconteceu apenas','O desespero','Não há técnica','Mas não está morto','Enquanto isso','Fazem-se cálculos','A família tem sobrevivido','Lenta, mas seguramente'],pula=PUL)
t=t.replace('O NAVEGADOR Era encarregado','**O NAVEGADOR**\n\nEra encarregado',1)
T1='**TEXTO 1**\n\n'+t+'\n\n**MILLÔR FERNANDES**  \n**O Cruzeiro, 19/07/1958.**  \n**Disponível em: https://revistapesquisa.fapesp.br/2004/06/01/o-navegador. Acesso em: 09/08/2019.**'
open('/tmp/claude-0/s/304092147065/scratchpad/T1_1337.txt','w').write(T1)
# Q008
st_sub('P1337-Q008',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (Débora Motta) é do Texto 2, não desta questão')
upd('P1337-Q008',fontes=[])
subs(L,'P1337-Q008',[(' LINGUAGENS TEXTO','')],'cabeçalho da seção seguinte colado na D saiu')
prefixo('P1337-Q008',T1,'Texto 1 (O navegador, de Millôr Fernandes), citado por linhas, posto no começo da questão (o extrator não o trouxe)')
T2=base_de('P1337-Q008',corta=r'OS DESAFIOS ÉTICOS',fix=[('OS DESAFIOS ÉTICOS DOS AVANÇOS TECNOLÓGICOS','**OS DESAFIOS ÉTICOS DOS AVANÇOS TECNOLÓGICOS**')])
T2='**TEXTO 2**\n\n'+T2+'\n\n**DÉBORA MOTTA**  \n**Adaptado de http://www.faperj.br/?id=3540.2.6. Acesso em: 09/08/2019.**'
dist('P1337-Q008',[f'P1337-Q{k:03d}' for k in range(9,16)],T2,'texto-base (Texto 2, Os desafios éticos dos avanços tecnológicos) que veio depois da alternativa D levado para as questões 9–15 que o usam')
prefixo('P1337-Q009',T1,'Texto 1 (O navegador), citado no enunciado ("texto 1"), posto antes do Texto 2')
# Q015: redação (com espaços perdidos) descartada
descarta_apos(L,'P1337-Q015','a proposta de redação depois da alternativa D não é desta questão (e o texto extraído estava sem espaços)')
# Q020-ESP
st_sub('P1337-Q020-ESP',r'\{\{fonte:1\}\}\n\n','','a fonte "piedmont.org" pertence ao texto em inglês, não a esta questão')
upd('P1337-Q020-ESP',fontes=[])
subs(L,'P1337-Q020-ESP',[('  \nLINGUAGENS INGLÊS','')],'cabeçalho da seção seguinte colado na D saiu')
ING=base_de('P1337-Q020-ESP',corta=r'CAN A SUDDEN CHANGE',fim=r'\n+LINGUAGENS INGLÊS\s*$',fix=[('CAN A SUDDEN CHANGE IN THE WEATHER AFFECT YOUR HEALTH?','**CAN A SUDDEN CHANGE IN THE WEATHER AFFECT YOUR HEALTH?**')])
ING='**TEXTO 1**\n\n'+ING+'\n\n**piedmont.org, acesso em 20/09/2019.**'
dist('P1337-Q020-ESP',[f'P1337-Q{k:03d}-ING' for k in range(16,21)],ING,'texto-base em inglês que veio depois da alternativa D levado para Q16–Q20-ING')
# texto em espanhol (o extrator quase não o trouxe): montado do PDF e posto em Q16–Q20-ESP
lin=open('/tmp/claude-0/s/304092147065/scratchpad/tx/P1337.txt').read().split('\n')
i0=[k for k,l in enumerate(lin) if 'Conozca cuáles son' in l][0]
i1=[k for k,l in enumerate(lin) if 'FANNY PAZ' in l][0]
out=[];esp=5
for l in lin[i0+1:i1]:
    s=l.strip()
    if not s or 'UNIVERSIDADE DE VASSOURAS' in s or re.match(r'^LINGUAGENS',s): continue
    m=re.match(r'^(\d{1,2})\s+(\S.*)$',s)
    if m and int(m.group(1))==esp: s='**%d** %s'%(esp,m.group(2)); esp+=5
    out.append(s)
starts=['Las poblaciones más','Enfermedades','La gripe.','Resfriado común.','Rinofaringitis.','Amigdalitis.','Bronquitis.','Neumonía.','Prevención','Tome en consideración','Siguiendo algunas','− ','“La prevención']
pars=[];cur=''
for s in out:
    body=re.sub(r'^\*\*\d+\*\* ','',s)
    if any(body.startswith(x) for x in starts): pars.append(cur); cur=s
    else: cur=(cur+' '+s) if cur else s
pars.append(cur)
tt='\n\n'.join(p.strip() for p in pars if p.strip())
tt=tt.replace('Enfermedades\n\n','**Enfermedades**\n\n',1) if False else tt
ESP='**TEXTO 1**\n\n**ENFERMEDADES POR CAMBIO DE CLIMA**\n\n'+tt+'\n\n**FANNY PAZ**  \n**Adaptado de elheraldo.hn, 04/07/2012.**'
open('/tmp/claude-0/s/304092147065/scratchpad/ESP_1337.txt','w').write(ESP)
for k in range(16,21): prefixo(f'P1337-Q{k:03d}-ESP',ESP,'texto-base em espanhol (Texto 1, "Enfermedades por cambio de clima"), citado por linhas, posto no começo da questão (o extrator não o trouxe)')
# Q024
ed(L,'P1337-Q024',alts=[None,None,'\\(\\sqrt{2}\\)','\\(2\\sqrt{2}\\)'],remove=[1],motivo='alternativas C e D (raízes) lidas no recorte; a D não tinha sido extraída; gabarito D (razão √2: a₂ = 4/√2 = 2√2) bate')
# Q026
fig=crop('P1337-Q026',15,(300,1010,670,1148),'fig')
full(L,'P1337-Q026','Um cabo de aço FM sustenta uma viga PQ que está apoiada em um ponto Q do solo, formando um ângulo de 120º, conforme imagem a seguir:\n\n{{imgx:1}}\n\nConsidere \\(\\sqrt{7} = 2{,}65\\), FQ = 20 m e QM = 10 m.\n\nO comprimento do cabo FM, em metros, é igual a:',remove=[1,2],extra=[fig],motivo='raiz lida no recorte; figura recortada da página com o rótulo "solo"; gabarito B (FM² = 700 → 10√7 = 26,5) bate')
subs(L,'P1337-Q026',[(' MATEMÁTICA','')],'"MATEMÁTICA" depois da D é cabeçalho de seção')
# Q028
full(L,'P1337-Q028','A figura abaixo possui a forma de um cone circular reto com o diâmetro da base AC, tendo a mesma medida da geratriz AB.\n\n{{img:1}}\n\nA geratriz AB mede 40 cm e M é o seu ponto médio. Ao esticar uma linha MC sobre a superfície desse cone, seu comprimento mínimo, em centímetros, será de:',
     alts=['\\(10\\sqrt{5}\\)','\\(15\\sqrt{5}\\)','\\(20\\sqrt{5}\\)','\\(25\\sqrt{5}\\)'],motivo='raízes das alternativas lidas no recorte (a extração trazia símbolos soltos); rodapé "UNIVERSIDADE DE VASSOURAS…" saiu das fontes; gabarito C (planificação: MC² = 20² + 40² → 20√5) bate')
upd('P1337-Q028',fontes=[])
marca(L,'P1337-Q036','conferido no recorte: teia alimentar mantida; "sobiologia.com.br" é a fonte da figura')
# Q041
bx=[(60,335,400,600),(550,335,890,600),(60,655,400,925),(550,655,890,925)]
gs=[crop('P1337-Q041',21,b,n) for n,b in zip('ABCD',bx)]
full(L,'P1337-Q041','Uma das consequências do aquecimento global é o aumento da temperatura das águas dos oceanos. Esse efeito pode provocar estresse fisiológico nos peixes, uma vez que a solubilidade do oxigênio na água diminui com o aumento da temperatura.\n\nEm um experimento, a temperatura da água de um tanque contendo peixes da mesma espécie foi aquecida lentamente, de 10 °C a 40 °C, e a taxa de consumo de oxigênio pelos peixes foi medida.\n\nO consumo de oxigênio pelos peixes, durante o experimento, está representado pelo seguinte gráfico:',
     alts=['{{imgx:%d}}'%k for k in (1,2,3,4)],remove=[1,2,3,4,5],extra=gs,motivo='os 4 gráficos (A–D, com eixos e rótulos) recortados nítidos da página 21 (a extração os trazia partidos e o D cortado)')
# Q063
fm=crop('P1337-Q063',29,(478,212,592,288),'formula')
full(L,'P1337-Q063','Ácidos carboxílicos, comparados aos ácidos inorgânicos, costumam ser ácidos fracos. Suas moléculas apresentam um grupamento X ligado à carboxila, conforme representado a seguir:\n\n{{imgx:1}}\n\nA força desses ácidos varia, podendo ser mais forte ou mais fraca, de acordo com os grupamentos X.\n\nNa tabela a seguir, são apresentados quatro ácidos carboxílicos e diferentes grupamentos X que os constituem.\n\n| ÁCIDO | GRUPAMENTO X |\n|---|---|\n| I | –H |\n| II | –CH<sub>3</sub> |\n| III | –CH<sub>2</sub>Cℓ |\n| IV | –CH<sub>2</sub>–CH<sub>3</sub> |\n\nDentre esses ácidos, aquele mais forte é:',
     remove=[1],extra=[fm],motivo='fórmula estrutural (X–C(=O)OH) recortada da página; tabela transcrita; gabarito C (grupo –CH₂Cℓ, retirador de elétrons) bate')
subs(L,'P1337-Q063',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção')
marca(L,'P1337-Q064','conferido no recorte: tela de Tarsila mantida; "culturagenial.com" é a fonte da imagem')
subs(L,'P1337-Q067',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção; "Getúlio Vagas" está assim no enunciado impresso; "históriahoje.com" é a fonte da charge')
subs(L,'P1337-Q068',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção; os dois gráficos e as fontes "iesa.ufg.br." conferidos no recorte')
# Q070
mp=crop('P1337-Q070',33,(140,578,988,1100),'mapa')
full(L,'P1337-Q070','CONFLITOS COMERCIAIS NO MUNDO (2019)\n\n{{imgx:1}}\n\n**bbc.com**\n\nNos conflitos destacados, a principal estratégia adotada é a imposição de:',remove=[1],extra=[mp],motivo='mapa recortado inteiro (com a caixa da legenda, que estava cortada) da página 33')
subs(L,'P1337-Q070',[(' HUMANAS','')],'"HUMANAS" depois da D é cabeçalho de seção')
# Q080
subs(L,'P1337-Q080',[(' CLASSIFICAÇÃO PERIÓDICA DOS ELEMENTOS (Adaptado da IUPAC - 2018)','')],'título da tabela periódica (apêndice) colado na D saiu; "disputas econômicos" está assim na alternativa D impressa')
descarta_apos(L,'P1337-Q080','a tabela periódica depois das alternativas é apêndice da prova')
upd('P1337-Q080',remove_imagens=[1],motivo='imagem 1 = tabela periódica do apêndice, removida; texto da reportagem conferido no recorte')
