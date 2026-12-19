exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
# ---------- P1334 ----------
t=monta('P1334',r'^\s+TEXTO 1\s*$',r'MIA COUTO\s*$',
  pars=['O MENDIGO SEXTA','Lhe concordo','Desta feita','Só há ali','Eu sei, doutor','Pois eu, conforme','E logo me desando','O que eu vi','Afinal, o vermelho'],
  sup=[('maleitas1','maleitas<sup>1</sup>'),('montra2','montra<sup>2</sup>'),('tecto3','tecto<sup>3</sup>'),('boleia4','boleia<sup>4</sup>'),('ecrã5','ecrã<sup>5</sup>')])
t=t.replace('O MENDIGO SEXTA-FEIRA JOGANDO NO MUNDIAL','**O MENDIGO SEXTA-FEIRA JOGANDO NO MUNDIAL**',1)
T1='**TEXTO 1**\n\n'+t+'\n\n**MIA COUTO**  \n**O fio das missangas. São Paulo: Companhia das Letras, 2009.**\n\n<sup>1</sup> Maleitas – doenças de fácil resolução.  \n<sup>2</sup> Montra – vitrina.  \n<sup>3</sup> Tecto – teto.  \n<sup>4</sup> Boleia – carona.  \n<sup>5</sup> Ecrã – tela.'
open('/tmp/claude-0/s/304092147065/scratchpad/T1_1334.txt','w').write(T1)
# Q007
subs(L,'P1334-Q007',[(' 2 TEXTO','')],'"2 TEXTO" depois da D é número de página e cabeçalho do texto seguinte')
st_sub('P1334-Q007',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (istoe) é da entrevista (Texto 2), não desta questão')
upd('P1334-Q007',fontes=[])
prefixo('P1334-Q007',T1,'Texto 1 (conto de Mia Couto), citado nas alternativas pelas linhas, posto no começo da questão (o extrator não o trouxe)')
T2=base_de('P1334-Q007',fix=[('ENTREVISTA COM O ESCRITOR MIA COUTO','**ENTREVISTA COM O ESCRITOR MIA COUTO**')])
T2='**TEXTO 2**\n\n'+T2+'\n\n**Adaptado de https://istoe.com.br/teremos-que-inventar-um-outro-modo-de-fazer-politica/, 15/06/2017.**'
dist('P1334-Q007',[f'P1334-Q{k:03d}' for k in range(8,16)],T2,'texto-base (Texto 2, entrevista com Mia Couto) que veio depois da alternativa D levado para as questões 8–15 que o usam')
# Q015
subs(L,'P1334-Q015',[(' LINGUAGENS ESPANHOL TEXTO','')],'cabeçalho da seção seguinte colado na D saiu')
st_sub('P1334-Q015',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (Wilson Castro) pertence ao texto em espanhol, não a esta questão')
upd('P1334-Q015',fontes=[])
ESP=base_de('P1334-Q015',fix=[('SALUD MENTAL EN LA COLA DE ATENCIÓN DE ENFERMEDADES','**SALUD MENTAL EN LA COLA DE ATENCIÓN DE ENFERMEDADES**')])
ESP='**TEXTO 1**\n\n'+ESP+'\n\n**WILSON CASTRO. Trujillo**  \n**Adaptado de: https://larepublica.pe.**'
dist('P1334-Q015',[f'P1334-Q{k:03d}-ESP' for k in range(16,21)],ESP,'texto-base em espanhol que veio depois da alternativa D levado para Q16–Q20-ESP')
# Q020-ESP
subs(L,'P1334-Q020-ESP',[('  \nLINGUAGENS INGLÊS','')],'cabeçalho da seção seguinte colado na D saiu')
st_sub('P1334-Q020-ESP',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (stress.org) pertence ao texto em inglês, não a esta questão')
upd('P1334-Q020-ESP',fontes=[])
ING=base_de('P1334-Q020-ESP',corta=r'WHAT IS STRESS',fim=r'\n+LINGUAGENS INGLÊS\s*$')
ING=ING.replace('WHAT IS STRESS?','**WHAT IS STRESS?**',1)
ING='**TEXTO 1**\n\n'+ING+'\n\n**Excerpt from the text What is Stress?. The American Institute of Stress**  \n**stress.org, 17/03/2019.**'
dist('P1334-Q020-ESP',[f'P1334-Q{k:03d}-ING' for k in range(16,21)],ING,'texto-base em inglês que veio depois da alternativa D levado para Q16–Q20-ING')
# Q022
full(L,'P1334-Q022','Observe a figura abaixo, onde \\(\\frac{PD}{DA} = \\frac{PE}{EB} = \\frac{PF}{FC} = \\frac{2}{3}\\).\n\n{{img:1}}\n\nSe **x** e **y** representam, respectivamente, as áreas dos triângulos ABC e DEF, a razão \\(\\frac{x}{y}\\) é igual a:',motivo='frações e razão lidas no recorte; figura conferida; gabarito D (6,25 = (5/2)²) bate')
# Q025
pg=13
al=[crop('P1334-Q025',pg,b,n) for n,b in zip('ABCD',[(62,662,327,710),(62,716,327,764),(62,770,327,818),(62,824,327,872)])]
full(L,'P1334-Q025','Considere a tabela abaixo.\n\n| Ângulo x | 60° | 90° | 120° | 180° |\n|---|---|---|---|---|\n| Cos (x) | a | b | c | d |\n\nO segmento de reta que melhor representa os valores a, b, c e d dos cossenos, no intervalo \\([-1, 1]\\), é:',
     alts=['{{imgx:%d}}'%k for k in (1,2,3,4)],remove=[1,2,3,4],extra=al,motivo='tabela transcrita; as 4 alternativas (retas com pontos a, b, c, d) recortadas da página 13 (a extração só tinha 3); gabarito A (d=−1, c=−0,5, b=0, a=0,5) bate')
# Q034
subs(L,'P1334-Q034',[(' NATUREZA','')],'"NATUREZA" depois da D é cabeçalho da seção seguinte; texto conferido (sem hífen de quebra no enunciado)')
marca(L,'P1334-Q057','conferido no recorte: título, mapa e texto da reportagem corretos')
subs(L,'P1334-Q060',[(' CLASSIFICAÇÃO PERIÓDICA DOS ELEMENTOS (Adaptado da IUPAC - 2018)','')],'título da tabela periódica (apêndice) colado na D saiu')
descarta_apos(L,'P1334-Q060','a tabela periódica depois das alternativas é apêndice da prova')
upd('P1334-Q060',remove_imagens=[1],motivo='imagem 1 = tabela periódica do apêndice, removida; texto da reportagem conferido no recorte')
