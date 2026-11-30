# Mutirão uea — fórmula (6 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7895-Q051
- recorte: `_banco/pendentes/uea/P7895-Q051.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Um gás foi confinado hermeticamente no interior de um recipiente cilíndrico dotado de um êmbolo móvel que exerce pressão constante.

Quando o gás se encontra à temperatura T, seu volume é V. Para que o volume seja reduzido à metade, a temperatura do gás deve ser
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7898-Q037
- recorte: `_banco/pendentes/uea/P7898-Q037.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas A, B, C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Em um plano cartesiano, tem-se um dodecágono com um lado de medida 10 e todos os demais lados com medida 2. Além disso, dois lados consecutivos quaisquer desse polígono formam ângulo reto, conforme a figura.

{{img:1}}

A distância entre o ponto médio do lado DE e o ponto médio do lado KL é
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7898-Q040
- recorte: `_banco/pendentes/uea/P7898-Q040.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “complexo” e “←” na linha “Considere o número complexo ← , em que i é a unida-” — transcrever lendo a ; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
{{img:1}}

Considere o número complexo ←, em que i é a unida-

de imaginária e α um número real. Dado que a parte real de z é igual a (-1), a parte imaginária de z é
  (A) 1.
  (B) 11.
  (C) 21.
  (D) 31.
  (E) 41.
```

## P7898-Q051
- recorte: `_banco/pendentes/uea/P7898-Q051.png`
- motivos: imagem 2 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 5 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; imagem 6 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas C, D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
A associação apresentada na figura foi construída utilizando- -se capacitores de mesma capacitância C.

{{img:1}}

O valor da capacitância equivalente entre os terminais A e B é igual a
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) {{img:6}}
```

## P7898-Q059
- recorte: `_banco/pendentes/uea/P7898-Q059.png`
- motivos: imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas D, E são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Ressonância, ou efeito mesomérico, é observado na molécula orgânica representada na estrutura:
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P7904-Q045
- recorte: `_banco/pendentes/uea/P7904-Q045.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; tabela transcrita automaticamente — conferir; tabela transcrita automaticamente — conferir; tabela transcrita automaticamente — conferir; tabela transcrita automaticamente — conferir; 2 alternativas encontradas (esperado 5); há alternativas com texto idêntico — conferir; texto curto solto junto da imagem (“**QuEsT ãO 45**”): pode ser rótulo da figura — conferir; alternativas fora do padrão A–E

```
{{img:1}}

**QuEsT ãO 45**

(C)

Dois pequenos asteroides, R e S, estão em uma região do espaço em que não há ação de campos gravitacionais. Suponha que o asteroide S está em repouso em relação a  
um referencial inercial e que o asteroide R se movimenta em direção a S, conforme indica o vetor quantidade de movimento , representado na malha quadriculada da figura 1.

Figura 1

(D)

|  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

(E) Após uma colisão lateral e perfeitamente elástica, o vetor quantidade de movimento do asteroide R passou a ser

{{img:2}}

Figura 2

|  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

{{img:3}}

De acordo com o princípio da conservação da quantidade de movimento, o vetor quantidade de movimento do asteroide S,
  (A) |  |  |  |  |  |  |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
  (B) |  |  |  |  |  |  |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
```
