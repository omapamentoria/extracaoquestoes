# Mutirão uea — figura (7 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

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

## P7892-Q058
- recorte: `_banco/pendentes/uea/P7892-Q058.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Um terreno retangular ABCD, com 30 m de comprimento, será utilizado como espaço comunitário para aulas de artesanato. Nesse terreno, serão construídos um galpão, uma cozinha e banheiros (W). Os banheiros ocuparão uma área de 12 m<sup>2</sup> e a cozinha terá 24 m<sup>2</sup> de área.

{{img:1}}

*fora de escala*

A área destinada ao galpão será de
  (A) 333 m<sup>2</sup>.
  (B) 324 m<sup>2</sup>.
  (C) 342 m<sup>2</sup>.
  (D) 351 m<sup>2</sup>.
  (E) 360 m<sup>2</sup>.
```

## P7892-Q059
- recorte: `_banco/pendentes/uea/P7892-Q059.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Para sustentar uma prateleira, foi fixada na parede uma estrutura de metal no formato de um triângulo retângulo ABC, reto em A, com BC = 20 cm, AB = x cm e AC = 12 cm. A figura mostra o perfil dessa estrutura.

{{img:1}}

*fora de escala*

Sabendo que largura da prateleira, que ficará apoiada

\(\frac{a}{AB}\)

sobre o lado da estrutura de metal, tem 14 cm a mais do que o próprio lado AB, a medida da largura dessa prateleira é
  (A) 22 cm.
  (B) 25 cm.
  (C) 20 cm.
  (D) 28 cm.
  (E) 30 cm.
```

## P7892-Q063
- recorte: `_banco/pendentes/uea/P7892-Q063.png`
- motivos: texto curto solto junto da imagem (“(https://canoadetolda.org.br)”): pode ser rótulo da figura — conferir

```
A fotografia mostra um barco de massa 140 kg conduzido, em um rio, por um pescador de massa 80 kg.

{{img:1}}

(https://canoadetolda.org.br)

Considere que, no instante em que a fotografia foi tirada, o barco estava com aceleração de 0,50 m/s<sup>2</sup>. Nesse instante, a intensidade da resultante das forças que atuavam sobre esse barco era de
  (A) 440 N.
  (B) 30 N.
  (C) 40 N.
  (D) 110 N.
  (E) 90 N.
```

## P7892-Q076
- recorte: `_banco/pendentes/uea/P7892-Q076.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Lixo eletrônico é o termo utilizado para designar qualquer equipamento eletrônico descartado e que não tem mais utilidade. O quadro apresenta características de alguns metais empregados na fabricação de equipamentos eletrônicos.

{{img:1}}

Considerando as informações descritas na tabela, os metais cuja recuperação apresenta relevância econômica são:
  (A) ouro e cobre.
  (B) ouro e ferro.
  (C) chumbo e ferro.
  (D) alumínio e cobre.
  (E) alumínio e chumbo.
```
