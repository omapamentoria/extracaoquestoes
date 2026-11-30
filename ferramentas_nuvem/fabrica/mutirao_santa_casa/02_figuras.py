# Figuras, tabelas e rótulos conferidos com o recorte da página (mutirão figura_*). Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_santa_casa')
from sc import *
# --- só legenda/crédito/rótulo ao lado da imagem, no lugar certo: conferido
for o in ['P7039-Q042','P7039-Q056','P7039-Q066','P7043-Q020','P7043-Q030','P7043-Q046','P7043-Q050','P7043-Q054','P7043-Q056','P7043-Q057','P7043-Q067',
          'P7048-Q010','P7048-Q022','P7048-Q029','P7048-Q038','P7053-Q040','P7053-Q042','P7053-Q048','P7053-Q059','P7057-Q018','P7057-Q030',
          'P7062-Q025','P7062-Q033','P7067-Q020','P7067-Q022','P7075-Q030','P7075-Q065','P7080-Q041','P7086-Q013','P7086-Q024']: ok(o)
ok('P7043-Q073','tabela (imagem) conferida com o recorte: confere (pedidos 20180356, 20180411, 20180489)')
ok('P7062-Q072','tabela (imagem) conferida com o recorte')
ok('P7086-Q066','conferido: "Na situação descrita," é o começo do enunciado final, não rótulo; figura inteira')
ok('P7080-Q058','conferido: figura (foto do vulcão) e tabela de cinética são imagens inteiras; texto da questão completo')
# --- título acima da imagem
add('P7043-Q034',motivo='pirâmides etárias: os títulos "Brasil, 1980" e "Brasil, 2010" ficam acima de cada figura (imagem 1 = 1980, imagem 2 = 2010 pela posição na página); reposicionados',
    statement_sub=[[r"\{\{img:2\}\}\n\nBrasil, 1980\n\n\{\{img:1\}\}\n\nBrasil, 2010","Brasil, 1980\n\n{{img:1}}\n\nBrasil, 2010\n\n{{img:2}}"]])
add('P7043-Q040',motivo='"Imagem original" e "Imagem ampliada" ficam acima de cada imagem (imagem 1 = original, imagem 2 = ampliada pela posição na página); reposicionados',
    statement_sub=[[r"\{\{img:2\}\}\n\nImagem original\n\n\{\{img:1\}\}\n\nImagem ampliada","Imagem original\n\n{{img:1}}\n\nImagem ampliada\n\n{{img:2}}"]])
# --- reação sem a seta
add('P7048-Q055',motivo='seta (→) da equação perdida pelo extrator; equação reescrita pelo recorte; tabela (imagem) conferida',
    statement_sub=[[r"2Ι\*\*<sup>–</sup>\*\* \+ S<sub>2</sub>O<sub>8</sub><sup>2</sup>\*\*<sup>–</sup>\*\*  \nΙ<sub>2</sub> \+ 2SO<sub>4</sub><sup>2</sup>\*\*<sup>–</sup>\*\*",
                    "2I<sup>–</sup> + S<sub>2</sub>O<sub>8</sub><sup>2–</sup> → I<sub>2</sub> + 2SO<sub>4</sub><sup>2–</sup>"]])
add('P7053-Q044',motivo='enunciado cortado pelo extrator (figura no meio do texto em duas colunas): frase completada e figura posta depois dela; lido no recorte',
    statement_sub=[[ALL,"Analise a figura que ilustra, de forma simplificada, algumas fases do ciclo celular, no qual é possível observar um momento em que a célula não está se dividindo e outro em que a célula se divide em duas.\n\n{{img:1}}\n\n(https://microbenotes.com)\n\nDe acordo com as fases esquematizadas, pode-se afirmar que ocorre"]])
add('P7057-Q060',motivo='lacunas (traços) perdidas pelo extrator; reescritas pelo recorte (3 lacunas, 3 termos em cada alternativa)',
    statement_sub=[[r"Essa molécula apresenta átomos de carbono\n\n, que dão origem a isômeros\n\n\. Um desses átomos de carbono está ligado a um grupo funcional que pertence à função  \n\.",
                    "Essa molécula apresenta átomos de carbono ________, que dão origem a isômeros ________. Um desses átomos de carbono está ligado a um grupo funcional que pertence à função ________."]])
add('P7067-Q055',motivo='seta (→) da equação e alternativas desenhadas (1, 2, 0, 1/2, 3) lidas no recorte; tabela de dados (imagem 1) mantida; imagem 2 era a fração 1/2 da alternativa D',remove_imagens=[2],
    statement_sub=[[r"NO<sub>2</sub> \(\*g\*\) \+ O<sub>3</sub> \(\*g\*\)  \nNO<sub>3</sub> \(\*g\*\) \+ O<sub>2</sub> \(\*g\*\)","NO<sub>2</sub> (*g*) + O<sub>3</sub> (*g*) → NO<sub>3</sub> (*g*) + O<sub>2</sub> (*g*)"]],
    alternativas={'A':'1','B':'2','C':'0','D':'\\(\\dfrac{1}{2}\\)','E':'3'})
