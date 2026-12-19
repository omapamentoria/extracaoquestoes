exec(open('/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_oficiais_outras/u_lib.py').read())
from show import load
# ---------- P1336 ----------
IM=R+'/_banco/questoes/USS/2020/P1336/img/'
t=monta_dial('P1336',r'^TEXTO 1\s*$',r'^\s+Mia Couto\s*$',pars=['Quando ouviu dizer','A mim me tinha','Ainda tentei','Poço, fogueira','Dia seguinte','Foi assim','Passou-se o tempo','O silêncio','A sua certeza','O Verão passou','Aconteceu, depois','Quando entrámos','Explicar, como'],pula=[r'^continua$',r'UNIVERSIDADE DE VASSOURAS',r'^LINGUAGENS$'])
t=t.replace('A AVÓ, A CIDADE E O SEMÁFORO Quando','**A AVÓ, A CIDADE E O SEMÁFORO**\n\nQuando',1)
T1='**TEXTO 1**\n\n'+t+'\n\n**Mia Couto**  \n**(“O Fio das Missangas”. São Paulo: Companhia das Letras, 2016)**'
open('/tmp/claude-0/s/304092147065/scratchpad/T1_1336.txt','w').write(T1)
# Q008
st_sub('P1336-Q008',r'\{\{fonte:1\}\}\n\n','','a fonte 1 (Sandro Dias) é do Texto 2, não desta questão')
upd('P1336-Q008',fontes=[])
prefixo('P1336-Q008',T1,'Texto 1 (conto de Mia Couto), citado nas alternativas pelas linhas, posto no começo da questão (o extrator não o trouxe)')
T2=base_de('P1336-Q008',corta=r'SOBERANIA ALIMENTAR',fix=[('SOBERANIA ALIMENTAR: VOCÊ TEM FOME DE QUÊ?','**SOBERANIA ALIMENTAR: VOCÊ TEM FOME DE QUÊ?**')])
T2='**TEXTO 2**\n\n'+T2+'\n\n**Sandro Dias**  \n**Adaptado de epoca.globo.com. Atualizado em 06/05/2015**'
dist('P1336-Q008',[f'P1336-Q{k:03d}' for k in range(9,16)],T2,'texto-base (Texto 2, Soberania alimentar) que veio depois da alternativa D levado para as questões 9–15 que o usam')
# Q015: fontes 1-2 são do texto espanhol; D com cabeçalho colado
subs(L,'P1336-Q015',[(' LINGUAGENS ESPANHOL','')],'cabeçalho da seção seguinte colado na D saiu')
st_sub('P1336-Q015',r'\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n','','as fontes 1–2 (Physis, scielosp, picpanzee) pertencem aos textos em espanhol, não a esta questão')
upd('P1336-Q015',fontes=[],remove_imagens=[1])
b=base_de('P1336-Q015',corta=r'ACERCAMIENTO ANTROPOL',fim=r'\n+2\s*\n+TEXTO\s*\n')
b=b.replace('ACERCAMIENTO ANTROPOLÓGICO  \nDE LA ALIMENTACIÓN Y SALUD EN MÉXICO','**ACERCAMIENTO ANTROPOLÓGICO DE LA ALIMENTACIÓN Y SALUD EN MÉXICO**',1)
ESP='**TEXTO 1**\n\n**Physis: Revista de Saúde Coletiva**\n\n'+b+'\n\n**Retirado de scielosp.org, 10/06/2019**\n\n**TEXTO 2**\n\n{{imgx:1}}\n\n**Retirado de picpanzee.com, 10/06/2019**'
dist('P1336-Q015',[f'P1336-Q{k:03d}-ESP' for k in range(16,21)],ESP,'textos-base em espanhol (Texto 1 e a charge do Texto 2) que vieram depois da alternativa D levados para Q16–Q20-ESP (proposta de redação não era desta questão)',extra=[IM+'Q015_img1.png'])
# Q020-ESP: fontes 1-3 são do texto em inglês; texto em inglês -> Q016–Q020-ING
subs(L,'P1336-Q020-ESP',[(' LINGUAGENS INGLÊS','')],'cabeçalho da seção seguinte colado na D saiu')
st_sub('P1336-Q020-ESP',r'\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}\n\n\{\{fonte:3\}\}\n\n','','as fontes 1–3 pertencem aos textos em inglês, não a esta questão')
f=load('P1336')['P1336-Q020-ESP']['fontes']
upd('P1336-Q020-ESP',fontes=[],remove_imagens=[1])
b=base_de('P1336-Q020-ESP',corta=r'NUTRITION RESEARCH',fim=r'\n+2\s*\n+TEXTO\s*\n')
b=b.replace('NUTRITION RESEARCH TO AFFECT FOOD AND A HEALTHY LIFESPAN','**NUTRITION RESEARCH TO AFFECT FOOD AND A HEALTHY LIFESPAN**\n\n'+f[0].replace('Authors:','**Authors:**',1),1)
ING='**TEXTO 1**\n\n'+b+'\n\n**academic.oup.com. Published: 05 September 2013**\n\n**TEXTO 2**\n\n{{imgx:1}}\n\n'+f[2]
dist('P1336-Q020-ESP',[f'P1336-Q{k:03d}-ING' for k in range(16,21)],ING,'textos-base em inglês (Texto 1 e a charge do Texto 2) que vieram depois da alternativa D levados para Q16–Q20-ING',extra=[IM+'Q020-ESP_img1.png'])
# Q022
full(L,'P1336-Q022','As cartas I, II e III contêm um número real, conforme tabela abaixo:\n\n| CARTAS | NÚMEROS |\n|---|---|\n| I | \\(\\sqrt{2}\\) |\n| II | \\(\\sqrt[3]{3}\\) |\n| III | \\(\\sqrt[5]{5}\\) |\n\nO maior e o menor dos três números estão indicados, respectivamente, nas seguintes cartas:',
     alts=['II e I','III e I','III e II','II e III'],remove=[1,2,3,4,5,6],motivo='tabela e raízes transcritas em KaTeX; alternativas (A–C eram imagens) lidas no recorte; gabarito D (∛3 maior, ⁵√5 menor) bate')
