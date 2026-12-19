# Auditoria de gabarito — simulados SAS (rodada de 18–19/12/2026)

Ordem do Matheus: completar os simulados SAS do drive antigo e conferir o gabarito de todas as questões (as que já estavam no banco e as novas).
Método: gabarito = **só a resolução oficial da própria casa** (mesmo caderno/cor, conferida com a cor da prova), lida por **duas leituras
independentes** (`ferramentas_nuvem/fabrica/gab_sas.py`: pdftotext × pdfplumber, ou 3 leituras quando uma falha), e a letra tem que bater com a
alternativa que o próprio bloco da resolução marca como "(V)/CORRETA". Qualquer letra divergente ou chave lida por uma leitura só sem confirmação
deixa a prova **vermelha** (nada dela é publicado).

## Resultado por ano (PRs no `Banco-de-questoes`, todos sem merge)

| ano | PR | provas lidas | questões conferidas | já estavam no banco (conferidas contra o oficial) | **gabaritos do banco errados** | simulados com os 2 dias completos |
|---|---|---|---|---|---|---|
| 2026 | #137 | 9 | 835 | 167 | **4** | 1, 3, 4, 5 (+ dia 1 do 2) |
| 2025 | #155 | 9 | 835 | 0 (ausentes) | 0 | 3, 4, 5, 6 |
| 2024 | #149 | 8 | 735 | 143 | **4** | 1, 3, 6 |
| 2023 | #154 | 11 | 1.020 | 211 | **7** | 1, 2, 3, 5, 6 (+ dia 1 do 4) |
| 2018 | #156 | 10 | 924 | 784 | 0 | 1, 2, 3, 5 (+ dia 2 do 4) |
| 2017 | #157 | 6 | 464 | 331 | 0 | 2 (+ dia 2 do 1) |
| 2016 | #158 | 6 | 549 | 361 | 0 | nenhum (dia 1 do 3 e do 4 com selo) |
| 2020 | #160 | 6 | 858 | 233 | **3** (105582 C→B, 105586 C→E, 105588 C→D; opção espanhol) | 1 (+ dia 1 do 2) |
| 2019 | #161 | 8 | 744 | 0 (ausentes) | 0 | 1, 2, 5 (+ dia 1 do 6) |
| 2015 | #162 | 2 | 185 | 55 | 0 | 3 |
| **total** | | **75** | **7.149** | **2.285** | **18** | **28 simulados** |

### Gabaritos do banco antigo que estavam errados (15) — todos com comentário apagado e listados em `final/comentarios_a_refazer_2026-12_sas.json`
- 2026 (simulado 1, dia 1, opção espanhol): 113813 (C→E), 113815 (C→E), 113817 (C→B), 113821 (C→A)
- 2024 (simulado 1, dia 1): 113007 (C→A), 113010 (C→E), 113012 (C→B), 113014 (C→E)
- 2023: 111586 (C→B), 111590 (C→D), 111592 (C→D), 111747 (C→A), 111751 (C→E), 111753 (C→A), 111755 (C→B)

**Padrão importante:** os 15 erros são questões 1–5 da **opção espanhol** do dia 1 (a extração antiga copiou a letra da opção inglês, "C").
2018, 2017 e 2016 (que têm uma só versão de idioma) vieram limpos (0 erros em 1.476 questões do banco conferidas).
O padrão se repetiu em 2020 (3 erros). 2019 e 2015 não tinham questões antigas no banco para comparar (2015 simulado 3: 0 erros).

## O que ficou fora (e por quê)
- **Camada de texto corrompida / escaneada (vai para "fora - OCR depois"):** 2025 simulado 1 (dia 1 e 2) e simulado 2 dia 2; 2024 simulados 4 dia 1 e 5 (dia 1 e 2).
- **Sem resolução/gabarito no Drive:** 2026 simulado 2 dia 2 (P3529); 2024 simulado 2 dia 1 (P3474); 2020 simulado 4 dia 2 (P3885); 2015 P3799; 2016 P3815.
- **Resolução ilegível/divergente:** 2023 simulado 4 dia 2 (questões 94–96); 2017 simulados 3 (dia 2, P3825) e 4 (P3829/P3830); 2016 simulado 5 dia 2 (P3814).
- **Questões 91–95 (inglês/espanhol) em duas versões sem rótulo de idioma:** 2016 dias 2 dos simulados 2, 3 (P3807) e 4.
- **Pendentes de figura/fórmula não revisadas por custo:** 2024 dia 2 dos simulados 2 e 4; 2017 simulado 3 dia 1; 2016 simulados 1 e 2 e dia 2 do 4 (publicadas sem selo de prova completa, só as questões prontas).
- **Questão sem gabarito/extração:** 2018 simulado 4 dia 1 (questão 61 não achada pelo extrator); 2017 simulado 1 dia 1 (questão 5); 2016 simulado 4 dia 2 questão 164 (alternativas B e C idênticas no próprio PDF).
- **2021:** as 12 resoluções têm cadernos misturados (letras conflitantes): fora. **2022:** só 3 provas legíveis e nenhuma fecha simulado: nenhum PR. **2020:** simulados 2 dia 2, 3 dia 1, 5 dia 1 e 6 fora (letras conflitantes/ilegíveis). **2019:** simulados 3 dia 2 e 6 dia 2 fora. **2015:** simulados 1 e 2 fora. **2014:** 6 provas, nenhuma passa na conferência de gabarito (resoluções em formato antigo e extração zerada): fora.
- **Simulados SSA da SAS (7 provas B, 2022–2024):** formato próprio (disciplinas por prova, exame SSA); ficam para uma rodada específica com o leitor de SSA/UPE.

## Achados de metadados corrigidos
- O banco antigo gravava `Simulado SAS 4` / `simulado_n 4` para todos de 2025/2026 ("S4S" é a sigla da casa); agora vale o número da pasta.
- 2023 simulado 2: os arquivos do Drive estão com o dia trocado (o PDF traz "2o DIA" no arquivo rotulado dia 1).
- 2024 simulado 3 dia 2: o arquivo trazia as Humanas do dia 1 coladas no fim (ignoradas).
- Nome da prova: `SAS 2024 simulado 3 - dia 1` (um nome único por simulado + dia; `prova_completa_cor` vazio).
