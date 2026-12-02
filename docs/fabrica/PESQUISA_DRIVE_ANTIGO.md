# Pesquisa — provas do drive antigo: quais estão completas na plataforma?

*Rodada de pesquisa (02/12/2026). Nada foi extraído nem publicado. Tudo calculado por script a partir do banco publicado
(`Banco-de-questoes`, ramo `claude/busy-tesla-cibdm3`, `final/partes/`, 65.543 questões) e do catálogo do drive antigo.*

## 1. Como li os dados (e o que é "drive antigo")

- **Drive antigo** = os 4.237 PDFs de `_banco/catalogo.csv` (`origem` DRIVE = pasta "DRIVE ENEM + VEST - SIGAM @WAGNERNAMED", 3.543; `origem` MAPA = "O Mapa Mentoria", 694).
  **Drive novo (drive2)** = `_banco/catalogo_drive2/` (códigos P4238 em diante). 420 PDFs do drive novo já trazem o campo `ja_no_drive_antigo` (ligação exata com o PDF antigo).
- **Unidade de contagem = 1 PDF de prova objetiva** do catálogo antigo (`papel = prova`, `status = a extrair`): **1.154 PDFs**
  (698 de prova oficial + 456 de simulado). Duplicatas, gabaritos, resoluções e "sem questões" ficaram fora. Um PDF de ENEM/simulado é **um dia**.
- **Ligação PDF ↔ banco:** pelo código `Pxxxx` que cada questão guarda em `origem_texto` (27.204 das 28.090 questões das partes 1–37 têm esse código; as 886 restantes são FPS, SSA e ENEM antigo, sem código, e não entram na conta).
- **Prova completa (A/D)** = todas as questões da prova com `prova_completa` e `prova_completa_ordem` sem buracos (1..N; ENEM dia 2 começa em 91; idioma inglês/espanhol repete ordem).
- **N esperado** = `questoes_estimadas` do catálogo (estimativa do 1º passe, não confere cada PDF). Quando não há, escrevi **"N desconhecido"**.
- **Limites desta pesquisa (sem abrir PDFs):** o N do catálogo pode errar para mais ou para menos; "fragmentada" = menos números distintos no banco do que o N estimado;
  o cruzamento banca+ano do item D "média" é por **aproximação** (não prova que o PDF antigo e o novo são o mesmo caderno) — ver nota abaixo.

## 2. Totais (PDFs de prova objetiva do drive antigo)

| cat | situação | provas | q_esperadas_catalogo | q_ja_no_banco | q_que_faltam | provas_N_desconhecido |
|---|---|---|---|---|---|---|
| A | A completa (PDF do drive antigo) | 41 | 1710 | 1902 | 0 | 0 |
| B | B fragmentada | 285 | 22856 | 14501 | 8463 | 3 |
| C | C ausente do banco | 347 | 21518 | 0 | 21518 | 54 |
| D | D completa pela fábrica v2 (PDF do drive novo) | 319 | 11758 | 6889 | 0 | 127 |
| E | E impossível por ora | 162 | 2055 | 0 | 2055 | 75 |

- **A + D = 360 provas já completas** na plataforma (A = 41, SSA; D = 319, das quais 73 com ligação exata ao PDF do drive novo e 246 por correspondência banca+ano[+dia], confiança média).
- **Ainda dá para completar (B + C, com gabarito e texto legível): 626 PDFs, ≈ 29,872 questões** (a maior parte são simulados: ≈ 25,439 questões em 433 PDFs).
- Em B há **14,501 questões que já estão no banco** mas **sem a marca de prova completa** (extração rápida do drive antigo): elas serão reaproveitadas, não refeitas do zero.
- **E (impossível por ora): 162 PDFs** — motivos: sem gabarito/resolução no catálogo, discursiva/redação/2ª fase, escaneada ou texto corrompido. Detalhe no CSV (coluna `motivoE`).
- `N desconhecido`: 259 PDFs sem estimativa; não somados em "q que faltam".

> **Nota sobre D "média":** para provas que a fábrica v2 extraiu do drive novo sem ligação formal ao PDF antigo, usei banca + ano (+ dia; no ENEM, regular × PPL). Em UERJ, UFU, UNICAMP e FUVEST pode haver mais de um caderno/fase no mesmo ano, então vale **conferir esses D antes de dar como fechados** (coluna `conf` e `grupo_banco` no CSV).

