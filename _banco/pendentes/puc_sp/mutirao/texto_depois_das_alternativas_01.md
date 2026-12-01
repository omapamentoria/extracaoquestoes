# Mutirão puc_sp — texto depois das alternativas (30 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_sp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6995-Q004
- recorte: `_banco/pendentes/puc_sp/P6995-Q004.png`
- motivos: há texto depois das alternativas (“**3**”): conferir se é desta questão

```
Nos dois últimos parágrafos, os elementos de conexão entre ideias relacionam, de acordo com a ordem em que aparecem no texto, sentido de
  (A) concessão, confrontação, contraste e conformidade.
  (B) refutação, congruência, concessão e adição.
  (C) adição, comparação, contraste e integração.
  (D) contradição, equivalência, oposição e comparação.
  (E) concessão, explicação, oposição e conformidade.
```

## P6995-Q007
- recorte: `_banco/pendentes/puc_sp/P6995-Q007.png`
- motivos: há texto depois das alternativas (“**4**”): conferir se é desta questão

```
.............................................*

*Brás Cubas..................................................................*  
*......................................................................................* *Virgília.........................................................................!* *Brás Cubas........................................................* *Virgília..........................................................................* *..........................................?..........................................*  
*......................................................................................* *Brás Cubas...................................................* *Virgília.....................................................................* *Brás Cubas.................................................................* *...............................................!......................................* *............................................!.......................* *Virgília........................................................................?* *Brás Cubas................................................................!* *Virgília..................................................................!*

A representação gráfica acima subentende um texto vazio de palavras, mas pleno de significações. Integra o romance **Memórias Póstumas de Brás Cubas**, de Machado de Assis. Dessa proposta gráfico-visual **NÃO é correto concluir** que envolve
  (A) jogo semiótico de expressão das emoções, configurado no uso de pontuação interrogativa e exclamativa.
  (B) alusão bíblica ao pecado original da descoberta do sexo e encarnação dos desejos humanos.
  (C) exercício de fantasia de Brás Cubas que alude ao encontro amoroso dos amantes, pondo em diálogo seu pensamento com o de Virgília.
  (D) recurso gráfico inovador, mas negativo porque desestruturante da sequência da narrativa e obstáculo para o claro entendimento do leitor.
  (E) representação gráfica do encontro amoroso que dispensa palavras e instiga a imaginação/participação do leitor, pela obviedade da situação da experiência humana.
```

## P6995-Q010
- recorte: `_banco/pendentes/puc_sp/P6995-Q010.png`
- motivos: há texto depois das alternativas (“**5** MATEMÁTICA”): conferir se é desta questão

```
O menino mais velho não só é personagem como também empresta o nome a um capítulo da novela **Vidas Secas**, de Graciliano Ramos. Das alternativas abaixo, aponte aquela **cujo conteúdo FOGE** às ações do menino na busca do significado de uma palavra.
  (A) Envolve-se em um processo de incomunicação, de diálogo impossível, que resulta em violência física, contra a qual nem Baleia é capaz de minorar-lhe a mágoa e a decepção.
  (B) Vive um episódio que revela a frustração da criança perante o universo adulto, nas condições da vida sertaneja.
  (C) Insiste com a mãe para saber como é o inferno e, por isso, é repelido pela violência de um cocorote.
  (D) Quer apenas de Sinhá Vitória que a palavra vire coisa e espera da mãe que ela faça o inferno se transformar.
  (E) Não acredita que um nome tão bonito sirva para designar coisa ruim e acaba concluindo que o inferno é o local onde vive, cheio de jararacas e suçuaranas, e onde as pessoas recebem cocorotes, puxões de orelhas e pancadas com bainha de faca.
```

## P6995-Q013
- recorte: `_banco/pendentes/puc_sp/P6995-Q013.png`
- motivos: há texto depois das alternativas (“**6**”): conferir se é desta questão

```
No vestiário de uma Academia de Ginástica há exatamente 30 armários, cada qual para uso individual. Se, no instante em que dois alunos dessa Academia entram no vestiário para mudar suas roupas, apenas 8 dos armários estão desocupados, quantas opções eles terão para escolher seus respectivos armários?
  (A) 14
  (B) 28
  (C) 48
  (D) 56
  (E) 112
```

## P6995-Q016
- recorte: `_banco/pendentes/puc_sp/P6995-Q016.png`
- motivos: há texto depois das alternativas (“**7**”): conferir se é desta questão; sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
Por meio do processo conhecido como eletrização  
por atrito, eletriza-se com um tecido uma pequena  
esfera metálica, inicialmente neutra e presa a um  
suporte isolante. Após o atrito, constata-se que essa

