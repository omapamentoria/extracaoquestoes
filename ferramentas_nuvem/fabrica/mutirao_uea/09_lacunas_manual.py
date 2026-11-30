# Lacunas conferidas à mão (lendo o recorte): para cada questão, o trecho que vai de ANCORA até "As lacunas"/"Assinale" é refeito com os
# traços "______" no lugar certo. Antes, tira os "______" que o passo 08 tinha posto sozinho. Idempotente.
import json,glob,re,sys
R='/home/user/extracaoquestoes'
B="______"
LAC={
 'P7862-Q048':("Alguns sais minerais",f"Alguns sais minerais se deslocam, a favor do gradiente de concentração, do solo para o interior das células da raiz de uma planta, por meio {B}. Isso promove um aumento na concentração intracelular, favorecendo a entrada de água nas células da raiz por {B}."),
 'P7866-Q027':("As áreas destacadas",f"As áreas destacadas no mapa correspondem à intensidade da ocorrência de {B}, que impacta nas políticas ambientais mundiais por demandar {B}."),
 'P7866-Q079':("Numa reação de oxirredução",f"Numa reação de oxirredução, o agente oxidante provoca {B} na espécie com a qual reage e {B} seu próprio número de oxidação; e o agente redutor provoca {B} na espécie com a qual reage e {B} elétrons."),
 'P7866-Q084':("Nesse experimento, conclui-se",f"Nesse experimento, conclui-se que na passagem da etapa 1 para a etapa 2 a coloração da mistura gasosa passou de {B}, pois, com {B} da pressão, o equilíbrio reacional foi deslocado para a {B}, favorecendo a formação de {B}."),
 'P7871-Q047':("Atualmente, os",f"Atualmente, os “fatores” notados por Mendel são denominados {B}. Tais características “escondidas” são classificadas como {B} e só se manifestam em {B}."),
}

