# SSA da UPE (30/11/2026) — relatório

PR no `Banco-de-questoes`: ramo `claude/fabrica-ssa-upe` (sem merge, espera o Matheus). Faixa: parte 47, ids 370000–370942.

- 55 de 57 provas objetivas completas (SSA 1, 2 e 3, dia 1 e 2) = 2.676 questões publicadas; 943 novas e 1.733 que já estavam no banco (casadas pelo texto, mantêm id, comentário e classificação).
- Pendentes que sobraram (2 questões): 2022 SSA 3 dia 2, Q58 (a figura não existe no PDF) e 2021 SSA 3 dia 1, Q16 (o próprio PDF tem trechos em branco; gabarito "anulada"). A 2025 SSA 2 dia 2 foi fechada à mão (páginas escaneadas).
- Tabela por prova: `_banco/fabrica/ssa_upe/tabela_final.md`.
- Gabarito: leitura independente do PDF oficial (`gab_upe.py`, NULA = anulada). **Atenção:** os gabaritos do Drive novo (2021–2024) são "PRELIMINAR"; não achei os definitivos na internet. Os do Drive antigo (2015–2020, 2025) são definitivos.
- Gabaritos que mudaram em questões já no banco (comentário apagado, lista em `final/comentarios_a_refazer_2026-11_ssa_upe.json`): ids 8932, 116944, 116698 (viraram "anulada"). Mais 6 registros antigos (117059, 117093, 117131, 117203, 117258, 117384) que tinham o texto de OUTRA questão (numeração trocada na extração antiga): texto corrigido pelo PDF e comentário apagado.
- Classificação: as 943 novas conferidas à mão por lote (470 trocadas em `correcoes/ssa_upe_classif.txt`).
- Ferramentas novas: `gab_upe.py`, `ssa_upe_catalogo.py`, `injeta_transcritas.py` (questão que o extrator não acha, transcrita à mão), `recorta.py`; extrator corrigido (número partido "2 9.", "43.Observe", número sozinho na linha); `_nao_casa` e `apaga_comentario` nas correções.
- Defeito antigo do banco (não mexi): ids com `origem_texto` apontando para número errado.
- Fora do escopo: "SSA 1 ANO" e "6º ano fundamental" 2024 (outro público) e os simulados SAS.
- Não existem no Drive: 2022 SSA 1; 2023 SSA 2 dia 2; 2024 SSA 1 e SSA 2; 2025 SSA 3; 2026 (SSA 1, 2 e 3).