esfera perdeu 1,0 x 10<sup>20</sup> elétrons. A seguir, faz-se o  
contato imediato e sucessivo dessa esfera com  
outras três (3) esferas idênticas a ela, inicialmente  
neutras, fixadas em suportes isolantes e separadas entre si conforme mostra a figura. Depois dos  
contatos, a esfera inicialmente eletrizada por atrito é levada para bem longe das demais. Supondo o local do experimento eletricamente isolado, **k** a constante eletrostática do meio do local do experimento e o  
potencial de referência no infinito igual a zero,  
determine o potencial elétrico no ponto **C** devido às  
cargas das esferas fixas.

{{img:1}}

Dado: carga do elétron=1,6 x 19<sup>–19</sup>C
  (A) \(\frac{12.k}{r}\) *senθ*
  (B) \(\frac{14.k}{r^{2}}\)
  (C) \(\frac{14.k}{r}\) *cosθ*
  (D) \(\frac{16.k}{r^{2}}\)
  (E) \(\frac{14.k}{r}\)
```

## P6995-Q023
- recorte: `_banco/pendentes/puc_sp/P6995-Q023.png`
- motivos: há texto depois das alternativas (“**11**”): conferir se é desta questão

```
Dois béqueres idênticos estão esquematizados na figura 1. Um deles contém certa massa de ácido acético (ácido etanóico) e o outro, a mesma massa de tolueno (metilbenzeno).

As densidades das duas substâncias foram avaliadas utilizando-se uma mesma bolinha como indicado na figura 2.

{{img:1}}

Designando o número de moléculas presentes no  
frasco A por N<sub>A</sub> e o número de moléculas presentes no frasco B por N<sub>B</sub>, pode-se afirmar que o frasco  
que contém o ácido acético e a relação entre o  
número de moléculas contidas em cada frasco é,  
respectivamente,
  (A) frasco A, N<sub>A</sub> = N<sub>B</sub>.
  (B) frasco A, N<sub>A</sub> < N<sub>B</sub>.
  (C) frasco A, N<sub>A</sub> > N<sub>B</sub>.
  (D) frasco B, N<sub>A</sub> = N<sub>B</sub>.
  (E) frasco B, N<sub>A</sub> < N<sub>B</sub>.
```

## P6995-Q025
- recorte: `_banco/pendentes/puc_sp/P6995-Q025.png`
- motivos: há texto depois das alternativas (“**12** BIOLOGIA”): conferir se é desta questão

```
A melanina é o pigmento responsável pela pigmentação da pele  
e do cabelo. Em nosso organismo, a melanina é produzida a  
partir da polimerização da tirosina, cuja estrutura está  
representada a seguir.

{{img:1}}

Sobre a tirosina foram feitas algumas afirmações:  
I. A sua fórmula molecular é C<sub>9</sub>H<sub>11</sub>NO<sub>3</sub>.  
II. A tirosina contém apenas um carbono quiral (assimétrico) em  
sua estrutura.  
III. A tirosina apresenta as funções cetona, álcool e amina.

Está(ão) correta(s) apenas a(s) afirmação(ões)
  (A) I e II.
  (B) I e III.
  (C) II e III.
  (D) I.
  (E) III.
```

## P6995-Q028
- recorte: `_banco/pendentes/puc_sp/P6995-Q028.png`
- motivos: há texto depois das alternativas (“**13**”): conferir se é desta questão

```
No lóco referente ao sistema sanguíneo ABO, há três formas,

normalmente representadas por **I<sup>A</sup>**, **I<sup>B</sup>** e **i**. Da combinação dessas  
formas há seis genótipos possíveis na população humana.

Com relação a esse sistema sanguíneo foram feitas cinco afirmações.

Assinale a única **INCORRETA**.
  (A) Trata-se de um caso de alelos múltiplos e cada pessoa normal só poderá apresentar, no máximo, duas dessas formas.
  (B) Pessoas que apresentam simultaneamente as formas **I<sup>A</sup>** e **I<sup>B</sup>** têm aglutinogênios ou antígenos A e B em suas hemácias.
  (C) Uma mulher do grupo A heterozigota poderá ter com um homem do grupo B também heterozigoto filhos dos grupos A,B, AB e O.
  (D) Pessoas com genótipo **ii** poderão receber, sem problemas de aglutinação, hemácias de pessoas pertencentes aos grupos A e B.
  (E) Um casal que pertence ao grupo AB não poderá ter filhos do grupo O.
