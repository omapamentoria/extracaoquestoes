# Mutirão ufgd — figura (6 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8733-Q058
- recorte: `_banco/pendentes/ufgd/P8733-Q058.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Em 1935, o geólogo americano Charles Richter (1900-1985) definiu a magnitude M de um terremoto como:

{{img:1}}

O terremoto de São Francisco (EUA) de 1906 teve uma magnitude estimada de 8,3 na escala de Richter. No mesmo ano, um forte terremoto ocorreu na fronteira entre a Colômbia e o Equador, que foi quatro vezes mais intenso. Assim, qual foi a magnitude do terremoto entre a Colômbia e o Equador na escala Richter?

**(Dado: log 2 = 0,3)**
  (A) 33,2 graus.
  (B) 16,6 graus.
  (C) 12,1 graus.
  (D) 10,7 graus.
  (E) 8,9 graus.
```

## P8735-Q002-ING
- recorte: `_banco/pendentes/ufgd/P8735-Q002-ING.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```

of how this might work is the tax on the soft drinks industry. It mainly **(2)**

manufacturers reformulating products, and didn’t put the burden on the consumer. A meat tax would mainly incentivise manufacturers to put **(3)**

meat in products (eg, a sausage might have 60% meat instead of 70%) but there is no government appetite for it.

There are many reasons for this, including lobbying from interest groups saying it would **(4)**

the domestic farming sector. Neoliberal governments also have a tendency to believe the market will internalise health and environmental costs if better information is provided, and the government does not want to appear to be a “nanny state”, says Dominic Moran, professor of agricultural and resource economics from the University of Edinburgh. There is also concern the burden of taxes falls disproportionately on lower income groups. “But this isn’t **(5)**

,” says Moran.

If you make it easier for companies to advertise products that are better for the environment, you expose fewer people to products which are bad for the environment. Good in theory, but it would be really hard to

tobacco, eating meat is not all bad for people, it’s just the quantity it is being eaten in. It would also be hard to know what needs to be regulated – would it just be

{{fonte:1}}

No texto apresentado, foram omitidos sete termos cujas grafias estão contidas nas alternativas a seguir. Assinale a que completa, correta e respectivamente, as lacunas numeradas nele.
  (A) 1. evident; 2. involved; 3. less; 4. damage; 5. inevitability; 6. unlike; 7. processed
  (B) 1. evidence; 2. involved; 3. less; 4. damage; 5. inevitably; 6. unlike; 7. unprocessed
  (C) 1. evidently; 2. involved; 3. lost; 4. damage; 5. inevitable; 6. like; 7. processed
  (D) 1. evidence; 2. involved; 3. lost; 4. damage; 5. inevitable; 6. unlike; 7. processed
  (E) 1. evidence; 2. involved; 3. less; 4. damage; 5. inevitable; 6. unlike; 7. processed
```

## P8735-Q019
- recorte: `_banco/pendentes/ufgd/P8735-Q019.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
eve abdicar do sedentarismo, afinal, a desenvoltura no palco depende do preparo do corpo fora dele.

{{fonte:2}}

**TEXTO III**

**Afinal, o que é a Educação Física?**

A Educação Física é a área do conhecimento que se dedica ao desenvolvimento da saúde integral das pessoas, que acontece por meio do desenvolvimento corporal e cognitivo. Era comum que a Educação Física se limitasse ao ambiente escolar. Apenas na década de 1980 que a disciplina conquistou clubes e academias, promovendo atenção para públicos de todas as idades.

Por meio de atividades físicas coletivas ou individuais, como jogos e esportes, a Educação Física promove experiências construtivas de convivência, cidadania e consciência corporal. Além, é claro, de estimular um estilo de vida saudável. Através de atividades físicas é possível criar espaços de desenvolvimento crítico, respeito às diferenças, solidariedade e cooperação. Também contribui na promoção, prevenção e reabilitação da saúde física e mental.

Sendo assim, o estudo da Educação Física é o ser humano como um todo. Isso é, aspectos emocionais, sociais, cognitivos e, claro, biológicos. Portanto, é uma área que utiliza de outras ciências para abordar o homem e todas as suas complexidades.

{{fonte:3}}

Os textos apresentados desenham, em parte, a importância da prática de atividades e exercícios físicos, hoje disseminada, para o desenvolvimento do corpo humano, em sua integralidade. Considerando o contexto aqui referido, assinale a alternativa correta.
  (A) A atividade física promove o desenvolvimento apenas motor, não tendo relação com atenção, memória, colaboração, motricidade, pensamento, emoções, corroborando a ideia de que o desenvolvimento intelectual é decorrente de formas estáticas de aprendizagem.
  (B) A prática de exercícios corporais é relevante para o desenvolvimento do ser humano, mas não está ligada à saúde física e mental, não tendo o sujeito com tal prática a possibilidade de ter uma melhor consciência de si mesmo.
  (C) A prática de atividades físicas é inerente ao ser humano, pois está relacionada às múltiplas dimensões da vida humana e, sob esse viés, o movimento não é apenas motor, é também histórico e social. Essa prática é salutar para mais qualidade de vida e melhor percepção pelo sujeito de sua corporeidade,
  (D) A junção do físico e do psicológico não importa nem é necessária, pois isso não ajuda na formação do ser humano e na habilidade de lidar com as esferas presentes diariamente na vida. O corpo humano é adaptável às circunstâncias existentes.
  (E) O sedentarismo, em qualquer nível, não é uma ameaça à saúde, antes, porém, uma percepção cinestésica de si, a fim de inibir alguns desajustes motores e, ao mesmo tempo, consolidar novos, a fim de atingir metas e um ideal corpóreo.
```

## P8735-Q055
- recorte: `_banco/pendentes/ufgd/P8735-Q055.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Segundo o estudo de crescimento logístico, as populações de alguns animais não são capazes de crescimento irrestrito, porque o habitat e a disponibilidade de alimentos são limitados. Sob essas condições, a população segue um modelo de crescimento logístico. Observe:

{{img:1}}

Para determinada população de peixe de um pequeno lago, tem-se d = 1200, c = 0,2 e t medido em anos. Sabendo-se que 100 peixes foram introduzidos inicialmente na lagoa no tempo t = 0, então o valor de 2k - 5 é igual a
  (A) 29.
  (B) 21.
  (C) 17.
  (D) 13.
  (E) 9.
```

## P8735-Q058
- recorte: `_banco/pendentes/ufgd/P8735-Q058.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

Sejam *A1, A2, A3, ..., Aⁿ* n circunferências de centros *C1, C2, C3, ..., Cⁿ* e raios *r1=1, r2=2, r3=3, ..., rⁿ = n* unidades de comprimento, respectivamente, suponha que essas n circunferências satisfazem as seguintes condições:

```

## P8737-Q060
- recorte: `_banco/pendentes/ufgd/P8737-Q060.png`
- motivos: figura na pág. 40 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
O decaimento radioativo do Iodo-131 é descrito pela seguinte função exponencial:

{{img:1}}

em que *P* é a concentração inicial do elemento (medida em pCi/l), *t* é o tempo transcorrido (em dias) desde que foi medida a concentração e *a* é uma constante real positiva. Sabendo-se que a meia-vida do Iodo-131 é de 8 dias (isto é, que a concentração desse composto químico em uma amostra cai pela metade em 8 dias), então o valor da constante *a* é igual a
  (A) 1/2.
  (B) 1/4.
  (C) 1/8.
  (D) 1/16.
  (E) 1/32.
```
