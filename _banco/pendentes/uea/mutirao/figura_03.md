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

## P7878-Q053
- recorte: `_banco/pendentes/uea/P7878-Q053.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

(C) 4.

(D) 6.

(E) 2.

```

## P7878-Q074
- recorte: `_banco/pendentes/uea/P7878-Q074.png`
- motivos: texto curto solto junto da imagem (“(www.cupcakeproject.com) (http://bilgiol”): pode ser rótulo da figura — conferir

```
A evolução do conhecimento da estrutura da matéria teve a contribuição de diversos pesquisadores que elaboraram modelos explicativos para a estrutura do átomo. Um desses modelos assemelha-se a um doce inglês denominado pudim de passas, pois descreve uma massa esférica que tem partículas carregadas negativamente inseridas em seu interior, conforme representado nas figuras.

{{img:1}}

(www.cupcakeproject.com) (http://bilgioloji.com)

O nome do pesquisador que propôs esse modelo atômico e o nome dessas partículas são, respectivamente,
  (A) Thomson e prótons.
  (B) Thomson e elétrons.
  (C) Dalton e elétrons.
  (D) Rutherford e prótons.
  (E) Rutherford e elétrons.
```

## P7880-Q002
- recorte: `_banco/pendentes/uea/P7880-Q002.png`
- motivos: texto curto solto junto da imagem (“(https://culturaesaude.wordpress.com)”): pode ser rótulo da figura — conferir

```
Considere a tirinha do cartunista Quino, baseada na ideia de que o planeta Terra é o nosso habitat.

{{img:1}}

(https://culturaesaude.wordpress.com)

Habitat não é apenas um local geográfico, mas também inclui características como o clima, a topografia e a disponibilidade de recursos alimentares.

A interação de uma espécie com os fatores bióticos e abióticos de um habitat corresponde
  (A) ao mutualismo obrigatório.
  (B) à diversidade biológica.
  (C) à taxonomia da população.
  (D) à resiliência ambiental.
  (E) ao nicho ecológico.
```

## P7880-Q007
- recorte: `_banco/pendentes/uea/P7880-Q007.png`
- motivos: texto curto solto junto da imagem (“(www.biologianet.com)”): pode ser rótulo da figura — conferir

```
A figura ilustra o processo de hematose nos alvéolos pulmonares humanos.

{{img:1}}

(www.biologianet.com)

A cor

, dos vasos sanguíneos ilustrados, representa o fluxo de sangue em direção imediata

.

As lacunas do texto são preenchidas, respectivamente, por:
  (A) azul – às artérias pulmonares.
  (B) azul – ao ventrículo direito do coração.
  (C) vermelha – ao átrio direito do coração.
  (D) vermelha – ao átrio esquerdo do coração.
  (E) vermelha – à artéria aorta.
```

## P7880-Q036
- recorte: `_banco/pendentes/uea/P7880-Q036.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A interação de crianças com a int”): conferir se é desta questão

```
Leia o poema “Sanduíche matinal”, de Astrid Cabral.

Sanduíche matinal

Mastigam-se ao café

entre fatias torradas

jornais com pingos de sangue

jornais com furos de bala.

No portal da manhã

o sinistro sanduíche

energiza os transeuntes do dia.

(Engavetado o remorso

dos crimes bem menores)

Omissões? traições? covardias?

Transgressões mínimas.

Todos, subitamente, melhores.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

No contexto apresentado pelo poema, a leitura matinal dos jornais
  (A) faz com que as infrações usuais e cotidianas pareçam, para o leitor, pequenas em comparação com os crimes noticiados.
  (B) oferece ao leitor um espelho para suas próprias atitudes, conduzindo-o ao sofrimento e ao sentimento de culpa a respeito de suas transgressões cotidianas.
  (C) desperta no leitor um instinto destrutivo que o leva a ter prazer em presenciar o sofrimento alheio.
  (D) estabelece um critério objetivo do que é correto, dando ao leitor uma sensação reconfortante de justiça social.
  (E) prepara o leitor para a violência da realidade urbana, fazendo com que fique mais precavido em sua rotina no espaço público. **redação**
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

## P7889-Q002
- recorte: `_banco/pendentes/uea/P7889-Q002.png`
- motivos: texto curto solto junto da imagem (“(www.gov.br)”): pode ser rótulo da figura — conferir

```
Leia o cartaz sobre a campanha do março lilás.

{{img:1}}

(www.gov.br)

Um dos principais objetivos dessa campanha é o estímulo
  (A) à higienização diária da região genital com antissépticos específicos receitados por um médico.
  (B) à ingestão de antivirais logo após o contato com secreções de uma pessoa infectada.
  (C) ao uso do diafragma como método contraceptivo de barreira que protege o colo do útero.
  (D) à imunização contra o papilomavírus humano e à realização periódica do exame Papanicolau.
  (E) ao uso de antibióticos de amplo espectro após relações sexuais desprotegidas.
```

## P7889-Q036
- recorte: `_banco/pendentes/uea/P7889-Q036.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** “Imigração” é um termo que se ref”): conferir se é desta questão

```
“Entre esses valores, está a escolha de poemas com versos fechados, como o soneto — em virtude do culto à forma —, a preocupação em evitar excessos, bem como os clichês, as imagens vulgarizadas, os hiatos nos versos, as rimas óbvias (-ão, -ar, -oso).

O ideário poético desse movimento era a busca da perfeição formal, a ‘arte pela arte’, sem preocupação com a realidade social. Segundo tal conceito, o mais importante para um artista era a busca da perfeição estética, do verso e da palavra com precisão.”

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

Esse excerto refere-se ao seguinte movimento literário:
  (A) Naturalismo.
  (B) Barroco.
  (C) Simbolismo.
  (D) Romantismo.
  (E) Parnasianismo.  
**REDAÇÃO**
```

## P7890-Q036
- recorte: `_banco/pendentes/uea/P7890-Q036.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** “Imigração” é um termo que se ref”): conferir se é desta questão

```
“Entre esses valores, está a escolha de poemas com versos fechados, como o soneto — em virtude do culto à forma —, a preocupação em evitar excessos, bem como os clichês, as imagens vulgarizadas, os hiatos nos versos, as rimas óbvias (-ão, -ar, -oso).

O ideário poético desse movimento era a busca da perfeição formal, a ‘arte pela arte’, sem preocupação com a realidade social. Segundo tal conceito, o mais importante para um artista era a busca da perfeição estética, do verso e da palavra com precisão.”

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

Esse excerto refere-se ao seguinte movimento literário:
  (A) Parnasianismo.
  (B) Barroco.
  (C) Naturalismo.
  (D) Simbolismo.
  (E) Romantismo.  
**REDAÇÃO**
```

## P7891-Q036
- recorte: `_banco/pendentes/uea/P7891-Q036.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** “Imigração” é um termo que se ref”): conferir se é desta questão

```
“Entre esses valores, está a escolha de poemas com versos fechados, como o soneto — em virtude do culto à forma —, a preocupação em evitar excessos, bem como os clichês, as imagens vulgarizadas, os hiatos nos versos, as rimas óbvias (-ão, -ar, -oso).

O ideário poético desse movimento era a busca da perfeição formal, a ‘arte pela arte’, sem preocupação com a realidade social. Segundo tal conceito, o mais importante para um artista era a busca da perfeição estética, do verso e da palavra com precisão.”

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

Esse excerto refere-se ao seguinte movimento literário:
  (A) Romantismo.
  (B) Parnasianismo.
  (C) Simbolismo.
  (D) Naturalismo.
  (E) Barroco.  
**REDAÇÃO**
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

## P7892-Q043
- recorte: `_banco/pendentes/uea/P7892-Q043.png`
- motivos: texto curto solto junto da imagem (“(https://super.abril.com.br)”): pode ser rótulo da figura — conferir

```
As figuras 1 e 2 mostram, respectivamente, um ouriço-do-mar (*Sphaerechinus granularis*) e um cacto-barril (*Echinocactus* *grusonii*).

{{img:1}}

(https://super.abril.com.br)

(https://pt.wikipedia.org)

A semelhança morfológica observada entre essas espécies constitui uma evidência de
  (A) evolução divergente.
  (B) especiação alopátrica.
  (C) evolução convergente.
  (D) especiação simpátrica.
  (E) deriva genética.
```

## P7892-Q056
- recorte: `_banco/pendentes/uea/P7892-Q056.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Uma jarra, no formato de um prisma reto de base quadrada, tem suas medidas internas indicadas na figura.

{{img:1}}

*fora de escala*

Se esta jarra estiver completamente cheia de água, será possível encher 14 copos, cada um deles contendo 300 mL de água, e ainda restarão 120 mL de água dentro da jarra. A medida, em centímetros, da aresta interna da base dessa jarra, indicada na figura pela letra x, é igual a
  (A) 12.
  (B) 14.
  (C) 15.
  (D) 16.
  (E) 18.
```

## P7892-Q057
- recorte: `_banco/pendentes/uea/P7892-Q057.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Em um plano cartesiano, a parábola que representa a função f(x) = – x<sup>2</sup> + bx + c, em que b e c são constantes reais, tem vértice V(3, 4), intersecta o eixo das ordenadas no ponto (0, – 5) e intersecta o eixo das abscissas nos pontos A e B.

{{img:1}}

*fora de escala*

A abscissa do ponto B é
  (A) 4.
  (B) 6.
  (C) 5.
  (D) 5,5.
  (E) 4,5.
```
