# Mutirão fameca — figura (20 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fameca.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6414-Q067
- recorte: `_banco/pendentes/fameca/P6414-Q067.png`
- motivos: texto curto solto junto da imagem (“(www.folha.uol.com.br)”): pode ser rótulo da figura — conferir

```
Considere a tirinha de Laerte.

{{img:1}}

(www.folha.uol.com.br)

O personagem desenhado na tirinha conversa com alguém que afirma que voar
  (A) é uma ação mais difícil do que parece.
  (B) é o resultado do cumprimento de alguns pré-requisitos.
  (C) é uma ilusão promovida por quem quer vender cursos.
  (D) é uma capacidade inata de determinados animais.
  (E) é possível apenas para quem acredita que pode voar.
```

## P6414-Q083
- recorte: `_banco/pendentes/fameca/P6414-Q083.png`
- motivos: figura na pág. 23 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
bacteria, which, if consumed as part of someone’s diet, are supposed to improve the health of the gut. One commonly promoted probiotic is *Lacticaseibacillus casei* (known previously as *Lactobacillus casei).* Now, evidence of the pathogen-fighting abilities of this bug comes from another direction — a study of the nose by Sarah Lebeer of the University of Antwerp.

Dr Lebeer and her colleagues took samples from 100 healthy people and 225 who were suffering from chronic sinus infections. These revealed an intriguing difference between the groups’ bacterial floras. Nearly 80% of the upper-respiratory- -tract bacteria collected from healthy people were members of the genus *Lacticaseibacillus*. In those who suffered chronic infections the proportion was 55%.

That suggested members of *Lacticaseibacillus* might have some protective effect. But correlation is not causation so, to investigate further, the team carried out some experiments using tissue cultures. They pitted<sup>1</sup> various types of *Lacticaseibacilli* that they had found in their samples against<sup>1</sup> common bacterial pathogens. They discovered that the bug best able to stand its ground against these threats was a type of *L. casei* called ambr2.

Dr Lebeer suggests that developing a nasal probiotic therapy from this bacterium has the potential to help people with chronic sinus infections, and is something that ought to be explored.

{{fonte:1}}

{{fonte:2}}

De acordo com o terceiro e quarto parágrafos,
  (A) a presença de lactobacilos nas vias respiratórias não alivia os sintomas de alergias e outras infecções.
  (B) a alteração do microbioma nasal pode causar infecções como a sinusite crônica.
  (C) os patógenos encontrados nas vias respiratórias prejudicam o desenvolvimento de lactobacilos.
  (D) a criação de um probiótico nasal pode auxiliar no tratamento de certas infecções crônicas.
  (E) a bactéria ambr2 não é adequada para uso em medicamentos por combater algumas bactérias benéficas. Leia a tirinha *Calvin e Haroldo*, de Bill Watterson, para responder às questões de **84** a **86.**
```

## P6418-Q011
- recorte: `_banco/pendentes/fameca/P6418-Q011.png`
- motivos: texto curto solto junto da imagem (“7”): pode ser rótulo da figura — conferir

```
A distribuição das notas obtidas pelos alunos de uma turma na prova de matemática está representada no gráfico.

7

{{img:1}}

Excluindo-se as 25% notas mais baixas e as 25% notas mais altas, a média das demais notas é
  (A) 5,75.
  (B) 6,75.
  (C) 6,5.
  (D) 6,0.
  (E) 6,25.
```

## P6418-Q019
- recorte: `_banco/pendentes/fameca/P6418-Q019.png`
- motivos: texto curto solto junto da imagem (“(www.chegg.com)”): pode ser rótulo da figura — conferir

```
Analise a figura que representa o conteúdo genético de uma célula em determinado momento do ciclo celular.

{{img:1}}

(www.chegg.com)

De acordo com o conteúdo genético analisado, a célula é
  (A) diploide e apresenta quatro cromátides homólogas com seus respectivos alelos.
  (B) haploide e apresenta oito cromátides duplicadas com seus respectivos alelos.
  (C) diploide e apresenta oito pares de cromossomos homólogos duplicados.
  (D) haploide e apresenta oito cromátides homólogas com seus respectivos alelos.
  (E) diploide e apresenta quatro pares de cromossomos homólogos duplicados.
