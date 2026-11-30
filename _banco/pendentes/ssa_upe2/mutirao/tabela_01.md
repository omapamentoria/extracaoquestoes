# Mutirão ssa_upe2 — tabela (3 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe2.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9918-Q007
- recorte: `_banco/pendentes/ssa_upe2/P9918-Q007.png`
- motivos: tabela transcrita automaticamente — conferir

```
Roberto pratica caminhada diariamente. Ele instalou no seu celular um aplicativo que registra o horário da caminhada, o percurso e o tempo gasto. O aplicativo dispõe de um sistema de notificações que acessa os registros com os horários do início das caminhadas nos últimos 10 dias, determina a moda desses valores e programa uma notificação 20 minutos antes desse horário, para lembrar o usuário de realizar a caminhada. A tabela a seguir indica os horários de acesso ao aplicativo nos últimos 10 dias anteriores ao dia de hoje.

| **Dia** | **Dia 1** | **Dia 2** | **Dia 3** | **Dia 4** | **Dia 5** | **Dia 6** | **Dia 7** | **Dia 8** | **Dia 9** | **Dia 10** |
|---|---|---|---|---|---|---|---|---|---|---|
| **Horário** | 7h50 | 7h35 | 7h40 | 7h30 | 7h50 | 7h30 | 7h15 | 7h50 | 7h40 | 7h20 |

Que horas o aplicativo notificará o usuário, hoje, lembrando-o de sua caminhada?
  (A) 7h20
  (B) 7h25
  (C) 7h30
  (D) 7h40
  (E) 7h50
```

## P9938-Q017
- recorte: `_banco/pendentes/ssa_upe2/P9938-Q017.png`
- motivos: tabela transcrita automaticamente — conferir

```
Em uma pesquisa de opinião sobre o consumo de dois detergentes líquidos (Lava Bem e Limpa Mais) foram entrevistadas 300 pessoas que compraram algum detergente em um supermercado. Os resultados das entrevistas estão apresentados no quadro a seguir.

| *Detergente* | Lava Bem | Limpa Mais | Ambos |
|---|---|---|---|
| *Quantidade de* *Consumidores* | 180 | 120 | 50 |

Se escolhermos ao acaso uma dentre as pessoas entrevistadas, qual é, aproximadamente, a probabilidade de ela não consumir nenhum dos detergentes?
  (A) 13,2%
  (B) 16,7%
  (C) 43,3%
  (D) 62,7%
  (E) 83,3%
```

## P9942-Q005
- recorte: `_banco/pendentes/ssa_upe2/P9942-Q005.png`
- motivos: tabela transcrita automaticamente — conferir

```
Um engenheiro está calibrando um equipamento que capta três tipos de ondas de referência, modeladas por meio das funções matemáticas w(x), y(x) e z(x). O manual de calibração do equipamento detalha as características de domínio e contradomínio dessas funções, definidas no conjunto dos números reais ℝ, conforme a tabela a seguir.

| Função | Domínio | Contradomínio |
|---|---|---|
| w = sen(x) | ℝ | ℝ |
| y = cos (x) | ℝ | ℝ |
| z = tg(x) | {x ∈ R | x ≠ π/2 + kπ, k ∈ Z} | ℝ |

Com base no comportamento e nas propriedades das referidas funções,
  (A) a função z é decrescente em todos os intervalos de seu domínio nos quais as funções w e y assumem sinais contrários.
  (B) as funções w e y são, ambas, crescentes no intervalo {0 ≤ x < π/2}.
  (C) a função w é crescente, e a função z é decrescente no intervalo {π ≤ x < 3π/2}.
  (D) as funções w, y e z são periódicas e de mesmo período, que é π.
  (E) a função z é uma função periódica cujo período é π.
```
