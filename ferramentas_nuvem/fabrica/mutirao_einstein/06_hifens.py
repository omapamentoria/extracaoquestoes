import sys; sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/enem','/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_einstein']
from eins import add
ALL=r"(?s)\A.*\Z"
def hy(o,*pares,motivo=None): add(o,motivo=motivo or 'hífen de quebra de linha desfeito: '+', '.join(a+' → '+b for a,b in pares),texto_sub=[[a,b] for a,b in pares])
add('P6055-Q005',motivo='conferido: não há palavra quebrada; o cabeçalho do texto 6–8 foi para o texto-base')
hy('P6060-Q049',('vesicou-reteral','vesicoureteral'))
hy('P6064-Q003',('desuni-do','desunido'))
hy('P6064-Q007',('au-toexpressão','autoexpressão'))
add('P6069-Q001',motivo='conferido: "Depreende-se" é palavra com hífen; sem quebra')
hy('P6069-Q018',('alusi-va','alusiva'))
hy('P6069-Q030',('tubu-linas','tubulinas'))
hy('P6073-Q017',('articula-vam','articulavam'))
hy('P6073-Q022',('con-correnciais','concorrenciais'))
hy('P6078-Q033',('bioorto-gonal','bioortogonal'),('cicloa-dição','cicloadição'))
hy('P6088-Q026',('erradi-cá-lo','erradicá-lo'))
hy('P6096-Q005',('fabri-quemos','fabriquemos'))
hy('P6096-Q049',('emba-ralhada','embaralhada'))
add('P6069-Q024',motivo='quadro de duas colunas embaralhado pelo extrator; transcrito do recorte',
    statement_sub=[[ALL,"**Quadro Síntese – Conferências mundiais sobre o meio ambiente**\n\n| 1 | 2 |\n|---|---|\n| Revisão da Agenda 21, reforçando o “desenvolvimento sustentável” em escala global. | Focada em combater a poluição em suas diversas formas. |\n| Presença de Cuba e da China, que apresentaram um grande pavilhão com suas ações em prol da sustentabilidade. | Criação do PNUMA — Programa das Nações Unidas sobre o Meio Ambiente. |\n\n(Leandro Dias de Oliveira. *Revista Brasileira de Geografia Econômica*, 2014. Adaptado.)\n\nAs características apresentadas em 1 e em 2 fazem referência, respectivamente,"]],fontes=[],remove_imagens=[1])