```

## P6995-Q030
- recorte: `_banco/pendentes/puc_sp/P6995-Q030.png`
- motivos: há texto depois das alternativas (“**14** HISTÓRIA”): conferir se é desta questão

```
Analise a tira de quadrinhos abaixo:

{{img:1}}

Sobre os "tijolinhos" que o leão não consegue fabricar foram feitas três afirmações:

I. Eles são obtidos a partir da ingestão de proteínas de outros animais.

II. As ligações que unem esses tijolinhos começam a ser quebradas no estômago  
do leão, por ação da enzima pepsina.

III. Os tijolinhos que ele não consegue sintetizar são aminoácidos essenciais.

Assinale:
  (A) Se apenas uma das afirmações for correta.
  (B) Se apenas as afirmações I e II forem corretas.
  (C) Se apenas as afirmações I e III forem corretas.
  (D) Se apenas as afirmações II e III forem corretas.
  (E) Se as três afirmações forem corretas.
```

## P6995-Q032
- recorte: `_banco/pendentes/puc_sp/P6995-Q032.png`
- motivos: há texto depois das alternativas (“**15**”): conferir se é desta questão

```
Leia o texto para responder as questões **31** e **32**:

"O apóstolo Paulo era cidadão de Tarso,

uma pequena cidade, muito antiga, que era a capital provincial da Cilícia. Mas Paulo era

aderência a uma religião, cujo templo se

encontrava distante, em Jerusalém. Era um

judeu da diáspora. Numa viagem para

Damasco, Paulo se tornou cristão e, entre os cristãos, apóstolo. Nessa condição, assumiu

Mediterrâneo oriental. Foi a Chipre, à

Panfilia, passou pela Capadócia, pelo centro

da Anatólia, e morou em Éfeso, onde foi confrontado pelos artesãos locais,

escapando apenas pelo medo geral de uma intervenção do poder romano. Muitas vezes

estabeleceu-se com o apoio das comunidades judaicas locais. Morou na

cidade de Felipe, visitou a Macedônia e a

Acaia e, segundo os Atos, passou por

A trajetória do apóstolo Paulo, descrita no texto,  
revela que
  (A) o intercâmbio cultural na Antiguidade era regular e sistemático desde a globalização da filosofia grega e da hegemonia dos valores helenísticos no Oriente extremo.
  (B) os povos da Antiguidade mantinham-se firmemente fechados em suas comunidades, sem que houvesse qualquer tipo de integração ou transformação cultural.
  (C) a força política do cristianismo na Grécia e em Roma garantia a segurança e a ampla possibilidade de circulação de seus adeptos, empenhados na difusão dessa fé religiosa.
  (D) a tolerância religiosa existente na Grécia e na Roma antigas permitia contínuas romarias de todos os seus habitantes por todos os territórios de seus impérios.
  (E) o Império Romano era bastante heterogêneo no seu interior e parte de seus habitantes podia valer-se de suas várias identidades e vínculos pessoais e religiosos.
```

## P6995-Q033
- recorte: `_banco/pendentes/puc_sp/P6995-Q033.png`
- motivos: há texto depois das alternativas (“*quando mal haviam aberto o champanhe e se* *consa”): conferir se é desta questão

```
*"Do século XVI ao XIX o comércio de escravos na* *costa atlântica da África foi negócio entre* *comerciantes europeus e africanos, ou* *representantes dos reis africanos, pois na maioria* *das vezes eram estes os grandes fornecedores de* *escravos para os navios negreiros. As trocas eram* *feitas em alguns pontos da costa, seguindo regras* *estabelecidas principalmente pelas sociedades* *africanas. Os comerciantes europeus agiam* *conforme era determinado nos locais de comércio;* *apesar disso, conseguiam ter alguma influência sobre* *os chefes locais, que passaram a depender cada vez* *mais das mercadorias estrangeiras."*

{{fonte:1}}

Observe a imagem e leia o texto para responder às questões **34** e **35**:

{{img:1}}

{{fonte:2}}

{{fonte:3}}

