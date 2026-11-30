# Mutirão puc_camp — figura (20 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_camp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6570-Q019
- recorte: `_banco/pendentes/puc_camp/P6570-Q019.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “CH” e “(CH” na linha “CH 3 (CH 2 ) 7” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “\(\overline{C}\)” e “\(\overline{C}\)” na linha “\(\overline{C}\) \(\overline{C}\)” — transcrever len; alternativas são figuras (gráficos/esquemas) numa imagem só: recortadas uma por alternativa — conferir o recorte; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

Na tabela abaixo, a alternativa que compara corretamente o coração de um lagarto com o de um sapo e o de um jacaré é

________________________________________________________________

<u>Atenção:</u> Para responder às questões de números 20 e 21 utilize

as informações abaixo.

Os feromônios são compostos liberados por um animal para, por exemplo, atrair outro da mesma espécie. O cis-9-tricoseno, representado abaixo, é uma dessas estruturas, sendo secretado pelas fêmeas das moscas domésticas como atrativo sexual.

CH<sub>3</sub> (CH<sub>2</sub>)<sub>7</sub>  
(CH<sub>2</sub>)<sub>12</sub> CH<sub>3</sub>

\(\overline{C}\) \(\overline{C}\)

\(\overline{H}\)  
H

cis-9-tricoseno
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P6570-Q041
- recorte: `_banco/pendentes/puc_camp/P6570-Q041.png`
- motivos: texto curto solto junto da imagem (“Glicose”): pode ser rótulo da figura — conferir

```
Um dos testes para identificação de glicose em amostras diversas é o teste de Benedict, conforme indicado na equação:

{{img:1}}

Glicose

Nessa reação, cada íon de cobre
  (A) se reduz, perdendo 1 elétron.
  (B) se reduz, ganhando 1 elétron.
  (C) se oxida, perdendo 1 elétron.
  (D) se oxida, ganhando 1 elétron.
  (E) permanece com estado de oxidação inalterado. ________________________________________________________________ <u>Instruções:</u> Para responder às questões de números 42 a 47
```

## P6577-Q032
- recorte: `_banco/pendentes/puc_camp/P6577-Q032.png`
- motivos: texto curto solto junto da imagem (“tetraciclina”): pode ser rótulo da figura — conferir

```
Tetraciclina é um antibiótico inibidor do desenvolvimento das bactérias porque interfere na síntese das proteínas nos microorganismos.

{{img:1}}

tetraciclina

Sobre esse antibiótico, pode-se afirmar que:

I. possui um grupo fenol.

II. faz ligações de hidrogênio com a água.

III. é um ácido carboxílico.

Está correto o que se afirma SOMENTE em
  (A) I.
  (B) II.
  (C) III.
  (D) I e II.
  (E) II e III. ________________________________________________________________
```

## P6577-Q039
- recorte: `_banco/pendentes/puc_camp/P6577-Q039.png`
- motivos: texto curto solto junto da imagem (“Hydrozoa”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“*Aequorea*  
*Obelia*”): pode ser rótulo da figura — conferir

```
Observe o esquema abaixo, referente à classificação de duas espécies de cnidários.

Cnidaria

Hydrozoa

{{img:1}}

*Aequorea*  
*Obelia*

*Aequorea victoria*  
*Obelia comissuralis*

A classificação dessas duas espécies começa a divergir a partir da categoria taxonômica de
  (A) filo.
  (B) classe.
  (C) ordem.
  (D) família.
  (E) gênero. ________________________________________________________________
```

## P6581-Q011
- recorte: `_banco/pendentes/puc_camp/P6581-Q011.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
PUCCAMP-10-Língua Portuguesa

**QUÍMICA**

<u>Atenção:</u> Para responder às questões de números 11 a 15, con-

sidere o texto abaixo.

