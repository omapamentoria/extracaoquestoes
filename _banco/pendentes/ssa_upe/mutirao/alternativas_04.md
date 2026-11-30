# Mutirão ssa_upe — alternativas (2 questões)

As alternativas não foram separadas direito. Escreva as 5 (alternativas_lista) lendo o recorte.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9700-Q055
- recorte: `_banco/pendentes/ssa_upe/P9700-Q055.png`
- motivos: alternativa vazia; alternativa vazia

```
Observe a imagem a seguir.

{{img:1}}

O cartaz é utilizado como instrumento de divulgação de informações importantes para as crianças. O seu conteúdo ajuda a internalizar comportamentos e condiciona as condutas dos membros sociais em momentos de transformações e mudanças ocorridas na sociedade, consolidando-se por meio do processo cultural definido por
  (A) 
  (B) 
  (C) 
  (D) 
  (E) 
```

## P9706-Q023
- recorte: `_banco/pendentes/ssa_upe/P9706-Q023.png`
- motivos: 1 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Com o fim do período da pandemia, João conseguiu voltar ao mercado de trabalho e agora tem um emprego com carteira assinada. Com salário fixo, ele conseguiu pagar 20% da dívida que ele tinha com a administradora de imóveis do seu apartamento. No mês que vem, ele pagará 35% do que falta ser pago, o que corresponde a R$ 4.368,00. Com base nessas informações, qual é a dívida inicial de João com a administradora de imóveis?
  (A) R$ 20.000,00 b) R$ 18.200,00 c) R$ 17.800,00 d) R$ 15.600,00 e) R$ 12.400,00
```