*"Os efeitos políticos do suicídio de Getúlio Vargas* *(1882-1954), que hoje completa 60 anos, já se* *dissiparam há muito tempo, mas o ato continua a* *reverberar pela singularidade. Num homem tão* *racional e metódico, mesmo os lances da paixão* *foram comedidos pelo cálculo. Psicologia à parte, o* *extraordinário nesse suicídio é seu alcance político —* *num derradeiro passe de mágica o velho* *prestidigitador inverte a maré, derrota os inimigos*  
A partir do texto, pode-se afirmar que a ação europeia na África
  (A) estimulou o comércio de escravos, promovendo alterações culturais e econômicas significativas em sociedades africanas.
  (B) era limitada pelas decisões e pela vontade dos governantes locais, que não aceitavam quaisquer interferências externas.
  (C) aproveitou-se da tradicional prática africana de vender escravos para outras regiões do mundo, o que gerava lucros bastante altos.
  (D) resumia-se ao fornecimento de produtos industrializados, evitando estabelecer outros tipos de relação mercantil com governantes africanos.
  (E) ocorreu dentro de um contexto de ocupação territorial e domínio político, que determinaram a hegemonia europeia no continente.
```

## P6995-Q038
- recorte: `_banco/pendentes/puc_sp/P6995-Q038.png`
- motivos: há texto depois das alternativas (“**19**”): conferir se é desta questão

```
Considerando a dinâmica climática brasileira e a estiagem atual, pode  
ser dito que
  (A) áreas menos suscetíveis a estiagem, como o sul do país, estão vivendo-a com frequência, e logo as mudanças climáticas obrigar-nos- -ão a redesenhar o mapa climático do Brasil.
  (B) as mudanças climáticas criam paradoxos no mapa climático do Brasil, com estiagens fortes nas regiões de climas úmidos e com períodos chuvosos mais longos nas áreas de climas secos.
  (C) o Centro-Oeste brasileiro e os estados de São Paulo e de Minas Gerais, que sempre tiveram seus territórios livres do problema da estiagem, sofrem agora com esse problema em razão do aquecimento global.
  (D) as regiões brasileiras influenciadas por frentes frias têm o clima mais úmido do país e são aquelas que, nesse momento, estão livres das estiagens que afetam algumas zonas metropolitanas e certas bacias hidrográficas.
  (E) as áreas de climas úmidos que estão sob o efeito de situações de estiagem que atingem o país não são áreas que estão em meio a vastas zonas úmidas e sim nas proximidades de áreas e regiões que registram climas mais secos.
```

## P6995-Q040
- recorte: `_banco/pendentes/puc_sp/P6995-Q040.png`
- motivos: há texto depois das alternativas (“**20** LÍNGUA INGLESA”): conferir se é desta questão

```
“Se algum acordo de comércio tinha tudo para dar certo foi aquele firmado entre México, Estados Unidos e Canadá. Sancionado em 1994, o Acordo de Livre Comércio da América do Norte (NAFTA) criou o que era, na época, a maior área de livre-comércio do mundo, com 376 milhões de pessoas e um PIB de quase 9 trilhões de dólares.”

{{fonte:1}}

Tendo em vista essa informação e considerando as questões comerciais da chamada globalização, pode ser dito que
  (A) esse acordo comercial, mesmo considerando as desigualdades entre México e EUA, foi bem sucedido e trouxe novas possibilidades à nação mexicana, algo que no contexto da globalização é praticamente o único caso de sucesso.
  (B) esse pacto abriu o país mais rico do mundo ao México e assim esses países continuaram a sua história compartilhada, agora de forma institucionalizada, mostrando que países pobres se beneficiam com o livre-comércio.
  (C) na era da globalização ocorrem vários pactos comerciais – regionais ou não, que nem sempre foram (e são) bem sucedidos, e vários são vistos como contrários à lógica do livre-comércio, já que privilegiam os países membros dos acordos.
  (D) acordos comerciais regionais, como o citado, fracassaram em razão da condição desigual dos membros, e por isso só se insiste, no mundo globalizado, em acordos e uniões com membros mais homogêneos, como a União Europeia.
  (E) tal como o Nafta, o Mercosul é bem sucedido pelas associação com os EUA formando a ALCA (Área de Livre Comércio das Américas), pois o sucesso está em combinar países de economias de pesos e formas diferentes.
```

## P6997-Q003
- recorte: `_banco/pendentes/puc_sp/P6997-Q003.png`
- motivos: há texto depois das alternativas (“**2** **Racionalidade e tolerância no contexto ped”): conferir se é desta questão

```
{{fonte:1}}

No texto de Hélio Schwartsman, as aspas sinalizam, respectivamente,
  (A) palavra estrangeira e dito popular.
  (B) expressão latina e citação direta de autor.
  (C) palavra em latim e conceito de uma regra social.
  (D) palavra em sentido figurado e provérbio.
