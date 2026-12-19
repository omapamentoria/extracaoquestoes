# Auditoria de gabarito — simulados Somos (rodada de 19/12/2026)

Ordem do Matheus: completar os simulados Somos do drive antigo e conferir o gabarito de **todas** as questões (as que já estavam no banco e as novas).
Método: gabarito = **só a resolução oficial da própria prova** (`ferramentas_nuvem/fabrica/gab_somos.py`): duas leituras independentes (`pdftotext -layout` × `pdfplumber`), mais a conferência pelo bloco da própria resolução (`X) CORRETA/INCORRETA` de cada alternativa) com o cabeçalho `Questão N  Resposta X`. Qualquer divergência entre as leituras, ou entre cabeçalho e bloco, para a prova (nada dela é publicado) ou é resolvida **pelo conteúdo** (resolvendo a questão) e anotada em `final/notas_gabarito_somos_<ano>.json`.

## Resultado por ano

| ano | provas lidas | provas com gabarito lido | questões conferidas | já estavam no banco (conferidas contra o oficial) | **gabaritos do banco errados** |
|---|---|---|---|---|---|
| 2026 | 7 | 7 | 650 | 0 | **0** |
| 2025 | 10 | 10 | 930 | 55 | **2** |
| 2024 | 10 | 10 | 925 | 261 | **11** |
| 2023 | 10 | 10 | 925 | 448 | **13** |
| 2022 | 9 | 7 | 650 | 304 | **8** |
| 2021 | 12 | 12 | 1110 | 915 | **22** |
| **total** | | 56 | 5190 | 1983 | **56** |

## Gabaritos do banco antigo que estavam errados (comentário apagado, listados em `final/comentarios_a_refazer_2026-12_somos_<ano>.json`)

- **2025** (2): 113302 (B→E), 113303 (C→A)
- **2024** (11): 111970 (C→E), 111961 (B→A), 111963 (B→D), 111965 (A→D), 111967 (A→C), 111969 (C→D), 112035 (C→E), 112037 (B→E), 112038 (B→A), 112040 (E→D), 112042 (E→B)
- **2023** (13): 109906 (A→C), 109967 (E→D), 110104 (E→A), 110108 (A→C), 110110 (A→C), 110178 (B→E), 110182 (B→A), 110186 (C→A), 110293 (B→A), 110294 (C→E), 110136 (C→D), 110143 (C→D), 110147 (B→D)
- **2022** (8): 108219 (E→C), 108222 (C→D), 108224 (B→E), 108226 (A→E), 108228 (C→B), 108376 (C→D), 108378 (E→B), 108380 (A→C)
- **2021** (22): 105807 (D→E), 105809 (B→C), 105811 (B→A), 105813 (A→D), 105892 (E→A), 105894 (E→D), 105896 (B→C), 105898 (A→C), 106121 (C→E), 106123 (D→A), 106156 (C→B), 106160 (B→A), 106162 (C→B), 106158 (E→C), 106325 (B→D), 106327 (B→A), 106329 (B→A), 106331 (C→A), 106333 (B→C), 106497 (B→E), 106501 (B→D), 106505 (B→C)

**Padrões encontrados:**
- A maioria é das questões 1–5 da **opção espanhol** do dia 1: a extração antiga copiou a letra da opção inglês (mesmo padrão do SAS e Bernoulli).
- Em 2023 (3º simulado dia 1: Q39, Q46, Q51; 1º simulado dia 1: Q60) e 2024 (4º simulado dia 1, Q83), o **cabeçalho da resolução oficial contradiz o próprio bloco** da questão (ex.: `Resposta C` mas o bloco marca D como CORRETA). Resolvidas pelo conteúdo (vale o bloco) e anotadas em `notas_gabarito_somos_<ano>.json`; nas de 2023 o banco antigo seguia o cabeçalho, portanto estava errado.
- 2022, 1º simulado dia 2, Q180 (colunas cilíndricas): banco E, oficial e conteúdo C (área lateral 2π·X·3 = 18X; 25·18X = 450X).
- No 1º simulado de 2024 os arquivos dos dois dias estavam trocados no Drive (P2952 = dia 2, P2953 = dia 1).

## O que ficou fora (e por quê)

- 2022 P2914: gabarito: 90 divergência(s) entre o PDF oficial e a extração
- 2022 P2923: gabarito: 90 divergência(s) entre o PDF oficial e a extração
- **PDF escaneado / sem texto (fora - OCR depois):** 2026 simulado 3 dia 2 (P2863); 2022 resoluções P2916 e P2925 (simulados 4 e 6, dia 2).
- **Texto corrompido (categoria E, fora do escopo):** 2022 P2904, P2907, P2909; resoluções 2022 P2902, P2906, P2908.
- **Numeração/extração que não bate com a resolução:** 2025 simulado 1 dia 2 (P2976); **resolução ilegível:** 2025 simulado 3 dia 2 (P2984).
- **Provas Fuvest do Somos** (P1229, P1231; formato Fuvest, não ENEM): fora deste escopo.
- **Questões pendentes** (tabela/figura/símbolo/alternativas duplicadas, a conferir olhando a imagem; não publicadas): ver o relatório de cada PR. Nenhum simulado ganhou o selo de prova completa além dos listados nos PRs.

Ferramentas: `ferramentas_nuvem/fabrica/gab_somos.py`, `roda_lote.py` (lotes `somos2021`…`somos2026`), relatórios em `_banco/fabrica/somos<ano>/relatorio.md`.
