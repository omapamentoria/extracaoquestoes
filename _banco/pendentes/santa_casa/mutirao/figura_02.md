# Mutirão santa_casa — figura (14 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/santa_casa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7067-Q020
- recorte: `_banco/pendentes/santa_casa/P7067-Q020.png`
- motivos: texto curto solto junto da imagem (“(www.gocomics.com)”): pode ser rótulo da figura — conferir

```
Leia a tirinha de Jim Davis.

{{img:1}}

(www.gocomics.com)

Na tirinha, o gato se mostra
  (A) intransigente.
  (B) impetuoso.
  (C) narcisista.
  (D) negligente.
  (E) hipócrita.
```

## P7067-Q022
- recorte: `_banco/pendentes/santa_casa/P7067-Q022.png`
- motivos: texto curto solto junto da imagem (“(https://societearcheologiquedumidi.fr)”): pode ser rótulo da figura — conferir

```
Analise o “Mapa do Céu”, desenhado no século XIII, numa parede da Igreja de Saint-Sernin da cidade de Toulouse, no sul da França.

{{img:1}}

(https://societearcheologiquedumidi.fr)

Nesse mapa, o planeta Terra é representado imóvel no centro do universo, em consonância com os saberes de astronomia
  (A) sustentados pela concepção dos seres humanos como criaturas eleitas de Deus.
  (B) comprovados empiricamente graças ao emprego dos telescópios.
  (C) difundidos para consolidar a tese de que o Sol é o planeta mais importante do Universo.
  (D) inspirados na valorização da luz solar na arquitetura religiosa.
  (E) baseados na irregularidade dos movimentos da Terra e do Sol.
```

## P7067-Q055
- recorte: `_banco/pendentes/santa_casa/P7067-Q055.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; alternativa vazia; alternativa vazia

```
Os gases atmosféricos poluentes, resultantes da queima de combustível fóssil, realizam reações secundárias gerando diversos produtos. A reação entre dois desses gases, representada pela equação a seguir, teve a sua cinética estudada a 20 <sup>o</sup>C.

NO<sub>2</sub> (*g*) + O<sub>3</sub> (*g*)  
NO<sub>3</sub> (*g*) + O<sub>2</sub> (*g*)

Os dados dos experimentos desse estudo estão apresentados na tabela.

{{img:1}}

Considere que a equação da rapidez dessa reação, v, seja representada pela equação:

v = k [NO<sub>2</sub>]<sup>x</sup> · [O<sub>3</sub>]<sup>y</sup>

A ordem global dessa reação dada pela soma dos valores de x e y é igual a
  (A) 
  (B) 
  (C) 
  (D) {{img:2}}
  (E) 
```

## P7067-Q057
- recorte: `_banco/pendentes/santa_casa/P7067-Q057.png`
- motivos: texto curto solto junto da imagem (“(https://edu.rsc.org)”): pode ser rótulo da figura — conferir

```
Um experimento para medidas eletroquímicas foi montado empregando-se uma folha de papel de filtro recortada em formato de cruz, conforme pode ser visto na imagem. Nas extremidades de cada braço dessa cruz de papel foi posicionado um pedaço de metal M e, ao redor de cada um dos metais, o papel foi umedecido com solução aquosa 0,10 mol/L do sal MSO<sub>4</sub> correspondente. A parte central da cruz de papel foi umedecida com solução de KNO<sub>3</sub> 0,1 mol/L, de modo a estabelecer o contato elétrico entre os braços da cruz de papel.

{{img:1}}

(https://edu.rsc.org)

Usando um multímetro, foram medidas as diferenças de potenciais de pilhas possíveis de serem formadas pela associação de pares dos metais, constituindo, em cada caso, o cátodo e o ânodo da pilha formada.

Os dados relacionados aos metais e seus respectivos potenciais padrão de redução estão fornecidos na tabela.

{{img:2}}

ZnSO<sub>4</sub> Zn<sup>2+</sup> (*aq*) + 2e**<sup>–</sup>**

Zn (*s*) – 0,76 V Zn

Fe  
FeSO<sub>4</sub> Fe<sup>2+</sup> (*aq*) + 2e**<sup>–</sup>**

Fe (*s*) – 0,44 V

Cu  
CuSO<sub>4</sub> Cu<sup>2+</sup> (*aq*) + 2e**<sup>–</sup>**

Cu (*s*) + 0,34 V

No experimento, o par de metais que apresentou o valor positivo mais alto de diferença de potencial na pilha formada teve como seu polo negativo e seu polo positivo, respectivamente, os metais
  (A) Cu e Fe.
  (B) Zn e Cu.
  (C) Fe e Zn.
  (D) Zn e Mg.
  (E) Mg e Cu.
```

## P7075-Q030
- recorte: `_banco/pendentes/santa_casa/P7075-Q030.png`
- motivos: texto curto solto junto da imagem (“(https://banksyexplained.com)”): pode ser rótulo da figura — conferir

```
Examine a pintura, intitulada “A troca do brinquedo”, composta pelo artista britânico Banksy, em 2020.

{{img:1}}

(https://banksyexplained.com)

A pintura, produzida durante a recente pandemia de covid-19, simboliza
  (A) a carência de recursos das populações pobres e sujeitas a riscos cotidianos.
  (B) a preservação do espaço doméstico para evitar o perigo do convívio social.
  (C) a redefinição de valores sociais e culturais em um contexto de medo e tensão.
  (D) o desprezo por produtos da cultura de massa em um momento de opressão política.
  (E) o esforço para manter a serenidade e a alegria em meio aos milhões de mortos.
```

## P7075-Q065
- recorte: `_banco/pendentes/santa_casa/P7075-Q065.png`
- motivos: texto curto solto junto da imagem (“(www.dellta.com.br.)”): pode ser rótulo da figura — conferir

```
A calibração de uma proveta de vidro, de volume 500 mL, foi efetuada para a temperatura de 20 <sup>o</sup>C.

{{img:1}}

(www.dellta.com.br.)

Considerando o coeficiente de dilatação linear desse vidro igual a 3,3 × 10<sup>–</sup><sup>6</sup> <sup>o</sup>C<sup>–1</sup>, a diferença entre o volume de 500 mL indicado pela proveta na temperatura de 25 <sup>o</sup>C e o volume real do líquido nela contido, a essa mesma temperatura, é, aproximadamente,
  (A) 3,3 × 10<sup>–2</sup> mL.
  (B) 6,2 × 10<sup>–2</sup> mL.
  (C) 1,8 × 10<sup>–2</sup> mL.
  (D) 2,5 × 10<sup>–2</sup> mL.
  (E) 4,1 × 10<sup>–2</sup> mL.
```

## P7075-Q070
- recorte: `_banco/pendentes/santa_casa/P7075-Q070.png`
- motivos: texto curto solto junto da imagem (“(https://fap.if.usp.br.)”): pode ser rótulo da figura — conferir

```
No modelo de átomo do hidrogênio proposto por Bohr, o elétron pode se encontrar somente em determinados níveis de energia, os quais estão representados na figura.

{{img:1}}

{{img:2}}

(https://fap.if.usp.br.)

Considere que um elétron se encontre no estado fundamental de energia no átomo de hidrogênio. De acordo com o modelo de Bohr, a menor quantidade de energia necessária para remover esse elétron do átomo e a menor quantidade de energia necessária para excitá-lo são, respectivamente,
  (A) 3,4 eV e 1,5 eV.
  (B) 10,2 eV e 1,9 eV.
  (C) 3,4 eV e 13,6 eV.
  (D) 13,6 eV e 10,2 eV.
  (E) 13,6 eV e 3,4 eV.
```

## P7080-Q041
- recorte: `_banco/pendentes/santa_casa/P7080-Q041.png`
- motivos: texto curto solto junto da imagem (“(www.estadao.com.br)”): pode ser rótulo da figura — conferir

```
Leia a tirinha “Frank & Ernest”, do cartunista Bob Thaves, publicada em 07.05.2025.

{{img:1}}

(www.estadao.com.br)

Suponha que a árvore cortada transversalmente pelo roedor permita visualizar os anéis de crescimento. Esses anéis, que se encontram no cerne do caule, correspondem aos tecidos do
  (A) xilema, os quais possuem paredes de lignina espessas produzidas na primavera.
  (B) xilema, os quais são inativos na condução de seiva bruta para o topo da planta.
  (C) floema, os quais exibem espessas paredes celulares ricas em lignina.
  (D) xilema, os quais realizam o armazenamento de nutrientes nas raízes.
  (E) floema, os quais morreram e perderam a função de conduzir seiva elaborada.
```

## P7080-Q051
- recorte: `_banco/pendentes/santa_casa/P7080-Q051.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“Sódio  
Amarela intensa”): pode ser rótulo da figura — conferir

```
Os sinalizadores de fumaça, itens obrigatórios em embarcações, são usados para indicar a localização para outras embarcações ou aeronaves em situações de emergência. Quando acionados, inicia-se uma reação química que libera fumaça densa e colorida, visível a grandes distâncias, mesmo com mau tempo. A cor produzida nessa reação química, essencial para a sinalização, tem origem na transição de elétrons dos elementos químicos que participam da reação.

A tabela apresenta as cores produzidas por alguns elementos químicos.

{{img:1}}

Sódio  
Amarela intensa

Potássio  
Violeta-azulada

Estrôncio  
Vermelha intensa

Cobre  
Verde-azulada

Determinada marca de sinalizadores apresenta em sua composição um elemento químico de número de massa A = 88 e que possui 50 nêutrons. A cor da fumaça gerada por esse sinalizador é
  (A) vermelho-arroxeada.
  (B) amarela intensa.
  (C) violeta-azulada.
  (D) verde-azulada.
  (E) vermelha intensa.
```

## P7080-Q058
- recorte: `_banco/pendentes/santa_casa/P7080-Q058.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Leia o texto para responder às questões **57** e **58**.

O maior vulcão da Europa, o Monte Etna, na Itália, teve uma erupção intensa em 02.06.2025 com lançamento de uma coluna densa de cinza e gases, que atingiu cerca de 6 km de altitude. Satélites da Agência Espacial Europeia detectaram, na atmosfera, altas concentrações de dióxido de enxofre (SO<sub>2</sub>), sulfeto de hidrogênio (H<sub>2</sub>S), cloreto de hidrogênio (HCl), dióxido de carbono (CO<sub>2</sub>) e monóxido de nitrogênio (NO), dentre outros gases. Essas emissões gasosas podem gerar neblina ácida e prejudicar a qualidade do ar e a saúde da população das regiões próximas ao vulcão.

{{img:1}}

{{fonte:1}}

Os gases emitidos nas erupções vulcânicas são muito reativos. O cloreto de hidrogênio pode originar o gás cloro (Cl<sub>2</sub>),

que, por sua vez, reage com o monóxido de nitrogênio (NO) e forma o gás irritante e tóxico NOCl, conforme representado

na equação a seguir.

2NO (g) + Cl<sub>2</sub> (g) ⇌ 2NOCl (g)

Um estudo cinético foi realizado em laboratório, em um sistema fechado contendo os gases cloro e monóxido de nitrogênio, sob condições controladas. Os resultados da rapidez de formação do gás NOCl para três experimentos são representados na tabela.

{{img:2}}

Os resultados desse estudo mostram que a ordem da reação global e o valor da constante de velocidade para essa reação são, respectivamente,
  (A) 3 e 1,8 × 10**<sup>–</sup>**<sup>1</sup>.
  (B) 3 e 1,8 × 10<sup>2</sup>.
  (C) 3 e 3,6 × 10**<sup>–</sup>**<sup>1</sup>.
  (D) 2 e 1,44 × 10**<sup>–</sup>**<sup>2</sup>.
  (E) 2 e 1,44 × 10<sup>2</sup>.
```

## P7086-Q013
- recorte: `_banco/pendentes/santa_casa/P7086-Q013.png`
- motivos: texto curto solto junto da imagem (“(https://sarahparkercreative.com)”): pode ser rótulo da figura — conferir

```
Examine the IKEA<sup>1</sup> advertisement below. One of IKEA’s most recognizable symbols is the blue bag, often associated with practicality, storage, and everyday use.

{{img:1}}

(https://sarahparkercreative.com)

1 IKEA: a Swedish multinational company known for its furniture and home accessories.

In the sentence from the advertisement “New wonders can come out of the blue”, the expression “out of the blue”, in this context, means:
  (A) from a familiar and predictable source.
  (B) in a sudden and unexpected way.
  (C) from a distant and inaccessible place.
  (D) through careful planning and organization.
  (E) as a result of technological innovation.
```

## P7086-Q024
- recorte: `_banco/pendentes/santa_casa/P7086-Q024.png`
- motivos: texto curto solto junto da imagem (“(www.bridgemanimages.com)”): pode ser rótulo da figura — conferir

```
Analise a caricatura “Liberdade”, desenhada por L’Assiette au Beurre em 1902.

{{img:1}}

(www.bridgemanimages.com)

A caricatura critica a
  (A) oposição das instituições republicanas aos interesses da burguesia urbana.
  (B) contradição entre o discurso liberal e a dominação exercida pelo capital industrial.
  (C) associação entre progresso industrial e ampliação da participação política popular.
  (D) valorização do trabalho fabril como fundamento da emancipação operária.
  (E) defesa da liberdade econômica como meio de reduzir a desigualdade social.
```

## P7086-Q058
- recorte: `_banco/pendentes/santa_casa/P7086-Q058.png`
- motivos: texto curto solto junto da imagem (“H H O”): pode ser rótulo da figura — conferir

```
A figura representa a estrutura de um peptídeo, que é um fragmento de uma proteína.

{{img:1}}

H H O

H

H H O

A seta que indica uma ligação peptídica é a de número
  (A) 2.
  (B) 5.
  (C) 3.
  (D) 4.
  (E) 1.
```

## P7086-Q066
- recorte: `_banco/pendentes/santa_casa/P7086-Q066.png`
- motivos: texto curto solto junto da imagem (“Na situação descrita,”): pode ser rótulo da figura — conferir

```
Um raio de luz monocromática propaga-se no ar e incide obliquamente sobre a superfície da água contida em um copo. Ao atravessar a fronteira entre o ar e a água, observa-se que o raio refratado desvia no sentido de se aproximar da reta normal (n) à superfície da água, como mostra a figura.

{{img:1}}

Na situação descrita,
  (A) o raio luminoso poderia sofrer reflexão total ao tentar passar do ar para a água se o ângulo de incidência aumentasse.
  (B) a frequência da luz diminui quando ela atravessa a fronteira entre o ar e a água.
  (C) a velocidade da luz aumenta quando ela passa a se propagar na água, pois a água é mais refringente do que o ar.
  (D) o comprimento de onda da luz diminui quando ela passa a se propagar na água.
  (E) o índice de refração do ar é maior do que o da água, de acordo com o desvio sofrido pela luz.
```