```

## P6997-Q007
- recorte: `_banco/pendentes/puc_sp/P6997-Q007.png`
- motivos: há texto depois das alternativas (“**3**”): conferir se é desta questão

```
Os parênteses empregados por Nadja Hermann, de acordo com a ordem em que aparecem do texto, têm a função de
  (A) assinalar o período em que Mill viveu e a fonte de onde foi retirada a citação.
  (B) discriminar a citação e a época em que o filósofo nasceu e morreu.
  (C) discernir quando e onde nasceu Stuart Mill.
  (D) indicar informações irrelevantes para um texto acadêmico.
```

## P6997-Q018
- recorte: `_banco/pendentes/puc_sp/P6997-Q018.png`
- motivos: há texto depois das alternativas (“anthropomorphism happening here. But on the other,”): conferir se é desta questão

```
**Sentimento do Mundo**, obra de Carlos Drummond de Andrade, marcada pela função poética, constrói-se com figuras de linguagem que imprimem ao texto uma fina dimensão estética. Indique, abaixo, a alternativa que contém, no mesmo texto, uma anáfora e uma gradação.
  (A) *Havemos de amanhecer. O mundo* *se tinge com as tintas da antemanhã* *e o sangue que escorre é doce, de tão necessário* *para colorir tuas pálidas faces, aurora.* (A Noite dissolve os homens)
  (B) *E vejo a mão que levanta a colher, enquanto a outra* *sustenta a cabeça*
  (C) *A vontade de amar, que me paralisa o trabalho,* *vem de Itabira, de suas noites brancas, sem* *mulheres e sem horizontes.* *E o hábito de sofrer, que tanto me diverte,* *é doce herança itabirana.* (Confidência do Itabirano)
  (D) *É preciso salvar o país,* *é preciso crer em Deus,* *e vejo o fio oleoso que escorre pelo queixo do menino,* *escorre pela rua, escorre pela cidade (um fio apenas.)* *E não há ninguém mais no mundo a não ser esse* *menino chorando.* (Menino chorando na noite)

*é preciso pagar as dívidas,* *é preci
```

## P6997-Q023
- recorte: `_banco/pendentes/puc_sp/P6997-Q023.png`
- motivos: há texto depois das alternativas (“**7**”): conferir se é desta questão

```
reporting in the Cell Press journal *Current Biology*  
on October 1 show in a study of twins that those  
Assinale a alternativa que mostra três sintomas de insolação differences of opinion are mostly the result of  
mencionados no folheto.  
personal experiences that are unique to each
  (A) peso excessivo, gengivas vermelhas, inquietação individual. In other words, even identical twins don't agree.
  (B) inquietação, salivação excessiva, respiração ofegante
  (C) respiração ofegante, sobrepeso, pelos escuros Escolha a alternativa correta.
  (D) diarreia, vômito, braquicefalia
```

## P6997-Q026
- recorte: `_banco/pendentes/puc_sp/P6997-Q026.png`
- motivos: há texto depois das alternativas (“**8**”): conferir se é desta questão

```
**Leia o texto a seguir e responda às questões 25 e 26**

**Ackman-Backed Harvard Grads Make**  
**Aiding the Poor a New Business**  
Disponível em: www.bloomberg.com/news/articles/2015-09-  
21/ackman-backed-harvard-grads-make-aiding-the-poor-a-new-business. Acessado em 30/09/2015. Reorganizado e adaptado  
para fins educacionais.

Sangwon Yoon

Michael Faye and Paul Niehaus spent summers as  
Harvard graduate students trying to give cash to the  
poor in the villages of Kenya. The villagers were  
perplexed; development experts thought the two had lost their minds. People who live on less than a dollar a day, the experts said, were sure to spend the money on  
cigarettes and alcohol.

{{img:1}}

Photographer: Thomas Campean/Anadolu Agency/

distribute goods and food. Those in extreme need take the cash and use it wisely. Giving a year's income of $1,000 to Kenyans who live on about 60 cents a day via mobile banking system M-Pesa, showed a 34 percent increase in earnings and a 52 percent rise in assets. Beneficiaries invested the cash, buying livestock and land for longer-term returns.

Heavyweight investors such as Mr Ackman, from Ackman's Pershing Square Foundation, have decided to back the former grads' project, transforming it into a new business.

O texto menciona que
  (A) os moradores dos vilarejos pobres do Quênia ficavam perplexos por ver estudantes de Harvard passar seus verões entre eles.
  (B) especialistas em desenvolvimento apoiaram o projeto incondicionalmente, desde o princípio.
  (C) o Sr. Ackman aconselhou os moradores a investir em criação de animais e compra de terras.
  (D) os resultados do projeto surpreenderam os organismos de ajuda internacional.
