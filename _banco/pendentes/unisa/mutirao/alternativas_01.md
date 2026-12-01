# Mutirão unisa — alternativas (1 questões)

As alternativas não foram separadas direito. Escreva as 5 (alternativas_lista) lendo o recorte.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unisa.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7443-Q011
- recorte: `_banco/pendentes/unisa/P7443-Q011.png`
- motivos: há alternativas com texto idêntico — conferir

```
{{img:2}}

{{img:4}}

O gráfico retrata o percurso realizado por Mariana partindo de sua casa (ponto A), chegando em seu trabalho (ponto B), onde permaneceu sem se deslocar, até iniciar o retorno (ponto C) até sua casa (ponto D).

{{img:1}}

{{img:3}}

A velocidade média de Mariana, em km/h, nos três trechos de sua jornada, representados no gráfico por , e , foi
  (A) menor no trecho do que em .
  (B) menor no trecho do que na soma dos trechos e .
  (C) menor no trecho do que em .
  (D) maior no trecho do que em .
  (E) maior no trecho do que em .
```
