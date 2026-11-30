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

- **Lote 3, UEA (30/11):** PR #35 do `Banco-de-questoes` espera o Matheus (491 questões novas, ids 210000–210490, parte 39). 121 pendentes no mutirão (`_banco/pendentes/uea/mutirao/`); só depois dele as provas ganham `prova_completa*`. Prova vermelha: P7889 (UEA 2027, prova 002, 1 divergência de gabarito). Ficaram de fora as UEA com tipo diferente (SIS I/II/III, P7895–P7906) e as provas 003/004 de 2027. **UECE e UFJF ficam vermelhas hoje:** o gabarito vem em tabela de duas linhas (números em cima, letras embaixo), com vários "GABARITO 1, 2, 3…" por versão; o `gab_generico.py` ainda não lê isso (precisa de um leitor novo que escolha a versão pela prova).
- **Lote 2, FAMERP (30/11):** PR #34 do `Banco-de-questoes` espera o Matheus (216 questões novas, ids 200000–200215, parte 38; 439 antigas ganham só `origem_texto`). 145 pendentes no mutirão (`_banco/pendentes/famerp/mutirao/`). O Matheus aprovou (30/11) o nome sem cor, ex.: `FAMERP 2024 regular - dia 1` (`prova_completa_cor` vazio); o `publica.py` já gera assim, e a FAMERP só ganha esses campos depois do mutirão das pendentes (prova inteira). Regra de gabarito de fonte não oficial: gravada no `CLAUDE.md`. Próximas instituições do lote 2: Unifesp (8 verdes), Unesp (17), UNICAMP (9), Einstein (11), Santa Casa (10), Santa Marcelina (19), São Camilo (11), FACISB (12), FMJ (11), Fameca (12), Humanitas (15), FMABC (8), PUC-SP (24), PUC-Campinas (35).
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