*Um empresário sueco está tentando comercializar um saco* *de plástico biodegradável que funciona como um banheiro de uso* *único, para favelas urbanas no mundo em desenvolvimento. Depois* *de usado, o saco pode ser amarrado e enterrado, e uma camada de* *cristais de ureia decompõe os dejetos em fertilizante, matando os* *micro-organismos que produzem doenças encontradas nas fezes.*

*Segundo a ONU, no mundo em desenvolvimento, cerca de* *2,6 bilhões de pessoas não têm acesso a banheiros. É uma crise de* *saúde pública: a defecação a céu aberto pode contaminar a água* *potável, e cerca de 1,5 milhão de crianças em todo o mundo* *morrem anualmente de diarreia, principalmente por causa das más* *condições sanitárias e de higiene.*

(Adaptado: Sindya N. Bhanoo. Sueco cria banheiro para fa-velas. **Folha** − **The New York Times** − 2<sup>a</sup> feira, 29 de março de 2010)

Um saco de plástico biodegradável* pode ser obtido a partir de reações de adição ou condensação, conforme o tipo dos monômeros utilizados. Para obter um polímero de adição, o monômero deve ter
  (A) o anel benzênico.
  (B) grupos hidroxila.
  (C) insaturação entre átomos de carbono.
  (D) duplas ligações de hidrogênio.
  (E) um haleto ligado à cadeia carbônica saturada.

{{img:1}}
```

## P6581-Q018
- recorte: `_banco/pendentes/puc_camp/P6581-Q018.png`
- motivos: imagem 4 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“I”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“II”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“III”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“IV”): pode ser rótulo da figura — conferir

```
Considere as seguintes estruturas de substâncias utilizadas como agrotóxicos:

{{img:1}}

I

{{img:2}}

II

{{img:3}}

III

{{img:4}}

IV

Os agrotóxicos que devem ser *solúveis em gorduras* são:
  (A) I e II, somente.
  (B) III e IV, somente.
  (C) I, II e III, somente.
  (D) II, III e IV, somente.
  (E) I, II, III e IV.
```

## P6581-Q026
- recorte: `_banco/pendentes/puc_camp/P6581-Q026.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
As *escamas dorsais* dos répteis são formadas de queratina. Parte de sua estrutura está representada a seguir:

{{img:1}}

Essa estrutura caracteriza:
  (A) uma proteína.
  (B) um polissacarídeo.
  (C) um óleo mineral.
  (D) uma gordura animal.
  (E) um carboidrato. ________________________________________________________________
```

## P6581-Q032
- recorte: `_banco/pendentes/puc_camp/P6581-Q032.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A dissociação do *H<sub>2</sub>S* em água pode ser representada pelos

seguintes equilíbrios químicos:

{{img:1}}

Para aumentar a concentração dos íons S<sup>2</sup><sup>−</sup> (aq), pode-se:
  (A) aumentar o pH. Dados: Força de ácidos e bases: NH<sub>3</sub> = fraca
  (B) aquecer a solução. HC = forte l
  (C) diminuir a pressão do sistema.
  (D) adicionar uma solução de HCl.
  (E) adicionar solução de NH<sub>4</sub>Cl. ________________________________________________________________
```

## P6581-Q036
- recorte: `_banco/pendentes/puc_camp/P6581-Q036.png`
- motivos: imagem 2 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
<u>Atenção:</u> Para responder às questões de números 36 a 38, con-

*Os benefícios da atividade física para ajudar a conter a*

*epilepsia podem ser ampliados por meio de uma segunda terapia*

*complementar: o consumo de combinações de ácidos graxos*

*poliinsaturados do tipo ômega-3, encontrados em nozes e peixes e*

*adotado como suplemento alimentar para fortalecer o coração. (...)*

*doses diárias de um a três gramas de ômega-3 podem proteger ou*

*mesmo estimular a formação de neurônios do hipocampo, uma área*

*do córtex cerebral associada ao aprendizado e à aquisição da*

*memória, danificada em alguns tipos de epilepsia.*

(Adaptado: Tremores sob controle. **Revista Pesquisa FAPESP**, março de 2010, p. 43)

Pelo texto, verifica-se que o ômega-3 é importante para o sistema circulatório. Considere o esquema abaixo que se aplica tanto aos peixes como ao homem.

{{img:1}}

{{img:2}}

A alternativa que indica corretamente o significado de I e II para peixes e para o homem é

```