```

## P6418-Q022
- recorte: `_banco/pendentes/fameca/P6418-Q022.png`
- motivos: texto curto solto junto da imagem (“(www.washingtonpost.com)”): pode ser rótulo da figura — conferir

```
As cobras-de-vidro são lagartos ápodes, isto é, não possuem membros ou os apresentam de forma vestigial. Essas “cobras” são parentes mais próximas dos atuais lagartos com patas e todos descendem de um grupo ancestral que possuía quatro membros locomotores.

{{img:1}}

(www.washingtonpost.com)

Segundo a teoria sintética de evolução, os lagartos ápodes surgiram porque
  (A) a pressão seletiva do ambiente provocou a transformação anatômica no corpo de seus ancestrais e a ausência das patas foi transmitida geneticamente aos descendentes.
  (B) ocorreram variações anatômicas e mutações como respostas a uma mudança ambiental, fazendo os ancestrais se adaptarem às galerias e tocas presentes no solo.
  (C) mudanças repentinas no ambiente favoreceram, por seleção natural, os animais que tinham a capacidade de reduzir o porte das patas com o tempo.
  (D) a seleção natural atuou sobre a variabilidade fenotípica, favorecendo os indivíduos sem patas ou com patas menos desenvolvidas, os quais geraram descendentes com as mesmas características.
  (E) seus ancestrais deixaram de usar as patas para entrar em tocas e galerias no solo; por falta de uso, essas patas atrofiaram e a característica adquirida foi transmitida aos descendentes.
```

## P6418-Q036
- recorte: `_banco/pendentes/fameca/P6418-Q036.png`
- motivos: texto curto solto junto da imagem (“(https://ligveiculos.com.br)”): pode ser rótulo da figura — conferir

```
O giroflex rotativo é um aparelho utilizado em veículos de resgate, como ambulâncias e carros de bombeiro, que consiste em uma lâmpada que gira circularmente causando um efeito estroboscópico que alerta a população para emergências.

{{img:1}}

