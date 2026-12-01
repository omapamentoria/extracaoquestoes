# Mutirão ufg — texto depois das alternativas (1 questões)

Há texto depois da alternativa E. Se for de outra questão ou rodapé, apague (apos_alternativas: "").

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufg.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8728-Q048
- recorte: `_banco/pendentes/ufg/P8728-Q048.png`
- motivos: há texto depois das alternativas (“**CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS (CN)**”): conferir se é desta questão

```
Um atleta de arco e flecha está em uma plataforma e dispara duas flechas em um terreno horizontal plano. Cada flecha é disparada com a extremidade da ponta estando a uma altura de 30 metros do terreno. O atleta posiciona seu arco e dispara a primeira flecha, que sai num ângulo de 45° com a reta vertical e percorre um caminho retilíneo até acertar um ponto A. O atleta reposiciona sua flecha, estando a ponta da flecha na mesma altura da anterior, e atira a segunda flecha, agora num ângulo de 30° com a mesma reta vertical do primeiro disparo. A flecha sai em trajeto retilíneo e acerta um ponto B. A menor e a maior distância, em metro, entre os pontos A e B, respectivamente, são
  (A) 13 e 47.
  (B) 17 e 43.
  (C) 30 e 47.
  (D) 34 e 43.
  (E) 43 e 47.
```
