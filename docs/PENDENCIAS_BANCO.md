# Pendências do banco de questões

Lista só do banco de questões. O Matheus acrescenta itens quando quiser (direto no GitHub: botão de lápis, escrever,
"Commit changes"). Quando um item for resolvido, ele sai daqui e vai para o HANDOFF.

## Faltam arquivos (o Matheus consegue e põe no Drive)

| Prova | O que falta | Por que importa |
|---|---|---|
| ENEM 2010 regular, dias 1 e 2 | Gabarito oficial do INEP (caderno amarelo) | Sem ele a prova não entra inteira. O "(Gabarito)" do dia 1 no Drive é o caderno com as respostas circuladas, e o do dia 2 é o gabarito de 2009. |
| ENEM 2019 PPL/reaplicação, dias 1 e 2 | Prova e gabarito (não estão no Drive novo) | As 128 questões dela no banco antigo seguem sem prova completa. |
| ENEM 2021 PPL/reaplicação | Prova e gabarito no Drive novo (só existem no Drive antigo) | Prova ainda não está inteira no banco. |
| ENEM 2022 PPL/reaplicação | Prova e gabarito no Drive novo (só existem no Drive antigo) | Prova ainda não está inteira no banco. |
| ENEM 2020 digital, dia 1 | Caderno com o Espanhol | As 4 questões de espanhol (4850, 4943, 4981, 5024) não estão no caderno do Drive novo. |

## Decisões do Matheus

- Regra nova de gabarito pela internet: o Matheus achou boa (28/11) e pediu para aplicar na próxima conta (texto em
  `docs/fabrica/PROMPT_OUTRA_CONTA.md`, logo abaixo do prompt).

## A fazer (trabalho do Claude)

