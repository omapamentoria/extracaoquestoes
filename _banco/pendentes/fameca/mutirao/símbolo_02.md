# Mutirão fameca — símbolo (1 questões)

Há símbolo desenhado ou sem tradução no texto. Leia o recorte e escreva o símbolo certo (fórmula em KaTeX entre \( \)).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fameca.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6435-Q044
- recorte: `_banco/pendentes/fameca/P6435-Q044.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “horizontal” e “,” na linha “tra, com velocidade horizontal , em uma região do espaço” — transcrever l; imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “a” e “,” na linha “pendicular a , como mostra a figura. A partícula penetra” — transcrever lendo a im; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “velocidade” e “é:” na linha “velocidade é:” — transcrever lendo a imagem; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 7 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, D são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

Uma partícula positiva de massa m e carga elétrica q penetra, com velocidade horizontal , em uma região do espaço na qual atua um campo magnético uniforme , vertical, perpendicular a , como mostra a figura. A partícula penetra nessa região por uma fenda 1 e sai dessa região por uma fenda 2. No trajeto entre as duas fendas, a partícula percorre uma semicircunferência de centro C, contida em um plano horizontal.

{{img:2}}

Desprezando ações gravitacionais sobre a partícula e sendo d a distância entre as duas fendas, o módulo da velocidade é:
  (A) {{img:3}}
  (B) {{img:4}}
  (C) {{img:5}}
  (D) {{img:6}}
  (E) {{img:7}}
```