## P6581-Q050
- recorte: `_banco/pendentes/puc_camp/P6581-Q050.png`
- motivos: texto curto solto junto da imagem (“O piruvato”): pode ser rótulo da figura — conferir

```
Uma das espécies produzidas no *metabolismo glicídico* é o

piruvato:

{{img:1}}

O piruvato

I. é derivado de ácido carboxílico;  
II. apresenta o grupo carbonila;  
III. possui carbono primário.

É correto o que se afirma em
  (A) I, somente.
  (B) III, somente.
  (C) I e II, somente.
  (D) II e III, somente.
  (E) I, II e III.
```

## P6585-Q029
- recorte: `_banco/pendentes/puc_camp/P6585-Q029.png`
- motivos: texto curto solto junto da imagem (“QUITOSANA”): pode ser rótulo da figura — conferir

```
Compare as estruturas abaixo.

{{img:1}}

{{img:2}}

QUITOSANA

(**http://cvnaturplas.dnsalias.com/materiais-naturais/polimeros- biodegradaveis-de-origem-natural**. Acesso em 10/11/2009)

Estruturalmente, a quitosana se diferencia da quitina porque possui
  (A) aminas primárias.
  (B) grupos carbonila.
  (C) grupos OH.
  (D) cadeia fechada.
  (E) estrutura polimérica.
```

## P6585-Q030
- recorte: `_banco/pendentes/puc_camp/P6585-Q030.png`
- motivos: texto curto solto junto da imagem (“O”): pode ser rótulo da figura — conferir

```
Abaixo está representado o esquema de formação de um tipo de poliuretano.

OCN R NCO + HO R' OH

{{img:1}}

O

Sobre esse tipo de poliuretano, pode-se afirmar que

I. se forma pela insaturação da cadeia carbônica dos monômeros;

II. é um polímero de condensação;

III. durante a polimerização há eliminação de água.

Está correto o que se afirma SOMENTE em
  (A) I.
  (B) II.
  (C) III.
  (D) I e II.
  (E) II e III. ________________________________________________________________
```

## P6589-Q007
- recorte: `_banco/pendentes/puc_camp/P6589-Q007.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; texto curto solto junto da imagem (“K”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“**LÍNGUA PORTUGUESA**”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“www.finep.gov.br”): pode ser rótulo da figura — conferir

```
Aconselha-se atenção ao transcrever as respostas deste Livrete de Questões para

K

{{img:1}}

**LÍNGUA PORTUGUESA**

<u>Atenção:</u> Para responder às questões de números 1 e 2, considere o texto publicitário abaixo.

{{img:2}}

www.finep.gov.br

Se a sua empresa tem um projeto inovador que precisa de investimento,  
a FINEP pode ajudar. Afinal, o que a gente faz é selecionar  
e investir em ideias inovadores de empresas de todos os setores.

FINEP  
Agência Brasileira de Inovação

{{img:3}}

1. Observada a organização do texto, é correto afirmar:
  (A) na metade esquerda da página, a fruta que a personagem segura é metáfora de *um problema,* que a propaganda apresenta como insolúvel, como o comprova o semblante do rapaz.
  (B) a imagem exibe duas situações antagônicas, e a linguagem verbal evidencia o modo como a entidade patrocinadora da publicidade se apresenta ao público: afirma que assume total responsabilidade pela situação positiva apresentada à direita da página.
  (C) a mensagem verbal, na parte superior direita da página, expressa a consequência da resposta que a propaganda subentende à pergunta reproduzida na parte superior esquerda.
  (D) o jogo entre as imagens explora o antagonismo entre a ideia expressa pelo texto publicitário e conhecido dito popular − *Se lhe* *derem um limão, faça com ele uma limonada.*
  (E) a relação de proximidade entre as duas imagens evidencia que elas formam uma sequência inevitável − na primeira, vê-se a personagem que não é ainda um empresário; na segunda, como evidencia o semblante tranquilo, ela já se tornou um empresário de sucesso.
