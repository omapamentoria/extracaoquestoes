# Mutirão unifimes — figura (6 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unifimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7240-Q035
- recorte: `_banco/pendentes/unifimes/P7240-Q035.png`
- motivos: texto curto solto junto da imagem (“(www.cals.ncsu.edu)”): pode ser rótulo da figura — conferir

```
Examine o pôster da instituição Steps to Health.

{{img:1}}

(www.cals.ncsu.edu)

No trecho do pôster <u>“They</u> learn from watching you”, o termo sublinhado refere-se
  (A) aos universitários.
  (B) aos leitores.
  (C) às crianças.
  (D) às mães.
  (E) aos agentes de saúde.
```

## P7245-Q015
- recorte: `_banco/pendentes/unifimes/P7245-Q015.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
No plano cartesiano, o ponto B(3, –1) é equidistante dos pontos A(0, 3) e C, sendo C um ponto que pertence ao quarto quadrante.

{{img:1}}

*fora de escala*

Sabendo que os pontos B e C estão sobre uma reta paralela ao eixo x, o coeficiente angular da reta que passa pelos pontos A e C é
  (A) 1,5.
  (B) 1.
  (C) –0,5.
  (D) –1,5.
  (E) –1.
```

## P7245-Q029
- recorte: `_banco/pendentes/unifimes/P7245-Q029.png`
- motivos: texto curto solto junto da imagem (“(https://atlas.fgv.br)”): pode ser rótulo da figura — conferir

```
Examine o gráfico que apresenta, em toneladas por ano, a produção de ouro no século XVIII (1705-1799) nas regiões de Mato Grosso, Goiás e Minas Gerais.

{{img:1}}

(https://atlas.fgv.br)

A partir das informações apresentadas no gráfico, depreende-se que
  (A) a produção de ouro em Goiás tendeu a superar os índices de extração registrados no Mato Grosso ao longo do século XVIII.
  (B) o aumento da produção entre 1739 e 1759 foi motivado pela redução da fiscalização sobre a atividade mineradora.
  (C) o constante declínio da produção, a partir de 1754, foi causado pelo esgotamento dos veios de ouro.
  (D) a oscilação da produção de ouro ocorreu na mesma proporção nas três regiões, ao longo do século XVIII.
  (E) as últimas três décadas do século XVIII foram caracterizadas pela regularidade na quantidade total de ouro retirada das três regiões.
```

## P7245-Q030
- recorte: `_banco/pendentes/unifimes/P7245-Q030.png`
- motivos: texto curto solto junto da imagem (“(Angeli. www.diariodocentrodomundo.com.b”): pode ser rótulo da figura — conferir

```
Analise a charge elaborada por Angeli.

{{img:1}}

(Angeli. www.diariodocentrodomundo.com.br)

Ao remeter à Ditadura Civil-Militar instaurada no Brasil em 1964, a charge critica
  (A) a violência cometida pelo Estado ditatorial, por meio de prisões arbitrárias, tortura, assassinatos e desaparecimentos de opositores.
  (B) a falta de delimitação do papel dos militares na sociedade, que assumiram diversas funções em empresas estatais e instituições públicas.
  (C) as condições de vida da população no período ditatorial, marcado por aumento no preço dos alimentos que gerou movimentos contra a carestia.
  (D) a ausência de diálogo entre os poderes, de tal forma que o Executivo acabou subjugando o Legislativo e o Judiciário, principalmente entre 1969 e 1974.
  (E) a colaboração dos meios de comunicação com os detentores do poder, por meio da promoção dos governos conduzidos por militares.
```

## P7245-Q036
- recorte: `_banco/pendentes/unifimes/P7245-Q036.png`
- motivos: texto curto solto junto da imagem (“(https://maquilinea.com.br)”): pode ser rótulo da figura — conferir

```
A pavimentação de vias e estradas de rodagem é realizada com uma máquina especializada denominada vibro acabadora de asfalto. Quando essa máquina está em funcionamento, sua velocidade máxima é de 20 metros por minuto.

{{img:1}}

(https://maquilinea.com.br)

Admita que uma dessas máquinas inicie a pavimentação de uma faixa reta de estrada, movendo-se ininterruptamente com velocidade máxima. Depois de duas horas e meia de funcionamento, o comprimento da faixa de rodagem pavimentada pela máquina é de
  (A) 3 km.
  (B) 8 km.
  (C) 5 km.
  (D) 4 km.
  (E) 6 km.
```

## P7245-Q040
- recorte: `_banco/pendentes/unifimes/P7245-Q040.png`
- motivos: figura na pág. 17 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 18 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 19 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Segundo levantamento realizado pe”): conferir se é desta questão

```
Um amperímetro e um voltímetro ideais foram conectados a um rádio ligado à rede elétrica, como mostra a figura.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Com o rádio em funcionamento, o voltímetro indica 120 V enquanto o amperímetro indica 0,05 A. Considerando esses valores, a potência elétrica dissipada pelo rádio e a resistência elétrica equivalente do seu circuito são, respectivamente,
  (A) 6 W e 2 400 Ω.
  (B) 6 W e 1 200 Ω.
  (C) 6 W e 6 000 Ω.
  (D) 36 W e 6 000 Ω.
  (E) 36 W e 1 200 Ω.  
**REDAÇÃO**
```
