# Fila de bancas do banco MAPA (autorização permanente do Matheus, 30/11/2026)

## Regra permanente
- Quando uma banca (instituição) fica **100% completa**, o Claude-coordenador **faz o merge** do PR dela no `Banco-de-questoes`, confere que o GitHub ficou certo e **abre a próxima banca da fila** no lugar dela (sessão nova), até acabar o banco.
- **Só vale para banca 100% completa.** Se não fechou 100%, **não** faz merge e **não** troca: pergunta ao Matheus no chat de coordenação e fica perguntando até resolver.
- Os PRs de avisos dos alunos (#15, #16, #17) **nunca** entram nessa regra (o Matheus decidiu deixar para depois).
- O SSA UPE (#44) o Matheus resolve sozinho.
- O Matheus quer manter o chat de coordenação aberto para perguntar o que quiser, quando quiser.

## O que é "100% completa" (o coordenador confere no banco, não só no resumo da sessão)
1. A sessão disse "pronta" (todas as provas objetivas resolvíveis da banca completas; discursivas/Prova II/redação ficam fora por decisão do Matheus).
2. No ramo do PR: cada prova com todas as questões (ordem 1..N sem repetir nem faltar; repetição só em língua estrangeira com `idioma` inglês/espanhol), `prova_completa` no padrão `EXAME ANO edição - dia N`, todas com classificação, gabarito válido (A–E ou `anulada`), **nenhum id repetido no banco**.
3. **Nenhuma decisão em aberto** (ex.: gabarito com duas letras, prova que ficou 59/60, gabarito de fonte não oficial a confirmar) e nenhuma questão fora "por incerteza" sem explicação.
4. O PR junta com o banco atual (se der conflito, junta por id com `ferramentas_nuvem/enem/junta_json.py`; conflito real = pergunta ao Matheus).
Se qualquer item falhar: **não é 100%** → perguntar ao Matheus.

## Como abrir a próxima banca
Sessão nova (tag "BANCO DE QUESTÕES", título `BANCO DE QUESTÕES · <banca>`), com o mesmo roteiro das anteriores (FAMERP/UEA/Unesp/Einstein/SSA UPE são o modelo), **parte e faixa de ids próprias, sem repetir**. No máximo 8 sessões de banca ao mesmo tempo.
Próximo livre (atualizar a cada sessão aberta): **PARTE=64, ID_BASE=690000**; cada banca recebe uma parte e 20.000 ids (banca grande: duas partes e 40.000 ids). Já usados: partes 38–59 (FAMEMA 56, FCM-MG 57, UNIMES 58, UNISA 59); antes: 38–55 (FAMERP 38, UEA 39, Unesp 40, Unifesp 41, UNICAMP 42, Einstein 43, Santa Casa 44, Santa Marcelina 45, São Camilo 46, SSA UPE 47, FACISB 48, FMJ 49, Fameca 50, Humanitas 51, FMABC 52, PUC-SP 53, PUC-Campinas 54, UECE 55).

## Sessões em andamento — atualizado em 30/11 20h35
Rodando: UNISA (59/610000), UNIMES (58/590000), Fameca (50), Humanitas (51, PR #48 aberto, sessão ainda conferindo), PUC-SP (53), PUC-Campinas (54), UECE (55), FAMEMA (56/550000), FCM-MG (57/570000).
**FMJ (#46):** publicada por decisão do Matheus (30/11) SEM a prova de 2015 (86 questões; falta o gabarito oficial da versão certa do caderno ou o caderno da Versão 2). Pendência aberta: 2015.
**Fora da regra automática:** SSA UPE (#44), avisos (#15, #16, #17).

## Já no banco: ENEM 2000–2025 (com pendências do ENEM abaixo), FAMERP, UEA, Unesp, Unifesp, UNICAMP, Einstein, Santa Casa, São Camilo, Santa Marcelina, FMABC (#45, merge 30/11 pelo coordenador; fica de fora 'ABC Vunesp início.pdf', sem ano e sem gabarito), FACISB (#47, merge 30/11 pelo coordenador), FMJ (#46, merge 30/11 sem a prova de 2015, a pedido do Matheus), Humanitas (#48, merge 30/11 sem a prova de 2019: falta gabarito oficial confiável; pendência aberta).

## Fila (na ordem; PDFs no catálogo entre parênteses)
**A. Medicina/saúde:** USCS (42) · Sírio-Libanês (15) · Moinhos de Vento (9) · UNIFIMES (58) · Beneficência Portuguesa (5) · UNIP Medicina (6) · FEMA (10) · FAMINAS (6) · FASEH (9) · UNIFUNEC (19) · UNILUS (16) · UNICID (12) · UNIFACEF (9) · UNICEUB (10) · UNIFAE (3).
**B. Públicas grandes (só provas verdes primeiro):** FUVEST (70) · UFJF (60) · UFU (149) · UNEMAT (59) · UEL (150) · UFRGS (174) · UERJ (104) · UFG (12) · UFAM (22) · UFPEL (22) · UFMS (19) · UFGD (9) · UFLA (16) · UFSM (14) · UFT (16) · UNIOESTE (28) · UNIMONTES (16) · UEMG (47) · UEMA (12) · UEG (15) · UEMS (7) · UERR (10) · UESB (11) · UNEB (10) · URCA (28) · UNITINS (18) · UFAL/UNIFAL (4) · UNIFEV (7) · UNIVAS (6) · UNICERRADO (20) · UNISUL (18) · UNITAU (1).
**C. Privadas e outras:** PUC-RS (170) · PUC-MG (30) · PUC-PR (31) · PUC-RJ (30) · PUC-GO (8) · Anhembi Morumbi (32) · Insper (13) · Clarentiano (14) · UNAERP (9) · Casper (2) · Barro Branco (3) · ESPCEX (4) · UNIVESP (4) · UNP (3) · UNIUBE (9) · Faculdade Bela Vista (4) · FAI (4) · UNIFADRA (10) · Regional/São Judas (6) · UNIVAG (4) · Coletânea de redações (fora).
**D. Pendências do ENEM:** PPL 2019, 2021 e 2022; espanhol do ENEM 2020 digital (questões 1–5 do dia 1 sem a outra língua e sem `idioma`); 2010 regular (gabarito oficial).
**E. Por último (vermelhas):** gabarito de somatória (UEM 207, UFSC 121, UEPG 43), certo/errado (UnB 30), UFPR sem gabarito (144), escaneadas e sem gabarito, e todas as discursivas.

## Decisões do Matheus (30/11)
- Gabarito com duas letras aceitas / duvidoso: publicar como `anulada`, com nota_revisao explicando (PUC-SP verão 2018 Q68 e Q69). (Santa Marcelina 2016.1 Q26 ficou D por escolha dele.)
- PUC-SP: só 2014–2027 agora; as provas mais antigas viram bloco separado depois.
- Banca com prova faltando por falta de gabarito (FMJ 2015, Humanitas 2019): pode publicar sem a prova; a pendência fica registrada.
- Plano: Supabase Pro só quando chegar perto de 1 GB; cancelar o plano do Lovable antes do dia 16/12; a cópia das 8.463 imagens que faltam no Supabase deve ser pedida ao Lovable ANTES de cancelar.

## Andamento (01/12, ~02h30 UTC)
- No banco (merge pelo coordenador): FMABC, FACISB, FMJ (sem 2015), Humanitas (sem 2019), Fameca (13 provas), UNIMES (sem 2020), FCM-MG (15 provas), UNISA (9 provas), SSA UPE #44.
- Abertas: Sírio-Libanês (parte 61/630000), Moinhos de Vento (62/650000), Beneficência Portuguesa (63/670000). Próximo livre: PARTE=64, ID_BASE=690000. SSA UPE bloco 2 usa PARTE=60 e ids 370945+.
- Aguardando o Matheus: FAMEMA #54 (publicar sem 2016–2020, escaneadas?); UECE #49 (aguardando resposta do Claude da plataforma sobre idioma 'francês'); blocos antigos da UECE em andamento.
- Regra: `nota_revisao` é NÚMERO; explicações de gabarito vão em arquivos laterais final/notas_gabarito_<banca>.json.

## Modo madrugada (autorizado pelo Matheus em 01/12)
- Manter 8 sessões de banca trabalhando ao mesmo tempo; sessão que fica esperando o Matheus não segura a fila.
- Banca 100% nas provas resolvíveis: merge direto. Prova que não dá para completar (gabarito, figura, escaneada, francês) fica FORA e vai para `docs/fabrica/PENDENCIAS_PARA_MATHEUS.md` (numerada, com pergunta e recomendação). Nunca publicar o incerto.
- Resumo do que foi feito: `docs/fabrica/RESUMO_MADRUGADA.md`.
- FPS: PARTE=140, ID_BASE=2150000 (feita, PR #138).
- Próximo livre: PARTE=137, ID_BASE=2090000 (FPS 136/2070000; oficiais drive antigo: ENEM 132/1990000, FUVEST 133/2010000, públicas 134/2030000, outras 135/2050000; USCS 130/1950000, UNIFAE 131/1970000; PUC-RS 117, UNIUBE 118, UNIFADRA 119, pequenas 120+ em 1810000–1949999; Insper 114, Claretiano 115, UNAERP 116, Anhembi 113; PUC-PR 110 ficou livre, sem publicar, parser de layout necessário, PUC-GO 112, PUC-RJ 111, PUC-PR 110, PUC-MG 109, UNIFAL 108, UNISUL 107, UNICERRADO 106 (feita, PR #100), UNIVAS 105, UNIFEV 104, UERR 103, UEG 97, UESB 98, UNEB 99, URCA 100, UNITINS 101, UEMS 102) (UNIMONTES 94, UEMG 95, UEMA 96; prompts em docs/fabrica/prompts/) (UFSM 91, UFT 92, UNIOESTE 93; UFLA mesclada) (UFMS 88, UFGD 89, UFLA 90; UFG 85, UFAM 86, UFPEL 87; UFRGS 81-82, UERJ 83-84; UEL 79-80; UNEMAT 78; FUVEST 74, UFJF 75, UFU 76-77; UNICEUB 73, UNIFIMES 64, UNIP 65, FEMA 66; UNICEUB 73; UNICID 71, UNIFACEF 72; UNIFIMES 64, UNIP 65, FEMA 66, FAMINAS 67, FASEH 68, UNIFUNEC 69, UNILUS 70).

## Regra de retomada (Matheus, 01/12)
- Banca publicada SEM todas as provas = "PUBLICADA PARCIAL". Cada item em PENDENCIAS_PARA_MATHEUS.md traz: banca, quais provas entraram, quais ficaram fora, motivo, PR, e o ID da sessão da banca.
- Nunca arquivar a sessão da banca: ela fica ociosa, para o coordenador retomá-la (send_message) quando o Matheus responder ("busque a prova X"). Sessão arquivada: desarquivar (unarchive_session).