## 3. Por banca

| banca / grupo | A | B | C | D | E | total | faltam (B+C) | faltam (E) |
|---|---|---|---|---|---|---|---|---|
| Simulado SAS | 0 | 57 | 77 | 0 | 3 | 137 | 8596 | 180 |
| Simulado Poliedro | 0 | 31 | 36 | 0 | 1 | 68 | 4713 | 90 |
| Simulado Bernoulli | 0 | 87 | 26 | 0 | 7 | 120 | 4274 | 360 |
| Simulado Somos | 0 | 33 | 30 | 0 | 4 | 67 | 3419 | 0 |
| Simulado Hexag | 0 | 15 | 29 | 0 | 8 | 52 | 3357 | 0 |
| UNEMAT | 0 | 2 | 26 | 9 | 2 | 39 | 1185 | 44 |
| ENCCEJA | 0 | 0 | 22 | 0 | 12 | 34 | 660 | 300 |
| ENEM (oficial) | 0 | 4 | 5 | 79 | 1 | 89 | 642 | 90 |
| FATEC | 0 | 28 | 2 | 0 | 0 | 30 | 634 | 0 |
| FUVEST | 0 | 6 | 43 | 6 | 5 | 60 | 582 | 36 |
| Simulado Farias Brito | 0 | 0 | 6 | 0 | 0 | 6 | 540 | 0 |
| Simulado Objetivo | 0 | 0 | 6 | 0 | 0 | 6 | 540 | 0 |
| UFGD | 0 | 4 | 4 | 2 | 10 | 20 | 316 | 202 |
| FAMERP | 0 | 0 | 7 | 23 | 0 | 30 | 195 | 0 |
| UEL | 0 | 2 | 4 | 2 | 47 | 55 | 162 | 159 |
| USS | 0 | 6 | 0 | 0 | 0 | 6 | 57 | 0 |
| UERJ | 0 | 3 | 3 | 73 | 44 | 123 | 45 | 536 |
| UFMS | 0 | 3 | 0 | 2 | 0 | 5 | 40 | 0 |
| UNICAMP | 0 | 3 | 20 | 40 | 7 | 70 | 24 | 48 |
| FAMEMA | 0 | 0 | 0 | 7 | 10 | 17 | 0 | 0 |
| SSA | 41 | 0 | 0 | 5 | 0 | 46 | 0 | 0 |
| UFU | 0 | 1 | 1 | 42 | 1 | 45 | 0 | 10 |
| UNESP | 0 | 0 | 0 | 10 | 0 | 10 | 0 | 0 |
| Unifesp | 0 | 0 | 0 | 19 | 0 | 19 | 0 | 0 |

*A=completa (antigo), B=fragmentada, C=ausente, D=completa pela v2, E=impossível. "faltam" = questões esperadas menos as que já existem (só somando PDFs com N conhecido).*

### Top 10 por questões a completar (B+C)
| banca / grupo | B | C | faltam (B+C) |
|---|---|---|---|
| Simulado SAS | 57 | 77 | 8596 |
| Simulado Poliedro | 31 | 36 | 4713 |
| Simulado Bernoulli | 87 | 26 | 4274 |
| Simulado Somos | 33 | 30 | 3419 |
| Simulado Hexag | 15 | 29 | 3357 |
| UNEMAT | 2 | 26 | 1185 |
| ENCCEJA | 0 | 22 | 660 |
| ENEM (oficial) | 4 | 5 | 642 |
| FATEC | 28 | 2 | 634 |
| FUVEST | 6 | 43 | 582 |

## 4. SAS e Bernoulli (simulados do drive antigo) — o caso que você citou

**Resposta curta: nenhum dos dois tem simulado completo na plataforma.** As questões extraídas na rodada rápida entraram no banco sem `prova_completa`, e quase todas as provas estão faltando 15–30% das questões.

