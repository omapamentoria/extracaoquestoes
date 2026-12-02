# Pendências para o Matheus (resolver de manhã)

1. FAMEMA 2016–2020 (escaneadas, ~200 questões a transcrever): fora do banco; recomendação: fazer depois.
2. SSA UPE 2026 SSA 3 dia 2: falta figura da Q8; fora.
3. UECE: versões em francês fora (plataforma só aceita inglês/espanhol).
4. FMJ 2015, Humanitas 2019, UNIMES 2020: sem gabarito oficial confiável; fora.
5. PUC-SP 2007–2013: extrator não lê 4 PDFs (P6969, P6971, P6975, P6987).

> Formato de cada item: "N. BANCA (PUBLICADA PARCIAL) — entraram: ... / ficaram fora: ... / motivo / PR / sessão: <id> / pergunta e recomendação". Sessões NÃO são arquivadas; quando o Matheus responder, o coordenador retoma a sessão com send_message.
- UNIFUNEC 2022 (1º semestre de 2022): o Drive só tem a Prova I (8 questões discursivas); **não há Prova II objetiva de 2022**. Fora do banco. Recomendação: pedir ao Matheus a Prova II 2022 (e o gabarito) se existir, ou deixar sem. As outras 5 provas (2023–2027) estão completas, no PR #65 do Banco-de-questoes.
6. **FAMINAS 2017 (1º Processo Seletivo Unificado 2017, prova branca, 49 questões; P6144) e a redação de 2017 (P6145): fora.** Motivo: sem gabarito oficial no Drive e nenhum oficial achado na internet (só a versão VERDE em site de terceiros); duas fontes confiáveis que concordem não existem para as 49 questões. Pergunta: você tem o gabarito oficial do caderno BRANCO 2017 (ou o caderno verde + gabarito)? Recomendação: deixar fora até aparecer o gabarito; a prova tem ainda 3 páginas sem texto (escaneadas). A redação nunca entra.
7. **FAMINAS 2018 e 2019: o gabarito do Drive é o "GABARITO PRELIMINAR".** Publiquei com ele (duas leituras iguais, tipo 01 branca, 0 anuladas). O definitivo após recursos fica no site da Consulplan (Medicina UNIFAMINAS e Faminas-BH, "Gabaritos Oficiais (Após Recursos)"); não consegui baixá-lo daqui. Recomendação: se puder, confira se alguma questão foi anulada depois dos recursos; se houver, é só trocar o gabarito para "anulada" (e, em outro gabarito, apagar o comentário).
- **UNILUS 2022 (P7268, 28 págs) fora:** PDF escaneado (15 MB, sem texto), com o gabarito "Tipo 2" (P7266). Recomendação: fazer depois, por transcrição (sessão pesada), se o Matheus quiser essa prova.
- **UNILUS 2021 fora:** o Drive só tem o gabarito (P7265); não há o caderno da prova. Recomendação: pedir o PDF da prova de 2021 ao Matheus.

## FUVEST 1ª fase — PUBLICADA PARCIAL (sessão 01LaGmkTphMcHDkMuH1ZbVEz, PR #73 no Banco, parte 74, ids 890000+)
- **Entraram (7 provas completas, `FUVEST ANO 1ª fase - dia 1`):** 2016, 2017, 2019, 2020, 2023, 2025 (90 questões) e 2027 (80). Gabarito oficial da versão da prova (V/X/V1), 0 divergências.
- **Ficaram fora (por prova):**
  - 2015, 2018, 2021: PDF com fonte desenhada (`(cid:3)`) ou página-imagem; o extrator só gera lixo (80–90 pendentes cada).
  - 2022 e 2024: texto bom, mas o extrator não acha as questões 1–25 / 1–27 (ordem das questões na página não é crescente). 14 e 48 questões prontas foram publicadas, sem `prova_completa`.
  - 2026: espaços saem como `(cid:172)` (dá para trocar por espaço) e as questões 51–90 não são achadas.
  - Simulados FUVEST (2026, 1º e 2º de 2027): não rodados nesta sessão.
- **Recomendação:** retomar esta sessão com um leitor próprio por coluna/número (pdfplumber) para 2022, 2024 e 2026 (texto no PDF); 2015/2018/2021 só com OCR ou transcrição pesada. Ferramentas: `ferramentas_nuvem/fabrica/gab_fuvest.py` (gabarito por versão), `correcoes/fuvest.json`.