```

## P6589-Q012
- recorte: `_banco/pendentes/puc_camp/P6589-Q012.png`
- motivos: texto curto solto junto da imagem (“(I)”): pode ser rótulo da figura — conferir

```
A *vimblastina* é utilizada no tratamento do câncer sob a forma de sulfato de vimblastina, que é obtido pela reação desse alcaloide com ácido sulfúrico. Este, por sua vez, é obtido pela seguinte *série de reações*:

{{img:1}}

(I)

Para cada mol de H<sub>2</sub>SO<sub>4</sub> formado são consumidos de SO<sub>2</sub> (g), em mol, o correspondente a
  (A) 1
  (B) 2
  (C) 3
  (D) 4
  (E) 5
```

## P6589-Q019
- recorte: `_banco/pendentes/puc_camp/P6589-Q019.png`
- motivos: texto curto solto junto da imagem (“A pirâmide”): pode ser rótulo da figura — conferir

```
Duas representações do ecossistema descrito no texto foram elaboradas (**I** e **II**):

{{img:1}}

A pirâmide
  (A) **I** representa a quantidade de indivíduos de cada população e as trufas estão representadas pelo número 1.
  (B) **II** representa a quantidade de indivíduos de cada população e as trufas estão representadas pelo número 8.
  (C) **I** representa a quantidade de biomassa de cada população e as trufas estão representadas pelo número 4.
  (D) **II** representa a quantidade de biomassa de cada população e as trufas estão representadas pelo número 5.
  (E) **I** representa a quantidade de biomassa de cada população e as trufas estão representadas pelo número 3. ________________________________________________________________
```

## P6589-Q024
- recorte: `_banco/pendentes/puc_camp/P6589-Q024.png`
- motivos: texto curto solto junto da imagem (“fenilalanina”): pode ser rótulo da figura — conferir

```
A molécula de *fenilalanina* apresenta:

I. anel aromático.

II. função amina.

III. grupo carboxila.

{{img:1}}

fenilalanina

Está correto o que afirma em
  (A) I, somente.
  (B) II, somente.
  (C) I e II, somente.
  (D) II e III, somente.
  (E) I, II e III. ________________________________________________________________
```

## P6589-Q036
- recorte: `_banco/pendentes/puc_camp/P6589-Q036.png`
- motivos: texto curto solto junto da imagem (“Levodopa  
Dopamina”): pode ser rótulo da figura — conferir

```
Considere os esquemas abaixo.

{{img:1}}

Levodopa  
Dopamina

Na conversão enzimática de *levodopa* em *dopamina*, há a eliminação de CO<sub>2</sub> na proporção molar de
  (A) 1 CO<sub>2</sub> : 1 dopamina
  (B) 1 CO<sub>2</sub> : 2 dopaminas
  (C) 2 CO<sub>2</sub> : 1 dopamina
  (D) 2 CO<sub>2</sub> : 3 dopaminas
  (E) 3 CO<sub>2</sub> : 2 dopaminas ________________________________________________________________
```

## P6589-Q045
- recorte: `_banco/pendentes/puc_camp/P6589-Q045.png`
- motivos: texto curto solto junto da imagem (“glicose  
frutose”): pode ser rótulo da figura — conferir

```
Considere as estruturas dos seguintes *açúcares*:

{{img:1}}

glicose  
frutose

{{img:2}}

Apresentam moléculas isômeras, SOMENTE
  (A) glicose e lactose.
  (B) glicose e sacarose.
  (C) glicose e frutose.
  (D) frutose e sacarose.
  (E) frutose e lactose. ________________________________________________________________