# Q031
full(L,'P1336-Q031','Três líquidos imiscíveis – I, II e III – encontram-se em equilíbrio em um vaso comunicante, como mostra o esquema abaixo.\n\n{{img:2}}\n\n{{img:3}}\n\nAs densidades de I, II e III são, respectivamente, iguais a 1 g/cm<sup>3</sup>, 0,8 g/cm<sup>3</sup> e 12 g/cm<sup>3</sup>.\n\nNesse caso, a altura h, ocupada pelo líquido I no vaso, em cm, é igual a:',
     remove=[1,4],motivo='esquema do vaso e legenda mantidos; imagens 1 e 4 eram pedaços de texto (I, II e III / h) já transcritos; "NATUREZA" depois da D é cabeçalho de seção; gabarito B (0,8·10+12·5=68) bate')
subs(L,'P1336-Q031',[(' NATUREZA','')],'"NATUREZA" depois da D saiu')
marca(L,'P1336-Q052','conferido no recorte: "3-metil-pentanamida" tem hífens reais (quebra de linha em "metil-/pentanamida" mantém o hífen); fórmulas A–D conferidas')
# Q068
ch=crop('P1336-Q068',30,(170,185,985,700),'grafico')
fonte2=load('P1336')['P1336-Q068']['fontes'][1]
full(L,'P1336-Q068','PROJEÇÃO DA POPULAÇÃO BRASILEIRA POR GRUPOS ETÁRIOS (2019 a 2059)\n\n{{imgx:1}}\n\n{{fonte:1}}\n\nA evolução do perfil etário brasileiro, no período projetado no gráfico, aponta para a necessidade de maior investimento para ampliar a seguinte rede pública:',
     remove=[1,2],extra=[ch],motivo='gráfico completo (barras, rótulos, eixo e legenda) recortado nítido da página 30 (a extração separava legenda e os números do eixo); título e pergunta conferidos')
upd('P1336-Q068',fontes=[fonte2])
# Q080
g=crop('P1336-Q080',38,(540,172,985,580),'traj')
a=crop('P1336-Q080',38,(50,732,482,978),'A'); b_=crop('P1336-Q080',38,(488,732,986,978),'B'); c=crop('P1336-Q080',38,(50,998,482,1275),'C'); d=crop('P1336-Q080',38,(488,998,986,1275),'D')
full(L,'P1336-Q080','**QUEM PAGA A CONTA**\n\nA crise econômica que se abate sobre o Brasil desde 2014 afetou muitas pessoas. E uma das principais medidas para tirar o país do “buraco” pode ter um significativo impacto sobre os brasileiros. Isso porque a chamada “emenda do teto de gastos” – como ficou conhecida a alteração do texto constitucional que limitou o aumento das despesas do governo à variação da inflação durante 20 anos, aprovada em 2016 – pode impedir a expansão da cobertura dos dois principais programas de proteção social do país, o Bolsa Família e a Estratégia Saúde da Família. A medida teria efeitos duradouros no ritmo da queda da mortalidade infantil, aponta estudo publicado no periódico científico “PLoS Medicine”.\n\n{{imgx:1}}\n\n{{fonte:1}}\n\nA reportagem projeta uma relação entre políticas públicas de austeridade e saúde da população.\n\nConsiderando que os números apresentados são referentes às médias para o conjunto dos cidadãos, o gráfico cujos dados explicitam os efeitos socioespaciais desiguais desse tipo de política sobre a sociedade brasileira é:',
     alts=['{{imgx:%d}}'%k for k in (2,3,4,5)],remove=[1,2,3,4,5],extra=[g,a,b_,c,d],motivo='gráfico da mortalidade infantil e as 4 alternativas (gráficos A–D, cada um com título e fonte) recortados nítidos da página 38; texto da reportagem conferido; tabela periódica (imagem 5, apêndice) e título dela saíram')
upd('P1336-Q080',fontes=[load('P1336')['P1336-Q080']['fontes'][0]],apos_alternativas='')