TB="| Metal | Solução do íon metálico 1,0 mol/L | Potencial padrão de redução (V) |\n|---|---|---|\n| Mg | MgSO<sub>4</sub> | Mg<sup>2+</sup> (*aq*) + 2e<sup>–</sup> → Mg (*s*) | – 2,36 V |\n"
TB="| Metal | Solução do íon metálico 1,0 mol/L | Potencial padrão de redução (V) |\n|---|---|---|\n"+"\n".join(f"| {m} | {m}SO<sub>4</sub> | {m}<sup>2+</sup> (*aq*) + 2e<sup>–</sup> → {m} (*s*) | {v} |" for m,v in [('Mg','–2,36 V'),('Zn','–0,76 V'),('Fe','–0,44 V'),('Cu','+0,34 V')])
TB="| Metal | Solução do íon metálico 1,0 mol/L | Potencial padrão de redução (V) |\n|---|---|---|\n"+"\n".join(f"| {m} | {m}SO<sub>4</sub> | {m}<sup>2+</sup> (*aq*) + 2e<sup>–</sup> → {m} (*s*)  {v} V |" for m,v in [('Mg','– 2,36'),('Zn','– 0,76'),('Fe','– 0,44'),('Cu','+ 0,34')])
add('P7067-Q057',motivo='tabela de potenciais (imagem cortada, só a linha do Mg, e texto solto) transcrita do recorte (4 metais)',remove_imagens=[2],
    statement_sub=[[r"(?s)\{\{img:2\}\}\n\nZnSO.*?\+ 0,34 V\n\n","\n\n".join([""])+TB+"\n"]])
add('P7080-Q051',motivo='tabela de cores (imagem cortada, sem a linha do lítio, e texto solto) transcrita do recorte: lítio, sódio, potássio, estrôncio e cobre',remove_imagens=[1],
    statement_sub=[[r"(?s)\{\{img:1\}\}\n\nSódio.*?Verde-azulada\n\n","| Elemento químico | Cor da fumaça |\n|---|---|\n| Lítio | Vermelho-arroxeada |\n| Sódio | Amarela intensa |\n| Potássio | Violeta-azulada |\n| Estrôncio | Vermelha intensa |\n| Cobre | Verde-azulada |\n\n"]])
crop('P7086-Q058',(25,78,398,215),'X_Q058_1.png'); crop('P7075-Q070',(25,90,398,302),'X_Q070_1.png')
add('P7086-Q058',motivo='figura do peptídeo cortada na imagem (faltavam os átomos H e O de baixo, que apareciam como texto solto); figura recortada inteira da página',remove_imagens=[1],
    imagens_extra=[pasta('P7086')+'/img/X_Q058_1.png'],statement_sub=[[r"\{\{img:1\}\}\n\nH H O\n\nH\n\nH H O\n\n","{{imgx:1}}\n\n"]])
add('P7075-Q070',motivo='diagrama de níveis de energia dividido em duas imagens (faltava o nível n = 1 completo); figura recortada inteira da página',remove_imagens=[1,2],
    imagens_extra=[pasta('P7075')+'/img/X_Q070_1.png'],statement_sub=[[r"\{\{img:1\}\}\n\n\{\{img:2\}\}\n\n\(https://fap.if.usp.br.\)","{{imgx:1}}\n\n(https://fap.if.usp.br.)"]])
# duas imagens com título: o extrator pôs a imagem 2 antes do texto (pela posição na página, imagem 1 = de cima)
add('P7039-Q039',motivo='mapas: imagem 1 (de cima) = "até 2011", imagem 2 = "de 2011 a 2015" pela posição na página; título acima de cada mapa, imagem 2 estava solta no início; reposicionados',
    statement_sub=[[r"\A\{\{img:2\}\}\n\nExamine os mapas\.\n\nPoluição do ar, até 2011\n\n\{\{img:1\}\}\n\nPoluição do ar, de 2011 a 2015\n\n","Examine os mapas.\n\nPoluição do ar, até 2011\n\n{{img:1}}\n\nPoluição do ar, de 2011 a 2015\n\n{{img:2}}\n\n"]])
add('P7048-Q039',motivo='gráficos: imagem 1 (de cima) = Gráfico 1, imagem 2 = Gráfico 2 pela posição na página; imagem 2 estava solta no início; reposicionados',
    statement_sub=[[r"\A\{\{img:2\}\}\n\nOs gráficos apresentam valores válidos para o Brasil em 2017\.\n\nGráfico 1\n\n\{\{img:1\}\}\n\nGráfico 2\n\n","Os gráficos apresentam valores válidos para o Brasil em 2017.\n\nGráfico 1\n\n{{img:1}}\n\nGráfico 2\n\n{{img:2}}\n\n"]])
