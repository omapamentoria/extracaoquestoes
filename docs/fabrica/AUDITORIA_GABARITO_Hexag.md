# Auditoria de gabarito — simulados Hexag ENEM (drive antigo), rodada de 19/12/2026

Ordem do Matheus: completar os simulados Hexag e conferir o gabarito de todas as questões (as que já estavam no banco e as novas).
Método: gabarito = **só a resolução oficial da própria Hexag** (um PDF por dia, "NN Alternativa X" / "Questão NN … Alternativa X"), lida por **3 leituras independentes** (`ferramentas_nuvem/fabrica/gab_hexag.py`: pdftotext por coluna, pdfplumber sem a marca d'água, pdftotext -raw); a chave só vale com as 3 completas e de acordo (4 chaves de 2023 tiveram voto 2×1 por causa da marca d'água e foram conferidas no bloco da resolução). A resolução do dia certo é escolhida pelo conteúdo (o catálogo trocava dias em 2021 e ligava as duas resoluções a cada prova).

## Resultado por ano (PRs no `Banco-de-questoes`, todos sem merge)

| ano | PR | provas | questões lidas com gabarito oficial | já no banco | **gabaritos do banco errados** | publicadas agora | fora (por quê) |
|---|---|---|---|---|---|---|---|
| 2023 | #182 | 4 (sim. 1–2) | 370 | 0 | 0 | 201 | 169: alternativas desenhadas como imagem, fórmulas |
| 2022 | #170 | 6 (sim. 1–3) | 555 | 19 | **16** | 496 | 59: fórmulas/símbolos a transcrever |
| 2021 | #187 | 8 (sim. 1–4) | 738 | 0 | 0 | 298 | 440: alternativas em imagem, fórmulas |
| 2020 | #188 | 10 (sim. 1–3, 5, 6) | 925 | 0 | 0 | 418 | 507: idem; dias 2 de 2020 quase todos em imagem |
| 2019 | #189 | 10 (sim. 1–5) | 925 | 306 | **5** | 590 | 335: idem; sim. 5 dia 2 quase todo em imagem |
| **total** | | **38** | **3.513** | **325** | **21** | **2.003** | **1.510** |

Nenhum simulado fechou 90/90 sem pendência, então **nenhum recebeu selo de prova completa** (`prova_completa`); as questões prontas foram publicadas sem selo. Cada dia fechará quando as pendentes forem transcritas (lista por prova em `_banco/pendentes/hexag<ano>/`).

## Gabaritos do banco antigo que estavam errados (21; comentário apagado, listados em `final/comentarios_a_refazer_2026-12_hexag_<ano>.json`)
- **2022 (16):** 108139 (E→B), 108141 (B→C), 108142 (D→B), 108143 (C→D), 108144 (C→D), 108146 (D→E), 108147 (C→B), 108148 (A→E), 108149 (E→A), 108150 (B→C), 108151 (A→D), 108152 (D→C), 108153 (B→E), 108155 (A→E), 108156 (C→E), 108157 (A→B). Amostra conferida pelo conteúdo (ex.: 108151, perímetro 2·(18+30)=96 m ×5 fios = 480 m ÷ 50 = 9,6 → 10 rolos = D).
- **2019 (5):** 103363 (B→E), 103520 (E→C); e 103625 (B→D, salto de 1,25 m → t = 2·√(2h/g) = 1,0 s), 103626 (D→A, 93 GeV / 3 km = 31 MV/m), 103627 (C→D, (108,3−90)/90 ≈ 20%), todos conferidos resolvendo a questão (essas 3 não casaram com a extração nova, que ficou toda em imagem).
- 2020, 2021 e 2023: nenhuma questão antiga no banco (ausentes); 0 erros possíveis de medir.
- Das 328 questões Hexag antigas (2019 e 2022): 19 de 2022 e 306 de 2019 foram conferidas; 3 ficaram sem par e foram conferidas à mão. Ou seja, **21 de 325 (6%) estavam erradas**; em 2022, 16 de 19 (84%).

## Achados
- No banco antigo, as questões 1–5 de **espanhol** do dia 1 estavam rotuladas como **inglês** (`N-ING`) em 2019; idioma, número e origem corrigidos nas que casaram (o extrator rotula as duas versões como inglês; o `roda_lote.py` agora separa pela ordem).
- Os PDFs de 2023 trazem **marca d'água de texto** (nome do aluno, Helvetica não embutida) que mistura letras ao texto; removida em cópia (`mutirao_hexag/limpa_marca.py` → `_norm/`).
- **2019 simulado 6 dia 2 (P2789):** o gabarito ligado no catálogo é cópia idêntica (mesmo md5) do gabarito do simulado 1 dia 2: **fora**, sem gabarito próprio.
- **Simulado 4 de 2020** e **dia 1 do simulado 6 de 2019** não existem no drive.
- Questão 5 de espanhol de 2019 simulado 2 (id 103369) está no banco antigo sem alternativas: continua pendente (a extração nova também não leu as alternativas).

## Fora desta rodada
- **Fuvest 2024 (P1224), UERJ 1–3 (P1370/P1372/P1374), Unesp (P2078):** são simulados de outros vestibulares, não ENEM: não tratados (formato e gabarito próprios).
- **Dias 2 dos simulados 2020 (alguns), 2021 e simulado 5/2019 dia 2:** quase toda a prova em imagem (alternativas/fórmulas): ficam para "fora – OCR depois" (regra de custo).
- Sem OCR e sem transcrição de PDF escaneado, como pedido.

## Ferramentas (ramo `claude/fabrica-simulado-hexag-ferramentas`)
`gab_hexag.py` (leitor 3×), `mutirao_hexag/hifens.py` (hífen de quebra de linha, conferido no texto do PDF), `mutirao_hexag/limpa_marca.py`, ajustes em `roda_lote.py`/`publica.py`/`integra.py`/`verifica_lote.py` e `catalogo.py` (`HEXAG_GAB`: dia e resolução certos de cada prova). Lembrete: `ln -s <repo> ~/mnt/BM` e `ENEM_LETRA_CIRCULO=1`.