```

## P6997-Q031
- recorte: `_banco/pendentes/puc_sp/P6997-Q031.png`
- motivos: há texto depois das alternativas (“**10**”): conferir se é desta questão

```
**Leia o texto abaixo para responder às questões**

**30 e 31.**

*“Entre todos os moradores e povoadores uns fazem*  
*engenhos de açúcar porque são poderosos para*  
*isso, outros canaviais, outros algodoais, outros*  
*mantimentos, que é a principal e mais necessária*  
*cousa para a terra, outros usam de pescar, que*  
*também é muito necessário para a terra, outros*  
*usam de navios que andam buscando mantimentos*  
*e tratando pela terra conforme ao regimento que*  
*tenho posto, outros são mestres de engenhos,*  
*outros mestres de açúcares, carpinteiros, ferreiros,*  
*oleiros e oficiais de fôrmas e sinos para os*  
*açúcares e outros oficiais que ando trabalhando e*  
*gastando o meu por adquirir para a terra, e os*  
*mando buscar em Portugal, na Galiza e nas*  
*Canárias às minhas custas, além de alguns que os*  
*que vêm fazer os engenhos trazem, e aqui moram e* *povoam, uns solteiros e outros casados, e outros*  
*que cada dia caso e trabalho por casar na terra.”*

Gonsalves de Mello e Albuquerque. *Cartas de Duarte* *Coelho a El Rei*. Recife: Fundação Joaquim Nabuco, 1997,

p. 114.

As observações do donatário de Pernambuco sobre  
suas atividades à frente da Capitania expõem a
  (A) exclusividade da produção açucareira e a inexistência de outras atividades produtivas no Brasil colonial.
  (B) destinação externa de toda a produção agrícola da colônia e a necessidade de importação de alimentos para abastecer a população que vivia na colônia.
  (C) centralidade da produção açucareira e o esforço de obtenção de mão de obra qualificada e de articulação da empresa agrícola com outros setores da economia.
  (D) carência de mercado interno para os produtos agrícolas e a necessidade de rigoroso controle sobre os escravos.
```

## P6997-Q036
- recorte: `_banco/pendentes/puc_sp/P6997-Q036.png`
- motivos: há texto depois das alternativas (“**11** {{img:1}}”): conferir se é desta questão

```
*“Desde a promulgação da constituição de 1988, o sistema partidário e o legislativo constituíram as principais vias* *pelas quais as demandas da população foram canalizadas para o sistema político. As mudanças socioeconômicas* *desde então promovidas podem ser insuficientes, mas não são poucas. E foram alcançadas por meio do voto e de* *sua representação no executivo e no legislativo.”*

{{fonte:1}}

A partir do texto, pode-se afirmar que, após o fim do regime militar brasileiro (1964-1985),
  (A) o processo de redemocratização fracassou, ao não realizar mudanças profundas na composição e na atuação dos partidos políticos brasileiros.
  (B) o aparato político partidário e parlamentar brasileiro, apesar de suas limitações, contribuiu para o aprimoramento da ordem democrática.
  (C) os projetos de democratização e de reforma social foram bem sucedidos graças aos eficazes mecanismos brasileiros de representação política.
  (D) os avanços sociais e políticos, ocorridos no país, foram mínimos e não provocaram alteração significativa no cotidiano da maioria dos brasileiros.
```

## P6997-Q038
- recorte: `_banco/pendentes/puc_sp/P6997-Q038.png`
- motivos: há texto depois das alternativas (“**12**”): conferir se é desta questão

```
Sobre a origem da divisão "Norte/Sul" do mundo:

É em 1980 que nasce o par Norte/Sul, numa publicação do Banco Mundial (presidido por Willy Brandt) da Comissão Independente sobre os problemas de desenvolvimento internacional, intitulado *Norte-Sul: um programa de sobrevivência.* Em seguida o termo se torna corrente e é utilizado tanto no domínio público quanto nos materiais escolares.

