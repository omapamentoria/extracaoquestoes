# Mutirão ufg — símbolo (1 questões)

Há símbolo desenhado ou sem tradução no texto. Leia o recorte e escreva o símbolo certo (fórmula em KaTeX entre \( \)).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufg.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8721-Q051
- recorte: `_banco/pendentes/ufg/P8721-Q051.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “C” e “C” na linha “C C” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
O polietileno (PE), formado pela polimerização do etileno (C<sub>2</sub>H<sub>4</sub>), é o polímero mais utilizado no mundo. Cada unidade de repetição do polímero é formada por 2 átomos de carbono e 4 átomos de hidrogênio, representada pela estrutura a seguir:

H H

C C

H H

n

Um laboratório produziu uma amostra de PE com massa molar média de 20.000 g/mol por redução eletroquímica de gás CO<sub>2</sub>. Considerando as informações fornecidas, aproximadamente quantos átomos de carbono terá uma molécula desse polímero?
  (A) 714.
  (B) 1.429.
  (C) 1.667.
  (D) 17.140.
  (E) 20.000.
```