- **Lote 10, SSA da UPE (30/11): PRONTA, espera o Matheus aprovar o PR** do `Banco-de-questoes` (ramo `claude/fabrica-ssa-upe`): 55 de 57 provas SSA 1/2/3 (2015–2025, dia 1 e 2) completas, 2.676 questões, 943 novas (ids 370000–370942, parte 47). Faltam 2 questões (2022 SSA 3 dia 2 Q58; 2021 SSA 3 dia 1 Q16). Gabaritos do Drive novo 2021–2024 são PRELIMINARES (definitivos não achados). Comentários a refazer: `final/comentarios_a_refazer_2026-11_ssa_upe.json` (9 ids). Falta no Drive: 2022 SSA 1, 2023 SSA 2 dia 2, 2024 SSA 1 e 2, 2025 SSA 3, 2026. Relatório: `docs/fabrica/SSA_UPE.md`.
- **Lote 4, Unesp (30/11): PR #37** do `Banco-de-questoes` espera o Matheus (15 provas 1ª fase 2017–2027, 1.350 de 1.350 questões; 876 novas, ids 230000–230875, parte 40; 15 provas completas). Todas as 15 provas completas (a Q20 da 2022 Biológicas foi recuperada: as 5 pinturas estavam na página 7). Discursivas/2ª fase ficam de fora por decisão do Matheus.
- **Lote 8, São Camilo (30/11): PRONTA, espera o Matheus aprovar o PR** do `Banco-de-questoes` (ramo `claude/fabrica-sao-camilo`): 14 provas objetivas (Prova II 2016–2019 e 2021–2026, mais a prova única de 2014 e 2015), 640 questões, todas com `prova_completa` (`SÃO CAMILO 2025 1º semestre - dia 1`; só 2025 e 2026 têm duas edições no ano, as outras ficam `regular`); 640 novas (ids 350000–350639, parte 46, sem comentário); 0 pendentes; gabarito = oficial; classificação das 640 conferida à mão (245 trocadas). **Fica de fora a prova II de 2020 (`P7135`, 50 questões):** o gabarito do Drive é cópia do de 2019 e não achei o oficial na internet (Vunesp bloqueia); sem ele não se publica. Também fora: Prova I (discursiva) 2016–2026, redações e critérios.
- **Lote 5, Unifesp (30/11): PRONTA, espera o Matheus aprovar o PR #38** do `Banco-de-questoes` (ramo `claude/fabrica-unifesp`): 10 provas objetivas (2017–2026), 310 questões, todas com `prova_completa` (`UNIFESP 2024 regular - dia 1`); 196 novas (ids 250000–250195, parte 41, sem comentário) e 114 que já estavam no banco; 0 pendentes; gabarito = oficial em todas (0 corrigidos); classificação das 196 conferida à mão (114 trocadas). Fora: discursivas/2ª fase e redações (decisão do Matheus).
- **Lote 5, Einstein (30/11): PRONTA, espera o Matheus aprovar o PR #39** do `Banco-de-questoes` (9 provas objetivas de Medicina, 2019–2027, 50 questões cada = 450 novas, ids 290000–290449, parte 43; todas com `prova_completa*`; 0 pendentes; 0 gabaritos corrigidos; classificação conferida nas 450, 190 trocadas à mão). Fora: discursivas/redação e as provas de Enfermagem/Administração do mesmo Drive.
- **Lote 6, UNICAMP (30/11): PRONTA, espera o Matheus aprovar o PR #40** do `Banco-de-questoes` (ramo `claude/fabrica-unicamp`): 13 provas objetivas 2015–2027 (1ª fase, Conhecimentos Gerais), 1.044 questões, todas com `prova_completa` (`UNICAMP 2024 regular - dia 1`); 480 novas (ids 270000–270479, parte 42, sem comentário) e 564 que já estavam no banco; 0 pendentes; gabarito = oficial do caderno da prova; 1 corrigido (2022 Q42, D → anulada; comentário apagado, em `comentarios_a_refazer_2026-11_unicamp.json`); classificação das 480 conferida à mão (199 trocadas). Fora: discursivas/2ª fase (decisão do Matheus) e o simulado 2027 da Comvest (P9602). Sem gabarito oficial no Drive: 2018 (lido da imagem do PDF do site da Comvest) e 2027 (PDF no site).
- **Lote 7, Santa Casa (30/11): PRONTA, espera o Matheus aprovar o PR #41** do `Banco-de-questoes` (ramo `claude/fabrica-santa-casa`): 10 provas objetivas de Medicina (Conhecimentos Gerais, 2018–2027), 80 questões cada = 800 novas, ids 310000–310799, parte 44; todas com `prova_completa` (`SANTA CASA 2024 regular - dia 1`); 0 pendentes; gabarito = oficial (0 corrigidos; anuladas 2020 Q12 e Q73, 2023 Q77); classificação das 800 conferida à mão (331 trocadas); sem comentário (falta o lote do Gemini). Fora: discursivas/2ª fase/redação e a prova de "Outros cursos" 2026 (P7082, não é Medicina).
- **Lote 3, UEA (30/11): PRONTA, espera o Matheus aprovar o PR #36** do `Banco-de-questoes` (substitui o #35, fechado): 25 provas objetivas completas, 1.460 questões (parte 39, ids 210000–211459), 0 pendentes, gabarito oficial em todas, 2 anuladas ("N"), classificação conferida nas 1.460. Fora: redações/discursivas e a CG 2024 (o Drive só tem o gabarito).
- **Lote 9, Santa Marcelina (30/11): PRONTA, espera o Matheus aprovar o PR #43** do `Banco-de-questoes` (23 provas objetivas 2012–2027, 1.359 publicadas, 22 completas, ids 330000+, parte 45). **Resolvido (30/11):** 2016 1º semestre Q26 tem dois gabaritos oficiais (`B/D`: tropical e equatorial); foi publicada como `anulada`, com nota explicando, e a prova ficou 60/60 completa (23 provas, 1.360 questões; id 331359). Fora: Prova I (discursiva) e redação.
- **Lote 11, FMABC (30/11): PRONTA, espera o Matheus aprovar o PR #45** do `Banco-de-questoes` (8 provas 2020–2027, 640 questões, todas com `prova_completa`; todas novas em ids 470000+, parte 52; 0 pendentes; 0 gabaritos corrigidos; sem comentário). Fora: redações/critérios e "ABC Vunesp início.pdf" (sem ano e gabarito).
- **Lote 2, FAMERP (30/11): PRONTA, espera o Matheus aprovar o PR #34** do `Banco-de-questoes` (12 provas 2015–2026, 960 questões, 80 por prova, todas com `prova_completa`; 459 novas em ids 200000+, parte 38; 0 pendentes; 0 gabaritos corrigidos). Ficam de fora só as provas II (discursivas) e o dia 2 de 2023. Próximas instituições do lote 2: Unifesp (8 verdes), Unesp (17), UNICAMP (9), Einstein (11), Santa Casa (10), Santa Marcelina (19), São Camilo (11), FACISB (12), FMJ (11), Fameca (12), Humanitas (15), FMABC (8), PUC-SP (24), PUC-Campinas (35). Antes de cada uma, procurar texto-base colado na questão anterior e lacunas perdidas (ver HANDOFF, seção 11).
- ENEM 2000–2008: 567 de 567 publicadas (PR #30 + PR #32 com as 13 que faltavam). Falta o Matheus aprovar o PR #33 (campos `prova_completa*` das 9 provas de 2000–2008, já no padrão da plataforma: `ENEM 2000 regular - dia 1 - caderno amarelo`, 567 questões).
- ENEM 2020 digital, dia 1: as questões 1 a 5 vieram numa versão só e sem idioma. Falta a outra língua e marcar as cinco como `inglês` ou `espanhol` (minúsculo, com acento). Hoje o simulado abre sem a escolha de idioma. Precisa do caderno com a versão que falta (ver também as 4 de espanhol acima).
- Regra nova de gabarito de fonte não oficial (duas fontes concordando): o Matheus aprovou em 28/11, mas ainda não está no `CLAUDE.md`; ele precisa confirmar para eu gravar lá.
- Questão 1042: resolvida (gabarito D, de volta à prova completa, PR #31).
- Questões 2261 e 2477 (ENEM 2014, banco antigo): não são das provas do Drive novo (outra aplicação ou dia).
- Simulados marcados como prova oficial no banco: conferir e corrigir.
- Questões novas sem comentário (ENEM 2009–2025): falta mandar os lotes ao Gemini.
- Plataforma: o Lovable ainda não usa os campos `prova_completa*` ("fazer a prova inteira").
- Catálogo do Drive novo: 1.030 provas vermelhas (sem gabarito, escaneadas, gabarito em formato que o script não lê) e
  169 discursivas, para depois das verdes e amarelas (`_banco/catalogo_drive2/resumo/`).