(https://ligveiculos.com.br)

Um giroflex que gira com uma frequência de 2 Hz possui uma velocidade angular de
  (A) 2! rad/ s
  (B) ! rad/ s
  (C) 4! rad/ s
  (D) \(\frac{!}{4}\) rad/ s
  (E) \(\frac{!}{2}\) rad/ s
```

## P6418-Q042
- recorte: `_banco/pendentes/fameca/P6418-Q042.png`
- motivos: texto curto solto junto da imagem (“(https://imall.com)”): pode ser rótulo da figura — conferir

```
O equipamento da figura, comum em academias de ginástica, possui cinco molas extensoras idênticas, cada uma com constante elástica k = 500 N/m.

{{img:1}}

(https://imall.com)

A força necessária para se esticar horizontalmente o equipamento em 10 cm deve ser igual a:
  (A) 50 N.
  (B) 250 N.
  (C) 10 N.
  (D) 500 N.
  (E) 1 000 N.
```

## P6418-Q055
- recorte: `_banco/pendentes/fameca/P6418-Q055.png`
- motivos: texto curto solto junto da imagem (“(www.ernanileiloeiro.com.br)”): pode ser rótulo da figura — conferir

```
Analise a obra inspirada em papel moeda “Zero Real”, produzida pelo artista Cildo Meireles.

{{img:1}}

(www.ernanileiloeiro.com.br)

Concluída em 2013, essa obra pode ser definida como uma intervenção artística que
  (A) enaltece a sobrevivência de nações indígenas nas áreas florestais protegidas pelo Estado.
  (B) emprega um objeto solene como propagador das reivindicações políticas dos povos originários.
  (C) insere conteúdos significativos de cultura milenar nos espaços privilegiados dos museus.
  (D) incorpora a arte plumária das populações pré-colombianas no circuito da cultura contemporânea.
  (E) acrescenta uma denúncia política a um objeto cotidiano associado à noção de valor.
```

## P6422-Q023
- recorte: `_banco/pendentes/fameca/P6422-Q023.png`
- motivos: texto curto solto junto da imagem (“(https://cartoonmovement.com)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://cartoonmovement.com)

A charge apresenta uma problemática a qual corresponde
  (A) ao crescimento da população mundial.
  (B) à intolerância religiosa.
  (C) ao aumento da mortalidade infantil.
  (D) ao aquecimento global.
  (E) à crise de refugiados.
```

## P6422-Q025
- recorte: `_banco/pendentes/fameca/P6422-Q025.png`
- motivos: texto curto solto junto da imagem (“(https://atlasescolar.ibge.gov.br)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(https://atlasescolar.ibge.gov.br)

Essa representação cartográfica é denominada projeção
  (A) equivalente de Robinson.
  (B) equidistante de Peters.
  (C) afilática de Mollweide.
  (D) cilíndrica de Mercator.
  (E) descontínua de Goode.
```

## P6422-Q026
- recorte: `_banco/pendentes/fameca/P6422-Q026.png`
- motivos: texto curto solto junto da imagem (“(www.correiosc.com.br)”): pode ser rótulo da figura — conferir

```
Analise as imagens de satélite que retratam a região metropolitana de Florianópolis.

{{img:1}}

(www.correiosc.com.br)

As imagens revelam um problema ambiental urbano denominado
  (A) inversão térmica.
  (B) ilha de calor.
  (C) canyon urbano.
  (D) deslizamento de terra.
  (E) chuva ácida.
```

## P6422-Q031
- recorte: `_banco/pendentes/fameca/P6422-Q031.png`
- motivos: texto curto solto junto da imagem (“(https://imazon.org.br)”): pode ser rótulo da figura — conferir

```
O Instituto do Homem e Meio Ambiente da Amazônia (Imazon), a Microsoft e o Fundo Vale lançaram oficialmente a PrevisIA, uma plataforma que usará Inteligência Artificial (IA) para monitorar as áreas sob maior risco de desmatamento na Amazônia. E, com isso, fornecerá dados para que a destruição da floresta possa ser evitada.

{{img:1}}

(https://imazon.org.br)

Com base nas informações, observa-se que atualmente as áreas mais ameaçadas pelo desmatamento na Amazônia
  (A) atingem preferencialmente as regiões interioranas da floresta, e o estado do Amazonas se torna o mais destruído.
  (B) afetam principalmente os estados do Mato Grosso e da Bahia, regiões de avanço da fronteira agrícola.
  (C) encontram-se na periferia da floresta, sendo o estado do Pará o de maior risco de desmatamento.
  (D) atingem um menor índice em 2022, graças ao uso dessa tecnologia de monitoramento.
  (E) têm diminuído devido à presença de órgãos de fiscalização, que cumpreem os protocolos ambientais dos quais o Brasil é signatário.
```

## P6422-Q032
- recorte: `_banco/pendentes/fameca/P6422-Q032.png`
- motivos: texto curto solto junto da imagem (“(https://cartoonmovement.com)”): pode ser rótulo da figura — conferir

```
Analise a charge do cartunista Jawad Morad, de 07.07.2022.

{{img:1}}

(https://cartoonmovement.com)

A charge faz referência
  (A) à renúncia de Boris Johnson ao cargo de primeiro-ministro britânico.
  (B) ao movimento conhecido como BREXIT, que resultou na saída do Reino Unido da União Europeia.
  (C) ao processo de impeachment contra Donald Trump, acusado de incentivar a invasão no Capitólio.
  (D) às restrições impostas aos imigrantes recém-chegados aos Estados Unidos.
  (E) aos acordos secretos assinados entre Wladimir Putin e Donald Trump sobre armas nucleares.
```

## P6422-Q057
- recorte: `_banco/pendentes/fameca/P6422-Q057.png`
- motivos: imagem 3 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Foram testadas em laboratório misturas preparadas entre água e as substâncias apresentadas na tabela.

{{img:1}}

As misturas numeradas aleatoriamente de 1 a 4 foram submetidas a testes de condutividade elétrica da fase líquida (experimento representado na figura) e teste de caráter ácido- -base com uso de papel indicador de pH.

{{img:2}}

Os resultados dos testes são mostrados no quadro.

{{img:3}}

As misturas 1, 2, 3 e 4 contêm, respectivamente,
  (A) cloreto de potássio, ureia, amido e cal.
  (B) cal, ureia, amido e cloreto de potássio.
  (C) amido, cal, cloreto de potássio e ureia.
  (D) ureia, cloreto de potássio, cal e amido.
  (E) amido, cloreto de potássio, ureia e cal.
```

## P6422-Q064
- recorte: `_banco/pendentes/fameca/P6422-Q064.png`
- motivos: texto curto solto junto da imagem (“(www.sigmaaldrich.com)”): pode ser rótulo da figura — conferir

```
O mentol é um produto natural empregado na indústria farmacêutica e de alimentos. Sua fórmula estrutural é representada na figura.

{{img:1}}

(www.sigmaaldrich.com)

A cadeia carbônica da molécula do mentol é classificada como

e o número de átomos de carbono assimétrico que ela apresenta é igual a  
.

As lacunas são preenchidas, respectivamente, por:
  (A) aromática e 1.
  (B) aromática e 3.
  (C) alifática e 1.
  (D) alifática e 2.
  (E) alifática e 3.
```

## P6422-Q067
- recorte: `_banco/pendentes/fameca/P6422-Q067.png`
- motivos: texto curto solto junto da imagem (“O cartum ironiza”): pode ser rótulo da figura — conferir

```
Examine o cartum de Vaughan Tomlinson, publicado em sua conta do Instagram em 05.05.2022.

{{img:1}}

O cartum ironiza
  (A) o alto custo dos serviços médicos.
  (B) a demora para se obter os resultados dos exames médicos.
  (C) a mercantilização dos serviços médicos.
  (D) a linguagem técnica empregada pelos médicos.
  (E) o caráter inconclusivo dos exames médicos.
```

## P6427-Q007
- recorte: `_banco/pendentes/fameca/P6427-Q007.png`
- motivos: texto curto solto junto da imagem (“gulo ABCD é”): pode ser rótulo da figura — conferir

```
Um retângulo ABCD foi dividido em 3 triângulos, ADE, BCE e CDE, sendo E um ponto sobre o lado AB do retângulo, con­ forme mostra a figura.

{{img:1}}

gulo ABCD é
  (A) 45 cm<sup>2</sup>.
  (B) 30 cm<sup>2</sup>.
  (C) 40 cm<sup>2</sup>.
  (D) 35 cm<sup>2</sup>.
  (E) 25 cm<sup>2</sup>.
```

## P6427-Q016
- recorte: `_banco/pendentes/fameca/P6427-Q016.png`
- motivos: texto curto solto junto da imagem (“(http://souslesmers.free.fr)”): pode ser rótulo da figura — conferir

```
A gorgônia (*Ctenocella pectinata*) é uma colônia conhecida por ter ramos verticais e paralelos que a fazem parecer uma lira, uma harpa ou um pente. Da base, saem 2 ou 3 ramos oblíquos principais de onde estão conectados ramos verti­ cais mais finos. Esses ramos são geralmente retos, mas às vezes se apresentam bifurcados com vários indivíduos. Cada um dos indivíduos dessa colônia possui forma de pólipo, com células de defesa nos tentáculos e consegue produzir um esqueleto de calcário.

{{img:1}}

(http://souslesmers.free.fr)

Os organismos que integram a colônia mostrada na imagem apresentam
  (A) tecidos xilemáticos e floemáticos.
  (B) respiração branquial.
  (C) células ricas em celulose.
  (D) rede difusa de células nervosas.
  (E) vasos sanguíneos com hemolinfa.
```

## P6427-Q050
- recorte: `_banco/pendentes/fameca/P6427-Q050.png`
- motivos: texto curto solto junto da imagem (“(www.stgilesonline.org)”): pode ser rótulo da figura — conferir

```
Analise a imagem, que retrata uma rua do bairro de St. Giles, em Londres, na década de 1840.

{{img:1}}

(www.stgilesonline.org)

A imagem apresenta características de uma área de moradia
  (A) burguesa, com verticalização das construções e com espaços de sociabilidade.
  (B) operária, com alta densidade demográfica e precarie­ dade habitacional.
  (C) burguesa, com limitada infraestrutura sanitária e de trans­ portes públicos.
  (D) camponesa, com espaço para a criação de animais e a comercialização de frutas.
  (E) operária, com intenso comércio e opções de lazer e entretenimento.
```

## P6427-Q063
- recorte: `_banco/pendentes/fameca/P6427-Q063.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Um estudo cinético foi realizado envolvendo a reação entre os gases hidrogênio (H<sub>2</sub>) e monóxido de nitrogênio (NO) a 700 ºC. A equação da reação e os dados do experimento são apresentados a seguir.

2H<sub>2</sub> (*g*) + 2NO (*g*)  
2H<sub>2</sub>O (*g*) + N<sub>2</sub> (*g*)

{{img:1}}

Considere que a equação da rapidez (v) dessa reação é dada por:

v = k · [H<sub>2</sub>]<sup>x</sup> · [NO]<sup>y</sup>

Os coeficientes x e y, que correspondem às ordens de reação para os reagentes, são, respectivamente,
  (A) 0 e 2.
  (B) 2 e 2.
  (C) 1 e 2.
  (D) 1 e 1.
  (E) 0 e 1.
```
