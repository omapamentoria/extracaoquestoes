# Mutirão uea — figura (30 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7871-Q061
- recorte: `_banco/pendentes/uea/P7871-Q061.png`
- motivos: texto curto solto junto da imagem (“(www.voceselembra.com)”): pode ser rótulo da figura — conferir

```
Nos anos 80 e 90, uma caneta esferográfica muito conhecida possuía em seu nome o apelo de que seria possível escrever o equivalente a vários quilômetros com a carga total da caneta.

{{img:1}}

(www.voceselembra.com)

Considerando que a velocidade média com que uma pessoa desliza a ponta de uma caneta sobre uma folha de papel enquanto escreve é de 1,05 cm/s, o tempo total de utilização de uma dessas canetas, supondo que ela pudesse escrever o equivalente a 3,6 km, seria de, aproximadamente,
  (A) 5 dias.
  (B) 6 dias.
  (C) 4 dias.
  (D) 2 dias.
  (E) 3 dias.
```

## P7871-Q069
- recorte: `_banco/pendentes/uea/P7871-Q069.png`
- motivos: texto curto solto junto da imagem (“(www.mestresdotransito.com.br)”): pode ser rótulo da figura — conferir

```
Sonorizadores, como o da imagem, são dispositivos utilizados para causar vibrações nos veículos que trafegam em rodovias, de forma a alertar os condutores de que há uma situação atípica à frente.

{{img:1}}

(www.mestresdotransito.com.br)

Um sonorizador, que foi construído em formato ondulado, possui uma distância de 20 cm entre duas saliências consecutivas, conforme ilustrado.

{{img:2}}

Se as rodas dianteiras de um veículo passarem, simultaneamente, por esse sonorizador com velocidade de 72 km/h, a frequência das vibrações experimentada pelo condutor será de
  (A) 40 Hz.
  (B) 200 Hz.
  (C) 100 Hz.
  (D) 10 Hz.
  (E) 400 Hz.
```

## P7873-Q001
- recorte: `_banco/pendentes/uea/P7873-Q001.png`
- motivos: texto curto solto junto da imagem (“(www.zoo.df.gov.br)”): pode ser rótulo da figura — conferir

```
O tracajá (*Podocnemis unifilis*) e a tartaruga-da-Amazônia (*Podocnemis expansa*) são dois répteis cujas histórias evolutivas são bastante semelhantes.

{{img:1}}

(www.zoo.df.gov.br)

(www.zoo.df.gov.br)

Considerando os nomes científicos desses dois répteis, conclui-se que ambos os animais pertencem, taxonomicamente,
  (A) ao mesmo reino e ao mesmo gênero.
  (B) à mesma família e à mesma subespécie.
  (C) ao mesmo gênero e à mesma espécie.
  (D) à mesma ordem e à mesma espécie.
  (E) ao mesmo filo e à mesma subespécie.
```