LAC.update({
 'P7876-Q024':("Os compostos 1 e 2 têm grupos",f"Os compostos 1 e 2 têm grupos funcionais pertencentes {B}. O composto 2 é o isômero {B}."),
 'P7895-Q029':("Uma pessoa inspira",f"Uma pessoa inspira e expira fortemente. Para que o ar entre nos pulmões, é necessário que o músculo {B}, {B} o volume torácico e, consequentemente, tornando a pressão interna dos pulmões {B} que a pressão atmosférica."),
 'P7871-Q074':("O processo de separação descrito",f"O processo de separação descrito foi empregado para separar uma mistura {B} de líquidos {B}. No béquer, foi recolhida a substância {B} densa."),
 'P7873-Q007':("A estrutura locomotora",f"A estrutura locomotora presente no microrganismo {B} também está presente em algumas células humanas, mais especificamente, {B}."),
 'P7873-Q019':("Nessa hidrogenação",f"Nessa hidrogenação a variação da entalpia (ΔH) é {B} e a reação é {B}, porque se processa com {B} de calor."),
 'P7876-Q013':("Essa atmosfera é considerada",f"Essa atmosfera é considerada uma mistura {B}, e o gás mais abundante na atmosfera terrestre é o {B}, que compõe cerca de {B} de sua massa."),
 'P7883-Q018':("Para a reação de combustão completa",f"Para a reação de combustão completa de 2 mol de gás metano, há o consumo de {B} de gás oxigênio, o que resulta na formação de {B} de produtos no total."),
 'P7884-Q045':("O tipo de procedimento biotecnológico",f"O tipo de procedimento biotecnológico representado é {B} e uma das medicações produzidas há décadas, após o desenvolvimento desse procedimento biotecnológico, é {B}."),
 'P7884-Q076':("Em condições padrão",f"Em condições padrão, a ddp da pilha representada na figura é igual a {B}. Nessa pilha, {B} doa elétrons para o circuito externo e os íons {B} são reduzidos no compartimento {B}."),
 'P7884-Q079':("Para que a colisão",f"Para que a colisão entre as moléculas A<sub>2</sub> e B<sub>2</sub> seja efetiva, é necessário que a energia da colisão seja {B} à energia para formação do complexo ativado. A energia relacionada à formação do complexo ativado recebe o nome de {B}."),
 'P7889-Q007':("De acordo com o gráfico",f"De acordo com o gráfico, a presença de HCl no duodeno estimula a liberação de uma grande quantidade de NaHCO<sub>3</sub>, responsável por {B} o pH do ambiente intestinal. Na presença de nutrientes, observa-se uma liberação mais intensa de {B} em comparação à de {B}."),
 'P7889-Q016':("Após sua extração",f"Após sua extração na natureza, o petróleo segue para uma refinaria, onde seus componentes são separados de acordo com suas propriedades físicas, por um processo denominado {B}. Parte dos componentes obtidos é encaminhada para a indústria petroquímica, onde são produzidas as matérias-primas utilizadas principalmente para a fabricação de {B}."),
 'P7892-Q040':("De acordo com a análise",f"De acordo com a análise do gráfico, a solução A é {B}, e a solução B é {B}. A plasmólise sofrida pela célula vegetal ocorreu {B}."),
 'P7892-Q064':("Ao se analisar",f"Ao se analisar um incêndio natural em uma floresta, pode-se perceber as três modalidades de transferência de energia térmica. A {B} pode ser exemplificada quando uma folha em brasa, sobre o solo da mata, toca outra folha seca, incendiando-a. Já a movimentação do ar aquecido que leva o calor para o alto da copa das árvores configura um exemplo de transferência de calor por {B}. De modo geral, toda a propagação de calor, próxima ou a distância, ocorre por ondas eletromagnéticas, configurando um exemplo de troca de calor por {B}."),
 'P7892-Q082':("A molécula do glifosato apresenta",f"A molécula do glifosato apresenta uma cadeia carbônica que contém dois elementos do grupo 15 da Classificação Periódica, o nitrogênio e o {B}. Por ser uma molécula {B}, ela apresenta {B} na água."),
 'P7852-Q082':("Na reação de combustão completa da glicose",f"Na reação de combustão completa da glicose, os produtos têm {B} energia armazenada do que os reagentes, portanto, essa reação é {B} e o sinal de seu ∆H é {B}."),
 'P7890-Q017':("A matriz",f"A matriz {B} impacta diretamente a economia do Brasil ao abastecer a produção, o transporte e os serviços. Já a matriz {B} afeta principalmente os setores industrial, comercial e residencial, com reflexos diretos na competitividade das empresas, na inflação e no custo de vida das famílias brasileiras. Ambas as matrizes são fundamentais para reduzir as emissões de carbono e alinhar o país às metas climáticas estabelecidas em acordos internacionais, como o {B}."),
 'P7893-Q059':("Um exemplo dessas soluções",f"Um exemplo dessas soluções é a que se obtém pela dissolução de {B} em água."),
 'P7895-Q059':("Portanto, a água mineral",f"Portanto, a água mineral {B} é ácida. A concentração de íons H<sup>+</sup> é {B} na água {B}."),
 'P7904-Q036':("De acordo com as regras de nomenclatura",f"De acordo com as regras de nomenclatura binominal científica, na composição dos dois nomes criados para o inseto, a palavra “*Kaikaia*” corresponde {B} e “*gaga*” corresponde {B}."),
 'P7904-Q051':("Nesse caso, a tampa",f"Nesse caso, a tampa da garrafa dificulta o estabelecimento da troca de calor por {B}, ao evitar que o ar aquecido no interior da garrafa saia dela. O bulbo da garrafa, feito de vidro e com paredes duplas separadas por vácuo, reduz a perda de calor por {B}, já que não há átomos vizinhos entre as paredes de vidro. O espelhamento do bulbo de vidro tem a capacidade de refletir a energia térmica, reduzindo a transmissão de calor por {B}."),
 'P7904-Q059':("Essas espécies serão removidas",f"Essas espécies serão removidas da água por meio da adição de sulfato de alumínio, Aℓ<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>, que promove a {B} das partículas em suspensão, facilitando sua posterior separação por {B}."),
 'P7906-Q035':("As imagens dos embriões",f"As imagens dos embriões mostram {B} semelhança nos padrões iniciais do desenvolvimento desses animais e comprovam que, quanto mais {B} evolutivamente são os organismos, {B} é o grau de parentesco evolutivo entre eles."),
 'P7906-Q054':("A molécula de pregabalina",f"A molécula de pregabalina apresenta, em sua estrutura, {B} átomos de carbono terciários e os grupos funcionais característicos das funções orgânicas {B}."),
 'P7853-Q015':("Suas moléculas são",f"Suas moléculas são {B} e seus átomos estão unidos por ligações {B}. O número total de elétrons presentes em cada molécula é {B}."),
 'P7858-Q017':("A equação que representa",f"A equação que representa uma reação de óxido-redução é a decomposição {B} e a soma dos menores coeficientes inteiros das duas equações é igual a {B}."),
 'P7868-Q015':("O valor do pH do solo",f"O valor do pH do solo indicado para o plantio da pimenta vermelha a essa temperatura é de {B}, sendo, portanto, o solo considerado {B} e o valor da concentração de íons OH<sup>–</sup>, em mol/L, {B} 10<sup>–7</sup>."),
 'P7868-Q024':("Devido ao efeito indutivo",f"Devido ao efeito indutivo ao longo da cadeia carbônica, a densidade de cargas negativas (δ<sup>–</sup>) irá prevalecer no átomo de {B} eletronegatividade, o átomo de {B}. Com a diminuição do efeito indutivo ao longo da cadeia carbônica, o átomo numerado, representado pelo símbolo {B} será o átomo de menor densidade de carga positiva (δ<sup>+</sup>)."),
 'P7878-Q032':("Uma estratégia que vem sendo",f"Uma estratégia que vem sendo adotada no estado do Amazonas para superar esses desafios ocorre por meio de iniciativas {B}, que alinha os conhecimentos das comunidades tradicionais à valorização econômica da floresta, e cria novas oportunidades de negócio fundamentadas no princípio {B}."),
 'P7878-Q068':("Com base no gráfico",f"Com base no gráfico, afirma-se que {B} é um planeta gasoso e {B} é um planeta rochoso."),
 'P7878-Q069':("Na grande maioria",f"Na grande maioria das usinas de produção de energia elétrica, independentemente de qual seja a fonte de energia empregada, há sempre um princípio básico envolvido, que é a movimentação de turbinas para a conversão de energia {B} em energia elétrica. Mesmo que indiretamente, esse princípio está presente na conversão da energia potencial gravitacional em usinas {B} e da energia térmica, proveniente de combustíveis fósseis e nucleares, em usinas {B} e {B}, respectivamente."),
 'P7878-Q073':("O dado da substância",f"O dado da substância {B} da tabela corresponde à substância {B} do quadro."),
 'P7880-Q007':("A cor",f"A cor {B}, dos vasos sanguíneos ilustrados, representa o fluxo de sangue em direção imediata {B}."),
 'P7880-Q018':("A curva de aquecimento representada",f"A curva de aquecimento representada refere-se a uma mistura {B}, e os números {B} representam as faixas de temperatura em que coexistem dois estados físicos."),
 'P7880-Q021':("Na cuba eletrolítica apresentada",f"Na cuba eletrolítica apresentada, o eletrodo 1 é o {B}, no eletrodo 2 ocorre a reação de {B}, e, pelo circuito externo, os {B} migram do polo positivo para o polo negativo."),
})
SUBS=[ # (origem, regex, novo) — troca no enunciado E nos textos-base da prova (origem "*" = qualquer questão da prova)
 ('P7873-Q019',r"\(\*g\*\)\s*\n?C<sub>3</sub>H<sub>8</sub>","(*g*) ⟶ C<sub>3</sub>H<sub>8</sub>"),
 ('P7858-Q017',r"CaCO<sub>3</sub>\s*\n?CaO \+ CO<sub>2</sub>\s*\n+H<sub>2</sub>O\s*\n?H<sub>2</sub> \+ O<sub>2</sub>","CaCO<sub>3</sub> ⟶ CaO + CO<sub>2</sub>\n\nH<sub>2</sub>O ⟶ H<sub>2</sub> + O<sub>2</sub>"),
 ('P7893-Q032',r"orgânico\s*\n+, cujo","orgânico ______, cujo"),
]
AUTO_LIMPAR=['P7862-Q048','P7866-Q027']  # (já em LAC)
def subs():
    n=0
    for o,a,b in SUBS:
        pid=o.split('-Q')[0]; F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/questoes.json')[0]; qs=json.load(open(F))
        for q in qs:
            if q['id']==o:
                t,k=re.subn(a,b.replace('\\','\\\\'),q['enunciado']); q['enunciado']=t; n+=k
        json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1)
    # em todas as provas: lacuna seguida de quebra de linha no meio da frase / espaço antes da pontuação
    m=0
    for F in glob.glob(f'{R}/_banco/questoes/UEA/*/P*/questoes.json')+glob.glob(f'{R}/_banco/questoes/UEA/*/P*/textos_base.json'):
        d=json.load(open(F)); mud=False
        for q in d:
            for k in ('enunciado','texto'):
                if k in q and q[k] and '______' in q[k]:
                    t=re.sub(r"______[ \t]*(?:\n[ \t]*)+(?=[a-zà-ÿº,.;:\)])","______ ",q[k]); t=re.sub(r"(?<=\S)(?=______)"," ",t) if False else re.sub(r"______ ([,.;:])",r"______\1",t); t=re.sub(r"[ \t]+(?=\n|$)","",t) if False else t
                    t=re.sub(r"(?<=\S)[ \t]*(?:\n[ \t]*)+(?=______)"," ",t) if False else t
                    t=re.sub(r'(?<=[^\s(“"\'_])______',' ______',t)
                    if t!=q[k]: q[k]=t; mud=True; m+=1
        if mud: json.dump(d,open(F,'w'),ensure_ascii=False,indent=1)
    print('trocas literais:',n,'| linhas de lacuna consertadas:',m)

def aplica():
    n=0
    for o,(anc,novo) in LAC.items():
        pid=o.split('-Q')[0]; F=glob.glob(f'{R}/_banco/questoes/UEA/*/{pid}/questoes.json')[0]; qs=json.load(open(F))
        for q in qs:
            if q['id']!=o: continue
            t=q['enunciado']
            t=re.sub(r"[ \\t]*______[ \\t]*"," ",t) if '___' in t and anc not in t.replace(B,'') else t
            t0=t.replace(' '+B,'').replace(B,'') if False else t
            i=t.find(anc)
            if i<0: print('ANCORA não achada',o); continue
            m=re.search(r"\\s*(?:\\n\\n)?(As lacunas|Assinale a alternativa que (?:completa|preenche))",t[i:])
            j=i+(m.start() if m else len(t)-i)
            q['enunciado']=t[:i]+novo+"\n\n"+t[j:].lstrip()
            n+=1
        json.dump(qs,open(F,'w'),ensure_ascii=False,indent=1)
    print('lacunas refeitas à mão:',n)
aplica()
subs()
