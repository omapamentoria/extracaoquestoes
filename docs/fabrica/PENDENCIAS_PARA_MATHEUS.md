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