## P7873-Q010
- recorte: `_banco/pendentes/uea/P7873-Q010.png`
- motivos: texto curto solto junto da imagem (“(https://brasilescola.uol.com.br)”): pode ser rótulo da figura — conferir

```
A figura ilustra o movimento de flexionar o braço, o qual depende da ação dos músculos esqueléticos.

{{img:1}}

(https://brasilescola.uol.com.br)

Os músculos esqueléticos, responsáveis pela realização desse movimento,
  (A) são coordenados pelos sistemas nervosos simpático e parassimpático.
  (B) são caracterizados pelos movimentos involuntários e constantes.
  (C) dependem do ácido lático produzido pela fermentação anaeróbica.
  (D) representam o principal local de armazenamento de energia do organismo humano.
  (E) atuam de forma antagônica, por meio da contração e do relaxamento.
```

## P7873-Q023
- recorte: `_banco/pendentes/uea/P7873-Q023.png`
- motivos: texto curto solto junto da imagem (“vanilina”): pode ser rótulo da figura — conferir

```
A vanilina é o principal componente da essência de baunilha, um aromatizante muito utilizado industrialmente.

{{img:1}}

vanilina

As funções orgânicas presentes na vanilina são
  (A) álcool, cetona e aldeído.
  (B) fenol, éter e aldeído.
  (C) fenol, cetona e éter.
  (D) álcool, éter e ácido carboxílico.
  (E) fenol, éter e ácido carboxílico.
```

## P7873-Q036
- recorte: `_banco/pendentes/uea/P7873-Q036.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Ativismo digital é um conceito qu”): conferir se é desta questão

```
 chegou aos EUA. A pop Art se caracteriza pela apropriação de imagens do universo de consumo (embalagens de produtos) e da cultura de massa (televisão, cinema, revistas de celebridades, quadrinhos, propaganda) como tema de suas obras e, ao mesmo tempo, faz uma crítica a essa indústria que, na visão dos artistas, exercia uma poderosa influência na vida cotidiana das pessoas.

Desenhista talentoso, reconhecido nos anuários de publicidade, Warhol tornou-se um dos mais célebres artistas comerciais na sua época. No final da década de 1950, realiza uma exposição emblemática na Ferus Gallery em Los Angeles, na qual está presente a notória obra com latas de sopas Campbell. Ele também passa a utilizar a serigrafia e outros métodos de reprodução mecânica para fazer suas obras, diminuindo a distância entre a fotografia e a pintura. Assim como a pop Art faz desaparecer a distinção entre arte “erudita” e “comercial”, Warhol parte da publicidade para as artes.

“Por um lado, Andy Warhol trazia para suas obras as estrelas de Hollywood, políticos e esportistas que eram representantes do glamour e do poder americano, ou mesmo os ícones do consumo, da industrialização, da superioridade tecnológica e triunfante dos EUA nas décadas de 1960 e 1970”, aponta a professora e pesquisadora Elaine Caramelo. “Mas, ao mesmo tempo, ele demonstrava claramente que não acreditava no sonho americano”.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

{{fonte:5}}

Identifica-se ideia de comparação no trecho:
  (A) “Andy Warhol trazia para suas obras as estrelas de Holywood, políticos e esportistas que eram representantes do glamour e do poder americano” (3<u><sup>o</sup></u> parágrafo).
  (B) “Assim como a pop Art faz desaparecer a distinção entre arte ‘erudita’ e ‘comercial’, Warhol parte da publicidade para as artes” (2<sup>o</sup> parágrafo).
  (C) “A pop Art se caracteriza pela apropriação de imagens do universo de consumo (embalagens de produtos) e da cultura de massa (televisão, cinema, revistas de celebridades, quadrinhos, propaganda)” (1<sup>o</sup> parágrafo).
  (D) “Surgido nos anos 1950, na Inglaterra, o movimento teve seu ápice na década de 1960, quando chegou aos EUA” (1<sup>o</sup> parágrafo).
  (E) “No final da década de 1950, realiza uma exposição emblemática na Ferus Gallery em Los Angeles, na qual está presente a notória obra com latas de sopas Campbell” (2<sup>o</sup> parágrafo). **redação**
```

## P7876-Q001
- recorte: `_banco/pendentes/uea/P7876-Q001.png`
- motivos: texto curto solto junto da imagem (“meio”): pode ser rótulo da figura — conferir

```
A figura ilustra o processo de entrada e saída de água em três hemácias imersas em meios diferentes.

{{img:1}}

meio

meio

meio isotônico

hipotônico

hipertônico

{{fonte:1}}

Com relação ao processo ilustrado, afirma-se que,
  (A) em meio hipertônico, a hemácia perde água por difusão facilitada.
  (B) em meio isotônico, a hemácia ganha água por transporte ativo.
  (C) em meio hipertônico, a hemácia perde água por transporte ativo.
  (D) em meio hipotônico, a hemácia perde água por difusão facilitada.
  (E) em meio hipotônico, a hemácia ganha água por osmose.
```

## P7876-Q007
- recorte: `_banco/pendentes/uea/P7876-Q007.png`
- motivos: texto curto solto junto da imagem (“(https://biogeografia-ufsm.blogspot.com)”): pode ser rótulo da figura — conferir

```
O esquema ilustra uma metodologia biotecnológica para a obtenção de plantas transgênicas.

{{img:1}}

(https://biogeografia-ufsm.blogspot.com)

O desenvolvimento de plantas transgênicas, como o representado no esquema, depende, essencialmente,
  (A) do melhoramento genético a partir do próprio genoma do organismo manipulado.
  (B) da reprodução assexuada por clonagem entre organismos eucarióticos.
  (C) da produção, em laboratório, de novas espécies de seres uni e pluricelulares.
  (D) da adição de genes de uma espécie em organismos de outra espécie.
  (E) do cruzamento por hibridização entre espécies de grupos diferentes.
```

## P7876-Q012
- recorte: `_banco/pendentes/uea/P7876-Q012.png`
- motivos: texto curto solto junto da imagem (“(www.greenpeace.org)”): pode ser rótulo da figura — conferir

```
A fotografia mostra uma relação ecológica entre uma abelha e uma planta produtora de flores.

{{img:1}}

(www.greenpeace.org)

A relação ecológica fotografada é classificada como
  (A) comensalismo, pois somente a abelha é beneficiada.
  (B) harmônica, em função de não ocorrer prejuízo para os indivíduos.
  (C) interespecífica, pois se trata de uma relação obrigatória.
  (D) desarmônica, em função do consumo de pólen e néctar pela abelha.
  (E) intraespecífica, pois envolve espécies diferentes.
```

## P7876-Q014
- recorte: `_banco/pendentes/uea/P7876-Q014.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Na tabela são apresentados os valores de calor de combustão de cinco diferentes substâncias:

{{img:1}}

Comparando-se a quantidade de calor produzida por grama de substância, a substância indicada na tabela que fornece maior valor é a representada pela fórmula:
  (A) C<sub>2</sub>H<sub>2</sub>
  (B) C<sub>3</sub>H<sub>8</sub>
  (C) C<sub>2</sub>H<sub>6</sub>
  (D) C<sub>4</sub>H<sub>10</sub>
  (E) CH<sub>4</sub>
```

## P7876-Q015
- recorte: `_banco/pendentes/uea/P7876-Q015.png`
- motivos: texto curto solto junto da imagem (“Final  
Início”): pode ser rótulo da figura — conferir

```
Em uma aula de química, o professor demostrou o seguinte experimento: dentro de uma cápsula de porcelana foram adicionados 112 g de um metal finamente dividido (reagente A), figura 1. A massa do metal foi submetida à chama de um bico de Bunsen que favoreceu a ocorrência de uma reação (figura 2). Após o resfriamento da cápsula, a massa do produto da reação foi determinada e era igual a 160 g (figura 3).

{{img:1}}

Final  
Início

Reação química

Massa: 160 g Massa: 112 g

A reação é representada de acordo com a equação:

A + B  
C

Considerando a lei da conservação da matéria, conclui-se que, nesse experimento,
  (A) o reagente B é gasoso e o produto é gasoso.
  (B) o reagente B é líquido e o produto é gasoso.
  (C) o reagente B é líquido e o produto é sólido.
  (D) o reagente B é sólido e o produto é líquido.
  (E) o reagente B é gasoso e o produto é sólido.
```

## P7876-Q036
- recorte: `_banco/pendentes/uea/P7876-Q036.png`
- motivos: figura na pág. 12 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 13 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **T 3** **exTo** **exTo** *Democracia*: si”): conferir se é desta questão

```
{{fonte:1}}

{{fonte:2}}

No livro *A ilusão do fausto*, a autora Edineia Mascarenhas Dias faz considerações sobre a cidade de Manaus na passagem do século XIX para o século XX. A autora dá destaque no livro
  (A) às dificuldades técnicas que o clima e a geografia local impuseram ao crescimento urbano manauara.
  (B) às contradições entre um centro urbano europeizado e uma periferia pobre e marginalizada.
  (C) à oposição feita pelas elites locais à construção de uma cidade amazônica semelhante às mais modernas cidades europeias.
  (D) à preocupação das elites em incluir os trabalhadores e lhes garantir acesso à região mais moderna da cidade.
  (E) à convivência harmoniosa entre a elite urbana e as classes sociais mais pobres. **redação**
```

## P7883-Q001
- recorte: `_banco/pendentes/uea/P7883-Q001.png`
- motivos: texto curto solto junto da imagem (“(www.mundovestibular.com.br)”): pode ser rótulo da figura — conferir

```
A figura ilustra uma célula bacteriana e seus componentes estruturais.

{{img:1}}

(www.mundovestibular.com.br)

Tendo em vista os componentes estruturais indicados, a função principal
  (A) da membrana plasmática é a permeabilidade seletiva.
  (B) do ribossomo é a digestão intracelular.
  (C) do flagelo é a conjugação bacteriana.
  (D) da parede celular é a locomoção.
  (E) do nucleoide é a produção de energia.
```

## P7883-Q004
- recorte: `_banco/pendentes/uea/P7883-Q004.png`
- motivos: texto curto solto junto da imagem (“(http://educacao.globo.com)”): pode ser rótulo da figura — conferir

```
Examine o esquema que ilustra, em um ecossistema, a energia do Sol captada pelas plantas e que, a partir delas, é transformada e transferida aos demais seres vivos por meio das cadeias alimentares.

{{img:1}}

(http://educacao.globo.com)

A matéria é transferida entre os organismos e o ambiente, passando por processos como alimentação, excreção e decomposição.

De acordo com o comportamento da energia e da matéria ao longo das cadeias alimentares, espera-se que
  (A) a matéria seja totalmente eliminada no final da cadeia.
  (B) a energia solar seja reciclada da mesma forma que a matéria.
  (C) a energia circule indefinidamente entre os seres vivos.
  (D) a energia flua e se dissipe, enquanto a matéria seja reciclada.
  (E) a matéria seja perdida constantemente como calor.
```

## P7883-Q009
- recorte: `_banco/pendentes/uea/P7883-Q009.png`
- motivos: texto curto solto junto da imagem (“(www.todamateria.com.br)”): pode ser rótulo da figura — conferir

```
A sequência de imagens mostra o movimento peristáltico, processo responsável pelo transporte do bolo alimentar ao longo do esôfago. Esse processo é fundamental para a digestão, pois garante que o alimento chegue ao estômago mesmo quando estamos deitados.

{{img:1}}

(www.todamateria.com.br)

Com relação ao processo ilustrado, tem-se que o movimento peristáltico
  (A) depende da ação de músculos esqueléticos e tem seu início na cavidade bucal.
  (B) ocorre por meio de contrações voluntárias e tem seu início no estômago.
  (C) ocorre nos intestinos para intensificar a absorção de nutrientes.
  (D) ocorre por meio de contrações involuntárias controladas pelo sistema nervoso.
  (E) depende da secreção constante de hormônios pancreáticos.
```

## P7883-Q019
- recorte: `_banco/pendentes/uea/P7883-Q019.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Em uma aula de química, para estudar os fatores que influenciam a rapidez da reação, foram preparados cinco experimentos, 1, 2, 3, 4, 5, contendo uma mistura de carbonato de cálcio sólido (CaCO<sub>3</sub>) e solução de ácido clorídrico (HCl), conforme ilustrado nas figuras e descrito na tabela a seguir.

{{img:1}}

Foi monitorado o tempo necessário para a reação completa do carbonato de cálcio, que ocorreu de acordo com a equação:

CaCO<sub>3</sub> (s) + 2HCl (aq)

CaCl<sub>2</sub> (aq) + CO<sub>2</sub> (g) + H<sub>2</sub>O (l)

O experimento em que a massa de carbonato de cálcio reagiu completamente no menor intervalo de tempo corresponde ao número
  (A) 3.
  (B) 2.
  (C) 4.
  (D) 1.
  (E) 5.
```

## P7883-Q024
- recorte: `_banco/pendentes/uea/P7883-Q024.png`
- motivos: figura na pág. 9 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Analise a fórmula estrutural da molécula de um princípio ativo empregado em medicamentos analgésicos e anti-inflamatórios.

{{img:1}}

Nessa molécula estão presentes os grupos funcionais oxigenados característicos das funções orgânicas
  (A) cetona e álcool.
  (B) éter e ácido carboxílico.
  (C) cetona e ácido carboxílico.
  (D) éter e álcool.
  (E) éster e ácido carboxílico. Considere a tirinha de Eduardo Arruda, publicada no perfil @eduardobarruda do Instagram em 25.01.2025, para responder às questões **25** e **26**.
```

## P7883-Q036
- recorte: `_banco/pendentes/uea/P7883-Q036.png`
- motivos: figura na pág. 12 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 13 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“(Gilmar Fraga. https://gauchazh.clicrbs.com.br) **”): conferir se é desta questão

```
“Começou a suspeitar de outro jovem funcionário cujo <u>traba-</u> <u>lho era levar o dinheiro ao banco.”</u> (3<u><sup>o</sup></u> parágrafo)

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Suponha que o trecho sublinhado seja substituído por “era destinada a tarefa de levar o dinheiro ao banco”. Para manter a correção gramatical, na nova frase a palavra “cujo” deve ser substituída por:
  (A) de quem.
  (B) à qual.
  (C) o qual.
  (D) do qual.
  (E) a quem. **redação**
```

## P7884-Q017
- recorte: `_banco/pendentes/uea/P7884-Q017.png`
- motivos: texto curto solto junto da imagem (“(https://memorialdademocracia.com.br)”): pode ser rótulo da figura — conferir

```
A fotografia mostra o presidente Getúlio Vargas anunciando a Consolidação das Leis Trabalhistas (CLT), em 1<u><sup>o</sup></u> de maio de 1943, no Rio de Janeiro.

{{img:1}}

(https://memorialdademocracia.com.br)

A CLT estabeleceu
  (A) a duração da jornada de trabalho de oito horas diárias.
  (B) a extensão de direitos básicos aos trabalhadores rurais.
  (C) a adoção do seguro desemprego para trabalhadores temporários.
  (D) a regulamentação do trabalho intermitente.
  (E) a ampliação de direitos aos trabalhadores domésticos.
```

## P7884-Q022
- recorte: `_banco/pendentes/uea/P7884-Q022.png`
- motivos: texto curto solto junto da imagem (“(https://aca.org.br)”): pode ser rótulo da figura — conferir

```
Analise a fotografia do prédio da Alfândega, localizado no centro da cidade de Manaus no estado do Amazonas. Ele foi inaugurado em 1907 e hoje faz parte do Conjunto Arquitetônico do Porto de Manaus, tombado como patrimônio histórico nacional em 1987.

{{img:1}}

(https://aca.org.br)

O prédio da Alfândega de Manaus é um exemplo de patrimônio
  (A) arqueológico.
  (B) material.
  (C) imaterial.
  (D) natural.
  (E) mundial.
```

## P7884-Q029
- recorte: `_banco/pendentes/uea/P7884-Q029.png`
- motivos: texto curto solto junto da imagem (“Amazonas, por hectare”): pode ser rótulo da figura — conferir

```
{{img:2}}

Analise os mapas referentes ao período entre setembro de 2022 e setembro de 2023.

Perda de água na superfície dos municípios do estado do

Amazonas, por hectare

{{img:1}}

Áreas dos municípios do estado do Amazonas em

situação de emergência pela perda de água na superfície

{{fonte:1}}

No estado do Amazonas, a perda de água na superfície tem como consequência o impacto
  (A) econômico, pois leva à substituição do manejo na pecuária de corte extensiva por intensiva.
  (B) logístico, pois dificulta o escoamento das mercadorias pela contração na circulação hidroviária.
  (C) ambiental, pois aumenta o processo de evapotranspiração da floresta pelo excesso de calor.
  (D) social, pois aumenta a oferta e o consumo de alimentos produzidos pela agricultura familiar.
  (E) político, pois provoca o aumento da migração da capital Manaus para o interior do estado.
```

## P7884-Q036
- recorte: `_banco/pendentes/uea/P7884-Q036.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“Cinco componentes celulares internos, 1, 2, 3, 4 e”): conferir se é desta questão

```
A crise de 2008 revelou as fragilidades do sistema financeiro global. Nesse contexto, uma instituição financeira foi fundada oficialmente em 2014 na reestruturação da ordem econômica global, defendendo maior representatividade dos países para promover alternativas ao financiamento global. Essa instituição tem o propósito de impulsionar o crescimento econômico e o desenvolvimento sustentável entre os países do Sul Global.

{{fonte:1}}

{{fonte:2}}

O excerto caracteriza
  (A) o Banco Interamericano de Desenvolvimento (BID).
  (B) o Novo Banco de Desenvolvimento (NBD).
  (C) o Fundo Amazônia.
  (D) o Banco do G20.
  (E) o Banco de Desenvolvimento da China (BDC). Analise a fotografia de uma célula acinosa pancreática, obtida por microscopia eletrônica, para responder às questões **37** e **38**.
```

## P7884-Q041
- recorte: `_banco/pendentes/uea/P7884-Q041.png`
- motivos: texto curto solto junto da imagem (“(https://flores.culturamix.com)”): pode ser rótulo da figura — conferir

```
A figura mostra uma planta que, a partir da assimilação da energia luminosa do Sol, realiza o processo de fotossíntese. Esse processo depende da absorção de gás carbônico e de água, para que ocorra a liberação de gás oxigênio e a produção de compostos orgânicos que formam os tecidos e órgãos da planta.

{{img:1}}

(https://flores.culturamix.com)

Tendo por base os reagentes e os produtos da fotossíntese, afirma-se que
  (A) o gás carbônico corresponde ao reagente que gera o produto gás oxigênio.
  (B) o gás carbônico corresponde ao reagente que é a fonte de carbono para formar a glicose.
  (C) a glicose corresponde a um reagente inorgânico importante da fotossíntese.
  (D) a água corresponde ao produto orgânico que é usado no crescimento da planta.
  (E) o gás oxigênio corresponde ao produto orgânico abundante em energia química.
```

## P7884-Q046
- recorte: `_banco/pendentes/uea/P7884-Q046.png`
- motivos: texto curto solto junto da imagem (“(www.yourgenome.org)”): pode ser rótulo da figura — conferir

```
Examine os três tipos de RNA (ácido ribonucleico): o RNAm, RNAr e o RNAt.

{{img:1}}

(www.yourgenome.org)

Os três diferentes tipos de RNA atuam de forma coordenada durante o processo metabólico de tradução, no qual
  (A) o RNAr codifica diretamente a sequência de aminoácidos que compõem a proteína.
  (B) o RNAt leva um aminoácido até o ribossomo, de acordo com a sequência de códons do RNAm.
  (C) o RNAm carrega nucleotídeos até as moléculas de DNA no núcleo celular.
  (D) o RNAt atua como molde para a produção da proteína, carregando a sequência de códons.
  (E) o RNAr leva a informação genética do DNA para o citoplasma.
```

## P7884-Q062
- recorte: `_banco/pendentes/uea/P7884-Q062.png`
- motivos: texto curto solto junto da imagem (“(www.enelgreenpower.com)”): pode ser rótulo da figura — conferir

```
Para a Física, a energia é uma grandeza que não pode ser criada ou destruída, embora possa ser transformada entre suas diversas modalidades. Essa capacidade de transição possibilitou que o ser humano construísse usinas, como a apresentada na figura.

{{img:1}}

(www.enelgreenpower.com)

Nessa usina eólica, o objetivo é transformar a energia
  (A) térmica em energia mecânica.
  (B) química em energia mecânica.
  (C) mecânica em energia térmica.
  (D) mecânica em energia elétrica.
  (E) química em energia elétrica.
```

## P7884-Q069
- recorte: `_banco/pendentes/uea/P7884-Q069.png`
- motivos: texto curto solto junto da imagem (“(https://coolscienceexperimentshq.com.)”): pode ser rótulo da figura — conferir

```
O balão de festas mostrado na foto atrai os cabelos de uma criança porque está eletrizado com carga elétrica negativa, após ter sido atritado contra um pedaço de lã.

{{img:1}}

(https://coolscienceexperimentshq.com.)

Considerando que, inicialmente, o balão estava eletricamente neutro, a sua eletrização a partir do atrito contra o pedaço de lã ocorreu devido ao deslocamento de
  (A) prótons e elétrons do balão para o pedaço de lã.
  (B) elétrons do balão para o pedaço de lã.
  (C) elétrons do pedaço de lã para o balão.
  (D) prótons do balão para o pedaço de lã.
  (E) prótons do pedaço de lã para o balão.
```

## P7884-Q070
- recorte: `_banco/pendentes/uea/P7884-Q070.png`
- motivos: texto curto solto junto da imagem (“(www.iazamoveisdemadeira.com.br)”): pode ser rótulo da figura — conferir

```
Analise a foto que mostra um sofá colocado à frente de uma estante.

{{img:1}}

(www.iazamoveisdemadeira.com.br)

Nessa foto, não é possível enxergar a parte da estante que está encoberta pelo sofá. Isso ocorre porque, nessa situação,
  (A) a luz se propaga em linha reta.
  (B) a luz se propaga no sentido do sofá para a estante.
  (C) a luz emitida pela parte encoberta da estante é desviada pela luz emitida pelo sofá.
  (D) a parte encoberta da estante absorve a luz emitida pelo sofá.
  (E) a parte encoberta da estante não emite luz.
```

## P7884-Q084
- recorte: `_banco/pendentes/uea/P7884-Q084.png`
- motivos: texto curto solto junto da imagem (“(https://sbradioterapia.com.br)”): pode ser rótulo da figura — conferir

```
A cientista Marie Curie foi pioneira nos estudos a respeito da radioatividade e recebeu dois prêmios Nobel por suas contribuições para a ciência.

{{img:1}}

(https://sbradioterapia.com.br)

Um dos elementos químicos descobertos por ela foi nomeado em homenagem ao seu país natal. Trata-se do elemento
  (A) germânio.
  (B) frâncio.
  (C) polônio.
  (D) amerício.
  (E) índio.
```

## P7892-Q005
- recorte: `_banco/pendentes/uea/P7892-Q005.png`
- motivos: figura na pág. 4 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (““Arte abstrata” designa pinturas ou esculturas que”): conferir se é desta questão

```
urmurou:

— Aqui serve.

Dispôs os manos nas esperas, botou fogo no bosque e ficou também amoitado esperando que saísse algum viado mateiro pra ele caçar. Porém não tinha nenhum viado lá e quando queimada acabou, jacaré saiu? pois nem viado ma-teiro nem viado catingueiro, saíram só dois ratos chamusca-dos. Então o herói caçou os ratos chamuscados, comeu-os e sem chamar os manos voltou pra pensão.

Lá chegado ajuntou os vizinhos, criados a patroa cunhãs datilógrafas estudantes empregados-públicos, muitos empregados-públicos! todos esses vizinhos e contou pra eles que tinha ido caçar na feira do Arouche e matara dois...

5 — ...mateiros, não eram viados mateiros não, dois viados catingueiros que comi com os manos. Até vinha trazendo um naco pra vocês mas porém escorreguei na esquina, caí der-rubei o embrulho e cachorro comeu tudo.

Toda a gente se sarapantou com o sucedido e desconfiaram do herói. Quando Maanape e Jiguê voltaram, os vizinhos foram perguntar pra eles si era verdade que Macunaíma ca-çara dois catingueiros na feira do Arouche. Os manos ficaram muito enquizilados<sup>1</sup> porque não sabiam mentir e exclamaram irritadíssimos:

— Mas que catingueiros esses! O herói nunca matou

viado! Não tinha nenhum viado na caçada não! Gato miador, pouco caçador, gente! Em vez foram dois ratos chamusca-dos que Macunaíma pegou e comeu.

{{fonte:1}}

{{fonte:2}}

No romance *Macunaíma*, a “mata virgem” onde o protagonista nasceu contrasta com a urbanidade representada, sobretudo,
  (A) pela cidade de Manaus.
  (B) pela Europa.
  (C) pelo espaço mítico.
  (D) pela cidade de São Paulo.
  (E) pelos rios que cortam o país. Para responder às questões de **06** a **08**, leia um trecho do (C) livro *Isto é arte?, de* Will Gompertz*.*
```

## P7892-Q018
- recorte: `_banco/pendentes/uea/P7892-Q018.png`
- motivos: texto curto solto junto da imagem (“(https://artvee.com)”): pode ser rótulo da figura — conferir

```
Analise a obra *A Tomada da Bastilha*, de Charles Thévenin, produzida em 1793.

{{img:1}}

(https://artvee.com)

O evento representado na obra ocorreu em 14 de julho de 1789 e tornou-se o principal símbolo da Revolução Francesa, sobretudo porque
  (A) marcou o início da monarquia parlamentar com a aprovação da Constituição.
  (B) inaugurou a fase mais violenta da revolução sob o domínio dos jacobinos.
  (C) promoveu a proclamação da primeira república do país.
  (D) constituiu um movimento popular contra a opressão do monarca.
  (E) consolidou a vitória dos franceses contra os austríacos e prussianos.
```
