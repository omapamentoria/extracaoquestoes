# Mutirão santa_casa — figura (30 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/santa_casa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7039-Q042
- recorte: `_banco/pendentes/santa_casa/P7039-Q042.png`
- motivos: texto curto solto junto da imagem (“(http://parasite.org.au)”): pode ser rótulo da figura — conferir

```
A figura mostra os ovos encontrados nas fezes de um paciente com verminose. Os ovos têm cerca de 0,15 milímetro de comprimento e são dotados de um pequeno espinho na superfície que perfura os vasos sanguíneos que irrigam o intestino. Dessa forma, os ovos alcançam a cavidade intestinal e se misturam às fezes.

{{img:1}}

(http://parasite.org.au)

Considerando essa etapa do ciclo de vida do parasita, é correto afirmar que o paciente adquiriu
  (A) teníase.
  (B) ascaridíase.
  (C) ancilostomose.
  (D) oxiurose.
  (E) esquistossomose.
```

## P7039-Q056
- recorte: `_banco/pendentes/santa_casa/P7039-Q056.png`
- motivos: texto curto solto junto da imagem (“THC”): pode ser rótulo da figura — conferir

```
A Agência Nacional de Vigilância Sanitária (Anvisa) divulgou em 16.05.17 a inclusão da *Cannabis sativa L.*, nome científico da maconha, em sua relação de plantas medicinais. O tetraidrocanabinol (THC), um dos principais componentes da *Cannabis*, é o responsável pelas propriedades medicinais.

{{fonte:1}}

{{img:1}}

THC

As funções orgânicas presentes na estrutura do THC são
  (A) fenol e álcool.
  (B) éter e álcool.
  (C) éster e álcool.
  (D) éter e fenol.
  (E) éster e fenol.
```

## P7039-Q066
- recorte: `_banco/pendentes/santa_casa/P7039-Q066.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
O gráfico representa parte da curva de aquecimento de determinada massa de gelo, inicialmente a uma temperatura de – 40 ºC, até transformar-se em água líquida a 20 ºC. As etapas 1, 2 e 3 indicadas ocorrem em intervalos de tempo ∆t<sub>1</sub>, ∆t<sub>2</sub> e ∆t<sub>3</sub>, respectivamente.

{{img:1}}

*fora de escala*

Considerando que a energia necessária para provocar essa transformação tenha sido fornecida por uma fonte térmica de potência constante, que todo o calor fornecido por essa fonte tenha sido absorvido pela massa que sofreu a transformação, que o calor específico do gelo é 0,5 cal/(g · ºC), que o calor específico da água líquida é 1 cal/(g · ºC) e que o calor latente de fusão do gelo é 80 cal/g, é correto afirmar que
  (A) ∆t<sub>1</sub> > ∆t<sub>2</sub> > ∆t<sub>3</sub>
  (B) ∆t<sub>1</sub> = ∆t<sub>3</sub> > ∆t<sub>2</sub>
  (C) ∆t<sub>1</sub> = ∆t<sub>3</sub> < ∆t<sub>2</sub>
  (D) ∆t<sub>1</sub> = ∆t<sub>2</sub> = ∆t<sub>3</sub>
  (E) ∆t<sub>1</sub> < ∆t<sub>3</sub> < ∆t<sub>2</sub>
```

## P7043-Q020
- recorte: `_banco/pendentes/santa_casa/P7043-Q020.png`
- motivos: texto curto solto junto da imagem (“(www.glasbergen.com)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(www.glasbergen.com)

Humor in the cartoon derives from the fact that
  (A) an old woman would never make a statement about gender in a formal workplace context.
  (B) the man obviously misinterprets his female colleagueʼs words.
  (C) it is absolutely impossible to use any language in perfectly impartial or objective ways.
  (D) combinations such as “ethnic-neutral” and “age-neutral” cannot exist in ordinary English language.
  (E) there is a contradiction in proposing “being neutral” and “celebrating diversity” at the same time.
```

## P7043-Q030
- recorte: `_banco/pendentes/santa_casa/P7043-Q030.png`
- motivos: texto curto solto junto da imagem (“(www.diariodocentrodomundo.com.br)”): pode ser rótulo da figura — conferir

```
Observe o desenho do caricaturista M. Rifaï.

{{img:1}}

(www.diariodocentrodomundo.com.br)

O desenho, que viralizou nas redes sociais, faz menção à vitória da seleção francesa de futebol na Copa do Mundo da Rússia, vinculando-a
  (A) ao padrão de organização científica dos esportes na história da República francesa.
  (B) à ideologia da separação entre política e atividades esportivas na França.
  (C) ao caráter multiétnico da sociedade formada por populações das antigas colônias.
  (D) à utilização pelo governo francês de talentos esportivos das sociedades africanas.
  (E) à exploração do nacionalismo por políticos franceses de extrema direita.
```

## P7043-Q034
- recorte: `_banco/pendentes/santa_casa/P7043-Q034.png`
- motivos: texto curto solto junto da imagem (“Brasil, 1980”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“Brasil, 2010”): pode ser rótulo da figura — conferir

```
{{img:2}}

Brasil, 1980

{{img:1}}

Brasil, 2010

{{fonte:1}}

A análise das pirâmides etárias permite afirmar que, nesse período, entrou em curso no Brasil o processo de
  (A) transição demográfica, com a queda das taxas de fecundidade e de mortalidade.
  (B) explosão demográfica, com o repentino aumento das taxas de natalidade e de fecundidade.
  (C) crescimento vegetativo negativo, com o aumento da expectativa de vida e da taxa de natalidade.
  (D) bônus demográfico, com a queda da população economicamente ativa e a elevação da expectativa de vida.
  (E) envelhecimento populacional, com a queda da população economicamente inativa e o aumento da taxa de mortalidade.
```

## P7043-Q040
- recorte: `_banco/pendentes/santa_casa/P7043-Q040.png`
- motivos: texto curto solto junto da imagem (“Imagem original”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“Imagem ampliada”): pode ser rótulo da figura — conferir

```
{{img:2}}

Imagem original

{{img:1}}

Imagem ampliada

{{fonte:1}}

Considerando que a ampliação realizada dobrou o tamanho da imagem, as escalas gráfica e numérica da imagem ampliada são:
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```

## P7043-Q046
- recorte: `_banco/pendentes/santa_casa/P7043-Q046.png`
- motivos: texto curto solto junto da imagem (“(https://hiveminer.com)”): pode ser rótulo da figura — conferir

```
A figura mostra detalhes da folha de uma planta.

{{img:1}}

(https://hiveminer.com)

Os pontos escuros enfileirados na face inferior dos folíolos encontram-se maduros. Para se reproduzir esta planta artificialmente, é necessário
  (A) retirar os pontos escuros dos seus folíolos e esfregá-los nos pontos escuros de outra planta.
  (B) destacar os pontos escuros dos seus folíolos e transferi- -los para o ovário de outra planta.
  (C) extrair o conteúdo dos pontos escuros dos seus folíolos e colocá-los sobre os arquegônios de um gametófito.
  (D) extrair o conteúdo dos pontos escuros dos seus folíolos e colocá-los sobre os anterídios de um gametófito.
  (E) romper as estruturas presentes nos pontos escuros dos seus folíolos e colocá-las sobre o solo úmido.
```

## P7043-Q050
- recorte: `_banco/pendentes/santa_casa/P7043-Q050.png`
- motivos: texto curto solto junto da imagem (“(www.umsabadoqualquer.com)”): pode ser rótulo da figura — conferir

```
Na charge, o personagem Darwin mostra uma árvore filogenética a um chimpanzé.

{{img:1}}

(www.umsabadoqualquer.com)

A argumentação da personagem na charge é
  (A) procedente, pois o genoma dos humanos e dos chimpanzés apresentam poucas semelhanças.
  (B) improcedente, pois os humanos e os chimpanzés não compartilham características de um ancestral comum.
  (C) improcedente, pois, se os humanos e os chimpanzés coexistem, ambas as espécies são igualmente evoluídas.
  (D) procedente, pois os seres humanos são mais adaptados ao ambiente natural do que os chimpanzés.
  (E) procedente, pois, apesar de serem espécies atualmente distintas, o homem evoluiu dos macacos.
```

## P7043-Q054
- recorte: `_banco/pendentes/santa_casa/P7043-Q054.png`
- motivos: texto curto solto junto da imagem (“acetato de alumínio”): pode ser rótulo da figura — conferir

```
O líquido de Bürow, com formulação descrita na farmacopeia brasileira, é utilizado como adstringente e antisséptico em dermatites agudas e no alívio de queimaduras da pele. Esta formulação contém acetato de alumínio dissolvido em água purificada em quantidade suficiente para 100 mL de solução com densidade 1 g/mL.

{{img:1}}

acetato de alumínio

Sabendo que a formulação descrita contém 0,025 mol de alumínio, o líquido de Bürow tem teor percentual, em massa, de acetato de alumínio próximo de
  (A) 5%.
  (B) 7%.
  (C) 3%.
  (D) 8%.
  (E) 10%.
```

## P7043-Q056
- recorte: `_banco/pendentes/santa_casa/P7043-Q056.png`
- motivos: texto curto solto junto da imagem (“bromazepam”): pode ser rótulo da figura — conferir

```
O Lexotan® é um ansiolítico que tem como princípio ativo o bromazepam. Esse medicamento é indicado para o tratamento de distúrbios emocionais: estados de tensão e ansiedade, humor depressivo-ansioso, tensão nervosa, agitação e insônia.

{{img:1}}

bromazepam

Na estrutura do bromazepam, o grupo I e a função orgânica II correspondem, respectivamente, a
  (A) carbonila e amida.
  (B) cetona e amida.
  (C) carbonila e amina.
  (D) cetona e amina.
  (E) amida e amina.
```

## P7043-Q057
- recorte: `_banco/pendentes/santa_casa/P7043-Q057.png`
- motivos: texto curto solto junto da imagem (“flavorizante de framboesa”): pode ser rótulo da figura — conferir

```
As substâncias que conferem sabor a alimentos e medicamentos são chamadas de flavorizantes, como o flavorizante de framboesa, utilizado em medicamentos de uso infantil para mascarar o sabor amargo de algumas formulações.

{{img:1}}

flavorizante de framboesa

Para a síntese da substância que confere sabor de framboesa, são utilizados os reagentes
  (A) ácido butanoico e metanol.
  (B) ácido isobutanoico e metanol.
  (C) ácido metanoico e sec-butanol.
  (D) ácido metanoico e n-butanol.
  (E) ácido metanoico e isobutanol.
```

## P7043-Q067
- recorte: `_banco/pendentes/santa_casa/P7043-Q067.png`
- motivos: texto curto solto junto da imagem (“(http://blog.brasilacademico.com)”): pode ser rótulo da figura — conferir

```
Para demonstrar a vantagem de se utilizar espelhos convexos ao invés de planos na montagem de retrovisores de veículos, foi feita a fotografia a seguir, em que se comparam os campos visuais dos dois espelhos.

{{img:1}}

(http://blog.brasilacademico.com)

Os dois espelhos mostram a imagem de um mesmo carro prata que está parado à mesma distância deles. Sabendo que a imagem formada pelo espelho plano, abaixo, dista 10 m desse espelho, e que a imagem formada pelo espelho convexo, acima, dista 6 m dele, a distância focal do espelho convexo, em módulo, é
  (A) 14 m.
  (B) 10 m.
  (C) 12 m.
  (D) 15 m.
  (E) 8 m.
```

## P7043-Q073
- recorte: `_banco/pendentes/santa_casa/P7043-Q073.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Uma empresa vende cilindros para armazenamento de oxigênio com três capacidades: 10, 30 ou 50 litros. Uma rede de assistência médica já havia feito dois pedidos para essa empresa e agora fez um terceiro, solicitando a manutenção dos preços praticados nas vendas anteriores. Os pedidos estão descritos na tabela:

{{img:1}}

Sabendo que na ocasião dos pedidos anteriores o cilindro de 50 L custou R$ 600,00 a mais do que o cilindro de 10 L, se a solicitação feita for atendida, o valor do pedido em análise deverá ser igual a
  (A) R$ 3.600,00.
  (B) R$ 3.800,00.
  (C) R$ 2.700,00.
  (D) R$ 3.110,00.
  (E) R$ 3.960,00.
```

## P7048-Q010
- recorte: `_banco/pendentes/santa_casa/P7048-Q010.png`
- motivos: texto curto solto junto da imagem (“(www.folha.uol.com.br)”): pode ser rótulo da figura — conferir

```
Considere a tirinha de André Dahmer.

{{img:1}}

(www.folha.uol.com.br)

O efeito de humor da tirinha decorre, sobretudo, do fato de
  (A) o primeiro personagem assumir uma postura que exemplifica a fala do segundo.
  (B) o segundo personagem confirmar, em sua fala, o que foi dito pelo primeiro.
  (C) as falas dos dois personagens se contradizerem.
  (D) o segundo personagem ignorar completamente a fala do primeiro.
  (E) o primeiro personagem valer-se da concretização de uma ideia abstrata.
```

## P7048-Q022
- recorte: `_banco/pendentes/santa_casa/P7048-Q022.png`
- motivos: texto curto solto junto da imagem (“(www.artbible.info)”): pode ser rótulo da figura — conferir

```
Observe a reprodução do *Retábulo dos Sete Sacramentos* (1445) de Rogier van der Weyden.

{{img:1}}

(www.artbible.info)

A pintura, pertencente ao Museu Real de Belas Artes de Antuérpia, na Bélgica, reproduz uma arquitetura tipicamente
  (A) barroca, considerando a oposição entre as figuras e o espaço.
  (B) gótica, considerando as linhas ascensionais da construção.
  (C) maneirista, considerando a fusão de estilos construtivos diversos.
  (D) clássica, considerando os arcos redondos de inspiração românica.
  (E) renascentista, considerando a utilização de colunas de mármore.
```

## P7048-Q029
- recorte: `_banco/pendentes/santa_casa/P7048-Q029.png`
- motivos: texto curto solto junto da imagem (“(https://intranet.catalogodasartes.com.b”): pode ser rótulo da figura — conferir

```
Observe a intervenção artística de Cildo Meirelles “Quem matou Herzog” (1975).

{{img:1}}

(https://intranet.catalogodasartes.com.br)

O “Projeto Cédula” de Cildo Meirelles
  (A) evidenciou a impossibilidade de criação artística em momentos de ausência de liberdades democráticas.
  (B) popularizou a crítica filosófica à ideologia governamental do desenvolvimento econômico.
  (C) procurou atualizar a arte de contestação política brasileira com os movimentos da vanguarda europeia.
  (D) denunciou, fora dos controles imediatos da censura estatal, uma violência política impune.
  (E) comprovou a filiação da classe artística aos partidos políticos de resistência clandestina.
```

## P7048-Q038
- recorte: `_banco/pendentes/santa_casa/P7048-Q038.png`
- motivos: texto curto solto junto da imagem (“(http://blogecoando.blogspot.com)”): pode ser rótulo da figura — conferir

```
Considere o logotipo oficial da Rio+20 (Conferência das Nações Unidas sobre o Desenvolvimento Sustentável) e a charge criada a partir dele.

{{img:1}}

(http://blogecoando.blogspot.com)

Considerando as análises realizadas por ambientalistas sobre os resultados da Rio+20, a releitura apresentada na charge está relacionada
  (A) à ausência de meios e de metas concretas para atingir os compromissos propostos.
  (B) ao debate teórico realizado na Conferência, sem a representação do país que abrigou o evento.
  (C) ao descompasso de organizações internacionais em discutir temas já superados pelos países.
  (D) à realização de um evento ambiental em um país que não criminaliza o desmatamento.
  (E) à indisposição da população para debates pragmáticos sobre o meio ambiente.
```

## P7048-Q055
- recorte: `_banco/pendentes/santa_casa/P7048-Q055.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Considere a reação entre o íon iodeto e o íon persulfato e a tabela que apresenta dados do estudo de cinética dessa reação.

2Ι**<sup>–</sup>** + S<sub>2</sub>O<sub>8</sub><sup>2</sup>**<sup>–</sup>**  
Ι<sub>2</sub> + 2SO<sub>4</sub><sup>2</sup>**<sup>–</sup>**

{{img:1}}

De acordo com os dados obtidos, verifica-se que se trata de uma reação
  (A) elementar e de ordem global 2.
  (B) elementar e de ordem global 3.
  (C) não elementar e de ordem global 2.
  (D) não elementar e de ordem global 3.
  (E) não elementar e de ordem global 4.
```

## P7053-Q040
- recorte: `_banco/pendentes/santa_casa/P7053-Q040.png`
- motivos: texto curto solto junto da imagem (“Rosa dos ventos”): pode ser rótulo da figura — conferir

```
Analise a imagem.

Rosa dos ventos

{{img:1}}

{{fonte:1}}

Ao utilizar essa rosa dos ventos para elaborar um mapa, o cartógrafo
  (A) reforça a ideia de que a indicação do Norte para cima é uma convenção, podendo ser alterada sem prejuízo ao mapa.
  (B) incorre em um erro de compreensão espacial, comprometendo a precisão do mapa realizado.
  (C) despreza o sistema geodésico terrestre, apresentando coordenadas geográficas por ele criadas.
  (D) restringe o uso de seu mapa para fins didáticos, cabendo a seus leitores identificar o erro gráfico.
  (E) combate uma visão de mundo eurocêntrica, induzindo os leitores do hemisfério Norte ao erro.
```

## P7053-Q042
- recorte: `_banco/pendentes/santa_casa/P7053-Q042.png`
- motivos: texto curto solto junto da imagem (“(www.biologycorner.com)”): pode ser rótulo da figura — conferir

```
Existem intrincadas teias alimentares nos diversos ecossistemas. Nelas os seres vivos formam uma complexa rede de transferência de energia e matéria, mantendo, na maioria das vezes, um equilíbrio populacional. Analise a teia a seguir.

{{img:1}}

(www.biologycorner.com)

Sobre a transferência de energia e matéria que ocorre entre os níveis tróficos ocupados pelos seres vivos presentes nas cadeias alimentares que formam essa teia, pode-se afirmar que
  (A) as populações de águia e de raposa possuem a maior quantidade de energia porque ocupam o último nível trófico.
  (B) o nível trófico do sapo obtém mais energia ao se alimentar de borboleta do que o nível trófico do esquilo ao se alimentar de vegetais.
  (C) toda matéria e toda energia presentes nos seres vivos dessa teia alimentar serão reciclados pelos consumidores.
  (D) o nível trófico da raposa obtém mais energia quando se alimenta de pardal do que quando se alimenta de esquilo.
  (E) as plantas pertencem ao nível trófico com maior quantidade de energia, que segue um fluxo unidirecional em cada cadeia alimentar.
```

## P7053-Q044
- recorte: `_banco/pendentes/santa_casa/P7053-Q044.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

Analise a figura que ilustra, de forma simplificada, algumas fases do ciclo celular, no qual é possível observar um momento em que a célula não está se dividindo e outro em que

(https://microbenotes.com)
  (A) a permutação entre cromossomos homólogos na fase 3.
  (B) a disjunção dos cromossomos homólogos na fase 2.
  (C) a máxima condensação cromossômica na fase 4.
  (D) o desaparecimento do nucléolo na fase 5.
  (E) o crescimento celular na fase 1.
```

## P7053-Q048
- recorte: `_banco/pendentes/santa_casa/P7053-Q048.png`
- motivos: texto curto solto junto da imagem (“(http://la1.bcx.news)”): pode ser rótulo da figura — conferir

```
A imagem ilustra um cavalo-marinho (*Phycodurus eques*) que vive nos mares da Austrália.

{{img:1}}

(http://la1.bcx.news)

Esses animais apresentam nadadeiras que se assemelham ao formato das algas marinhas. Essa adaptação é um exemplo de
  (A) mimetismo, que permite aos animais se modificarem para portar essa característica e se proteger dos predadores.
  (B) mimetismo, que porpociona aos animais portadores dessa característica maior chance de sobrevivência e reprodução.
  (C) aposematismo, que permite aos animais portadores dessa característica desenvolverem uma coloração que mantém os predadores distantes.
  (D) camuflagem, que permite aos animais se modificarem para portar essa característica e se proteger dos predadores.
  (E) camuflagem, que proporciona aos animais portadores dessa característica maior chance de sobrevivência e reprodução.
```

## P7053-Q059
- recorte: `_banco/pendentes/santa_casa/P7053-Q059.png`
- motivos: texto curto solto junto da imagem (“Molécula 1”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“Molécula 2”): pode ser rótulo da figura — conferir

```
As moléculas representadas pelas fórmulas estruturais 1 e 2 são unidades que compõem macromoléculas presentes no sistema biológico.

Molécula 1

{{img:1}}

Molécula 2

{{img:2}}

As macromoléculas formadas por moléculas representadas por 1 e aquelas formadas por moléculas representadas por 2 são, respectivamente,
  (A) amido e proteínas.
  (B) colesterol e proteínas.
  (C) triglicerídeos e colesterol.
  (D) proteínas e celulose.
  (E) triglicerídeos e amido.
```

## P7057-Q018
- recorte: `_banco/pendentes/santa_casa/P7057-Q018.png`
- motivos: texto curto solto junto da imagem (“(https://doublegracemedia.com)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://doublegracemedia.com)

According to the context, the campaign intends to achieve behavioural changes by associating
  (A) tornadoes safety tips with a well-known fable.
  (B) the worst kind of storm with animal cruelty issues.
  (C) the main causes of tornadoes with climate change.
  (D) long-term life goals with meat consumption.
  (E) an unhealthy lifestyle with animal-derived ingredients.
```

## P7057-Q030
- recorte: `_banco/pendentes/santa_casa/P7057-Q030.png`
- motivos: texto curto solto junto da imagem (“(www.scienceandmediamuseum.org.uk)”): pode ser rótulo da figura — conferir

```
Observe a fotografia de Eliot Erwitt, de 1953, denominada de “The White and Colored”.

{{img:1}}

(www.scienceandmediamuseum.org.uk)

A foto, registrada no estado norte-americano da Carolina do Norte,
  (A) capta uma cena cotidiana de discriminação econômico- -racial.
  (B) representa a transgressão das leis raciais pelo movimento negro.
  (C) expõe a base econômica do preconceito racial nos Estados Unidos.
  (D) revela a proximidade democrática nos mesmos espaços de raças diferentes.
  (E) mostra a ascensão social dos negros num quadro de segregação racial.
```

## P7057-Q060
- recorte: `_banco/pendentes/santa_casa/P7057-Q060.png`
- motivos: texto curto solto junto da imagem (“(www.lgcstandards.com)”): pode ser rótulo da figura — conferir

```
A molécula representada na figura é uma substância empregada em medicamentos para tratamento de asma.

{{img:1}}

(www.lgcstandards.com)

Essa molécula apresenta átomos de carbono

, que dão origem a isômeros

. Um desses átomos de carbono está ligado a um grupo funcional que pertence à função  
.

As lacunas são preenchidas, respectivamente, por
  (A) insaturados – cis-trans – amida
  (B) assimétricos – cis-trans – álcool
  (C) assimétricos – ópticos – amina
  (D) assimétricos – ópticos – amida
  (E) insaturados – ópticos – éter
```

## P7062-Q025
- recorte: `_banco/pendentes/santa_casa/P7062-Q025.png`
- motivos: texto curto solto junto da imagem (“(https://enciclopedia.itaucultural.org.b”): pode ser rótulo da figura — conferir

```
Observe as imagens do quadro *Mata reduzida a carvão*, pintado em 1830 por Félix-Émile Taunay.

{{img:1}}

(https://enciclopedia.itaucultural.org.br)

Félix-Émile Taunay chegou ao Brasil em 1816 com a Missão Artística Francesa. No quadro e no seu detalhe seguinte, o pintor representa
  (A) a expansão da urbanização sobre o espaço natural preservado.
  (B) a extração de matérias primas para o abastecimento de indústrias brasileiras.
  (C) a exploração do trabalho escravo em uma floresta tropical.
  (D) a força de um meio ambiente indomável ao esforço humano.
  (E) a baixa produtividade proporcionada pelo emprego do trabalho compulsório.
```

## P7062-Q033
- recorte: `_banco/pendentes/santa_casa/P7062-Q033.png`
- motivos: texto curto solto junto da imagem (“(https://blogs.correiobraziliense.com.br”): pode ser rótulo da figura — conferir

```
Avalie a charge de Ivan Cabral de 2008.

{{img:1}}

(https://blogs.correiobraziliense.com.br)

A charge retrata um problema socioeconômico brasileiro que tem como uma de suas causas
  (A) a produção monocultora voltada para exportação.
  (B) o predomínio da agricultura familiar no espaço rural.
  (C) a elevada capacidade de produção agropecuária.
  (D) o processo de estatização das indústrias alimentícias.
  (E) a política do pleno emprego nas áreas urbanas.
```

## P7062-Q072
- recorte: `_banco/pendentes/santa_casa/P7062-Q072.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A tabela indica o orçamento anual destinado à saúde de três países e as conversões de suas respectivas moedas em reais.

{{img:1}}

A soma do orçamento anual destinado à saúde desses três países, em reais, é igual a
  (A) 5,232 ⋅ 10<sup>13</sup>
  (B) 2,616 ⋅ 10<sup>13</sup>
  (C) 1,004 ⋅ 10<sup>14</sup>
  (D) 6,100 ⋅ 10<sup>13</sup>
  (E) 1,489 ⋅ 10<sup>14</sup>
```
