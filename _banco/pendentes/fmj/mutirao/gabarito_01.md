# Mutirão fmj — gabarito (1 questões)

Sem gabarito. NÃO invente: só marque _fora com o motivo se o gabarito oficial da mesma cor não traz a questão.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmj.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6320-Q001
- recorte: `_banco/pendentes/fmj/P6320-Q001.png`
- motivos: sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
Leia o texto para responder às questões **01** e **02**.

Planta amazônica é a nova arma  
contra o mosquito da dengue

Uma planta encontrada nas áreas alagadas da Floresta Amazônica pode ser a mais nova arma contra a proliferação do mosquito *Aedes aegypti*. Os pesquisadores do Museu Paraense Emilio Goeldi (MPEG) estão desenvolvendo um larvicida e um repelente à base da *Montrichardia linifera*, planta que também é conhecida como aninga.

O estudo vem acontecendo há dez anos, quando o grupo soube, por meio da população ribeirinha, que não existiam mosquitos transmissores da malária nas regiões onde a planta se encontrava. A partir daí, o grupo passou a analisar seu composto químico e descobriu que os extratos de aninga inibiam o crescimento dos ovos do *Plasmodium falciparum*, o parasita causador da malária.

{{fonte:1}}

Assinale a alternativa em que se interpreta corretamente o texto, apresentando os eventos em ordem cronológica.
  (A) Moradores de certas áreas alagadas da Floresta Amazônica usavam os extratos de uma planta local como repelente contra os mosquitos transmissores da malária. Depois, estudiosos interessaram-se por analisar os compostos químicos desse repelente produzido pela população ribeirinha.
  (B) Pesquisadores foram informados de que uma planta encontrada nas áreas alagadas da Floresta Amazônica poderia ser uma arma contra a proliferação do mosquito *Aedes aegypti*. Depois, os cientistas analisaram o composto químico da planta e descobriram que ela repelia os mosquitos transmissores da malár
  (C) Os pesquisadores do Museu Paraense Emilio Goeldi desenvolveram um repelente à base da aninga para afastar o parasita causador da malária. Depois, o mesmo repelente passou a ser testado com a intenção de combater a proliferação do mosquito *Aedes aegypti*.
  (D) Um grupo de pesquisadores, ao visitar uma população ribeirinha na Floresta Amazônica, descobriu que havia uma planta capaz de repelir os mosquitos causadores da malária e da dengue. Depois, os cientistas recolheram amostras da planta para produzir repelentes a partir de seu composto químico.
  (E) Uma população ribeirinha da Floresta Amazônica informou a um grupo de pesquisadores que não existiam mosquitos transmissores da malária onde havia a planta aninga. Depois, os pesquisadores constataram que os extratos dessa planta inibiam o crescimento dos ovos do mosquito causador da malária.
```