```

## P6589-Q047
- recorte: `_banco/pendentes/puc_camp/P6589-Q047.png`
- motivos: texto curto solto junto da imagem (“H O”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“nylon 66”): pode ser rótulo da figura — conferir

```
 contaminações muito menores ao redor do mundo.* *Por exemplo, no delta do rio Niger, na África Ocidental, onde, nos* *últimos 50 anos, cerca de 1,5 milhão de toneladas de petróleo* *escorreram de dutos esburacados, destruições causadas por sabo-* *tagem e descuidos durante roubo, diretamente para a natureza. Foi* *assim, por exemplo, na Bacia Amazônica, junto ao Equador:* ali*, o* *gigante petrolífero Texaco é acusado de, nas últimas três décadas,* *ter contaminado gigantescas áreas da floresta tropical, donas de* *bilhões de litros de águas residuais, com 60 000 toneladas de óleo* *pesado. Ou ainda na Rússia, cuja imensa rede de oleodutos* *revelou, só em 2005, perto de 22 000 pontos de vazamento.*

*De acordo com estimativas cautelosas, essas instalações* *antiquadas e decadentes deixam escapar na tundra e na taiga,* *anualmente, entre 100 000 e 300 000 toneladas de petróleo bruto.* *(...)*

*(...) Mas o consumidor final também tem sua fatia de culpa:* *só nos Estados Unidos pingam, anualmente, cerca de 48 000 tone-* *ladas de petróleo e derivados; eles escoam por pequenos* *vazamentos em veículos e tanques de armazenamento.*

(**Revista Geo** n. 20, p. 19)

Do *petróleo* pode-se obter vários *derivados*, como, por exemplo, os plásticos. A seguir estão alguns exemplos desses materiais.

{{img:1}}

{{img:2}}

H O

O  
<sub>2</sub>)<sub>6</sub> N C (CH<sub>2</sub>)<sub>4</sub> C  
\(\overline{n}\)

nylon 66

{{img:3}}

Os plásticos obtidos por mecanismo de adição são SOMENTE
  (A) polietileno e PVC.
  (B) acrílico e nylon 66.
  (C) polietileno, nylon 66 e PVC.
  (D) polietileno, acrílico e PVC
  (E) acrílico, nylon 66 e PVC.
```

## P6593-Q011
- recorte: `_banco/pendentes/puc_camp/P6593-Q011.png`
- motivos: texto curto solto junto da imagem (“CH<sub>2</sub>OH”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“H H”): pode ser rótulo da figura — conferir

```
PUCCAMP-11-Língua Portuguesa

**ESPECÍFICAS**

<u>Atenção:</u> Para responder às questões de números 11 a 15, con-

sidere o texto apresentado abaixo.

*A pelagem das preguiças parece ser realmente um bom* *meio de cultura de algas. Tem estrias e fissuras e, ao contrário do* *pelo de outros mamíferos, absorve água. Além de fornecer um* *despiste cromático para os mamíferos, as algas talvez sejam uma* *pequena fonte extra de nutrientes que seriam absorvidos por* *difusão pela pele das preguiças. Outras hipóteses ainda não* *testadas têm sido propostas para explicar essa estreita ligação* *entre algas e preguiças. As algas poderiam, por exemplo, produzir* *substâncias que deixariam os pelos com a textura mais apropriada* *para o crescimento de bactérias benéficas. Ou ainda produzir certos* *tipos de aminoácidos que absorveriam raios ultravioleta, ou seja,* *atuariam como protetores solares para as preguiças.*

(Adaptado: **Revista Pesquisa Fapesp**, junho de 2010, p. 61)

Os seguintes materiais foram misturados à *água*.

CH<sub>2</sub>OH

{{img:1}}

**I** - vitamina C

{{img:2}}

{{img:3}}

H H

H C C O H  
H H

**IV** - etanol  
**III** - glicose

Ocorre a dissolução das substâncias
  (A) I e II, somente.
  (B) III e IV, somente.
  (C) I, II e III, somente.
  (D) I, III e IV, somente.
  (E) I, II, III e IV. ________________________________________________________________ _ _
```
