# Mutirão ufgd — tabela (1 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8737-Q038
- recorte: `_banco/pendentes/ufgd/P8737-Q038.png`
- motivos: tabela transcrita automaticamente — conferir

```
Considere a seguinte tabela que indica os aminoácidos, a finalização da tradução proteicas (FIM) e as sequências de bases de RNA mensageiro (RNAm) correspondentes (trincas ou códons).

|  | **Códons possíveis de RNAm correspondentes** |
|---|---|
| Isoleucina | AUU ou AUC ou AUA |
| Glicina | GGU ou GGC ou GGA ou GGG |
| Valina | GUU ou GUC ou GUA ou GUG |
| Metionina | AUG |
| Arginina | CGU ou CGC ou CGA ou CGG |
| FIM | UAA ou UAG ou UGA |

A partir da tabela e dos conhecimentos sobre transcrição gênica e tradução, assinale a alternativa correta.
  (A) Qualquer alteração que houver nos códons da tabela acarretará modificação na proteína traduzida, pois o código genético é sensível a mutações.
  (B) No hipotético segmento deRNAm com sequênciaAUG-CGU-CGC-GGU-UAA,acadeiadeDNA correspondente seria UAC-GCA-GCG-CCA-AUU.
  (C) Com exceção da metionina, mais de um tipo de códon pode codificar o mesmo aminoácido. Isso possibilita que nem toda mutação acarrete alteração na proteína traduzida.
  (D) No hipotético segmento de RNAm com sequência AUG-AUU-AUC-CGG-GUG, tem-se a correspondência de 5 aminoácidos diferentes.
  (E) O processo de formação de RNAm a partir de uma fita de DNA é chamado tradução, enquanto a transcrição é a formação de RNAr a partir do RNAm.
```
