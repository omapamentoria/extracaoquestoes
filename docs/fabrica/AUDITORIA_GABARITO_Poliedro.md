# Auditoria de gabarito — simulados Poliedro (drive antigo)

*Rodada de 19/12/2026 (ordem do Matheus). Base: `Banco-de-questoes`, ramo `claude/busy-tesla-cibdm3`. Ferramentas: `extracaoquestoes`, ramo `claude/fabrica-simulado-poliedro-ferramentas` (`gab_poliedro.py`, `poliedro_ano.sh`, `poliedro_pr.py`).*

## 1. Resposta curta

- Reconferi o gabarito de **todas as questões de simulado ENEM da Poliedro** do drive antigo (2018–2026) contra a resolução/gabarito oficial da própria casa: as que já estavam no banco (sem `prova_completa`) e as novas.
- **73 gabaritos do banco antigo estavam errados**; em cada um o comentário foi apagado (8 campos vazios), a questão continua publicada com o gabarito certo e o id está em `final/comentarios_a_refazer_2026-12_poliedro_<ano>.json`.
- Os erros se concentram no **banco antigo de 2018 e 2021**: ali o gabarito tinha sido tirado do arquivo de outro dia/simulado (arquivos do Drive com nome/vínculo trocado).

## 2. Como foi conferido

1. **Resolução oficial da casa** ("QUESTÃO NN … Resposta correta/Gabarito: X", em duas colunas): duas leituras independentes do PDF (blocos ordenados por coluna e ordem de fluxo do PDF) que têm de dar a mesma letra; idioma (inglês/espanhol, questões 1–5) lido pelo marcador "opção".
2. **Grade de gabarito** de 1 página (simulados 2019–2021 e 2024), quando existe: duas leituras (pdftotext e pymupdf) e tem de concordar com a resolução; fonte de outro dia é ignorada (cabeçalho do PDF).
3. **Conteúdo:** a própria resolução diz quais alternativas são "incorretas"; a letra que sobra tem de ser a do gabarito (confere na grande maioria; as poucas discordâncias eram falha da leitura automática do texto, conferidas à mão). Exatas: amostra resolvida à mão (ex.: 2025 s2 d2 Q120 pneus: T = 293 K × 1,15 ≈ 337 K = 64 °C → D; 2023 s2 d2 Q153: ângulo BPI = 180° − 80° = 100° → C; Q161: área B − A = 200 − 72 = 128 → E; 2025 s1 d2 Q166, Q179, Q180 e 2021 s2 d2 Q140, Q093 idem).
4. Dia 2 numerado 1–90 nos PDFs antigos foi renumerado 91–180 (padrão da plataforma). Prova só vira `prova_completa` com todas as questões publicadas.

## 3. Resultado por ano

| ano | PDFs | questões conferidas | já no banco antigo | gabaritos errados no banco | PR |
|---|---|---|---|---|---|
| FUVEST | 0 | 0 | 0 | **3** | #181 |
| 2026 | 8 | 709 | 1 | **1** | #163 |
| 2025 | 8 | 650 | 9 | **8** | #164 |
| 2024 | 10 | 925 | 159 | **0** | #165 |
| 2023 | 8 | 740 | 8 | **1** | #166 |
| 2022 | 4 | 367 | 9 | **0** | #167 |
| 2021 | 7 | 650 | 207 | **23** | #169 |
| 2020 | 2 | 95 | 93 | **0** | #171 |
| 2019 | 3 | 280 | 147 | **0** | #172 |
| 2018 | 8 | 645 | 249 | **37** | #173 |

### Ids com gabarito corrigido (comentário apagado)

- **FUVEST (3):** 116368, 116370, 116372
- **2026 (1):** 113664
- **2025 (8):** 113357, 113359, 113360, 113361, 113362, 113363, 113364, 113365
- **2023 (1):** 110355
- **2021 (23):** 106832, 106834, 106831, 106833, 106835, 106836, 106837, 106838, 106839, 106840, 106841, 106842, 106843, 106845, 106846, 106847, 106848, 106849, 106851, 106854, 106856, 106857, 106863
- **2018 (37):** 102120, 102121, 102122, 102123, 102124, 102126, 102127, 102138, 102139, 102141, 102143, 102145, 102147, 102148, 102151, 102177, 102203, 102205, 102209, 102210, 102225, 102247, 102303, 102304, 102305, 102306, 102307, 102311, 102313, 102315, 102322, 102327, 102338, 102396, 102399, 102400, 102402

## 3b. Rodadas incrementais (completam provas já publicadas)

- #177 (2023): **Poliedro 2023 simulado 2 completo** (dia 1 + dia 2, 185 questões).
- #178 (2021): **Poliedro 2021 simulado 2 completo**; dia 1 do simulado 1 e do simulado 4 completos (esses simulados não têm dia 2 completo/PDF).
- #179 (2025): **Poliedro 2025 simulado 1 completo** (dia 1 + dia 2).
- #181 (FUVEST Poliedro 2025, ciclos 1–3): 149 questões novas, 3 gabaritos do banco corrigidos; ciclo 2025/1 FUVEST P1225 (2023) fora: extrator falhou.
- Pendentes que restam (símbolo/figura/fórmula): ~400, não publicadas; ver `_banco/pendentes/poliedro<ano>/`.

## 4. Ficaram de fora e por quê

| PDF | motivo |
|---|---|
| P3027 (2020, simulado 1 dia 2) | sem gabarito/resolução no Drive (categoria E); 65 questões do banco antigo ficam como estão (não conferidas) |
| P3010 (2018, simulado 3 dia 1) | a resolução oficial traz duas letras para as questões 25 e 90 (arquivo com mais de um caderno): prova vermelha, nada publicado |
| 2ª fase FUVEST/UNESP, simulados UNESP/UNICAMP | discursivas e provas de formato próprio: fora desta rodada |

## 5. Provas com selo de prova completa nesta rodada

Dias fechados (todas as questões publicadas): ver `Poliedro AAAA simulado N - dia D` nos PRs. Um simulado só é completo com os dois dias; as questões pendentes (símbolo/figura/fórmula que o extrator não traduz) **não foram publicadas** e estão em `_banco/pendentes/poliedro<ano>/` para o mutirão.
