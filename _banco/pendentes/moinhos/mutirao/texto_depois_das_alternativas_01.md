# Mutirão moinhos — texto depois das alternativas (1 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/moinhos.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6377-Q006
- recorte: `_banco/pendentes/moinhos/P6377-Q006.png`
- motivos: há texto depois das alternativas (“Eu bebo a Vida, a Vida, a longos tragos Como um di”): conferir se é desta questão

```
Examine o meme publicado pelo perfil @booksididnt no Instagram em 10.02.2026.

{{img:1}}

{{fonte:1}}

Implícita ao meme está uma crítica à
  (A) indiferença.
  (B) impaciência.
  (C) preguiça.
  (D) dissimulação.
  (E) ganância. Leia o soneto “O nosso mundo”, da poeta portuguesa Florbela Espanca (1894-1930), para responder às questões de **07** a **10**.
```
