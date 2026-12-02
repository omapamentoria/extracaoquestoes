# Mutirão uema — fórmula (1 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8468-Q041
- recorte: `_banco/pendentes/uema/P8468-Q041.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “2” e “5” na linha “d) 2 5” — transcrever lendo a imagem; PENDENTE: há um trecho desenhado (sem texto no PDF) entre “3” e “20” na linha “e) 3 20” — transcrever lendo a imagem; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
Como habitante do planeta Terra, sabemos que o Sol é de suma importância para a manutenção da vida em nosso planeta. Esse axioma é cantado também pelos cancioneiros populares. A letra da canção do Bumba meu Boi, da Maioba, *Se não existisse o Sol*, tem o seguinte trecho:

**Se não existisse o Sol**

**Como seria pra Terra se aquecer**

**E se não existisse o mar**

**Como seria pra natureza sobreviver [...]**

Na realidade, na perspectiva da Física, se não existisse o Sol, a Terra seria totalmente congelada e, sem a massa do Sol, não haveria a força gravitacional para manter todos os planetas “presos” em órbitas. Tanto a Terra quanto a lua e os demais planetas sairiam “voando” espaço afora.

Sabe-se que a força de atração entre a Terra e o Sol é vinte vezes maior que a força de atração entre Marte e o Sol. Por sua vez, a massa da Terra é nove vezes maior que a massa de Marte. Utilizando o Sol como referencial, a razão entre os quadrados dos raios das órbitas de Marte e da Terra é
  (A) \(\frac{20}{9}\)
  (B) \(\frac{9}{20}\)
  (C) \(\frac{2\,5}{3}\)

{{img:1}}
  (D) 2 5 9
  (E) 3 20
```
