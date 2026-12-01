# Mutirão unisa — figura (12 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unisa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7459-Q040
- recorte: `_banco/pendentes/unisa/P7459-Q040.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Em 2023, estimou-se que cerca de ”): conferir se é desta questão

```
O termistor é um componente eletrônico cuja resistência elétrica varia de acordo com a temperatura a que é submetido. A figura 1 mostra a curva que indica a variação da resistência, em função da temperatura, do termistor que se encontra no trecho do circuito elétrico representado na figura 2.

{{img:1}}

{{img:2}}

A temperatura a que esse termistor está submetido é de
  (A) 20 ºC.
  (B) 40 ºC.
  (C) 10 ºC.
  (D) 0 ºC.
  (E) - 10 ºC.
```

## P7461-Q020
- recorte: `_banco/pendentes/unisa/P7461-Q020.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Darci escreveu um programa de computador, em linguagem natural, com o objetivo de ordenar três nomes em ordem alfabética. Seu programa usa uma função chamada TrocaNomes(primeiroNome, segundoNome), que verifica se os nomes armazenados nas variáveis *primeiroNome* (primeiro parâmetro da função) e *segundoNome* (segundo parâmetro da função) estão, respectivamente, em ordem alfabética; e, caso os nomes não estejam em ordem alfabética, a função inverte os valores armazenados nessas variáveis. Por exemplo, suponha que os nomes armazenados nas variáveis *nome3* e *nome2* sejam, respectivamente, Tiago e Rosa; como esses nomes, nessa ordem, não estão em ordem alfabética, após a execução da função TrocaNomes(nome3, nome2), os valores armazenados nas variáveis *nome3* e *nome2* passarão a ser, respectivamente, Rosa e Tiago. Caso os nomes armazenados nas variáveis sejam iguais ou estejam em ordem alfabética, nenhuma alteração é feita.

O programa escrito por Darci foi:

{{img:1}}

Esse programa contém um erro em sua lógica de programação e, por isso, após sua execução, não ordenou os três nomes em ordem alfabética e imprimiu na tela, respectivamente:
  (A) Teano – Empedocles – Lilavati.
  (B) Empedocles – Teano – Lilavati.
  (C) Lilavati – Empedocles – Teano.
  (D) Lilavati – Teano – Empedocles.
  (E) Teano – Lilavati – Empedocles.
```

## P7461-Q024
- recorte: `_banco/pendentes/unisa/P7461-Q024.png`
- motivos: texto curto solto junto da imagem (“(www.grupochiru.com.)”): pode ser rótulo da figura — conferir

```
Analise a charge que trata da reação do consumidor à variação de bandeira tarifária e do seu impacto no valor da conta de energia elétrica.

{{img:1}}

(www.grupochiru.com.)

Nesse contexto, a crítica da charge e conhecimentos sobre o sistema elétrico brasileiro indicam que a mudança de bandeira tarifária do verde para o vermelho ocorre em razão do acionamento temporário
  (A) das usinas de biomassa, que queimam uma menor quantidade de bagaço de cana-de-açúcar devido ao fim da safra na região Sudeste.
  (B) das usinas nucleares, que produzem energia com alto custo devido ao pagamento de royalties pelo uso dessa fonte energética.
  (C) dos parques eólicos, que possuem funcionamento irregular devido à variação dos ventos contra-alísios.
  (D) das centrais nucleares, que possuem infraestrutura precária para transmitir a energia gerada aos consumidores dos grandes centros urbanos.
  (E) das termoelétricas, que queimam carvão e petróleo para produzir energia com valor atrelado ao preço dessas commodities.
```

## P7461-Q025
- recorte: `_banco/pendentes/unisa/P7461-Q025.png`
- motivos: texto curto solto junto da imagem (“(https://mappa.ag)”): pode ser rótulo da figura — conferir

```
Examine a representação cartográfica que aborda aspectos geográficos de uma região do Brasil.

{{img:1}}

