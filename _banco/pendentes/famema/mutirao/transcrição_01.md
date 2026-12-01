# Mutirão famema — transcrição (1 questões)

Um trecho só existe como desenho no PDF. Transcreva-o lendo o recorte, palavra por palavra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7771-Q014
- recorte: `_banco/pendentes/famema/P7771-Q014.png`
- motivos: PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); texto curto solto junto da imagem (“(E)”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
{{img:1}}

(B) 7.

(C) \(\widehat{.}\)

(D) \(\widehat{.}\)

{{img:2}}

(E)

```
