from cu import *
base='**Leia a matéria a seguir para responder às questões de números 06 a 08.**\n\nBasta uma gota de sangue para que um chip, criado por cientistas brasileiros do Instituto de Física da USP de São Carlos, consigam detectar, em poucos segundos e com baixo custo, se alguém está infectado com malária, leishmaniose e Chagas.\n\n{{imgx:1}}\n\n(www1.folha.uol.com.br/ciencia/1123618-chip-da-usp-flagra-malaria-e-mal-de-chagas.shtml Acesso em: 17.09.2012.)\n\n'
o='P0799-Q006'
inf=crop(o,4,(185,226,912,1252),'infografico')
quest(o,base+'Sobre esse assunto, assinale a alternativa correta.',
 ['A prevenção de pelo menos duas das doenças citadas na matéria é feita, nos países em geral, por meio de vacinas.','Os agentes causadores das doenças mencionadas na matéria são micro-organismos conhecidos como protozoários.','O sangue utilizado no exame deve estar coagulado para que a proteína específica do chip não sofra desnaturação.','No exame descrito, os anticorpos produzidos em contato com a proteína, presente no chip, são células especiais de defesa.','No exame descrito, se o sangue utilizado estiver contaminado, produzirá antígenos que neutralizam os anticorpos do chip da lâmina.'],
 remove=[1],extra=[inf],motivo='refeita lendo as páginas 4–5 do PDF: cabeçalho "Leia a matéria… questões 06 a 08", texto-base e infográfico completo (recortado da página 4) postos no começo; alternativas A–E conferidas (a E estava cortada: faltava "do chip da lâmina."); gabarito B (malária, leishmaniose e Chagas são causadas por protozoários) bate')
o='P0799-Q007'
inf2=crop(o,4,(185,226,912,1252),'infografico')
fig=crop(o,5,(658,390,970,552),'fig')
bx=[(250,635,425,750),(298,760,460,890),(255,900,480,988),(222,997,492,1095),(212,1106,432,1263)]
st=[crop(o,5,b,'m%d'%(i+1)) for i,b in enumerate(bx)]
fn=['amida','aminoácido','amina','ácido carboxílico','cetona']
quest(o,base+'A matéria menciona um polímero natural formado pela condensação de monômeros por meio de ligações peptídicas.\n\n{{imgx:2}}\n\nA alternativa que apresenta, corretamente, um exemplo de monômero para a formação desse polímero e a função orgânica formada na ligação peptídica é',
 ['Monômero: {{imgx:%d}}\n\nFunção orgânica: %s'%(i+3,f) for i,f in enumerate(fn)],remove=[1],extra=[inf2,fig]+st,motivo='quadro "Monômero × Função orgânica" (fórmulas estruturais desenhadas) separado linha a linha: recorte de cada fórmula + o texto da função orgânica em cada alternativa; figura da ligação peptídica refeita inteira da página 5; texto-base da matéria (infográfico da página 4) posto no começo; gabarito A bate com o quadro (linha A: glicina, "amida")')
