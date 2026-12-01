# Mutirão ufgd — alternativas (3 questões)

As alternativas não foram separadas direito. Escreva as 5 (alternativas_lista) lendo o recorte.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8731-Q034
- recorte: `_banco/pendentes/ufgd/P8731-Q034.png`
- motivos: 4 alternativas encontradas (esperado 5)

```
Os movimentos sociais no campo e na cidade são atores fundamentais da sociedade civil organizada, desempenhando papel importante para a estabilidade da democracia. Sobre a relação dos movimentos sociais com o Estado e com os poderes instituídos, assinale a alternativa correta.
  (A) Os movimentos sociais, exercendo constantemente a oposição, almejam a tomada do Estado a qualquer tempo.
  (B) Os movimentos sociais resultam de um fracionamento do Estado, ora como sua parcela orgânica, mas independente, ora como dissidência.
  (C) Os movimentos sociais são atores políticos, que buscam orientar suas ações e estruturas de forma autônoma em relação a governos e partidos.
  (D) Os movimentos sociais, com seu desenvolvimento, visam a substituir o Estado, tomando para si, cada vez mais, a execução das políticas públicas e a condução CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS QUESTÕES DE 35 A 52
```

## P8735-Q053
- recorte: `_banco/pendentes/ufgd/P8735-Q053.png`
- motivos: 1 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

Uma empresa prestadora de serviços telefônicos, ao estudar estratégias de atenuação de fibras óticas, depara- -se com a seguinte dificuldade: uma de suas torres que se encontra de um dos lados de determinado rio está diretamente a leste e ao norte de dois conjuntos habitacionais, A e B, localizados do outro lado do rio. O topo dessa torre tem ângulos de elevação α e β, respectivamente em relação a A e a B, conforme figura a seguir. Chamando de d a distância entre os dois conjuntos habitacionais e admitindo-se que ambos os lados do rio estejam na mesma elevação, conclui-se, corretamente, que a altura h, em metros, da torre é de
  (A) 10 m

{{img:2}}
```

## P8737-Q055
- recorte: `_banco/pendentes/ufgd/P8737-Q055.png`
- motivos: há alternativas com texto idêntico — conferir

```
Lançando-se simultaneamente dois dados comuns e observando-se as faces que caem voltadas para cima, a probabilidade da soma das faces ser igual a 7 ou igual a 9 é
  (A) 1/9.
  (B) 5/36.
  (C) 1/6.
  (D) 5/18.
  (E) 5/36.
```
