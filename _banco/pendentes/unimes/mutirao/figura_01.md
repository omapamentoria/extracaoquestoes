# Mutirão unimes — figura (15 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7284-Q017
- recorte: `_banco/pendentes/unimes/P7284-Q017.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Uma instituição de caridade ficou responsável por três quiosques na praça de alimentação de um evento. Cada quiosque vendia um determinado produto, com seu preço e lucro detalhados a seguir:

{{img:1}}

Considerando os três quiosques, a instituição obteve um lucro de R$ 10.200,00 no primeiro final de semana do evento.

Sabendo que o quiosque 1 vendeu 800 unidades a mais que o quiosque 2 e que o quiosque 3 vendeu 750 unidades de brigadeiro, o número de unidades de sanduíches vendidos no quiosque 1, nesse primeiro final de semana, foi igual a
  (A) 750.
  (B) 1 500.
  (C) 1 200.
  (D) 1 800.
  (E) 600.
```

## P7288-Q015
- recorte: `_banco/pendentes/unimes/P7288-Q015.png`
- motivos: texto curto solto junto da imagem (“Considere a matriz”): pode ser rótulo da figura — conferir

```
{{img:1}}

Considere a matriz

, cuja lei de formação é dada por m<sub>ij</sub> = a ⋅ i<sup>2</sup> + b ⋅ i + j. Dessa forma, o valor de z é igual a
  (A) 8.
  (B) 7.
  (C) 9.
  (D) 10.
  (E) 6.
```

## P7288-Q024
- recorte: `_banco/pendentes/unimes/P7288-Q024.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Uma fonte energética possuía participação praticamente nula no total de geração de energia no mundo em 1980. Em 2015, essa fonte já representava 3,5% desse total. A tabela apresenta dados sobre a utilização dessa fonte energética em determinados países.

{{img:1}}

{{fonte:1}}

A fonte de energia em questão é
  (A) a solar.
  (B) o gás natural.
  (C) a eólica.
  (D) o diesel.
  (E) a biomassa.
```

## P7288-Q040
- recorte: `_banco/pendentes/unimes/P7288-Q040.png`
- motivos: figura na pág. 17 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** No Brasil, é possível encontrar v”): conferir se é desta questão

```
Uma pequena esfera de plástico isolante, de massa m = 4 g, é suspensa por um fio ideal também isolante e está imersa em um campo elétrico uniforme E = 5 × 10<sup>3</sup> N/C, como mostra a figura.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Considerando que a aceleração da gravidade no local é g = 10 m/s<sup>2</sup>, que a esfera estará em equilíbrio quando o fio fizer um ângulo de 14<sup>º</sup> com a vertical e usando tg 14<sup>º</sup> = 0,25, é correto afirmar que a carga elétrica em excesso na esfera é de
  (A) 5 × 10**<sup>–</sup>**<sup>3</sup> C.
  (B) 2 × 10**<sup>–</sup>**<sup>3</sup> C.
  (C) 5 × 10**<sup>–</sup>**<sup>6</sup> C.
  (D) 2 × 10**<sup>–</sup>**<sup>6</sup> C.
  (E) 4 × 10**<sup>–</sup>**<sup>6</sup> C. **redação**
```

## P7292-Q013
- recorte: `_banco/pendentes/unimes/P7292-Q013.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
A tabela mostra a distribuição dos desfechos clínicos entre os grupos de classificação de risco para os pacientes que deram entrada no pronto-socorro de certa cidade, em um determinado dia.

{{img:1}}

Durante uma auditoria, ao se escolher aleatoriamente um caso oriundo do grupo “pouco ou não urgente” para análise, a probabilidade de o caso selecionado ser de um paciente que recebeu alta ou foi transferido é de, aproximadamente,
  (A) 90%.
  (B) 79%.
  (C) 69%.
  (D) 15%.
  (E) 12%.
```

## P7292-Q022
- recorte: `_banco/pendentes/unimes/P7292-Q022.png`
- motivos: texto curto solto junto da imagem (“(www.facebook.com/cerradoemquadrinhos)”): pode ser rótulo da figura — conferir

```
Analise o quadrinho de Evandro Alves.

{{img:1}}

(www.facebook.com/cerradoemquadrinhos)

Considerando aspectos da agricultura brasileira e a análise do quadrinho, conclui-se que uma característica da ocupação econômica do cerrado brasileiro é a
  (A) ampliação de investimentos agrícolas por países africanos.
  (B) predominância de técnicas tradicionais de manejo agropecuário.
  (C) retração da biodiversidade relacionada à adoção de espécies exóticas.
  (D) ausência de monoculturas com investimento de capital nacional.
  (E) instalação de fábricas japonesas de maquinários agrícolas.
```

## P7292-Q023
- recorte: `_banco/pendentes/unimes/P7292-Q023.png`
- motivos: texto curto solto junto da imagem (“Altimetria do Brasil”): pode ser rótulo da figura — conferir

```
Altimetria do Brasil

{{img:1}}

{{fonte:1}}

No relevo brasileiro predominam altitudes inferiores a 1 000 m. A baixa altitude média do país é explicada, entre outros motivos, pela
  (A) predominância de planaltos com subsidência.
  (B) ocorrência restrita de dobramentos modernos.
  (C) preponderância de rochas metamórficas.
  (D) localização territorial em borda de placa tectônica.
  (E) erosão de formações litológicas antigas.
```

## P7292-Q037
- recorte: `_banco/pendentes/unimes/P7292-Q037.png`
- motivos: texto curto solto junto da imagem (“(www.realezafurgoes.com.br)”): pode ser rótulo da figura — conferir