| | SAS | Bernoulli |
|---|---|---|
| PDFs de simulado (dias) | 137 (2014–2026) | 120 (2019–2026) |
| Fragmentados (B) | 57 | 87 |
| Ausentes do banco (C) | 77 | 26 |
| Impossíveis (E) | 3 | 7 |
| Completos (A/D) | 0 | 0 |
| Questões já no banco (em B) | 3,084 de 4,825 esperadas | 5,890 de 7,824 esperadas |
| Questões que faltam (B+C) | 8,596 | 4,274 |
| Com gabarito no catálogo | 133/137 | 115/120 |

**SAS por ano**
| ano | PDFs | B | C | E | q_esperadas | q_no_banco | faltam |
|---|---|---|---|---|---|---|---|
| 2014 | 6 | 6 | 0 | 0 | 540 | 42 | 498 |
| 2015 | 5 | 5 | 0 | 0 | 450 | 177 | 273 |
| 2016 | 9 | 9 | 0 | 0 | 809 | 580 | 229 |
| 2017 | 8 | 8 | 0 | 0 | 720 | 370 | 350 |
| 2018 | 10 | 10 | 0 | 0 | 895 | 760 | 135 |
| 2019 | 10 | 0 | 10 | 0 | 900 | 0 | 900 |
| 2020 | 11 | 3 | 7 | 1 | 992 | 228 | 764 |
| 2021 | 12 | 0 | 12 | 0 | 1080 | 0 | 1080 |
| 2022 | 14 | 3 | 11 | 0 | 1180 | 165 | 1015 |
| 2023 | 15 | 7 | 8 | 0 | 1222 | 383 | 839 |
| 2024 | 14 | 4 | 9 | 1 | 1186 | 217 | 969 |
| 2025 | 12 | 0 | 12 | 0 | 984 | 0 | 984 |
| 2026 | 10 | 2 | 8 | 0 | 902 | 162 | 740 |

**Bernoulli por ano**
| ano | PDFs | B | C | E | q_esperadas | q_no_banco | faltam |
|---|---|---|---|---|---|---|---|
| 2019 | 10 | 10 | 0 | 0 | 899 | 797 | 102 |
| 2020 | 8 | 8 | 0 | 0 | 715 | 609 | 106 |
| 2021 | 20 | 16 | 0 | 4 | 1799 | 1085 | 714 |
| 2022 | 16 | 16 | 0 | 0 | 1440 | 1180 | 260 |
| 2023 | 18 | 18 | 0 | 0 | 1621 | 1123 | 498 |
| 2024 | 16 | 11 | 2 | 3 | 1170 | 663 | 507 |
| 2025 | 16 | 6 | 10 | 0 | 1440 | 290 | 1150 |
| 2026 | 16 | 2 | 14 | 0 | 1440 | 143 | 1297 |

Observações:
- Cada simulado ENEM = 2 PDFs (dia 1 e dia 2) de ~90 questões; o simulado só vira "completo para o aluno" quando os **dois dias** estão completos. No total do catálogo há 193 simulados (SAS 56, Bernoulli 45, Poliedro 31, Somos 34, Hexag 21, Farias Brito 3, Objetivo 3).
- Nos PDFs B, o dia 2 está mais incompleto que o dia 1 (mediana do esperado já no banco: SAS 74% × 84%; Bernoulli 68% × 89%).
- Bernoulli ausente (C) são os simulados 2024–2026; SAS ausente (C) está espalhado de 2019 a 2026.
- Lista PDF a PDF: `_banco/pesquisa_drive_antigo/provas_drive_antigo.csv` (filtre `tipo=simulado`, `inst`).

## 5. ENEM (oficial) — separado, regras próprias de caderno/cor

Regra: cada **dia × cor** do ENEM é uma prova; o gabarito tem que ser **da mesma cor**. O ENEM tem 90 questões por dia (+5 de idioma no dia 1, inglês/espanhol). A fábrica v2 completou o ENEM pelo drive novo, numa cor que nem sempre é a do PDF antigo (várias vezes amarelo no PDF antigo × azul no banco), então um PDF do drive antigo de outra cor aparece como **D por correspondência ano+dia (a cor do banco está na coluna `conf`)** — o aluno tem a prova inteira, só não na mesma cor do PDF antigo.

Contagem ENEM oficial: 89 PDFs: A=0, D=79, B=4, C=5, E=1. Falta ≈ 642 questões.

