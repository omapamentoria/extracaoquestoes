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

- **SSA UPE, bloco 2 (01/12): PR #56** do `Banco-de-questoes` (ramo `claude/fabrica-ssa-upe-2`, parte 60, ids 370945–371757): 16 provas completas, 764 questões novas, classificação só automática (todas com subassunto válido). **PENDENTE: 2026 SSA 3, dia 2** (questão 8 sem a figura do quadrilátero, que não existe no PDF; a prova inteira ficou de fora e só entra com todas as questões, preciso da figura ou de outro PDF). Gabaritos preliminares de 2022 SSA 1, 2026 SSA 3 dia 1 e 2027 SSA 3 assumidos como oficiais (notas em `final/notas_gabarito_ssa_upe.json`).
- **FCM-MG (01/12): PR aberto no `Banco-de-questoes` (ramo `claude/fabrica-fcm-mg`), espera o coordenador/Matheus:** 15 provas objetivas (Enfermagem 2015–2017, Medicina 2015–2023 em 11 provas, Odontologia 2023), 789 questões publicadas, 14 provas completas (ids 570000+, parte 57). **Pendente do Matheus:** Odontologia 2023 Q28 (gabarito oficial diz só "ALTERADO", sem letra): prova com 44/45, sem `prova_completa`. Gabaritos de Medicina 2021/1, 2021/2 e 2022/2 só existem como "preliminar" no Drive; 2019 Q47 (oficial D) tem dúvida do ajudante sobre a B.
- **Lote FMJ (30/11): PRONTA, espera o Matheus aprovar o PR #46** do `Banco-de-questoes` (ramo `claude/fabrica-fmj`): 13 provas objetivas completas (Conhecimentos Gerais 2014 e 2016–2027), 798 questões novas (ids 410000–410714+, parte 49), gabarito = oficial, classificação conferida à mão. **Falta a prova de 2015:** o gabarito do Drive é da "Versão 2" e o caderno do Drive é de outra versão (a conta contradiz a letra); o Matheus precisa achar o gabarito oficial do caderno certo (ou o caderno da Versão 2). Discursivas, específicas e redações ficam fora.
- **Lote FACISB (30/11): PRONTA, espera o Matheus aprovar o PR #47** do `Banco-de-questoes` (ramo `claude/fabrica-facisb`): 13 provas objetivas completas (2014 e 2015–2026), 1.020 questões novas (ids 390000–391019, parte 48), gabarito = oficial (0 corrigidos; 2 anuladas: 2016 Q32 e 2020 Q55), classificação conferida à mão. Nada pendente. Ficam de fora a redação e os critérios (2024) e a parte discursiva; as outras versões do caderno de 2015, 2016, 2017 e 2019 são duplicatas (mesmas questões embaralhadas).
- **Lote UNIMES (30/11): quase pronta, espera o Matheus aprovar o PR #52** (ramo `claude/fabrica-unimes`): 9 provas objetivas (Prova II, 40 questões: 2017–2019 e 2021–2026), 360 questões novas (ids 590000–590359, parte 58), gabarito = oficial, 0 corrigidos, classificação conferida à mão. **PENDENTE:** UNIMES 2020 (Prova II) fica de fora: não há gabarito oficial no Drive e o site da Vunesp bloqueia o acesso daqui; falta o gabarito oficial (ou duas fontes confiáveis que concordem). Fora por serem discursivas: Prova I de todos os anos, redação e critérios.
- **Lote 10, SSA da UPE (30/11): PRONTA, espera o Matheus aprovar o PR** do `Banco-de-questoes` (ramo `claude/fabrica-ssa-upe`): 55 de 57 provas SSA 1/2/3 (2015–2025, dia 1 e 2) completas, 2.676 questões, 943 novas (ids 370000–370942, parte 47). Faltam 2 questões (2022 SSA 3 dia 2 Q58; 2021 SSA 3 dia 1 Q16). Gabaritos do Drive novo 2021–2024 são PRELIMINARES (definitivos não achados). Comentários a refazer: `final/comentarios_a_refazer_2026-11_ssa_upe.json` (9 ids). Falta no Drive: 2022 SSA 1, 2023 SSA 2 dia 2, 2024 SSA 1 e 2, 2025 SSA 3, 2026. Relatório: `docs/fabrica/SSA_UPE.md`.
- **Lote 10, SSA da UPE (30/11): PRONTA, espera o Matheus aprovar o PR** do `Banco-de-questoes` (ramo `claude/fabrica-ssa-upe`): 57 de 57 provas SSA 1/2/3 (2015–2025, dia 1 e 2) completas, 2.676 questões, 943 novas (ids 370000–370942, parte 47). Nada pendente (Q58 de 2022 SSA 3 dia 2 com a foto enviada pelo Matheus; Q16 de 2021 SSA 3 dia 1 anulada). Gabaritos do Drive novo 2021–2024 são PRELIMINARES (definitivos não achados). Comentários a refazer: `final/comentarios_a_refazer_2026-11_ssa_upe.json` (9 ids). Falta no Drive: 2022 SSA 1, 2023 SSA 2 dia 2, 2024 SSA 1 e 2, 2025 SSA 3, 2026. Relatório: `docs/fabrica/SSA_UPE.md`.
- **Lote 4, Unesp (30/11): PR #37** do `Banco-de-questoes` espera o Matheus (15 provas 1ª fase 2017–2027, 1.350 de 1.350 questões; 876 novas, ids 230000–230875, parte 40; 15 provas completas). Todas as 15 provas completas (a Q20 da 2022 Biológicas foi recuperada: as 5 pinturas estavam na página 7). Discursivas/2ª fase ficam de fora por decisão do Matheus.
- **Lote 8, São Camilo (30/11): PRONTA, espera o Matheus aprovar o PR** do `Banco-de-questoes` (ramo `claude/fabrica-sao-camilo`): 14 provas objetivas (Prova II 2016–2019 e 2021–2026, mais a prova única de 2014 e 2015), 640 questões, todas com `prova_completa` (`SÃO CAMILO 2025 1º semestre - dia 1`; só 2025 e 2026 têm duas edições no ano, as outras ficam `regular`); 640 novas (ids 350000–350639, parte 46, sem comentário); 0 pendentes; gabarito = oficial; classificação das 640 conferida à mão (245 trocadas). **Fica de fora a prova II de 2020 (`P7135`, 50 questões):** o gabarito do Drive é cópia do de 2019 e não achei o oficial na internet (Vunesp bloqueia); sem ele não se publica. Também fora: Prova I (discursiva) 2016–2026, redações e critérios.
- **Lote 5, Unifesp (30/11): PRONTA, espera o Matheus aprovar o PR #38** do `Banco-de-questoes` (ramo `claude/fabrica-unifesp`): 10 provas objetivas (2017–2026), 310 questões, todas com `prova_completa` (`UNIFESP 2024 regular - dia 1`); 196 novas (ids 250000–250195, parte 41, sem comentário) e 114 que já estavam no banco; 0 pendentes; gabarito = oficial em todas (0 corrigidos); classificação das 196 conferida à mão (114 trocadas). Fora: discursivas/2ª fase e redações (decisão do Matheus).
- **Lote 5, Einstein (30/11): PRONTA, espera o Matheus aprovar o PR #39** do `Banco-de-questoes` (9 provas objetivas de Medicina, 2019–2027, 50 questões cada = 450 novas, ids 290000–290449, parte 43; todas com `prova_completa*`; 0 pendentes; 0 gabaritos corrigidos; classificação conferida nas 450, 190 trocadas à mão). Fora: discursivas/redação e as provas de Enfermagem/Administração do mesmo Drive.
- **Lote 6, UNICAMP (30/11): PRONTA, espera o Matheus aprovar o PR #40** do `Banco-de-questoes` (ramo `claude/fabrica-unicamp`): 13 provas objetivas 2015–2027 (1ª fase, Conhecimentos Gerais), 1.044 questões, todas com `prova_completa` (`UNICAMP 2024 regular - dia 1`); 480 novas (ids 270000–270479, parte 42, sem comentário) e 564 que já estavam no banco; 0 pendentes; gabarito = oficial do caderno da prova; 1 corrigido (2022 Q42, D → anulada; comentário apagado, em `comentarios_a_refazer_2026-11_unicamp.json`); classificação das 480 conferida à mão (199 trocadas). Fora: discursivas/2ª fase (decisão do Matheus) e o simulado 2027 da Comvest (P9602). Sem gabarito oficial no Drive: 2018 (lido da imagem do PDF do site da Comvest) e 2027 (PDF no site).
- **Lote 7, Santa Casa (30/11): PRONTA, espera o Matheus aprovar o PR #41** do `Banco-de-questoes` (ramo `claude/fabrica-santa-casa`): 10 provas objetivas de Medicina (Conhecimentos Gerais, 2018–2027), 80 questões cada = 800 novas, ids 310000–310799, parte 44; todas com `prova_completa` (`SANTA CASA 2024 regular - dia 1`); 0 pendentes; gabarito = oficial (0 corrigidos; anuladas 2020 Q12 e Q73, 2023 Q77); classificação das 800 conferida à mão (331 trocadas); sem comentário (falta o lote do Gemini). Fora: discursivas/2ª fase/redação e a prova de "Outros cursos" 2026 (P7082, não é Medicina).
- **Lote 3, UEA (30/11): PRONTA, espera o Matheus aprovar o PR #36** do `Banco-de-questoes` (substitui o #35, fechado): 25 provas objetivas completas, 1.460 questões (parte 39, ids 210000–211459), 0 pendentes, gabarito oficial em todas, 2 anuladas ("N"), classificação conferida nas 1.460. Fora: redações/discursivas e a CG 2024 (o Drive só tem o gabarito).
- **Lote 9, Santa Marcelina (30/11): PRONTA, espera o Matheus aprovar o PR #43** do `Banco-de-questoes` (23 provas objetivas 2012–2027, 1.359 publicadas, 22 completas, ids 330000+, parte 45). **Resolvido (30/11):** 2016 1º semestre Q26 tem dois gabaritos oficiais (`B/D`: tropical e equatorial); foi publicada como `anulada`, com nota explicando, e a prova ficou 60/60 completa (23 provas, 1.360 questões; id 331359). Fora: Prova I (discursiva) e redação.
- **Lote 11, FMABC (30/11): PRONTA, espera o Matheus aprovar o PR #45** do `Banco-de-questoes` (8 provas 2020–2027, 640 questões, todas com `prova_completa`; todas novas em ids 470000+, parte 52; 0 pendentes; 0 gabaritos corrigidos; sem comentário). Fora: redações/critérios e "ABC Vunesp início.pdf" (sem ano e gabarito).
- **FAMEMA (01/12): 7 provas objetivas COMPLETAS (2021–2027), PR no `Banco-de-questoes` (ramo `claude/fabrica-famema`, sem merge, espera o coordenador/Matheus).** 280 questões (249 novas, ids 550000–550248, parte 56; 31 antigas ganharam `prova_completa*`), gabarito = oficial (2022: definitivo da FGV; anuladas 2022 Q4, 2024 Q15 e Q16), classificação conferida à mão (92 trocadas). **PENDENTE (decisão do Matheus): 2016, 2017, 2018, 2019 e 2020** — provas e gabaritos escaneados; o OCR perde cabeçalhos e erra o texto, o que exigiria transcrever à mão ~200 questões. Discursivas (Prova I), redação e a duplicata do 2022 (Tipos 2–4) ficam fora.
- **Humanitas (30/11): 16 provas COMPLETAS, espera o Matheus aprovar o PR #48** do `Banco-de-questoes` (ramo `claude/fabrica-humanitas`): Medicina, prova II objetiva, 2017 a 2027-1; 660 questões novas (ids 450000–450659, parte 51), todas com `prova_completa` (`HUMANITAS 2024 1º semestre - dia 1`); gabarito oficial em todas (0 anuladas, 0 corrigidos); classificação conferida à mão nas 660 (286 correções). **Fica de fora: Humanitas 2019 1º semestre** (40 questões, `P6446`): sem gabarito oficial no Drive nem na internet (precisa do gabarito da Vunesp/Humanitas; com ele roda de novo). Provas I (discursivas) e redações fora. Ferramentas: `ferramentas_nuvem/fabrica/mutirao_humanitas/`.
- **Lote 2, FAMERP (30/11): PRONTA, espera o Matheus aprovar o PR #34** do `Banco-de-questoes` (12 provas 2015–2026, 960 questões, 80 por prova, todas com `prova_completa`; 459 novas em ids 200000+, parte 38; 0 pendentes; 0 gabaritos corrigidos). Ficam de fora só as provas II (discursivas) e o dia 2 de 2023. Próximas instituições do lote 2: Unifesp (8 verdes), Unesp (17), UNICAMP (9), Einstein (11), Santa Casa (10), Santa Marcelina (19), São Camilo (11), FACISB (12), FMJ (11), Fameca (12), Humanitas (15), FMABC (8), PUC-SP (24), PUC-Campinas (35). Antes de cada uma, procurar texto-base colado na questão anterior e lacunas perdidas (ver HANDOFF, seção 11).
- **FAMECA (01/12): PRONTA, espera o Matheus aprovar o PR #51** do `Banco-de-questoes` (13 provas de Conhecimentos Gerais 2014–2026, 1.118 questões, todas com `prova_completa`; ids 430000+, parte 50; 0 pendentes; 0 gabaritos corrigidos). Ficam de fora só as provas II (discursivas) e redação.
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

