# Mutirão unimes — símbolo (2 questões)

Há símbolo desenhado ou sem tradução no texto. Leia o recorte e escreva o símbolo certo (fórmula em KaTeX entre \( \)).

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7299-Q012
- recorte: `_banco/pendentes/unimes/P7299-Q012.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “20” e “3” na linha “e que a hipotenusa do triângulo ABC mede 20 3 m , conclui-se” — transcrever lendo; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “100” e “\(\overline{3}\)” na linha “(A) 100 \(\overline{3}\) m 2” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “60” e “\(\overline{3}\)” na linha “(B) 60 \(\overline{3}\) m 2” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “60” e “\(\overline{3}\)” na linha “(C) 60 \(\overline{3}\) m 2” — transcrever lendo a imagem; símbolos lidos de glifos-imagem do PDF (fonte Type3: ×, ≈, sinais) — conferir com a página; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “50” e “\(\overline{3}\)” na linha “(D) 50 \(\overline{3}\) m 2” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “50” e “\(\overline{3}\)” na linha “(E) 50 \(\overline{3}\) m 2” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Na figura, que representa um terreno, os segmentos DE e EB dividem o triângulo ABC em 3 regiões, I, II e III, também triangulares e que são congruentes.

{{img:1}}

Sabendo-se que os segmentos DE e EC têm a mesma medida e que a hipotenusa do triângulo ABC mede 20 3 m, conclui-se que a área de cada uma das três regiões triangulares é
  (A) 100 \(\overline{3}\) m<sup>2</sup>
  (B) 60 \(\overline{3}\) m<sup>2</sup>
  (C) 60 \(\overline{3}\) m<sup>2</sup> +
  (D) 50 \(\overline{3}\) m<sup>2</sup> +
  (E) 50 \(\overline{3}\) m<sup>2</sup>
```

## P7299-Q013
- recorte: `_banco/pendentes/unimes/P7299-Q013.png`
- motivos: PENDENTE: há um trecho desenhado (sem texto no PDF) entre “Usando” e “2” na linha “h(x) = – (x – 2) 2 . Usando 2 = 1,41, o perímetro desse triângulo” — transcre; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Considere, em um sistema de coordenadas cartesianas ortogonais, o triângulo cujos vértices são os vértices das parábolas das funções quadráticas f(x) = –(x – 2)<sup>2</sup> – 2, g(x) = x<sup>2</sup> e h(x) = –(x – 2)<sup>2</sup>. Usando 2 = 1,41, o perímetro desse triângulo mede
  (A) 7,82.
  (B) 6,82.
  (C) 8,06.
  (D) 7,46.
  (E) 8,46.
```