## UFJF (PISM) — PUBLICADA PARCIAL
- **Entraram (13 provas, 260 questões, PR #74 no Banco, ids 910000–910259, parte 75):** PISM 1 (2022 dias 1 e 2; 2024 dias 1 e 2), PISM 2 (2022 dias 1 e 2; 2023 dia 2; 2024 dias 1 e 2), PISM 3 (2022 dia 1; 2023 dia 1; 2023 dia 2 economia e humanas; 2024 dia 2 economia). Uma questão anulada (2023 PISM 3 dia 2, Q16: alternativas C e D iguais; gabarito oficial "anulada").
- **Ficaram fora:** (a) 2023 PISM 1 dia 1 e dia 2 (P8771, P8756; caderno amarelo/escaneado leve), 2023 PISM 2 dia 1 (P8773) e 2024 PISM 3 dia 1 (P8786–P8789): as bolinhas das alternativas não foram todas reconhecidas; (b) 2022 PISM 3 dia 2 (P8751–P8754): gabarito com "D/E" (duas letras) na Q2 e a prova ainda não foi extraída; (c) PISM 3 dia 2 das áreas exatas/saúde (2023, 2024) e humanas 2024: a Física das Q1–5 muda por área e o gabarito oficial é um só, então não dá para conferir; (d) P8796 (parcial, 5 questões); (e) Prova II, discursivas e redação (decisão do Matheus).
- **Como foi feito:** `ferramentas_nuvem/fabrica/gab_ufjf.py` (gabarito em duas leituras), `mutirao_ufjf/prep_ufjf.py` (troca as bolinhas A–E por texto) e scripts `mutirao_ufjf/01..23`.
- **PR:** https://github.com/omapamentoria/Banco-de-questoes/pull/74 (sem merge). **Sessão:** session_01LaGmkU66oyQEQxSZv8FVXR (não arquivar; pode ser retomada).
- **Recomendação:** publicar as 13 provas agora; retomar depois (a) e (b), que repetem o mesmo trabalho.
- **UNEMAT (PUBLICADA PARCIAL) — entraram:** 9 provas completas (2013/2 dia 1 e dia 2, 2014/1, 2014/2, 2015/2, 2016/2, 2022/2, 2023/2, 2024/1; 360 questões, 108 novas na parte 78). **Ficaram fora:** as 24 provas de 2006–2012 (vestibulares 1 e 2, provas 1 e 2). **Motivo:** o gabarito delas é grade de X (2006–2007) ou tabela por disciplina (2008–2012), ainda sem leitor próprio, e a extração troca o texto-base de questão (mesmo problema já resolvido em 2013+; falta repetir); 2009–2011 têm ainda páginas escaneadas. **PR:** Banco-de-questoes #75 (sem merge: tem 16 gabaritos corrigidos, 13 deles da prova de 2013 dia 2, que o banco antigo trazia do Caderno I). **Sessão:** session_01LaGmkUYfj5XTCiMjE7Ujcu. **Recomendação:** aprovar o #75; mandar retomar esta sessão para 2006–2012 (ferramentas prontas em ferramentas_nuvem/fabrica/mutirao_unemat/). Observações: 2022 e 2023 só têm gabarito PRELIMINAR (tratado como oficial); 2024 usa o gabarito final de 15/12/2023 (anulada só a Q32).

## Aguardando APROVAÇÃO do Matheus (não mesclado)
- UNEMAT, PR #75: 9 provas completas (2013/2 d1 e d2, 2014/1, 2014/2, 2015/2, 2016/2, 2022/2, 2023/2, 2024/1 = 360 questões). Motivo da espera: 16 gabaritos do banco antigo foram corrigidos pelo oficial (13 de 2013 dia 2, que usava o gabarito do Caderno I); os comentários dessas 16 foram apagados e vão para o lote do Gemini. Passa do limite de 10 gabaritos da regra do CLAUDE.md. Pergunta: posso mesclar? Recomendação: sim. Sessão: session_01LaGmkUYfj5XTCiMjE7Ujcu.

## UFU (1ª fase objetiva) — PUBLICADA PARCIAL
- **Entraram (21 provas, 1.536 questões, 915 novas; PR #76 no Banco, ids 930000+, parte 76):** 2009, 2010, 2011 (1º semestre e regular), 2012, 2013 (dia 1); 2015, 2016, 2018 (dias 1 e 2); 2017 e 2019 (dia 1); 2020; 2021 (medicina e demais cursos, dia 1); 2022; 2023; 2024; 2025. Todas Tipo 1, gabarito oficial (preliminar tratado como oficial nas de 2018–2023; lista em `final/notas_gabarito_ufu.json`). **58 gabaritos do banco antigo foram corrigidos** (comentário apagado, ids em `comentarios_a_refazer_2026-12_ufu.json`): por isso o PR precisa de aprovação.
- **Ficaram fora:** (a) dia 2 de 2009–2013 (P9325, P9334, P9340, P9346, P9352, P9358): faltam 10 questões de língua estrangeira por prova que o extrator não achou e a tabela de gabarito do dia 2 mistura inglês/espanhol; (b) 2014 dias 1 e 2 (P9363, P9364): **sem gabarito oficial** no Drive e não achei na internet (só o caderno Tipo 2 no portal da UFU); (c) 2019 dia 2 (P9396): bloco de inglês Q21–30 colado numa questão só; (d) 2026 (P9472): Q14 e blocos de língua mal extraídos; (e) 2ª fase/Prova II/discursivas e o caderno de francês (2025): fora por regra; (f) 2010/2011 V1 dia 1–2 de 10 questões e 2ª fase 2009–2019 são discursivas.
- **Observações:** a folha de fórmulas ("Glossário de Física") do caderno de 2011/1 não entrou nas questões de Física. Classificação pelo vizinho mais parecido, não conferida uma a uma.
- **Como foi feito:** `ferramentas_nuvem/fabrica/gab_ufu.py` (gabarito por tipo/dia, língua pelos rótulos da tabela), `mutirao_ufu/` (01_auto, 02_auto2, 03_lingua_2022_2024, 04_checagem, 05_audita_apos, 06_bases), `correcoes/ufu.json`. **Lições:** (1) o gabarito das provas de 2009–2013 traz os dois dias no mesmo PDF; (2) inglês/espanhol repetem os números e o extrator dava a mesma letra aos dois; (3) "N*"/"N" = anulada; (4) letras só desenhadas no PDF (2024 Q20 e Q59, 2025 Q59) foram lidas da imagem; (5) texto-base fica colado no fim da questão anterior: precisa ser copiado para as questões seguintes (06_bases.py).
- **PR:** https://github.com/omapamentoria/Banco-de-questoes/pull/76 (sem merge). **Sessão:** session_01LaGmkURug4UnfskqPkyq6e (não arquivar; pode ser retomada).
- **Recomendação:** aprovar o PR #76; para as pendentes, buscar o gabarito oficial de 2014 e retomar (a), (c) e (d) com o parser de língua de `mutirao_ufu/lingua.py`.
- UFU, PR #76 (aguarda aprovação): 21 provas objetivas da 1ª fase completas (1.536 questões, 915 novas, parte 76). Motivo da espera: 58 gabaritos do banco antigo foram corrigidos pelo oficial (comentários apagados, ids em final/comentarios_a_refazer_2026-12_ufu.json); passa do limite de 10 gabaritos da regra do CLAUDE.md. Gabarito preliminar de 2018–2023 tratado como oficial. Fora (parcial): dia 2 de 2009–2013, 2014 (sem gabarito oficial), 2019 dia 2 e 2026. Pergunta: posso mesclar? Recomendação: sim. Sessão: session_01LaGmkURug4UnfskqPkyq6e.

## UEL — PUBLICADA PARCIAL (PR Banco-de-questoes #78, sessão session_01LaGmkRQehK54HVY5K6VboN)
- **Entraram (12 provas completas, 1ª fase):** 2012, 2014, 2015, 2016, 2017, 2018, 2020, 2021, 2022, 2026 (espanhol), 2026 (inglês), 2027. Anuladas: 2015 Q9 e 2017 Q12 (oficial "∗").
- **Ficaram fora:** 2011 (numeração e textos-base trocados na extração; precisa refazer à mão), 2013 (21 pendentes), 2019 (PDF com resoluções misturadas; 59 pendentes), 2023-1 (24), 2024 (26), 2025 (23) — pendentes de figura/símbolo/transcrição. 2ª fase, discursivas e redação não entram por decisão.
- **Observações:** "UEL 2023-2" do catálogo é prova da UFU (duplicata P9447). 2026 e 2027 usam o gabarito divulgado (pode ser provisório). Cinco questões tiveram a linha de fonte (Disponível em...) não transcrita (ids 990705, 990787, 990832, 990837, 990979). Textos-base compartilhados foram copiados para as questões seguintes do grupo por script (`ferramentas_nuvem/fabrica/mutirao_uel/05_propaga_base.py`).
- **Recomendação:** retomar esta sessão para 2011, 2013 e 2023–2025 (ferramentas e correções em `ferramentas_nuvem/fabrica/mutirao_uel/` e `correcoes/uel.json`; rodar `06_final.sh` e `07_ajustes_finais.py`).

## UFRGS (objetivas) — PUBLICADA PARCIAL (sessão 01LaGmkTQdkx3HvYEiaLUfUp; PRs #77 e #79 no Banco, partes 81 e 82, ids 1030000–1030384 e 1040000–1040269)
- **Entraram no PR #77 (2 provas, 135 questões: 2024 dias 1 e 2) e no #79 (4 provas, 270):** [2014 foi retirado do PR por decisão do coordenador, ver abaixo]; antes tinha: 2014 (10 provas, em 4 cadernos pela numeração do gabarito: dia 1 Física+Literatura+Inglês ou Espanhol (1–75), dia 2 Português, dia 3 Biologia+Química+Geografia, dia 4 História+Matemática; ordem = número do gabarito oficial); 2022 dias 1 e 2; 2023 dias 1 e 2; 2024 dias 1 e 2 (`UFRGS ANO regular - dia N`). Anuladas oficiais: 2022 dia 2 Q25 e Q60, 2023 dia 1 Q20, 2024 dia 1 Q46 e dia 2 Q40 (notas em `final/notas_gabarito_ufrgs*.json`). Dia 2: só a versão em inglês (o Drive não tem as outras línguas; espanhol/italiano/francês/alemão de 2022–2024 ficam fora).
- **Ficaram fora e por quê:** (a) 2007, 2010–2013 e 2015 (parte), 2016, 2008: PDFs escaneados ou com OCR ruim (letras "(8)" no lugar de "(B)", extrator acha 0 questões ou texto errado); 2009: o PDF do gabarito não abre (pdfinfo). 2016 Português: o gabarito oficial está em branco. (b) 2017 (cadernos 1D–4D, 30+ páginas, 5 idiomas), 2018, 2019, 2020: sem gabarito ligado no Drive (2019 também com OCR ruim); precisa do gabarito oficial. (c) 2025 (dia 1 e inglês): sem gabarito no Drive; o oficial está em ufrgs.br (o acesso daqui é bloqueado) e só achei fontes não oficiais. (d) Redação, Prova II e 2ª fase: fora por decisão do Matheus. (e) Francês/alemão/italiano: não aceitos.
- **Pergunta ao Matheus:** (1) você tem os gabaritos oficiais de 2017, 2018, 2019, 2020 e 2025 (PDF da Coperse)? Com eles eu fecho essas provas (2018–2020 têm texto bom, exceto 2019). (2) Para 2008–2016 as provas por disciplina estão escaneadas: fazer por transcrição (sessão pesada) ou deixar fora?
- **Recomendação:** fazer o merge dos PRs #77 e #79 agora; retomar esta sessão (send_message) quando os gabaritos chegarem. Ferramentas: `fabrica/gab_ufrgs.py`, `fabrica/mutirao_ufrgs/` (scripts 00–10 e `pos_publica.py`; ordem: roda_lote --reextrai sem --banco → 00, 00b, 06, 01–10 → roda_lote com --banco → pos_publica.py), `correcoes/ufrgs.json`.

- **UFRGS 2014 (retirado do PR #77; extraído e conferido, pronto para reinserir):** 10 provas por disciplina (Biologia, Espanhol, Física, Geografia, História, Inglês, Literatura, Matemática, Português, Química), gabarito oficial conferido, mas o Drive não diz quais disciplinas formam cada dia/caderno (deduzi pela numeração do gabarito: dia 1 Física+Literatura+Língua 1–75, dia 2 Português, dia 3 Biologia+Química+Geografia, dia 4 História+Matemática). **Pergunta ao Matheus:** o gabarito/caderno oficial de 2014 diz quais disciplinas formam cada dia? Se confirmar, é só rodar `mutirao_ufrgs/pos_publica.py` e republicar.

## UFG (objetivas) — PUBLICADA COMPLETA nas provas Tipo A (PR Banco-de-questoes #80, sessão session_01LaGmkVKeg6Yt7UmHiEXo5L)
- **Entraram (2 provas completas, 204 questões, todas novas; ids 1110000–1110203, parte 85):** `UFG 2026 regular - dia 1` e `UFG 2027 regular - dia 1` (matutino Linguagens 24 questões, com inglês/espanhol por `idioma`, + vespertino Matemática/Natureza/Humanas 72). Gabarito = PRELIMINAR da UFG (decisão do Matheus), 2 leituras independentes 100% iguais; 0 anuladas; 0 gabaritos do banco antigo alterados.
- **Ficaram fora:** (a) opção **francês** do matutino (6 questões por ano; francês não é aceito); (b) cadernos **Tipo B** de 2026 (P8718, P8722; mesmas questões em outra ordem; não publicados para não duplicar). Não existe Tipo B em 2027 no Drive. Prova II/redação fora por regra.
- **Observações:** 2026 Q60 e Q62 têm duas alternativas idênticas na própria prova impressa (cópia fiel). Gabarito é preliminar: se a UFG divulgar o definitivo com mudanças, rodar de novo `roda_lote.py --lote ufg`.
- **Recomendação:** aprovar o PR #80 (mudança grande, >30 questões; sem gabarito corrigido). Ferramentas: `fabrica/gab_ufg.py`, `correcoes/ufg.json`; o extrator ganhou o bloco de 3 línguas da UFG (`06_extrair.py`).


## UERJ (objetivas) — PUBLICADA PARCIAL (sessão 01LaGmkSb1ZdtfuFpsKb67cN, PR #81 no Banco, parte 83, ids 1070000+)
- **Entraram (18 provas completas):** 1º e 2º exame de 2016, 2017, 2018, 2019, 2020, 2024, 2026 e 2027; Exame Único 2022 e 2023 (`UERJ 2024 1º exame - dia 1`, `UERJ 2022 regular - dia 1`). 1.174 questões (1.033 novas). Gabarito oficial em todas; anuladas: 2024 1º Q29, 2024 2º Q59, 2026 1º Q38.
- **Ficaram fora:** (a) **2021 Exame Único (P8590):** o cabeçalho da questão tem o número grande ACIMA do rótulo "Questão" e o extrator só acha 7 de 74 questões; recomendação: ajuste de extrator (ou transcrição) numa sessão de retomada. (b) **2025 1º exame (P8625):** extração incompleta (60 de 70 questões; cabeçalho "Questão"/número em outra posição); o 2º exame de 2025 não existe no Drive (só 1º). (c) **Francês** de todas as provas (5 questões por prova; 7 em 2022/2023): decisão do Matheus, plataforma só aceita inglês/espanhol. (d) 2ª fase/discursivas/redações/critérios: fora por decisão.
- **Gabarito do 2º exame de 2024:** o Drive só tinha o gabarito do 1º exame; usei o **gabarito retificado oficial** de vestibular.uerj.br (cópia em `_banco/gabaritos_extra/uerj_2024_2eq_gabarito_retificado.pdf`).
- **Ferramentas:** `ferramentas_nuvem/fabrica/gab_uerj.py` (gabarito, 3 layouts), `uerj_prepara.py` (idiomas pela ordem do gabarito, francês em `_fora`), `uerj_textos.py` (textos-base), `uerj_correcoes.py` + `correcoes_parciais_uerj/` (mutirão), `uerj_pos.py` (rodapés nas alternativas), `mutirao_uerj/BRIEF.md`; extrator com cabeçalho UERJ (`QUESTAO_EMPILHADA_FINA`). Ordem para refazer: roda_lote com `--reextrai` (sem banco) → `uerj_prepara.py` → `uerj_textos.py` → `uerj_correcoes.py` → `roda_lote.py --lote uerj --banco …` (sem `--reextrai`) → `uerj_pos.py`.
- **Recomendação:** mergear o PR #81 agora; retomar esta sessão (não arquivar) para 2021 e 2025.

### UFAM (COMPEC) — PUBLICADA (só falta o francês) — PR #82 no Banco-de-questoes
- **Entraram:** 11 provas objetivas completas (PSC 2022 3ª; PSC 2023 1ª, 2ª, 3ª; PSC 2024 3ª; PSI 2022, 2023 e 2026, provas 1 e 2), 663 questões, parte 86, ids 1130000+.
- **Ficaram fora:** a versão em **francês** da língua estrangeira (5–6 questões por prova de 8 provas; francês não é aceito) e as redações. Não há outras provas da UFAM no Drive (2025 e 2024 PSI não existem no catálogo).
- **Motivo:** decisão do Matheus sobre o francês. Gabaritos preliminares tratados como oficiais (anotado em `final/notas_gabarito_ufam.json`).
- **Pergunta:** nas provas PSI 2022/2023 o PDF não diz o dia de cada prova; chamei de "PSI prova 1/prova 2 - dia 1" para não deduzir. Quer "dia 1/dia 2"? (2026 tem datas oficiais e está como dia 1/dia 2.)
- **Recomendação:** merge do PR #82 (0 gabaritos corrigidos do banco antigo). Sessão: session_01LaGmkSeHzywGt4FEeLxSfc (fica ociosa para retomada).

### UFGD — PUBLICADA PARCIAL — PR #83 no Banco-de-questoes
- **Entraram:** 3 provas completas (UFGD 2022, 2023 e 2024 regular - dia 1: 60 questões + 5 inglês/5 espanhol cada) e 64 questões da 2021; 259 publicadas, 95 novas (parte 89, ids 1190000+), classificadas até o subassunto.
- **Ficou fora:** a **prova de 2021 sem `prova_completa`**: a Q34 está cortada no PDF (alternativa E não existe em nenhuma página). Redação/discursivas não entram.
- **Gabaritos:** oficial da própria prova (2022–2024 são preliminares, tratados como oficiais; `final/notas_gabarito_ufgd.json`). **10 gabaritos do banco antigo corrigidos** (comentário apagado; `final/comentarios_a_refazer_2026-12_ufgd.json`): o banco antigo tinha a letra da versão em inglês nas questões em espanhol.
- **Pergunta:** o Matheus tem outro PDF da UFGD 2021 com a Q34 inteira? A 2024 do Drive é o vestibular da Educação do Campo (LEDUC), aplicado em 22/10/2023, nomeada "UFGD 2024 regular".
- **Recomendação:** merge do PR #83 (corrige 10 gabaritos: pede aprovação). Sessão: session_01LaGmkTHLi6vR8P6y5rnPiX (fica ociosa para retomada).

## Decisões do Matheus (01/12, manhã)
- UFU #76 e UNEMAT #75: mesclados (gabaritos corrigidos aprovados).
- UFRGS 2014, UFRGS 2017–2020 e 2025 (sem gabarito oficial) e UFAM PSI 2022/2023 (dia real desconhecido): deixar de fora, PENDENTES para depois. Atenção: UFAM PSI 2022/2023 já estão no banco com "dia 1"; se o Matheus quiser tirá-las, é mudança grande (pedir aprovação).
### UFMS — PUBLICADA PARCIAL — PR #84 no Banco-de-questoes
- **Entraram:** 9 provas objetivas completas, 60 questões + 5 espanhol/5 inglês cada (65 registros; 585 no total, 483 novos na parte 88, ids 1170000+, e 66 que já estavam no banco antigo): vestibular 2021, 2022, 2023 e 2024; PASSE 2018-20 3ª etapa, 2019-21 2ª etapa, 2022-24 1ª e 2ª etapas, 2023-25 1ª etapa. Classificadas até o subassunto.
- **Ficaram fora:** vestibular **digital 2024** (P8825, 67 páginas misturando edital, gabarito e prova base) e **digital 2026** (P8827, prova base + gabarito no mesmo PDF; extração com lixo): não feitos. Três arquivos do catálogo da UFMS (P8819–P8821) são da **UFSM** (outra instituição). Discursivas/redação não entram.
- **Gabaritos:** oficial da própria prova; os que faltavam no Drive (vestibular 2021, PASSE 2019-21 2ª, 2018-20 3ª, 2022-24 1ª) foram achados no site oficial ingresso.ufms.br (editais 44/2021, 60/2021, 49/2021, 26/2023, definitivos) e guardados em `_banco/gabaritos_oficiais/ufms/`. 2023 e PASSE 2022-24 2ª / 2023-25 1ª usam o preliminar (tratado como oficial; `final/notas_gabarito_ufms.json`). 14 anuladas. **0 gabaritos do banco antigo corrigidos.**
- **Observação:** o PDF "PASSE 3ª etapa" do catálogo é do triênio 2018-2020 (não 2019-2021). Nomes: "UFMS 2021 PASSE 2018-2020 3ª etapa - dia 1" etc.
- **Pergunta:** quer as provas digitais 2024 e 2026 da UFMS? (exigem separar a prova base do PDF misto.)
- **Recomendação:** merge do PR #84 (sem correção de gabarito do banco antigo; sem conflito). Sessão: session_01LaGmkRWRDKhaXuabKT5sxQ (fica ociosa para retomada).

### UFT — PRONTA (todas as provas objetivas do Drive) — PR no Banco-de-questoes (ramo claude/fabrica-uft)
- **Entraram:** 11 provas completas, 382 questões (parte 92, ids 1250000+): vestibular 2022.1 (manhã e tarde), 2022.2 (manhã e tarde), 2023.2 (manhã e tarde), EaD 2022.2 e Extravestibular 2026.1 (Exatas, Biológicas, Humanas, Letras e Línguas). Manhã = 32 questões + 8 de inglês + 8 de espanhol; tarde = 44.
- **Ficou fora:** nada além de redações/discursivas. (A prova "2022.1 manhã" estava marcada como "redação" no catálogo; é a prova objetiva.)
- **Gabaritos:** oficial da própria prova; 2022 e 2023 são PROVISÓRIOS (o definitivo não está no Drive), tratados como oficiais (`final/notas_gabarito_uft.json`); 2026 é definitivo (anulada: Q7 nas 4 provas). 0 gabaritos do banco antigo corrigidos.
- **Nomes:** manhã e tarde são do mesmo dia na UFT; o nome é "UFT 2022 2022.2 manhã - dia 1" / "... tarde - dia 1" (turno vem escrito no gabarito, nada deduzido).
- **Pergunta:** o nome por turno está bom, ou o Matheus prefere "dia 1/dia 2"? Sessão: session_01LaGmkRXBMTMeevJUB7emMh.
- **Recomendação:** merge do PR (sem correção de gabarito do banco antigo).

## UNIOESTE (fábrica v2, parte 93, ids 1270000+) — PUBLICADA PARCIAL — PR #87 no Banco-de-questoes (sem merge)
- **Entraram com `prova_completa` (4 provas, 175 questões):** 2014 dia 1, 2015 dia 1, 2016 dia 1, 2016 dia 2 (só inglês). **Completas mas SEM nome de prova (o dia não está escrito no PDF; decisão do coordenador, questões soltas):** 2010 grupo 2 (24), 2017 manhã (21, só inglês), 2018 tarde (56). **Publicadas sem `prova_completa` (120):** 2009, 2011, 2012, 2013 (grupo 2; 22–23 de 24) e 2017 2ª etapa (55/56).
- **Ficaram fora:** 7 questões com alternativas desenhadas (2009 Q16/Q19, 2011 Q15/Q17, 2012 Q16, 2013 Q21, 2017 tarde Q15); 2008 (72 questões, sem o gabarito da 1ª etapa no Drive); 2018 1ª etapa (manhã: o arquivo "E1" do Drive é a prova da tarde repetida); versão em espanhol de 2016 dia 2 e 2017 manhã (não está no Drive).
- **Nomes:** só as provas com "Primeiro/Segundo Dia" escrito têm `prova_completa`; as demais ficam sem nome (rodar `mutirao_unioeste/tira_prova_completa.py` depois do roda_lote). Se o Matheus informar o dia real, é só nomear. 2018 usa gabarito PROVISÓRIO (único do Drive), tratado como oficial (`final/notas_gabarito_unioeste.json`).
- **Gabaritos corrigidos do banco antigo:** 0. **Sessão:** session_01LaGmkRVDX5DsoZSDqyU2d8.
- **Recomendação:** merge do PR #87; depois, se o Matheus quiser, trazer a 1ª etapa de 2008/2018 e o espanhol.
### UFSM — PUBLICADA PARCIAL — PR #88 no Banco-de-questoes
- **Entraram:** 5 provas objetivas completas, 229 questões (parte 91, ids 1230000–1230228): UFSM 2024 ensino médio (50), UFSM 2024 técnicos subsequentes (50), UFSM 2024 vestibular prova 1, 2 e 3 (43 cada, 38–40 em espanhol e inglês).
- **Ficaram fora:** Vestibular Extraordinário 2023, prova 1 (manhã, 56 q) e prova 2 (tarde, 35 q) — P8820/P8821, catalogadas como "UFMS"; e PSI 2022 (P9295, 20 q). **Motivo:** letras das alternativas desenhadas e texto em imagem: quase todas as questões ficam pendentes (sem texto-base lido). A PSS 2024 prova 1 (P9301) é a mesma prova do vestibular prova 1 (só muda o cabeçalho): não entra em duplicata.
- **Gabaritos:** oficial da própria prova (2 leituras iguais). Vestibular 2024 é preliminar (tratado como oficial; `final/notas_gabarito_ufsm.json`). No gabarito de 2023 a 1ª letra aparece riscada e a 2ª vale (ex.: D→C); só importa se essa prova entrar. **0 gabaritos do banco antigo corrigidos.**
- **Atenção:** a classificação é automática (vizinho mais parecido), sem conferência uma a uma. As provas de janeiro/2024 foram refeitas à mão onde o extrator deslocou ids (conferido por checagem de número).
- **Pergunta:** o Matheus quer que o extraordinário 2023 e o PSI 2022 sejam transcritos à mão (91 + 20 questões)?
- **Recomendação:** merge do PR #88 (sem correção de gabarito do banco antigo). Sessão: session_01LaGmkV9R2CeXtrYbv2zVgt (fica ociosa para retomada).

## UNEB (fábrica v2, parte 99, ids 1390000+) — PUBLICADA PARCIAL — PR #91 no Banco-de-questoes (sem merge)
- **Entraram com `prova_completa` (2 provas, 95 questões):** UNEB 2022 regular - dia 1 (55: Português/Literatura, Inglês 16–25, Espanhol 16–25, Humanas) e dia 2 (40: Matemática e Natureza). Gabarito = oficial da Prova 1 (2 leituras iguais), 0 anuladas, 0 gabaritos do banco antigo alterados. Francês fora (não aceito).
- **Ficaram fora:** 2023 dia 1 (P9508) e dia 2 (P9510); 2024 dia 1 (P9511, catalogada como "redação" mas traz Português/Inglês/Humanas) e dia 2 (P9512). **Motivos:** 2023 dia 1: texto-base do Português (artigo com linhas numeradas) não extraído, idioma ing/esp/fra sem marcação e 10 "referências" lidas como questões; 2023 dia 2: 3 questões duplicadas pelo extrator e matemática/ciências sem revisão visual (na prova de 2022 o pipeline deixou passar matriz, conjugados e expoentes quebrados, corrigidos à mão); 2024: sem gabarito oficial no Drive nem achado na internet. O gabarito de 2023 (preliminar, Código 1) já é lido por `gab_uneb.py` (65/65 e 40/40, 2 leituras iguais).
- **Atenção:** classificação automática (vizinho mais parecido, com a área fixada por faixa), sem conferência uma a uma.
- **Pergunta:** o Matheus quer que a sessão faça 2023 (revisão visual das 85 questões) e traga o gabarito de 2024 (Drive ou site da UNEB)?
- **Recomendação:** merge do PR #91; depois 2023, se o Matheus quiser. **Sessão:** session_01LaGmkTjFRmeMzNr5n9vaZp (fica ociosa para retomada).

## UEMG (fábrica v2, parte 95, ids 1310000+) — PUBLICADA PARCIAL — PR #90 no Banco-de-questoes (sem merge)
- **Entraram (15 provas completas, 858 questões):** 2005, 2006 e 2007 (só o 1º dia/Caderno 1, 48 questões; o 2º dia não está no Drive), 2008 regular, 2008 2º semestre, 2010 2º semestre, 2011, 2012, 2013, 2014, 2015 regular, 2015 2º semestre, 2016, 2017 (54 + inglês/espanhol repetidos = 60) e 2026 (48 + 6 de língua repetidas). Nome: `UEMG ANO edição - dia 1`. Francês ficou fora (2008–2013).
- **Ficaram fora (8 provas):** 2009 (PDF em livreto, 2 páginas lado a lado, língua estrangeira fora de ordem), 2010 1º vestibular (gabarito e prova escaneados), 2018 e 2019 (duas colunas; a língua estrangeira e os textos-base precisam de leitura manual; gabaritos são preliminares), 2022 (duas colunas, Q1–5 não extraídas), 2023 e 2024 (o extrator confundiu as instruções com questões 1–12; a prova inteira precisa ser reextraída) e 2025 (gabaritos escaneados).
- **Gabaritos:** só o oficial da própria prova, lido por duas leituras independentes iguais (`gab_uemg.py`); 2017 preliminar (tratado como oficial, anotado em `final/notas_gabarito_uemg.json`). Anuladas marcadas. **Gabaritos corrigidos do banco antigo: 0** (o banco não tinha a UEMG).
- **Atenção:** classificação automática (vizinho mais parecido), sem conferência uma a uma; negrito/itálico dos textos-base não foi preservado nos textos de língua estrangeira.
- **Pergunta:** o Matheus quer que 2009, 2018, 2019 e 2022–2025 sejam transcritas à mão (≈ 8 provas × 54 questões)? Há o gabarito digital de 2010 (1º) e 2025?
- **Recomendação:** merge do PR #90 (mudança grande: 858 questões novas, sem gabarito corrigido). Sessão: session_01LaGmkUYDCRUkNMxCDpm51b (fica ociosa para retomada).

## UESB (fábrica v2, parte 98, ids 1370000+) — PUBLICADA PARCIAL — PR #93 no Banco-de-questoes (já mesclado pelo coordenador)
- **Entraram com `prova_completa` (4 provas, 190 questões):** UESB 2022 regular - dia 1 (40 + 10 de espanhol) e dia 2 (45); UESB 2023 regular - dia 1 (40 + 10 de espanhol) e dia 2 (45). Caderno "Prova 01" (confere com a capa e com a tabela oficial). Gabarito = oficial, 2 leituras iguais, 0 anuladas, 0 gabaritos do banco antigo alterados (a UESB não existia no banco). Inglês `-ING` e espanhol `-ESP` na mesma prova. **Francês fora** (não aceito).
- **Ficaram fora (4 provas):** 2020 dia 1 e dia 2; 2024 dia 1 e dia 2. **Motivos:** *2024*: a camada de texto do PDF é embaralhada (espaços no meio das palavras); com OCR (`_ocr/P8693.pdf`, `P8694.pdf`) o texto sai bom, mas os textos-base de Português/Inglês e do dia 2 caem dentro de outras questões ou viram "questões" duplicadas (dia 1: 8), as fórmulas/figuras de todas as 85 questões precisam de revisão visual e a Q28/Q40 do dia 1 têm só 2 alternativas. O gabarito vem impresso no caderno oficial da UESB ("(Correta: X)" em cada questão; é o mesmo arquivo publicado pelo Estratégia), lido por `gab_uesb.py`, 40/40 e 45/45; só tem a versão em inglês (as versões em espanhol/francês estão no site do Estratégia, não no Drive). *2020*: gabarito oficial numérico (01–05 = A–E, lido 60/60 e 45/45), mas as alternativas vêm como "01)…05)" (não reconhecidas), os textos-base (artigo com linhas numeradas, poemas, textos de inglês/francês/espanhol) não foram extraídos, e as 3 línguas saem sem marcação de idioma. O catálogo e o corte dos PDFs já estão em `mutirao_uesb/00_prepara.py` (PIDs P8684/P8685 + gabaritos P99501/P99502; 2024 = P8693/P8694).
- **Atenção:** classificação automática (vizinho mais parecido), só 9 trocas à mão, **não conferida uma a uma**; fórmulas/figuras das 4 provas conferidas contra o recorte por 2 agentes (36 correções).
- **Pergunta:** o Matheus quer que a sessão faça 2024 (revisão visual de 85 questões com OCR) e 2020 (reconstruir textos-base e alternativas)? 
- **Recomendação:** sim para 2024 (gabarito oficial já lido); 2020 depois. **Sessão:** esta (fica ociosa para retomada).
## UNIMONTES (fábrica v2, parte 94, ids 1290000+) — PUBLICADA PARCIAL — PR #92 no Banco-de-questoes (sem merge)
- **Entraram (11 provas completas, 539 questões):** 2024 (10/12/2023; Biológicas, Exatas, Humanas e Sociais Aplicadas, manhã e tarde = 8 provas, cadernos 101, 201, 301, 401 e 502, 602, 702, 802), 2025 (15/12/2024; Biológicas manhã caderno 101 e tarde caderno 201) e 2026 (30/11/2025; Biológicas manhã caderno 101). Nome: `UNIMONTES ANO Área turno - dia 1` (as 8 provas de 2024 são do mesmo dia e têm cadernos diferentes; o número do caderno vem da capa). Espanhol e inglês (Q16–19) na mesma prova, campo `idioma`.
- **Ficaram fora (provas que não estão no Drive):** 2025 manhã cadernos 102 (Humanas), 103 (Sociais Aplicadas), 104 (Exatas); 2025 tarde cadernos 202, 203, 204; 2026 manhã cadernos 102, 103, 104. **Motivo:** o Drive só tem a prova de Biológicas (o PDF do gabarito traz todas as áreas). Cadernos de 2024 todos entraram.
- **Gabaritos:** só o oficial do caderno, duas leituras independentes 100% iguais; 2024 é "após recursos" (11 anuladas e 5 retificadas, explicadas em `final/notas_gabarito_unimontes.json`); 2025 e 2026 são o gabarito divulgado no dia da prova (o documento não diz se é preliminar; tratado como oficial, anotado no mesmo arquivo). **Gabaritos corrigidos do banco antigo: 0** (o banco não tinha a UNIMONTES).
- **Atenção:** classificação automática (vizinho mais parecido, com a matéria fixada pela seção da prova), sem conferência uma a uma; numeração de linha da margem dos textos-base está em `<sup>` (as questões citam "linha 13-14").
- **Pergunta:** o Matheus consegue as provas de 2025 e 2026 das áreas Humanas, Sociais Aplicadas e Exatas (site da Unimontes/COTEC)? Com o PDF, a sessão fecha a banca.
- **Recomendação:** merge do PR #92 (mudança grande: 539 questões novas, sem gabarito corrigido). Sessão: session_01LaGmkVDiEMfyMKC5cdyNVM (fica ociosa para retomada).

## UEMS — PUBLICADA PARCIAL (sessão session_01LaGmkTPeUNh33A4cAfzYRE)
- **Entraram:** PSV-UEMS 2021, 2022 e 2023 (60 questões objetivas cada, inglês/espanhol por `idioma`): 195 questões, 3 provas completas, ids 1450000+, parte 102. PR #95 no Banco (sem merge).
- **Ficou fora:** UEMS 2024. **Motivo:** o Drive só tem o gabarito de 2024 (P8526), sem a prova; busca no Drive não achou o caderno.
- **Gabaritos:** definitivos oficiais (Diário Oficial 2021 e 2022, lidos duas vezes na imagem; Edital 02/2023, duas leituras de texto). 2023: questões 47 e 52 anuladas (`final/notas_gabarito_uems.json`). 0 gabaritos do banco antigo corrigidos.
- **Atenção:** classificação automática (vizinho mais parecido), sem conferência uma a uma.
- **Pergunta:** o Matheus consegue o caderno de prova da UEMS 2024 (e anos anteriores a 2021, se existirem)? **Recomendação:** merge do PR #95 (195 questões novas, sem gabarito corrigido).
## UEMA (fábrica v2, parte 96, ids 1330000+) — PR #96 no Banco-de-questoes (sem merge)
- **Entraram:** 6 provas objetivas completas, 322 questões (`UEMA 2021 PAES - dia 1` e `- dia 2`, `UEMA 2022 60+ - dia 1`, `UEMA 2022 PAES - dia 1`, `UEMA 2022 EAD - dia 1`, `UEMA 2023 PAES - dia 1`). Inglês e Espanhol na mesma prova. **Ficou fora:** só redação/Prova de Produção Textual.
- **Gabaritos:** só existe o PRELIMINAR da UEMA no Drive; tratado como oficial (`final/notas_gabarito_uema.json`). Uma anulada (2021 dia 1, Espanhol, Q10). Nenhum gabarito do banco antigo corrigido.
- **Nomes:** "dia 1/dia 2" de 2021 segue a data de aplicação (04/07 e 05/07); as outras provas têm nome pela modalidade (PAES, 60+, EAD).
- **Recomendação:** merge do PR (mudança grande: 322 questões novas; precisa da aprovação do Matheus). Sessão: session_01LaGmkUbGzWdfWFJDHQZgHg.
## URCA (fábrica v2, parte 100, ids 1410000+) — PUBLICADA PARCIAL — PR #97 no Banco-de-questoes (sem merge)
- **Entraram (10 provas completas, 718 questões):** 2020.2 dias 1 e 2; 2021.1 dia 2; 2022.1 dia 2; 2022.2 dias 1 e 2; 2023.1 dias 1 e 2; 2023.2 dias 1 e 2 (`URCA 2023 1º semestre - dia 1`; dia 1 = Física/Mat/Química/Biologia, dia 2 = História/Geografia/Português/Inglês), todas classificadas.
- **Ficaram fora:** 2021.1 dia 1 (59/60: Q41 sem a pergunta no PDF) e 2022.1 dia 1 (59/60: Q23, expressão impressa que não bate com nenhuma alternativa) — publicadas 59 questões soltas, sem nome de prova; 2021.2 dias 1 e 2 (PDFs escaneados sem texto, P9714/P9716).
- **Gabaritos:** 2020.2 oficial; os demais são PRELIMINARES (único no Drive), tratados como oficiais (`final/notas_gabarito_urca.json`). 8 anuladas. **0 gabaritos do banco antigo corrigidos.**
- **Língua estrangeira:** os PDFs do dia 2 só trazem a prova de INGLÊS (Q46–60); a de espanhol não está no Drive. Questões marcadas `idioma: inglês`.
- **Pergunta:** o Matheus tem as provas de espanhol, 2021.2 em PDF com texto e o gabarito definitivo?
- **Recomendação:** merge do PR #97. Sessão: session_01LaGmkVb19EHgSgWPmQAu8h.

## UERR — PUBLICADA PARCIAL (02/12/2026)
- **Banca:** UERR (Universidade Estadual de Roraima), parte 103, ids 1470000–1470184. **PR:** https://github.com/omapamentoria/Banco-de-questoes/pull/98 (sem merge). **Sessão da banca:** session_01LaGmkVxtnC8Qn3fC83ywoa.
- **Entraram (3 provas completas, 185 questões):** `UERR 2021 regular - dia 1` (72; sem a versão em espanhol das Q10–18), `UERR 2023 inverno EAD - dia 1` (32), `UERR 2024 regular - dia 1` (72 + 9 do outro idioma). Gabaritos oficiais de 2023 EAD e 2024 são **preliminares** (tratados como oficiais; notas em `final/notas_gabarito_uerr.json`). 0 gabaritos do banco antigo alterados.
- **Ficaram fora:** (1) **UERR 2022** (P8677, aplicada em 09/01/2022, 24 páginas) e (2) **UERR 2023 regular** (P8681, aplicada em 23/10/2022, 30 páginas): os dois PDFs são escaneados (sem texto) e pesados; os gabaritos oficiais existem (P8676, P8680). (3) Espanhol das Q10–18 de 2021: o gabarito oficial só traz uma coluna (inglês), não há como conferir.
- **Recomendação:** publicar assim. Se o Matheus quiser as duas escaneadas, é leitura visual de ~100 páginas (custo alto); depois conferir os gabaritos (a grade traz 81 valores: Q1–9, inglês 10–18, espanhol 10–18, Q19–72).

## UNIVAS — COMPLETA (sessão session_01LaGmkUXwZf5TVQ8cHZghVc) — PR #99 no Banco-de-questoes (sem merge)
- **Entraram (3 provas, 165 questões, parte 105, ids 1510000+):** UNIVAS 2025, 2026 e 2027 regular - dia 1 (55 objetivas cada; redação fora). Nada ficou fora.
- **Gabaritos:** oficiais, 2 leituras iguais, 0 anuladas, 0 do banco antigo corrigidos. 2025 é a Versão 2 (conferido pelo conteúdo); o de 2027 vem "confidencial até a publicação" (tratado como oficial, `final/notas_gabarito_univas.json`).
- **Atenção:** classificação automática, sem conferência uma a uma. **Recomendação:** merge do PR #99 (mudança grande: 165 questões novas).
## UNISUL (fábrica v2, parte 107, ids 1550000+) — PUBLICADA PARCIAL — PR #101 no Banco-de-questoes (sem merge)
- **Entraram (3 provas completas, 120 questões):** `UNISUL 2022 regular - dia 1`, `UNISUL 2026 regular - dia 1`, `UNISUL 2027 regular - dia 1` (Prova II objetiva de Medicina, 40 questões cada).
- **Ficou fora:** UNISUL 2023. **Motivo:** o gabarito do Drive (P7481) é da "Versão 2" e não bate com o caderno do Drive (P7483): Q3–Q8 não conferem pelo conteúdo; não achei o gabarito da outra versão na internet. 2024 e 2025 não estão no Drive. Prova I (discursiva) e redação não entram.
- **Gabaritos:** só o oficial (leitura dupla 100% igual), conferido pelo conteúdo em 2022, 2026 e 2027. Nenhuma anulada. **0 gabaritos do banco antigo corrigidos.** Notas em `final/notas_gabarito_unisul.json`.
- **Atenção:** classificação automática (vizinho mais parecido), sem conferência uma a uma. 2027 Q16: a fórmula vem impressa sem o "t" (copiada como impressa).
- **Pergunta:** o Matheus consegue o gabarito da Versão do caderno de 2023 (ou o caderno da Versão 2) e as provas de 2024 e 2025? **Recomendação:** merge do PR #101 (120 questões novas, sem gabarito corrigido; precisa da aprovação do Matheus). Sessão: session_01LaGmkTMpbB1fpmYXyLMngG (fica ociosa para retomada).

## PUC-PR (parte 110, ids 1610000–1610431) — PUBLICADA PARCIAL — PR #129 no Banco-de-questoes (sem merge)
- **Entraram (9 provas completas, 432 questões):** `PUC-PR 2022 inverno medicina` e `... demais cursos`; `2023 inverno medicina`, `2023 inverno demais cursos`, `2023 verão demais cursos`; `2024 verão medicina`, `2024 verão demais cursos`, `2024 verão Toledo`; `2025 verão medicina` (todas "- dia 1"). Inglês/Espanhol (Q38–40 dos demais cursos) na mesma prova.
- **Gabaritos:** o gabarito é o destaque ciano na própria prova (2 leituras iguais; arquivo DEFINITIVO do site quando existe). 2024 verão medicina: 2 questões (Q24, Q43) diferem da cópia do Drive; vale o definitivo. Toledo 2024: sem arquivo no site para conferir. **0 gabaritos do banco antigo corrigidos** (não havia PUC-PR). Notas: `final/notas_gabarito_pucpr.json`.
- **Ficaram fora:** (1) **2021 (2 provas) e 2022 verão (2)** — a prova "com gabarito" lista a alternativa certa sempre PRIMEIRA e sem letra (as outras com um "X"): a ordem original A–E se perdeu, não dá para publicar sem inventar; (2) **2014–2020 (17 provas)** — só têm o destaque na cópia, sem gabarito oficial nem 2ª fonte; (3) P6760 duplicada de P6758.
- **Atenção:** classificação automática, sem conferência uma a uma. **Pergunta:** o Matheus consegue as provas 2021/2022 verão com as alternativas na ordem original (e os gabaritos 2014–2020)? **Recomendação:** merge do PR #129 (mudança grande: 432 questões novas). Sessão: session_01LaGmkV4gG4sgh9QXoz2wxi.

## Decisões do Matheus (02/12, manhã, 2ª rodada) — tudo isto FICA NA PENDÊNCIA (nada a fazer agora)
- UNEB 2023 (revisão visual das 85 questões) e UNEB 2024 (sem gabarito): pendência.
- Provas sem nem o gabarito preliminar: FAMINAS 2017, FMJ 2015, Humanitas 2019, UNIMES 2020, PUC-RS 2017 V2 e 2019: pendência.
- PUC-PR 2021 (2 provas) e 2022 verão (2 provas) com alternativas embaralhadas, e PUC-PR 2014–2020 (17, sem gabarito oficial): pendência.
- UEMG (8 provas à mão): pendência. UFSM extraordinário 2023/PSI 2022: não fazer.

## NUNCA ABERTAS da fila A/E do Drive (descobertas em 02/12, ao conferir a FILA_BANCAS.md contra o banco)
- USCS (42 PDFs, fila A): não há sessão nem questões no banco.
- UNIFAE (3 PDFs, fila A): idem.
- Lista E (vermelhas, deixadas por último): gabarito de somatória (UEM 207, UFSC 121, UEPG 43), certo/errado (UnB 30), UFPR sem gabarito (144), escaneadas sem gabarito; discursivas nunca entram.
- Lista D (ENEM): PPL 2019, 2021 e 2022; espanhol do ENEM 2020 digital (Q1–5 dia 1); 2010 regular (gabarito oficial).

## UNIFAE Medicina — PUBLICADA PARCIAL? Não: completa na única prova objetiva do Drive (02/12/2026)
- **Entrou:** Prova II 2025.1 (P7429), 40/40 questões, `UNIFAE 2025 regular - dia 1`, gabarito oficial "Versão 1" (P7430), 0 corrigidos do banco antigo, ids 1970000–1970039, parte 131.
- **Ficou fora:** Prova I (P7428, 8 questões discursivas) e redação — não entram por regra. **Motivo:** o Drive só tem esta edição (2025.1).
- **PR:** Banco-de-questoes #130 (mudança grande: 40 questões novas; sem merge). Classificação automática, sem conferência uma a uma. Sem comentário (lote do Gemini). Sessão: session_01LaGmkSbAjNfDphSrU43wZV. **Recomendação:** merge do #130; se o Matheus achar outras edições da UNIFAE, abrir nova rodada.
## USCS (Medicina) — PUBLICADA PARCIAL (PR Banco-de-questoes #131, parte 130, ids 1950000–1950399; sessão session_01LaGmkSMwk8b6btKAerVmcL)
- **Entraram (10 provas objetivas, Prova II, 400 questões, todas completas):** 2021 2º sem., 2022 1º e 2º sem., 2024 1º e 2º sem., 2025 1º e 2º sem., 2026 1º e 2º sem., 2027 1º sem. (`USCS 2022 1º semestre - dia 1`...). Gabarito oficial Versão 1, 0 corrigidos do banco antigo.
- **Ficaram fora:** (a) **2023 2º sem. (P7345):** o gabarito do Drive é da *Versão 3* e não bate com o caderno (resolvi questões de inglês/matemática e deu diferente; o caderno não diz a versão) — não achei o gabarito certo na internet. (b) **2023 1º sem.:** o Drive só tem a Prova I discursiva. (c) Prova I, redação e discursivas: fora por decisão do Matheus.
- **Recomendação:** pedir ao Matheus o PDF do gabarito oficial USCS 2023-2 da versão do caderno "Prova 2 (1).pdf" (ou o caderno Versão 3) e a Prova II de 2023-1. Ferramentas: `ferramentas_nuvem/fabrica/mutirao_uscs/`, `correcoes/uscs.json`.

## USCS (02/12) — PUBLICADA PARCIAL — PR #131 (mesclado) — sessão session_01LaGmkSMwk8b6btKAerVmcL
- Entraram: 10 provas (2021 2º sem., 2022 1º/2º, 2024 1º/2º, 2025 1º/2º, 2026 1º/2º, 2027 1º), 400 questões. Gabarito oficial da prova.
- Fora: USCS 2023.2 (gabarito do Drive é da Versão 3 e não bate com o caderno "Prova 2 (1).pdf") e 2023.1 (Drive só tem a discursiva). Pendência: gabarito certo da USCS 2023.2.

## Rodada "completar OFICIAIS do drive antigo" (02/12, ordem do Matheus; simulados SAS/Poliedro/Bernoulli/Somos/Hexag ficam para DEPOIS)
- Sessões: ENEM session_01LaGmkVhw7a92QjBJLWTECn (parte 132); FUVEST session_01LaGmkVZsSEuuYBJPCNc9iS (133); públicas session_01LaGmkSeDYPCTNziWtkTEPH (134: UNEMAT, UFGD, UEL, UFMS, FAMERP, UERJ, UFU); outras session_01LaGmkT3Wm2XzKnnR55u5Uz (135: FATEC, USS, UNICAMP, ENCCEJA); AVISOS session_01LaGmkV5S9qAuebAXfLY5Fy (erros dos alunos 2026; PRs #15–#17 e docs/fabrica/AVISOS_POR_BANCA.md).
- Pesquisa base: docs/fabrica/PESQUISA_DRIVE_ANTIGO.md. Fica na pendência: simulados (SAS, Poliedro, Bernoulli, Somos, Hexag, Farias Brito, Objetivo), 621 questões sem imagem no GitHub (docs/fabrica/IMAGENS_AUSENTES_NO_GITHUB.md).

## PAUSA DAS EXTRAÇÕES (02/12, ordem do Matheus) — retomar só quando ele mandar
- Motivo: usar os créditos restantes para modificar a plataforma. Retomar quando o limite semanal acabar/renovar.
- Sessões interrompidas: ENEM session_01LaGmkVhw7a92QjBJLWTECn, FUVEST session_01LaGmkVZsSEuuYBJPCNc9iS, públicas session_01LaGmkSeDYPCTNziWtkTEPH, outras session_01LaGmkT3Wm2XzKnnR55u5Uz, AVISOS session_01LaGmkV5S9qAuebAXfLY5Fy. Prompts prontos em docs/fabrica/prompts/oficiais_*.txt. Rotina horária (trig_01Skbd3csx9JgvyS7uQDnKRP) desligada.
- Para retomar: mandar "retomar" a cada sessão (send_message). Depois dos oficiais, vêm os simulados (SAS, Poliedro, Bernoulli, Somos, Hexag), conforme docs/fabrica/PESQUISA_DRIVE_ANTIGO.md.
- (02/12) Confirmado: NENHUMA rotina/agendamento acorda sessões de extração. A rotina "MODO MADRUGADA" (trig_01Skbd3csx9JgvyS7uQDnKRP) está DESLIGADA (não dispara). Não há mensagens agendadas pendentes. Retomada: sexta-feira (renovação do limite semanal), só quando o Matheus mandar. A rotina diária "Avisos do banco MAPA" (trig_01GWapdxgP9h7xPbz5iTHyqg, 04:54 Recife) continua LIGADA — é outra coisa (avisos de alunos), aguardando decisão do Matheus se desliga.