(Transcrição de palestra de Christian Grataloup. Vida e morte do par Norte/Sul, In: Les Cafés Géographiques, 30/09/2015,

http://cafe-geo.net/, acesso 25/10/2015)

A expressão Norte/Sul, de largo uso atualmente, tem uma história que revela um aspecto das relações internacionais. A esse respeito, pode ser afirmado que
  (A) ela substitui a divisão do mundo entre países desenvolvidos e subdesenvolvidos, isso porque houve uma queda grande da desigualdade entre os países do mundo.
  (B) essa divisão é apenas uma frase de efeito, pois ao pretender distinguir os países ricos dos pobres, comete uma confusão, pois vários dos países ricos do mundo estão no Sul.
  (C) como expressão da moda, tem o mesmo significado que a oposição entre Primeiro, Segundo e Terceiro Mundo, e entre países desenvolvidos e países subdesenvolvidos.
  (D) foram as desigualdades existentes na escala mundial, entre os países, que deram origem à distinção entre Norte/Sul.
```

## P6997-Q042
- recorte: `_banco/pendentes/puc_sp/P6997-Q042.png`
- motivos: há texto depois das alternativas (“**13** Veja o mapa. Ele será a base para as respos”): conferir se é desta questão

```
"O tempo vem desgastando lentamente a paisagem das terras planas do interior de Minas Gerais e São Paulo. O planalto que abriga a bacia do São Francisco, rio que nasce no sudoeste de Minas Gerais e corre em direção ao nordeste até Pernambuco, está paulatinamente encolhendo pelo recuo das escarpas que formam sua borda. No último 1,3 milhão de anos, esse planalto perdeu área para uma região vizinha situada a altitudes menores, onde se assenta a bacia do rio Doce."

(Salvador Nogueira. A dança das bacias. São Paulo: Pesquisa

Fapesp, Janeiro de 2013. p. 51)

A transformação notada pode ser explicada como resultante
  (A) do movimento de oscilação da placa tectônica sul-americana, que na escala de tempo da natureza sofre eventuais soerguimentos.
  (B) de um processo erosivo acelerado produzido pelo aumento do volume das águas da bacia do Rio S. Francisco, em consequência de mudanças climáticas na região.
  (C) de um processo de erosão ou denudação muito lento ou, melhor dizendo, dentro de uma temporalidade que é a da natureza, cuja escala torna o tempo humano irrisório.
  (D) do desmatamento realizado pelo ser humano nos vales da bacia do Rio S. Francisco que facilitou a aceleração do processo de denudação. QUESTÃO 41 Desde os anos 1970 está em xeque o modo como as sociedades modernas se relacionam com a natureza. As intervenções humanas estariam produzindo verdadeiras c
```

## P6997-Q044
- recorte: `_banco/pendentes/puc_sp/P6997-Q044.png`
- motivos: há texto depois das alternativas (“**14** {{img:1}}”): conferir se é desta questão

```
Agora, considerando as condições socioeconômicas e suas relações com o investimento em educação, é adequado dizer que
  (A) o mapa nos indica uma nítida relação entre o crescimento econômico dos chamados países emergentes e o investimento em educação.
  (B) nem todos os países que aparecem com os percentuais mais elevados de investimentos são desenvolvidos, aliás, alguns são tidos como subdesenvolvidos.
  (C) o continente com os maiores Índices de Desenvolvimento Humano (IDH) é aquele no qual a totalidade dos países tem os maiores percentuais do PIB de investimentos.
  (D) o mapa mostra o esperado, uma relação bem clara entre a falta de investimentos em educação e os baixos níveis de desenvolvimento.
```

## P6997-Q054
- recorte: `_banco/pendentes/puc_sp/P6997-Q054.png`
- motivos: há texto depois das alternativas (“**17** {{img:1}}”): conferir se é desta questão

```
Para abastecer seu estoque, um comerciante comprou um lote de camisetas ao custo de 16 reais a unidade. Sabe-se que em um mês, no qual vendeu (40 – x) unidades dessas camisetas ao preço unitário de x reais, o seu lucro foi máximo. Assim sendo, pela venda de tais camisetas nesse mês, o percentual de aumento repassado aos clientes, calculado sobre o preço unitário que o comerciante pagou na compra do lote, foi de:
  (A) 80%
  (B) 75%
  (C) 60%
  (D) 45%
```

## P6997-Q060
- recorte: `_banco/pendentes/puc_sp/P6997-Q060.png`
- motivos: há texto depois das alternativas (“π e o sentido da corrente na espira deve ser anti-”): conferir se é desta questão

```
A figura representa dois fios condutores retilíneos e muito compridos, paralelos e percorridos por correntes

elétricas de mesma intensidade (i<sub>F</sub>), porém, de sentidos contrários. Entre os fios há uma espira circular de raio

R percorrida por uma corrente elétrica de intensidade (i<sub>E</sub>). Determine a razão \(\frac{i_{F}}{i_{E}}\) e o sentido da corrente

elétrica na espira circular para que o campo de indução magnética resultante no centro da espira seja nulo.

Os fios condutores e a espira circular estão situados no

mesmo plano.

π
  (A) e o sentido da corrente na espira deve ser anti-horário.

π
  (B) e o sentido da corrente na espira deve ser horário.

{{img:1}}
  (C) 1,5
  (D) 1,5 π e o sentido da corrente na espira deve ser horário.
```

## P6997-Q066
- recorte: `_banco/pendentes/puc_sp/P6997-Q066.png`
- motivos: há texto depois das alternativas (“**21**”): conferir se é desta questão

```
Abaixo encontram-se descrições feitas por um estudante a respeito de dois artrópodes:

I. Tem um par de antenas, três pares de pernas e possui dois pares de asas;

II. Tem corpo dividido em cefalotórax e abdome, não tem antenas e possui quatro pares de pernas.

Em relação às categorias taxonômicas, os animais indicados por I e II pertencem
  (A) ao mesmo filo e à mesma classe.
  (B) ao mesmo filo, porém a diferentes classes.
  (C) à mesma ordem e à mesma classe.
  (D) à mesma ordem, porém, a diferentes classes.
```

## P6997-Q068
- recorte: `_banco/pendentes/puc_sp/P6997-Q068.png`
- motivos: há texto depois das alternativas (“**22**”): conferir se é desta questão

```
Considere os seguintes tipos de relações ecológicas interespecíficas:

I. Parasitismo

II. Inquilinismo

III. Mutualismo

IV. Comensalismo

As relações nas quais os indivíduos de uma espécie são beneficiados, enquanto da outra espécie não são beneficiados nem prejudicados, são as indicadas por **APENAS**
  (A) I e II.
  (B) II e III
  (C) II e IV
  (D) II, III e IV
```

## P6997-Q070
- recorte: `_banco/pendentes/puc_sp/P6997-Q070.png`
- motivos: há texto depois das alternativas (“**23**”): conferir se é desta questão

```
Analise a tira de quadrinhos:

{{img:1}}

Os pintinhos nascem molhados, devido principalmente ao material proveniente
  (A) do âmnio, que armazena excretas nitrogenados do embrião, e do alantoide, que previne dessecação e amortece choques mecânicos.
  (B) do âmnio, que previne dessecação do embrião e amortece choques mecânicos, e do alantoide, que armazena excretas nitrogenados.
  (C) do âmnio, que previne a dessecação do embrião, e do grande número de vilosidades coriônicas ricas em vasos sanguíneos.
  (D) do alantoide, que armazena excretas nitrogenados do embrião, e do grande número de vilosidades coriônicas ricas em vasos sanguíneos.
```

## P6997-Q072
- recorte: `_banco/pendentes/puc_sp/P6997-Q072.png`
- motivos: há texto depois das alternativas (“**24** {{img:1}}”): conferir se é desta questão

```
Uma determinada espécie do grupo das traqueófitas (plantas vasculares) tem grande área foliar, garantindo a absorção de energia luminosa para realizar com sucesso o processo de fotossíntese. Nesse processo, além da luz, há utilização de
  (A) gás carbônico e água, e produção de substâncias orgânicas, que são transportadas da folha para o caule e para a raiz pelo floema.
  (B) oxigênio e água, e produção de substâncias orgânicas, que são transportadas da folha para o caule e para a raiz pelo floema.
  (C) gás carbônico e água, e produção de substâncias orgânicas, que são transportadas da folha para o caule e para a raiz pelo xilema.
  (D) oxigênio e água, e produção de substâncias orgânicas, que são transportadas da folha para o caule e para a raiz pelo xilema.
```

## P6997-Q078
- recorte: `_banco/pendentes/puc_sp/P6997-Q078.png`
- motivos: há texto depois das alternativas (“**27**”): conferir se é desta questão

```
O eugenol e o anetol são substâncias aromáticas presentes em óleos essenciais, com aplicações nas indústrias de cosméticos e farmacêutica. O eugenol está presente principalmente nos óleos de cravo, canela e sassafrás, já o anetol é encontrado nos óleos essenciais de anis e anis estrelado.

{{img:1}}

Sobre esses compostos foram feitas as seguintes afirmações.  
I. Ambos apresentam isomeria geométrica.

II. O eugenol apresenta funções fenol e éter, enquanto que o anetol apresenta função éter.

III. A fórmula molecular do eugenol é C<sub>10</sub>H<sub>12</sub>O<sub>2</sub>, enquanto que o anetol apresenta fórmula molecular C<sub>10</sub>H<sub>12</sub>O. IV. O anetol apresenta temperatura de ebulição maior do que o eugenol. Estão corretas **APENAS** as afirmações:
  (A) I e II.
  (B) I e IV.
  (C) II e III.
  (D) III e IV.
```