(https://mappa.ag)

O exame da representação cartográfica indica que se trata de um mapa
  (A) qualitativo.
  (B) quantitativo.
  (C) de anamorfose.
  (D) hipsométrico.
  (E) de dispersão.
```

## P7461-Q040
- recorte: `_banco/pendentes/unisa/P7461-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A desigualdade social é um proces”): conferir se é desta questão

```
Um lustre é composto por 25 lâmpadas idênticas de potência 25,4 W cada uma que funcionam sob diferença de potencial de 127 V, todas associadas em paralelo. Considerando que esse lustre esteja ligado corretamente, a corrente elétrica total que nele se estabelece, quando todas as lâmpadas estão acesas, é de
  (A) 6,5 A.
  (B) 5,0 A.
  (C) 1,5 A.
  (D) 2,0 A.
  (E) 3,5 A.
```

## P7467-Q027
- recorte: `_banco/pendentes/unisa/P7467-Q027.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Analise a tabela que registra a produção de ouro em Minas Gerais (1601-1800).

{{img:1}}

{{fonte:1}}

Tendo em vista a realidade da região durante a colonização, a tabela registra a
  (A) degradação da produção de ouro motivada pela escassez de mão de obra.
  (B) evolução crescente da produção de ouro na região de Minas Gerais.
  (C) catástrofe da intervenção metropolitana na atividade de produção aurífera.
  (D) queda na produção de ouro em virtude da redução da capacidade das minas.
  (E) redução da produção aurífera desde o aumento dos impostos portugueses.
```

