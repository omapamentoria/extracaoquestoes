from cu import *
o='P0793-Q049'
seq=crop(o,18,(138,518,965,635),'seq')
bx=[(142,662,258,768),(142,775,260,880),(140,900,260,1006),(140,1018,260,1124),(140,1135,260,1242)]
gs=[crop(o,18,b,'alt%d'%(i+1)) for i,b in enumerate(bx)]
quest(o,'Dada a sequência de quadrados e levando-se em conta que a posição dos triângulos pintados segue uma ordem lógica, assinale a alternativa que indica o quadrado que completa a sequência.\n\n{{imgx:1}}',
 ['{{imgx:%d}}'%i for i in range(2,7)],extra=[seq]+gs,fontes=[],motivo='sequência de 5 quadrados + "?" recortada da página 18 em uma só figura; alternativas A–E são quadrados desenhados, um recorte por alternativa; as tabelas vazias do extrator e o cabeçalho do texto das Q50–54 (colado depois da E) saíram')
