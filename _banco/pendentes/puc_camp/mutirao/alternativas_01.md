# Mutirão puc_camp — alternativas (1 questões)

As alternativas não foram separadas direito. Escreva as 5 (alternativas_lista) lendo o recorte.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_camp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6704-Q023
- recorte: `_banco/pendentes/puc_camp/P6704-Q023.png`
- motivos: há alternativas com texto idêntico — conferir

```
PUCCAMP-27-Prova4 − �10Geral-Medicina− 2√2

Sejam f(x) = − x<sup>2</sup> + 18x − 60 uma função quadrática e log<sub>n</sub>m o logaritmo do valor máximo de f(x) na base igual ao valor de x para

Adotando log 2 = 0,30 e log 3 = 0,48, o valor de log<sub>n</sub>m é  
o qual f(x) é máximo.<sup>3</sup><sub>4</sub>
  (A) 9 \(\frac{5}{16}\)
  (B) 9
  (C) 5 \(\frac{3}{14}\)
  (D) 9
  (E) 4 3
```
