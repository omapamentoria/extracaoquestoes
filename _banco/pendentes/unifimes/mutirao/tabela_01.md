# Mutirão unifimes — tabela (3 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unifimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7226-Q020
- recorte: `_banco/pendentes/unifimes/P7226-Q020.png`
- motivos: tabela transcrita automaticamente — conferir

```
Em uma aula sobre saúde pública, em que havia 20 alunos, foi feito um levantamento sobre o número de vacinas que cada aluno havia tomado nos últimos 5 anos. O resultado obtido foi sistematizado na seguinte tabela:

| 0 | 3 | 4 | 3 | 3 |
|---|---|---|---|---|
| 1 | 3 | 4 | 1 | 2 |
| 2 | 2 | 1 | 3 | 0 |
| 4 | 5 | 2 | 4 | 1 |

De acordo com a tabela, a média, a moda e a mediana do número de vacinas que esses alunos tomaram nos últimos 5 anos são, respectivamente,
  (A) 2,4; 3 e 4.
  (B) 2; 4 e 2,5.
  (C) 2,4; 3 e 2,5.
  (D) 2; 3 e 2,5.
  (E) 2,4; 2,5 e 3.
```

## P7240-Q039
- recorte: `_banco/pendentes/unifimes/P7240-Q039.png`
- motivos: tabela transcrita automaticamente — conferir

```
Um trem de ondas gerado em uma corda tensionada foi representado sobre uma malha quadriculada, cujas quadrículas medem 1 m × 1 m.

|  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |

Se a velocidade de propagação de um pulso nessa corda é de 8 m/s, a frequência do trem de ondas gerado é
  (A) 1 Hz.
  (B) 4 Hz.
  (C) 5 Hz.
  (D) 8 Hz.
  (E) 2 Hz.
```

## P7240-Q040
- recorte: `_banco/pendentes/unifimes/P7240-Q040.png`
- motivos: tabela transcrita automaticamente — conferir; palavra dividida no fim da linha com hífen incerto — conferir; figura na pág. 14 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** A violência contra a mulher segue”): conferir se é desta questão

```
Tentando reproduzir o processo de eletrização por indução, um aluno realiza um procedimento em quatro etapas, a partir de um corpo eletricamente neutro, nomeado como induzido, e de outro eletricamente negativo, nomeado como indutor.

{{img:1}}

|  |  |
|---|---|
|  |  |
|  |  |
|  |  |

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Ao fim do procedimento, o aluno constatou que o corpo que estava eletricamente neutro, e que se desejava eletrizar, continuava eletricamente neutro. Observando-se as etapas realizadas pelo aluno, verifica-se que o erro cometido por ele foi o de
  (A) impedir o estabelecimento do contato entre o corpo indutor e o corpo induzido, na etapa 2.
  (B) manter o aterramento do corpo induzido enquanto o corpo indutor era afastado dele, na etapa 4.
  (C) utilizar um corpo eletricamente neutro ao invés de um com carga oposta à do corpo indutor, na etapa 1.
  (D) conectar o corpo induzido ao aterramento ao invés de conectar o corpo indutor ao aterramento, na etapa 3.
  (E) iniciar o processo com um corpo indutor carregado eletricamente com carga negativa, na etapa 1.  
**REDAÇÃO**
```
