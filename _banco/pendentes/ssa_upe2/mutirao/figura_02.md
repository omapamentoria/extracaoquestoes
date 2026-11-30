# Mutirão ssa_upe2 — figura (3 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe2.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9938-Q038
- recorte: `_banco/pendentes/ssa_upe2/P9938-Q038.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; texto curto solto junto da imagem (“Disponíveis em: https://www.maisconhecer”): pode ser rótulo da figura — conferir

```
Analise o texto e o idiograma a seguir.

{{img:1}}

Disponíveis em: https://www.maisconhecer.com/mundo/12834/Pesquisadores-preenchem-as-lacunas-finais-na-sequencia-do-genoma-da-

{{fonte:1}}

Com base na interpretação dos dados, assinale a alternativa **CORRETA**.
  (A) O idiograma mostra a morfologia cromossômica metacêntrica para os cromossomos 1 e 5 e acrocêntrica para os demais.
  (B) A heterocromatina, por ser menos condensada, permite a expressão gênica e favorece a recombinação ao redor dos centrômeros.
  (C) Os cinco cromossomos de *A. thaliana* apresentam genes para RNAr, os quais, juntamente com as histonas, irão formar os ribossomos.
  (D) Independentemente da sequência de DNA, os genes para RNAr podem ser ligados ou desligados, como ocorre na RON2.
  (E) As plantas mutantes podem silenciar o DNA ribossomal, resultando maior capacidade de síntese de proteína e menor de RNAr.
```

## P9942-Q010
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q010.png`
- motivos: texto curto solto junto da imagem (“270,00”): pode ser rótulo da figura — conferir

```
Considere o retângulo ABCD representado na imagem, subdividido em seis regiões quadradas congruentes, cujas diagonais estão indicadas em vermelho. No centro de cada região, há um ponto (nomeado de O1 a O6 cada) que é baricentro do triângulo isósceles correspondente, conforme ilustrado na imagem. Sabe-se que os seis triângulos são congruentes entre si e que cada um tem uma base (o lado de menor medida de comprimento) paralela a um dos lados do retângulo ABCD.

{{img:1}}

270,00

180,00

Com base nas informações do enunciado e na imagem, conclui-se que
  (A) o triângulo de baricentro O3 pode ser obtido a partir do triângulo de baricentro O1 por meio de uma reflexão em relação a um eixo paralelo ao lado AD, seguida de uma translação.
  (B) o triângulo de baricentro O5 pode ser obtido a partir do triângulo de baricentro O1 por meio de uma reflexão em relação a um eixo paralelo ao lado AB, seguida de uma translação.
  (C) o triângulo de baricentro O6 pode ser obtido a partir do triângulo de baricentro O1 por meio de uma rotação, seguida de uma translação.
  (D) é impossível obter o triângulo de baricentro O4 a partir do triângulo de baricentro O1 por meio de uma rotação, seguida de uma translação.
  (E) é impossível obter o triângulo de baricentro O2 a partir do triângulo de baricentro O1 por meio de uma reflexão, seguida de uma translação.
```

## P9942-Q029
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q029.png`
- motivos: texto curto solto junto da imagem (“PET  
Celulose”): pode ser rótulo da figura — conferir

```
A tecnologia está presente em diversos locais, inclusive no uniforme das seleções na Copa do Mundo de Futebol. Diferentemente das camisas de antigamente, feitas de algodão (celulose), as atuais são feitas predominantemente de poliéster (PET), polímero sintético que garante maior resistência e menor absorção de água, além de ser bem mais leve.

O algodão é um polissacarídeo, enquanto o PET apresenta hidroxilas apenas nas extremidades. As unidades estruturais dos polímeros mencionados estão apresentadas a seguir.

{{img:1}}

PET  
Celulose

Considerando as propriedades dessas macromoléculas, qual é a justificativa para a diferença na absorção de água descrita?
  (A) As ligações peptídicas do poliéster repelem as moléculas de água, devido a sua polaridade, por meio de forças eletrostáticas.
  (B) Os grupos hidroxila, presentes em grande quantidade no algodão, formam ligações de hidrogênio com as moléculas de água.
  (C) A estrutura do poliéster dificulta a aproximação das moléculas de água, por impedimento estérico, impossibilitando a absorção no tecido.
  (D) A celulose apresenta uma cadeia carbônica apolar, devido à grande quantidade de átomos de carbono.
  (E) O poliéster é um aminoácido hidrofóbico polimerizado, que se fecha em torno dos centros reativos, impedindo espacialmente a aproximação das moléculas de água.
```