## PUC-Campinas Medicina (30/11–01/12/2026, sessão fábrica-puc-campinas): PRONTA, PR #53 espera o Matheus aprovar
- **18 provas objetivas de Medicina completas, 770 questões novas** (ids 510000–510769, parte 54, ramo `claude/fabrica-puc-campinas`): Prova Específica 2008–2013 (8 provas, 50 questões; 2010 e 2011 têm 1º e 2º semestre), Prova Geral de Medicina 2021–2024 (4 × 40) e Prova Geral (dia 1, 50) + Específica (dia 2, 20) de 2025, 2026 e 2027. 0 pendentes, 0 gabaritos corrigidos, 0 anuladas. Classificação das 770 conferida à mão (431 trocadas). Sem comentário (lote do Gemini).
- **Fora, esperando decisão do Matheus:** (a) Prova Geral "todos os cursos" de 2008 a 2020 (objetiva de 50 questões feita também pelos candidatos de Medicina; ~16 provas; falta gabarito do 2009 julho) e a Prova Geral/Específica de Direito, Arquitetura e demais cursos (2021–2024 são provas gerais de 40 questões); (b) Específica de Medicina 2014–2024 e Redação: discursivas.


- **UNISA Medicina (PR #55, sem merge):** 9 provas objetivas completas, 0 pendentes. Fora por decisão: Prova I discursiva e redação. Nada em aberto.

- **Beneficência Portuguesa (01/12/2026, ramo `claude/fabrica-beneficencia`, parte 63, ids 670000+):** 1 prova objetiva completa (2027, Prova II, 40/40 questões, todas novas, gabarito 100% igual ao oficial). Fora por decisão: Prova I discursiva, critérios da discursiva e da redação. Nada em aberto.
## Moinhos de Vento (01/12/2026, sessão fábrica-moinhos): PRONTA, espera o coordenador conferir e fazer o merge do PR
- **2 provas objetivas completas (Prova II 2026.1 e 2026.2), 80 questões novas** (ids 650000–650079, parte 62, ramo `claude/fabrica-moinhos`): `MOINHOS DE VENTO 2026 1º semestre - dia 1` e `2º semestre`. Gabarito oficial, 0 corrigidos, classificação conferida à mão. Sem pendências. Fora por serem discursivas: Prova I e redação.
## Sírio-Libanês Medicina (01/12/2026, sessão fábrica-sirio-libanes): PRONTA, PR no Banco espera o coordenador (sem merge)
- **3 provas objetivas completas (2025, 2026, 2027; Prova II de 40 questões), 120 questões novas** (ids 630000–630119, parte 61, ramo `claude/fabrica-sirio-libanes`). Gabarito oficial de cada prova, conferido 100% pelo script; 0 gabaritos corrigidos, 0 comentários a refazer, 0 anuladas.
- **Fora por decisão (não são objetivas):** Prova I discursiva de 2025, 2026 e 2027 (8 questões cada), redações e critérios de correção. Nenhuma prova objetiva ficou PENDENTE.
- Classificação das 120 conferida à mão (`correcoes/sirio_libanes_classif.txt`); o vizinho mais parecido errou muito (humanas e português).
## PUC-SP (30/11–01/12/2026, sessão fábrica-puc-sp): 2014–2027 PRONTA, PR #61 (sem merge)
- 18 provas objetivas (2014–2020, extra 2024, 2024–2027), 1.098 questões (parte 53, ids 490000–491226), todas completas, 0 pendentes, gabarito = oficial (leitor próprio `gab_puc_sp.py`), classificação conferida (715 trocadas em `correcoes/puc_sp_classif.txt`). Catálogo = vestibular unificado do campus SP (não há prova só de Medicina). Anuladas por gabarito com duas letras (decisão do Matheus): 2018 verão Q68/Q69 e, pela mesma regra, 2020 verão Q13 (`final/notas_gabarito_puc_sp.json`).
- Fora do PR (bloco separado): 2007–2013 (extrator não lê os cabeçalhos de P6969, P6971, P6975, P6987; ver `injeta_puc_sp.py`/mutirão) e 2021–2023 (discursivas). Ferramentas: `gab_puc_sp.py`, `junta_parts_puc_sp.py`, `injeta_puc_sp.py`, `fix_fontes_cid_puc_sp.py`; `corr.py` aceita `\A`/`\Z`.

## UECE (fábrica v2, bloco 1 = PR #49, 2023 = PR #57)
- **Francês (PENDENTE):** a plataforma só aceita idioma "inglês" e "espanhol" (decisão de 01/12/2026). As 72 questões em francês (questões 78–85 de 2023.1, 2024.1, 2025.2, 2026.1 e 2026.2) foram retiradas dos PRs (`mutirao_uece/06_remove_frances.py`). Aguardam a plataforma aceitar "francês" e a taxonomia ganhar código de francês; para recolocar, rodar o `roda_lote.py` das provas de novo e não aplicar o 06. Os `prova_completa_ordem` continuam sem faltar número (cada número 78–85 tem inglês e espanhol).
- **Faltam** (UECE): 1ª fase 2012–2022 e todas as 2ª fases por disciplina; provas sem gabarito ligado ou com "dois gabaritos possíveis" no catálogo precisam de conferência.

## UNIP Medicina (fábrica v2, parte 65, ids 710000–710149)
- 3 provas objetivas (2024, 2025, 2026; 50 questões cada), 150/150 publicadas, 3 completas (`UNIP 2024 regular - dia 1`), gabarito = oficial, 0 anuladas, 0 gabaritos corrigidos. Redação (Q50 de cada prova veio com a proposta) fica de fora.
- Sem pendências. Só existem essas 3 provas da UNIP no Drive (catálogo `drive2_unip_medicina.json`). Ferramentas: `ferramentas_nuvem/fabrica/mutirao_unip/` (01 correções, depois `roda_lote.py --lote unip`, depois 02 pós-ajustes).

## FEMA Medicina (fábrica v2, 01/12/2026, sessão fábrica-fema): 4 provas PRONTAS, PR no Banco (sem merge)
- 4 provas objetivas (2025.2, 2026.1, 2026.2, 2027.1; Conhecimentos Gerais, 60 questões cada), 240 questões novas (parte 66, ids 730000–730239), todas completas (`FEMA 2026 1º semestre - dia 1`), gabarito = oficial da própria prova (0 corrigidos, 0 anuladas), classificação até o subassunto (25 trocadas à mão em `correcoes/fema_classif.txt`). Ferramentas: `ferramentas_nuvem/fabrica/mutirao_fema/` (rodar 01, 02, depois `roda_lote.py --lote fema`, depois 03; sem `--reextrai`).
- **PENDENTE: FEMA 2025.1 (P6268 = P6269, duplicata)**: o Drive não tem o gabarito dessa prova (o código FEAS2402 está no site da Vunesp, que bloqueou o acesso; nenhuma fonte confiável achada). Fica fora até aparecer o gabarito oficial. Redações/Prova II não entram.
- Lições: o `roda_lote` só classifica questão sem classificação (trocas depois da publicação: `03_aplica_classif.py`); PDF de 2026.2 usa hífen suave (U+00AD): com espaço depois = quebra, sem espaço = hífen real; lacunas viram quebra de parágrafo; alternativas desenhadas (setas, frações, raízes) e ângulos/frações pequenos somem do texto; a proposta de redação vem colada na Q60.
## FASEH (fábrica v2, 01/12/2026) — PR #64 no Banco-de-questoes (sem merge)
- 3 provas objetivas (Prova II, 2024–2026), 120/120 publicadas e completas, sem pendências. Prova I (discursivas + redação) fora por decisão.

## UNIFUNEC Medicina (fábrica v2, 01/12/2026) — PR #65 no Banco-de-questoes (sem merge)
- 5 provas da Prova II objetiva (2023–2027, 40 questões), 200/200 publicadas e completas, 0 pendentes, gabarito = oficial (0 corrigidos, 0 anuladas). Pendência: 2022 não tem Prova II no Drive (só discursiva).
## UNIFIMES Medicina (fábrica v2, parte 64, ids 690000–690519)
- 13 provas objetivas (Prova II; Mineiros e Trindade, 2024–2027), 520/520 publicadas, 13 completas (`UNIFIMES 2025 2º semestre Trindade - dia 1`), gabarito = oficial (Versão 1), 0 anuladas, 0 gabaritos corrigidos. PR #66 no Banco (sem merge).
- Sem pendências. Fora de propósito: Prova I (discursiva), redação e critérios; duplicatas (versão 4 de 2024.1 Mineiros; cópias de 2025.1 Trindade). Ferramentas: `ferramentas_nuvem/fabrica/mutirao_unifimes/` (01_textos_base.py antes do `roda_lote.py --lote unifimes`, sem `--reextrai`; correções em `correcoes/unifimes*.json/.txt`; ajuste de catálogo `_banco/catalogo_drive2/2064_unifimes_ajustes.json`; depois aplicar `unifimes_classif.txt` com `grava_classif.py`, porque o roda_lote só classifica questão sem classificação).
## FAMINAS (fábrica v2, parte 67)
- **Feito:** FAMINAS 2018 e 2019 (Medicina, tipo 01 branca): 110 questões (ids 750000–750109), PR no Banco (sem merge). Gabarito = tabela preliminar do Drive (definitivo após recursos não conferido). Sem comentários (lote do Gemini).
- **Fora:** FAMINAS 2017 (sem gabarito oficial) e a redação de 2017. Ver `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md`.


- **UNICID (01/12):** nenhuma pendência nas provas objetivas 2017–2019 (Prova II, 180 questões). Prova I (discursiva) fora por decisão do Matheus. Classificação: sugestão do vizinho + 18 trocas à mão; subassuntos de Português/Inglês não conferidos um a um.

- **UNILUS (01/12):** 3 provas objetivas (2025–2027) completas, 120 questões, sem pendências. Fora: 2022 (escaneada) e 2021 (só gabarito, sem prova); ver `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md`.
## UNIFACEF Medicina (fábrica v2, parte 72, ids 850000–850399) — PR #71 no Banco-de-questoes (sem merge)
- 5 provas objetivas de Conhecimentos Gerais (2022, 2023, 2025, 2026, 2027; 80 questões), 400/400 publicadas e completas (`UNIFACEF 2025 regular - dia 1`), todas novas, gabarito = oficial (0 corrigidos, 0 anuladas). Sem pendências. Fora: redação. Não há prova de 2024 no Drive.
- Ferramentas em `ferramentas_nuvem/fabrica/mutirao_unifacef/` (`roda_todos.sh`). O 2022 vem num PDF só com prova+gabarito: a página 29 virou `_banco/gabaritos_extra/unifacef_2022_gabarito.pdf` (P7389G), porque o leitor pegava tabelas de cores no meio da prova.
## UNICEUB Medicina (fábrica v2, parte 73, ids 870000–870269)
- **Feito:** 5 provas objetivas (2025.1, 2025.2, 2026.1, 2026.2, 2027.1; 54 questões cada), 270/270 publicadas, 5 completas (`UNICEUB 2025 1º semestre - dia 1`, `... 2º semestre ...`), todas novas, gabarito = oficial da própria prova (leitura independente, 0 diferenças, 0 anuladas, 0 corrigidos), sem comentário. PR no Banco (sem merge). Sem pendências; a proposta de redação (depois da Q54) ficou de fora. Classificação: sugestão do vizinho + 12 trocas lidas à mão (`correcoes/uniceub_classif.txt`), códigos validados na taxonomia.
- Ferramentas: `ferramentas_nuvem/fabrica/mutirao_uniceub/roda_todos.sh` (refaz tudo: roda sem correções → `01_correcoes.py` → roda de novo → `02_pos.py`). Lições: a redação vem colada na Q54 (fontes no começo do enunciado); texto-base da Q1 (romance) veio depois da alternativa E e sua fonte ficou na Q1; tirinha da Q13–14 caiu na Q12; as raízes desenhadas viram "\overline" no extrator (lidas no recorte).

## FUVEST 1ª fase (parte 74, ids 890000+) — PARCIAL
- Completas: 2016, 2017, 2019, 2020, 2022, 2023, 2024, 2025, 2026, 2027 (PR #73 e PR #135, parte 133). Falta: 2010–2013 (~140 questões a transcrever), 2014, 2015, 2018, 2021 (fonte desenhada), e os simulados.
- (antes do PR #135:) Falta: 2015, 2018, 2021 (PDF imagem/fonte desenhada), 2022, 2024, 2026 (extrator não acha parte das questões), e os simulados. Detalhes em `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md`.

- **UFJF (PISM):** 13 provas objetivas completas no PR #74 (260 questões, ids 910000+, parte 75). Fora: 2023 PISM 1 dias 1 e 2, 2023 PISM 2 dia 1, 2024 PISM 3 dia 1, 2022 PISM 3 dia 2, áreas exatas/saúde do PISM 3 dia 2 (ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md).
- UNEMAT: 2006–2012 (24 provas) ainda fora do banco; ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md. PR #75 (2013–2016, 2022–2024) aguardando o Matheus.
- **UFU (1ª fase):** 21 provas completas no PR #76 (parte 76, ids 930000+), aguardando aprovação (58 gabaritos corrigidos). Fora: dia 2 de 2009–2013, 2014 (sem gabarito), 2019 dia 2, 2026; ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

- **UEL (PR #78):** 12 provas completas publicadas; fora: 2011, 2013, 2019, 2023-1, 2024, 2025 (detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md).

- **UFRGS (PARCIAL):** faltam 2017–2020 e 2025 (gabarito oficial), 2007–2016 (escaneadas/OCR ruim, 2009 gabarito ilegível), dia 2 só em inglês. Detalhe em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

- **UFG (objetivas):** 2026 e 2027 (Tipo A) completas no PR #80 (parte 85, ids 1110000+), aguardando aprovação. Fora: francês, Tipo B 2026 (duplicado); ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.


- **UERJ (PARCIAL, PR #81):** 18 provas objetivas completas; faltam 2021 Exame Único e 2025 1º exame (extrator não acha o cabeçalho das questões); francês fora. Detalhe em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

## UFAM (fábrica v2, parte 86, ids 1130000–1130662) — PR #82 no Banco-de-questoes (sem merge)
11 provas objetivas completas, 663 questões, 0 pendentes, 0 gabaritos corrigidos. Fora: francês (decisão do Matheus) e redações. Nomes PSI 2022/2023 sem "dia" real (ver PENDENCIAS_PARA_MATHEUS).

## UFGD (fábrica v2, parte 89, ids 1190000+) — PR #83 no Banco-de-questoes (sem merge)
3 provas completas (2022–2024) + 2021 com 64/65 (Q34 cortada no PDF, sem prova_completa); 10 gabaritos do banco antigo corrigidos (comentários a refazer em `final/comentarios_a_refazer_2026-12_ufgd.json`).

- **UFMS (PR #84, 02/12):** 9 provas completas; fora só as digitais 2024/2026. Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

## UFLA (PAS) — 01/12/2026
- 7 provas objetivas completas (413 questões, parte 90, ids 1210000+), PR no Banco `claude/fabrica-ufla`. Sem pendências de gabarito/figura. Fora por decisão: redações. Classificação automática por matéria (subassunto pelo vizinho; 345 de confiança baixa, não conferidas uma a uma).

## UFT (fábrica v2, parte 92, ids 1250000+) — PR no Banco-de-questoes (sem merge)
- 11 provas objetivas completas (382 questões), gabaritos 2022/2023 preliminares tratados como oficiais. Sem pendências; só a pergunta do nome por turno (manhã/tarde). Ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.
## UFSM — 02/12/2026
- 5 provas objetivas completas (229 questões, parte 91, ids 1230000+), PR #88 no Banco `claude/fabrica-ufsm`. Fora: extraordinário 2023 (2 provas) e PSI 2022 (alternativas desenhadas); PSS 2024 prova 1 = duplicata do vestibular prova 1. Classificação automática sem conferência.
## UEG — 02/12/2026
- 7 provas objetivas completas (401 questões, parte 97, ids 1350000+), PR no Banco `claude/fabrica-ueg` (sem merge). Nomes: `UEG 2022 1º semestre - dia 1` … `UEG 2026 medicina - dia 1` (2026 = Medicina, 65 questões). Espanhol/inglês na mesma prova (campo idioma). Gabaritos 2022/1, 2022/2, 2023/1, 2025/1 e 2026/1 são preliminares (tratados como oficiais; ver `final/notas_gabarito_ueg.json`); 2023/2 e 2024/1 são definitivos. 0 gabaritos do banco antigo corrigidos. Classificação automática (343 de confiança baixa, todas com subassunto válido). Sem pendências.

- **UNEB (parte 99, PR #91):** publicada parcial. Fora: 2023 dia 1 e dia 2 (texto-base/idioma e revisão visual) e 2024 dia 1 e dia 2 (sem gabarito oficial). Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.
## UEMG — 02/12/2026
- 15 provas objetivas completas (858 questões, parte 95, ids 1310000+), PR #90 no Banco `claude/fabrica-uemg`. Fora: 2009, 2010 (1º), 2018, 2019, 2022–2025 (duas colunas, livreto ou gabarito escaneado). Ver docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.
- **UESB (parte 98, PR #93):** publicada parcial. Fora: 2020 e 2024 (dias 1 e 2): textos-base/alternativas (2020) e PDF com texto embaralhado + revisão visual (2024). Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.
## UNIMONTES — 02/12/2026
- 11 provas objetivas completas (539 questões, parte 94, ids 1290000+), PR #92 no Banco `claude/fabrica-unimontes` (sem merge): 2024 (Biológicas, Exatas, Humanas e Sociais Aplicadas, manhã e tarde = 8 provas), 2025 (Biológicas manhã e tarde) e 2026 (Biológicas manhã). Nomes: `UNIMONTES 2024 Biológicas manhã - dia 1` etc. Espanhol/inglês (Q16–19) na mesma prova (campo idioma). 11 anuladas e 5 retificadas em `final/notas_gabarito_unimontes.json`. 0 gabaritos corrigidos do banco antigo.
- **Publicada parcial:** faltam as provas de 2025 (Humanas, Sociais Aplicadas, Exatas; manhã e tarde) e de 2026 (Humanas, Sociais Aplicadas, Exatas): o Drive só tem a de Biológicas (o gabarito dessas áreas está no Drive). Classificação automática, sem conferência uma a uma.

## UNIFEV (02/12/2026) — PR #94 no Banco
2 provas objetivas completas (2024 2º semestre, Prova II, 40 q; 2025 2º semestre, Tipo 1, objetivas 9–48 = 40 q), 80 novas (ids 1490000–1490079, parte 104). 0 pendentes. Obs.: o gabarito de 2024 é o da "Versão 3" (único no Drive; mesmo código UFEV2301 do caderno, sem versão impressa); em `final/notas_gabarito_unifev.json`. Dissertativas, redação e Prova discursiva ficam fora.
- **UEMA (02/12/2026):** 6 provas, 322 questões, PR #96 no Banco (sem merge), 0 pendentes; gabaritos preliminares tratados como oficiais; classificação automática (confiança baixa na maioria).
- URCA: fora 2021.1 dia 1 Q41 e 2022.1 dia 1 Q23 (enunciado/prova com problema), 2021.2 (escaneada), espanhol do dia 2 (não está no Drive). Gabaritos preliminares tratados como oficiais.
## UERR — 02/12/2026
- **UERR (parte 103, PR #98):** publicada parcial. 3 provas completas (2021, 2023 EAD, 2024; 185 questões). Fora: 2022 e 2023 regular (escaneadas) e o espanhol das Q10–18 de 2021 (sem gabarito). Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

- **UNIVAS:** completa (PR #99, aguardando merge). Sem pendências.

**UNICERRADO (02/12/2026):** 5 provas objetivas completas, PR #100 (Banco), 0 pendentes. Nada a decidir pelo Matheus além de aprovar o PR.

- **UNISUL (02/12/2026, PR #101):** falta a prova de 2023 (gabarito do Drive é de outra versão do caderno) e as de 2024/2025 (não estão no Drive). Detalhes em `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md`.
## UNITINS (02/12/2026) — PR #102 aguardando o Matheus
8 provas objetivas completas (410 questões, parte 101). Fora: 2023/1 (questões 36–50 sem número no PDF). Sem comentário (falta o lote do Gemini).
- **UNIFAL (02/12):** 2 provas completas no PR do ramo `claude/fabrica-unifal` (150 questões, gabarito preliminar tratado como oficial). Sem pendências; comentários a produzir pelo Gemini.

**PUC-GO (02/12/2026):** 4 provas objetivas completas (2022, 2023 inverno, 2023 verão, 2024), 240 questões, PR #104 (Banco), 0 pendentes, 0 gabaritos antigos corrigidos. Nada a decidir além de aprovar o PR. Redação (Prova II) fora.
- **Anhembi Morumbi (02/12):** 11 provas (520 q) no PR #106. Fora: 2021 (gabarito de outra versão do caderno), 2018 Prova II e 2010–2012 (sem gabarito oficial). Comentários a produzir pelo Gemini.

- Insper (02/12): 4 provas objetivas completas no PR #107 (parte 114); sem pendências. Classificação automática.
- **UNAERP (02/12):** 4 provas objetivas completas (240 q, parte 116) no PR #109 do Banco. Fora: Medicina 2021-1 Ribeirão e Medicina 2023-1 Guarujá (sem caderno no Drive). Comentários a produzir pelo Gemini.
- **Claretiano (02/12):** 4 provas objetivas de Medicina (2022–2025, `CLARETIANO ANO regular - dia 1`), 160 q (ids 1710000+, parte 115) no PR #110 do Banco. Todas completas, 0 pendentes, 0 gabaritos antigos corrigidos. Prova discursiva/redação fora por regra. Comentários a produzir pelo Gemini.

- **PUC-RJ** (PR #108): fora o 1º dia (2022 Linguagens; 2023 Língua Estrangeira, inglês/espanhol, 10 questões por prova; ferramentas já leem o gabarito marcado). Discursivas/Redação não entram.
- **UNIFADRA (02/12):** 3 provas objetivas completas (2025, 2026, 2027; 120 q, parte 119, ids 1790000–1790119) no PR #113 do Banco. Sem pendências, 0 anuladas, 0 gabaritos do banco antigo alterados. Prova II/Redação fora. Classificação automática.

- **UNIUBE (02/12):** PR #119 (5 provas, 200 questões). Faltam 2024.1 e 2024.2 (sem gabarito oficial); 2019 só discursiva.

- **Pequenas (02/12):** PRs #112 Casper, #114 Barro Branco, #115 ESPCEX, #116 UNIVESP, #117 UNP (sem Prova I), #118 UNITAU (gabarito de fonte única), #120 Bela Vista, #121 FAI (sem 2025), #123 UNIVAG; Regional/São Judas já está no banco (Anhembi 2025). Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.

## PUC-RS (sessão fábrica, 02/12/2026)
- Publicado: 2011–2016 (V1), 2018, 2020–2024 verão (PRs #124–#126). Faltam: 2016 V2, 2017, 2019 (sem gabarito oficial); 27 questões com figura/recorte ilegível (`_fora` em `correcoes/pucrs*.json`). Detalhes em `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md`.

## PUC-PR (sessão fábrica, 02/12/2026)
- Publicado (PR #129): 9 provas, 432 questões (2022–2025, medicina, demais cursos, Toledo). Fora: 2021 e 2022 verão (alternativas embaralhadas, sem letra), 2014–2020 (gabarito sem fonte oficial). Ferramentas: `prepara_pucpr.py`, `gab_pucpr.py`.

## UNIFAE (sessão fábrica, 02/12/2026)
- Publicado (PR #130): Prova II 2025.1, 40 questões, completa. Fora: Prova I discursiva. Só existe esta edição no Drive.
- USCS (02/12): 10 provas objetivas publicadas (PR #131). Fora: 2023.2 (gabarito de outra versão) e 2023.1 (só discursiva). Ver PENDENCIAS_PARA_MATHEUS.md.

## ENEM PPL 2019 e 2022 (sessão ENEM oficiais, 18/12/2026) — PR #132 aguardando o Matheus
- 4 provas completas (2019 PPL dias 1–2, 2022 PPL dias 1–2), 370 questões, 54 novas (ids 1990000+, parte 132) sem comentário (falta lote do Gemini). Fora: 2021 PPL (fonte do PDF quebrada, precisa OCR), 2010 regular (sem gabarito em texto), ENEM 1998/1999 (leitor de gabarito antigo), espanhol 2020 digital. Duplicata antiga 107992 (= 5814). Detalhes em docs/fabrica/PENDENCIAS_PARA_MATHEUS.md.
- **Oficiais do drive antigo, outras (18–19/12):** FATEC 29 provas (PR #148), USS 6 provas com 17 gabaritos corrigidos (PR #150), UNICAMP 1ª fase 2011/12/14 (PR #152), ENCCEJA 2018–2020 17 provas (PR #153). Fora: FATEC 2020.2/2021 (escaneado), UNICAMP 2013 (sem gabarito), ENCCEJA 2017 e gabaritos escaneados de 2018 (OCR depois). Ver PENDENCIAS_PARA_MATHEUS.md.