PDFs de ENEM que **não** estão completos (B/C/E):

| pid | ano | edicao | dia | caderno | N_catalogo | numeros_distintos | cat | motivoE | arquivo |
|---|---|---|---|---|---|---|---|---|---|
| P2377 | 1998 | regular |  | amarelo | 63.0 | 0 | C |  | ENEM - 1998 -  Prova amarela.pdf |
| P2381 | 1999 | regular |  | amarelo | 54.0 | 0 | C |  | ENEM - 1999 - Prova amarela.pdf |
| P2452 | 2019 | PPL/reaplicação | 1 | azul | 90.0 | 10 | B |  | BAIXA_PPL_1_DIA_CADERNO_1_AZUL.pdf |
| P2453 | 2019 | PPL/reaplicação | 2 | azul | 90.0 | 20 | B |  | BAIXA_PPL_2_DIA_CADERNO_7_AZUL.pdf |
| P2460 | 2021 | PPL/reaplicação | 1 |  | 90.0 | 0 | C |  | enem 2021 PPL - 1 dia PROVA.pdf |
| P2463 | 2021 | PPL/reaplicação | 2 |  | 90.0 | 0 | C |  | enem 2021 PPL - 2 dia PROVA.pdf |
| P2468 | 2022 | PPL/reaplicação | 1 | amarelo | 90.0 | 59 | B |  | enem2022-2_1dia_prova_amarelo.pdf |
| P2471 | 2022 | PPL/reaplicação | 2 | amarelo | 90.0 | 16 | B |  | enem2022-2_2dia_prova_amarelo.pdf |
| P2496 | 2010 | regular | 1 | amarelo | 90.0 | 0 | E | texto corrompido | ENEM - 2010 - 1° dia - Prova amarela (COM GABARITO).pdf |
| P2500 | 2010 | regular | 2 | amarelo | 90.0 | 0 | C |  | ENEM - 2010 - 2° dia - Prova amarela (COM  GABARITO).pdf |

Pendências já conhecidas em `docs/PENDENCIAS_BANCO.md` (PPL 2019, 2021, 2022, espanhol 2020 digital) coincidem com esta lista.

## 6. Ordem de prioridade sugerida (retorno por esforço)

1. **Simulados ENEM fragmentados (B) — SAS e Bernoulli primeiro.** Retorno máximo: 223 PDFs (SAS 57, Bernoulli 87, Poliedro 31, Somos 33, Hexag 15) onde 60–80% das questões já existem; falta ≈ 7,208 questões e o selo de prova completa. É o que o aluno pediu (simulado inteiro). Fazer **SAS e Bernoulli completos primeiro** (simulados inteiros = os 2 dias).
2. **Simulados ausentes (C) com gabarito:** SAS (77), Poliedro (36), Somos (30), Hexag (29), Bernoulli (26) — ≈ 18,231 questões. Mesma esteira, só que do zero.
3. **ENEM oficial B/C** (PPL e 2009–2012/2017–2019): ~642 questões, alto valor para o aluno e esteira já pronta (`ferramentas_nuvem/enem/`).
4. **Vestibulares com muitos C:** FUVEST (43 PDFs), UNEMAT (26), UNICAMP (20), UFU, ENCCEJA (22), FATEC (28 em B; só 61% das questões esperadas já no banco), UFGD. Verificar primeiro os D "média" desses grupos.
5. **Deixar para depois (E):** discursivas, sem gabarito (seguir a regra de duas fontes confiáveis), escaneadas (OCR caro, ~US$ 2/prova).

> Estimativa de custo (referência do HANDOFF: ~US$ 2 por prova, medido em outro lote; pode variar muito para simulados): os 433 PDFs de simulado dariam ≈ US$ 866; é preciso decidir o orçamento antes de começar.

## 7. Arquivos desta pesquisa
- `_banco/pesquisa_drive_antigo/provas_drive_antigo.csv` — 1 linha por PDF de prova (cat A–E, N do catálogo, questões no banco, questões que faltam, motivo E, confiança, caminho do PDF).
- `_banco/pesquisa_drive_antigo/resumo_por_banca.csv` — tabela da seção 3.
- Scripts em `ferramentas_nuvem/fabrica/pesquisa_drive_antigo/`.
