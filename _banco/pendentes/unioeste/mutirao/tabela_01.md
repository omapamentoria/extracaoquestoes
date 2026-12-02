# Mutirão unioeste — tabela (1 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unioeste.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9649-Q006
- recorte: `_banco/pendentes/unioeste/P9649-Q006.png`
- motivos: tabela transcrita automaticamente — conferir; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Em uma viagem à Espanha, Ana foi a um típico restaurante e pediu um prato de Paella, muito tradicional na região. Gostou tanto do sabor que, ao voltar para o Brasil, resolveu fazer a receita para a sua família. Ao pesquisar na internet, encontrou a seguinte receita:

**Paella tradicional - Ingredientes**  
1 kg de polvo  
1kg de lula  
2 kg de mexilhões  
½ kg de camarão médio  
½ kg de arroz  
400 g de pimentões  
400 g tomates  
Sal, pimenta, azeite e açafrão a gosto.  
Assim, pode-se dizer que esta receita

| A. | tem como ingredientes representantes dos filos Mollusca e Arthropoda. |
|---|---|
| B. | tem como ingredientes apenas crustáceos e moluscos cefalópodes. |
| C. | tem como ingredientes apenas moluscos bivalves e crustáceos. |
| D. | tem como ingredientes moluscos gastrópodes e bivalves, além de crustáceos. |
| E. | tem como ingredientes apenas representantes do filo Mollusca. |

```