```
Um caminhão possui uma plataforma elevatória para auxiliar na colocação da carga no interior do baú.

{{img:1}}

(www.realezafurgoes.com.br)

Em uma entrega, a plataforma ergueu do chão 230 kg de objetos, seus próprios 100 kg e ainda o ajudante de entregas, de 70 kg. Decorridos 30 s, toda a carga encontrava-se a 1,2 m do chão, pronta para entrar no baú.

Admitindo-se a aceleração da gravidade 10 m/s<sup>2</sup> e desconsiderando-se perdas por aquecimento, a potência empregada pelo motor da plataforma tem valor de
  (A) 160 W.
  (B) 200 W.
  (C) 240 W.
  (D) 360 W.
  (E) 120 W.
```

## P7299-Q015
- recorte: `_banco/pendentes/unimes/P7299-Q015.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

(B) 1,4.

(C) 1,8.

(D) 1,2.

(E) 1,6.

```

## P7299-Q017
- recorte: `_banco/pendentes/unimes/P7299-Q017.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Os recipientes A e B têm formato de cone circular reto e medidas da altura (h) e raio da base (R) invertidos, conforme mostram as figuras, sendo que, inicialmente, o recipiente A está completamente cheio e o recipiente B completamente vazio.

{{img:1}}

*fora de escala*

Sabe-se que h = 8 cm e R = 7 cm. Se despejarmos todo o conteúdo líquido do recipiente A no recipiente B, o nível deste líquido irá atingir a altura indicada por x na figura, que é igual a
  (A) 3,50 cm.
  (B) 3,00 cm.
  (C) 2,50 cm.
  (D) 3,25 cm.
  (E) 2,75 cm.
```

## P7299-Q040
- recorte: `_banco/pendentes/unimes/P7299-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Conveniência, senso de comunidade”): conferir se é desta questão

```
Segundo uma empresa fabricante de automóveis elétricos, uma das vantagens de utilizar baterias de 800 V é o tempo para recarregá-las. Se o carregador aplicar uma diferença de potencial de 800 volts e uma corrente elétrica de intensidade 300 ampères, as baterias podem ser carregadas em até 80% da sua carga total em 20 minutos.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

Considerando-se que toda energia fornecida por esse carregador é armazenada pelas baterias, nesses 20 minutos elas armazenam uma quantidade de energia igual a
  (A) 180 kWh.
  (B) 120 kWh.
  (C) 48 kWh.
  (D) 80 kWh.
  (E) 220 kWh. **redação**
```

## P7303-Q040
- recorte: `_banco/pendentes/unimes/P7303-Q040.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A meritocracia pode ser compreend”): conferir se é desta questão

```
No gráfico estão representados os valores da intensidade da corrente elétrica que percorre certo tipo de LED em função da diferença de potencial corretamente aplicada entre seus terminais.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

{{fonte:5}}

Ao se associarem três desses LEDs em série e ligá-los corretamente a uma bateria ideal de força eletromotriz igual a 6,0 V, essa bateria é percorrida por uma corrente elétrica de intensidade igual a
  (A) 60 mA.
  (B) 6,7 mA.
  (C) 12 mA.
  (D) 120 mA.
  (E) 20 mA. **rEDaÇÃo**
```

## P7312-Q001
- recorte: `_banco/pendentes/unimes/P7312-Q001.png`
- motivos: texto curto solto junto da imagem (“(Fernando Gonsales. www.niquel.com.br)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(Fernando Gonsales. www.niquel.com.br)

No último quadrinho, o efeito cômico realiza-se, sobretudo,
  (A) pelo sentido metafórico da palavra “livro”.
  (B) pela oralidade da fala da personagem.
  (C) pelo sentido ambíguo do verbo “prender”.
  (D) pelo sentido irônico na referência ao “leitor”.
  (E) pelo pessimismo contido na fala da personagem.
```

## P7312-Q040
- recorte: `_banco/pendentes/unimes/P7312-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** As crianças brasileiras acessam a”): conferir se é desta questão

```
O maior parque de energia fotovoltaica da América Latina, o Parque Fotovoltaico de Coya, representa a busca do Chile pela descarbonização de sua energia, baseando-se no uso de baterias de lítio para armazenamento de energia solar.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

{{fonte:4}}

{{fonte:5}}

O parque terá capacidade de armazenamento de 638 MWh e contará com uma grande quantidade de placas fotovoltaicas, somando uma potência instalada de 139 MW. Iniciando o processo de carga a partir das baterias completamente descarregadas, tendo garantida a plena incidência de raios solares e impedido o consumo da energia que está sendo armazenada, a capacidade máxima de armazenamento será atingida em um tempo aproximado de
  (A) 3 horas.
  (B) 7 horas.
  (C) 5 horas.
  (D) 1 hora.
  (E) 9 horas. **rEDaÇÃo**
```

## P7316-Q010
- recorte: `_banco/pendentes/unimes/P7316-Q010.png`
- motivos: texto curto solto junto da imagem (“(https://guiaecologico.wordpress.com)”): pode ser rótulo da figura — conferir

```
Leia a tirinha de Armandinho, personagem de Alexandre Beck.

{{img:1}}

(https://guiaecologico.wordpress.com)

Depreende-se da fala da criança no último quadrinho:
  (A) um alerta sobre a necessidade de ações contínuas de preservação ambiental.
  (B) a descrença de que os homens destroem a natureza de forma intencional.
  (C) a esperança de que os problemas ambientais se resolvam sem a ação do homem.
  (D) uma reclamação por aprender demais sobre preservar o meio ambiente.
  (E) o conformismo diante da destruição inevitável do meio ambiente.
```
