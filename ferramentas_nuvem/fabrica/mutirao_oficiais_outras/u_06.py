exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
from show import load
IM=R+'/_banco/questoes/USS/2021/P1341/img/'
PUL=[r'UNIVERSIDADE DE VASSOURAS',r'^LINGUAGENS( ESPANHOL| INGLÊS)?$']
Q=load('P1341')
# ---------- Q008: Texto 1 (Celso Furtado) + Texto 2 (tirinha)
t=monta('P1341',r'^TEXTO 1\s*$',r'CELSO FURTADO',pars=['As grandes metrópoles','Graças a ele','Não se encontra'],pula=PUL)
t=t.replace('A PROFECIA DO COLAPSO A literatura','**A PROFECIA DO COLAPSO**\n\nA literatura',1)
T1='**TEXTO 1**\n\n'+t+'\n\n**CELSO FURTADO**  \n**Adaptado de O Mito do Desenvolvimento Econômico. Círculo do Livro, São Paulo: 1974.**'
open('/tmp/claude-0/s/304092147065/scratchpad/T1_1341.txt','w').write(T1)
fq8=Q['P1341-Q008']['fontes'][0]
st_sub('P1341-Q008',r'\n\n\{\{fonte:1\}\}','','a fonte 1 (bichinhosdejardim) é da tirinha (Texto 2), não desta questão')
upd('P1341-Q008',fontes=[],remove_imagens=[1])
subs(L,'P1341-Q008',[(' LINGUAGENS','')],'"LINGUAGENS" depois da D é cabeçalho de página')
prefixo('P1341-Q008',T1,'Texto 1 (A profecia do colapso), citado por linhas, posto no começo da questão (o extrator não o trouxe)')
TIR='**TEXTO 2**\n\n{{imgx:1}}\n\n'+fq8
descarta_apos(L,'P1341-Q008','texto-base (Texto 2, a tirinha) que veio depois da D levado para as questões 9–12')
for k in (9,10,11,12): prefixo(f'P1341-Q{k:03d}',TIR,'Texto 2 (tirinha, veio depois da D da Q08) posto no começo da questão',[IM+'Q008_img1.png'])
# ---------- Q012: fonte 1 é do texto em espanhol; redação descartada; espanhol -> Q13–Q16-ESP
f12=Q['P1341-Q012']['fontes'][0]
st_sub('P1341-Q012',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (BBC) pertence ao texto em espanhol, não a esta questão')
upd('P1341-Q012',fontes=[],remove_imagens=[1])
b=base_de('P1341-Q012',corta=r'CORONAVIRUS: POR QU',fim=r'\n+LINGUAGENS ESPANHOL\s*$')
b=b.replace('CORONAVIRUS: POR QUÉ SE DISPARÓ EL NÚMERO  \nDE CASOS DE COVID-19 REPORTADOS EN CHINA','**CORONAVIRUS: POR QUÉ SE DISPARÓ EL NÚMERO DE CASOS DE COVID-19 REPORTADOS EN CHINA**',1).replace('{{img:1}}','{{imgx:1}}')
ESP='**TEXTO 1**\n\n'+b+'\n\n'+f12
for k in range(13,17): prefixo(f'P1341-Q{k:03d}-ESP',ESP,'texto-base em espanhol (com o gráfico) que veio depois da D da Q12 posto no começo da questão',[IM+'Q012_img1.png'])
descarta_apos(L,'P1341-Q012','proposta de redação (não é desta questão) e texto em espanhol, levado para Q13–Q16-ESP')
# ---------- Q016-ESP: inglês -> Q13–Q16-ING
f16=Q['P1341-Q016-ESP']['fontes'][0]
st_sub('P1341-Q016-ESP',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (Aljazeera) pertence ao texto em inglês, não a esta questão')
upd('P1341-Q016-ESP',fontes=[])
subs(L,'P1341-Q016-ESP',[(' LINGUAGENS INGLÊS','')],'cabeçalho da seção seguinte colado na D saiu')
b=base_de('P1341-Q016-ESP',corta=r'KENYA BLOCKS',fim=r'\n+LINGUAGENS INGLÊS\s*$',fix=[('KENYA BLOCKS ENTRY FOR NON-RESIDENTS IN VIRUS RESPONSE','**KENYA BLOCKS ENTRY FOR NON-RESIDENTS IN VIRUS RESPONSE**')])
ING='**TEXTO 1**\n\n'+b+'\n\n'+f16
for k in range(13,17): prefixo(f'P1341-Q{k:03d}-ING',ING,'texto-base em inglês que veio depois da D da Q16-ESP posto no começo da questão')
descarta_apos(L,'P1341-Q016-ESP','texto em inglês que veio depois da D levado para Q13–Q16-ING')
# ---------- Q018
full(L,'P1341-Q018','Admita que os dois triângulos representados abaixo tenham áreas iguais, cada uma medindo 0,25 m<sup>2</sup>.\n\n{{img:1}}\n\n\\(A\\hat{B}C = \\hat{\\theta}\\) e \\(D\\hat{E}F = \\hat{\\alpha}\\) são as medidas, em graus, de dois ângulos internos desses triângulos.\n\nA diferença \\(\\hat{\\alpha} - \\hat{\\theta}\\) é igual a:',remove=[2,3],motivo='ângulos lidos no recorte e transcritos em KaTeX; figura dos dois triângulos mantida; gabarito B (sen θ = 1/2 → θ = 30°, α = 150°; diferença 120°) bate')
# ---------- Q023
bx=[(72,502,182,554),(72,556,182,604),(72,606,182,652),(72,655,182,702)]
vs=[crop('P1341-Q023',14,b_,n) for n,b_ in zip('ABCD',bx)]
full(L,'P1341-Q023','Uma partícula desenvolve movimento circular uniforme ao longo da trajetória apresentada na figura abaixo.\n\n{{img:1}}\n\nOs vetores que representam a velocidade da partícula, ao passar pelos pontos I e II da trajetória, respectivamente, são:',
     alts=['{{imgx:%d}}'%k for k in (1,2,3,4)],remove=[2,3,4],extra=vs,motivo='texto "pontos I e II" lido no recorte; as 4 alternativas (pares de setas) recortadas da página 14; gabarito D (sentido anti-horário: I → ↗, II → ↙) bate')
# ---------- Q058
bx=[(62,432,476,766),(518,432,931,766),(62,798,476,1134),(518,798,931,1134)]   # A C B D no recorte; ordem A,B,C,D abaixo
A=crop('P1341-Q058',27,bx[0],'A'); C=crop('P1341-Q058',27,bx[1],'C'); B=crop('P1341-Q058',27,bx[2],'B'); D=crop('P1341-Q058',27,bx[3],'D')
ed(L,'P1341-Q058',alts=['{{imgx:1}}','{{imgx:2}}','{{imgx:3}}','{{imgx:4}}'],remove=[1,2,3,4],extra=[A,B,C,D],motivo='as 4 pirâmides etárias (A–D) recortadas nítidas da página 27 (a extração trazia 2 alternativas e rótulos misturados); texto da reportagem conferido')
subs(L,'P1341-Q058',[('\n\nHUMANAS','')],'"HUMANAS" no meio das alternativas é cabeçalho de seção') if False else None
# ---------- Q060
st_sub('P1341-Q060',r'Para elas, acho\n\nsuficiente','Para elas, acho suficiente','linha partida no meio da frase juntada')
subs(L,'P1341-Q060',[(' CLASSIFICAÇÃO PERIÓDICA DOS ELEMENTOS (Adaptado da IUPAC - 2018)','')],'título da tabela periódica colado na D saiu')
descarta_apos(L,'P1341-Q060','tabela periódica depois das alternativas é apêndice da prova')
upd('P1341-Q060',remove_imagens=[1],motivo='imagem 1 = tabela periódica (apêndice), removida; texto conferido')