## P7467-Q028
- recorte: `_banco/pendentes/unisa/P7467-Q028.png`
- motivos: texto curto solto junto da imagem (“(https://blogs.dickinson.edu)”): pode ser rótulo da figura — conferir

```
Analise a imagem publicada em um periódico da cidade de Baltimore, nos Estados Unidos da América, em fevereiro de 1923, que mostra a luta entre a civilização americana, representada por uma mulher, e o ódio racial, representado pela figura em primeiro plano. Essa luta é assistida por um indivíduo que diz: “Bom trabalho, garoto!!! Despedace-a!”.

{{img:1}}

(https://blogs.dickinson.edu)

A imagem foi assim composta com o intuito de ressaltar
  (A) a crítica à violência da exploração socioeconômica do sistema capitalista.
  (B) as diferenças econômicas entre os grupos étnicos dos Estados Unidos da América.
  (C) a animalização da população negra para justificar leis de segregação racial.
  (D) a feminilização dos Estados Unidos da América para mostrar a força do país.
  (E) a diversidade cultural como princípio fundamental da democracia estadunidense.
```

## P7467-Q040
- recorte: `_banco/pendentes/unisa/P7467-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A agricultura familiar ocupa um p”): conferir se é desta questão

```
A eletroestimulação muscular (EMS) é uma técnica terapêutica que envolve o uso de impulsos elétricos para estimular contrações nos músculos. Essa tecnologia pode ser empregada em várias áreas da saúde, incluindo reabilitação muscular, tratamento de dores e aumento da performance atlética.

{{img:1}}

{{fonte:1}}

Considere que os eletrodos do aparelho de EMS são submetidos a uma tensão de 50 V, produzindo uma corrente elétrica no músculo do paciente de 20 mA. A resistência elétrica equivalente desse circuito elétrico é de
  (A) 1 000 Ω.
  (B) 1 500 Ω.
  (C) 2 000 Ω.
  (D) 3 000 Ω.
  (E) 2 500 Ω.
```

## P7470-Q034
- recorte: `_banco/pendentes/unisa/P7470-Q034.png`
- motivos: texto curto solto junto da imagem (“(www.graciousquotes.com)”): pode ser rótulo da figura — conferir

```
tary satisfaction and reflects a deeper emotional connection to the work. The second is commitment to the organization. Loving your job involves feeling attached to the organization you work for, believing that its problems are your problems and finding meaning in your role within it. The third is connection with others at work. This does not mean oversharing or confusing professional boundaries. Rather, it reflects feeling emotionally connected to the people or community at work. This sense of trust and belonging makes work feel personally significant.

Employees who love their jobs often feel a strong sense of responsibility for their work and their organization. In supportive environments, this can be a strength; in unsupportive ones, it may make it harder to step back, set limits or recognize when demands have become unreasonable. In other words, love of the job may increase employees’ exposure to the effects of poor management.

Love cannot be manufactured, demanded or treated as a performance metric. It also cannot be substituted for effective management practices. Supporting love of the job means creating conditions where enjoyment, commitment, and connection can develop organically through meaningful work, supportive leadership and healthy job design. Love of the job does not replace good management; it depends on it.

{{fonte:1}}

Leia a citação de Steve Jobs.

{{img:1}}

(www.graciousquotes.com)

O trecho do texto que mais se aproxima da ideia expressa na citação é:
  (A) “Love cannot be manufactured, demanded or treated as a performance metric” (4<sup>o</sup> parágrafo).
  (B) “Employees who love their jobs often feel a strong sense of responsibility for their work and their organization” (3<sup>o</sup> parágrafo).
  (C) “People who love their jobs genuinely enjoy what they do and feel energized by their work” (2<sup>o</sup> parágrafo).
  (D) “The language of love has become increasingly common in contemporary discussions of work” (1<sup>o</sup> parágrafo).
  (E) “Loving your job involves feeling attached to the organization you work for” (2<sup>o</sup> parágrafo).
```

## P7470-Q036
- recorte: `_banco/pendentes/unisa/P7470-Q036.png`
- motivos: texto curto solto junto da imagem (“(www.olympics.com)”): pode ser rótulo da figura — conferir

```
O bobsled é um esporte em que quatro atletas descem uma pista de gelo em um trenó de quatro lugares. No início da descida, os quatro atletas precisam correr enquanto empurram o trenó para que ele atinja a maior velocidade possível.

{{img:1}}

(www.olympics.com)

O gráfico representa a força total F, medida em Newtons, exercida pelos quatro atletas sobre o trenó enquanto eles percorrem a distância x, em metros.

{{img:2}}

Supondo que a direção da força total F aplicada ao trenó seja sempre paralela à direção do deslocamento x, o trabalho realizado pela força total F sobre o trenó durante o deslocamento de 50 m é igual a
  (A) 8 000 J.
  (B) 7 000 J.
  (C) 6 000 J.
  (D) 9 000 J.
  (E) 10 000 J.
```

## P7470-Q040
- recorte: `_banco/pendentes/unisa/P7470-Q040.png`
- motivos: figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; palavra dividida no fim da linha com hífen incerto — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A terapia é um processo de tratam”): conferir se é desta questão

```
A hemoglobina é uma molécula presente nos glóbulos vermelhos do sangue que é responsável pelo transporte do oxigênio entre os pulmões e as células dos animais. Uma característica importante dessa molécula é que ela é carregada com uma carga elétrica negativa sendo, portanto, suscetível a forças elétricas. Considere que, em determinado momento, uma molécula de hemoglobina está posicionada em um ponto equidistante de dois outros objetos carregados com mesma intensidade de carga, mas de sinais opostos, como mostra a figura.

{{img:1}}

Nesse momento, o vetor que representa a direção e o sentido da força elétrica resultante na hemoglobina devido à interação com as duas cargas elétricas é:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7475-Q022
- recorte: `_banco/pendentes/unisa/P7475-Q022.png`
- motivos: texto curto solto junto da imagem (“(www.azolifesciences.com)”): pode ser rótulo da figura — conferir

```
Analise a imagem que apresenta uma área agrícola onde a remoção da cobertura vegetal para o plantio favoreceu o processo erosivo do solo.

{{img:1}}

(www.azolifesciences.com)

A continuidade desse processo erosivo tem como consequências
  (A) a deposição de partículas no solo e o aumento da fertilidade das áreas que sofreram erosão.
  (B) a concentração do escoamento superficial e a diminuição da lixiviação.
  (C) a remoção progressiva do solo e o assoreamento de cursos d’água.
  (D) a formação de terraços e o aumento da estabilidade nas áreas que sofreram erosão.
  (E) a redução da laterização e a desintegração da rocha matriz.
```
