# FPS — relatório final do mutirão (20/12/2026)

## Onde estamos
- **33 provas FPS completas** no banco (ordem inteira 1..N, gabarito só do quadro oficial do próprio PDF, textos-base ligados, classificação até subassunto), incluindo a **Medicina 2018.2 dia 1 (P13621, PR #206, parte 1419)** — total 34 com ela mesclada.
- Provas completas por grupo:
  - **Medicina:** 2016.1 d1/d2, 2017.1 d1/d2, 2018.1 d1/d2, 2018.2 d2, 2019.1 d1/d2, 2019.2 d1/d2, 2020.1 d1/d2, 2022.2 d1/d2, 2023.1 d1/d2, 2024.1 d1/d2, 2024.2 d1/d2, 2025.1 d1/d2.
  - **Odontologia:** 2020.1 d1/d2.
  - **Outros Cursos (Grupo I):** 2016.1, 2017.1, 2018.1, 2018.2, 2019.1, 2019.2, 2020.1 (59 questões cada, com Inglês e Espanhol 17–21 separados) e 2022.2 (50 questões, sem Espanhol).

## PRs desta sessão (Banco-de-questoes)
| PR | Conteúdo | Parte |
|---|---|---|
| #202 | Outros Cursos 2016.1 e 2017.1 | 1416 |
| #203 | Outros Cursos 2018.1 e 2019.1 | 1417 |
| #204 | Outros Cursos 2019.2, 2020.1 e 2022.2 | 1418 |
| #206 | Medicina 2018.2 dia 1 (52 questões; texto-base inglês, Q18 recortada) | 1419 |
| #205 | Só texto: 128 caracteres quebrados (fonte Symbol/Wingdings) trocados por Unicode em 11 registros antigos | — |

Nenhum PR tirou questão da publicação nem mudou gabarito.

## Caracteres quebrados
Varredura em todos os registros FPS do banco por `(cid:`, U+0000, U+E000–U+F8FF, U+FFFD e `PENDENTE`: só restavam 12 registros antigos (partes 05), todos por códigos da fonte Symbol/Wingdings. Trocados no #205 (α, θ, Δ, π, μ, Ω, √, →, ×, ·, °, − e colchetes grandes). **Ficaram** os códigos U+F0F3 dos ids 8054, 8055 e 8064 (provável seta de reação; precisa olhar a página). Esses registros antigos são "páginas inteiras misturadas" (vários enunciados num só) e valem uma revisão própria.

## Auditoria de palavras perdidas
`audita_perdidas.py` rodada nas 22 provas antigas de Medicina/Odontologia. O `conserta_perdidas.py` propôs 8 inserções e **todas estavam erradas** (ex.: "solução o saturada", "Os Após"); nenhuma foi aplicada. As linhas restantes da auditoria são falsos positivos da ordem das colunas do `pdftotext`. Conclusão: a ferramenta serve para apontar candidatos, **nunca** para corrigir sozinha; as palavras perdidas reais foram achadas lendo a imagem das páginas em cada PR. (A ferramenta agora também aceita ids -ING/-ESP.)

## Defeitos recorrentes achados (útil para outras bancas)
1. Fórmulas, unidades, constantes e expoentes sumidos ou soltos em Matemática/Física/Química — o pipeline **não avisa**; só a leitura da imagem acha.
2. Tabelas com letras duplicadas ("NNúúmmeerroo", "2200" = 20).
3. Alternativas que são imagens soltas (estruturas, vidrarias, gráficos, quadros) — recortar uma a uma.
4. Faixas de cabeçalho ("INGLÊS", "Questões de 21 a 42", logo FPS) entrando como texto-base ou imagem da questão.
5. Textos-base ligados só à 1ª questão da faixa, e questões de Física/Química/Biologia classificadas como Matemática pela classificação automática (corrigido à mão em `classif_outros.py`).
6. Registros antigos casados errado: usar `_casa` / `_nao_casa` (nunca casar alternativas em outra ordem).

## Observações para o Matheus
- **2016.1 Q44 (iodo-131, 32 dias, 10 mg):** o gabarito oficial é A = 0,75 mg; o cálculo dá 0,625 mg (não está nas alternativas). Mantido o oficial.
- **2017.1 Q32 (Δ):** o símbolo Δ não aparece desenhado no PDF (só um espaço); foi escrito ΔE_p porque o enunciado diz "a variação da energia potencial".
- **2022.2 Grupo I:** a edição tem 50 questões e não tem Espanhol.
- **2019.2 Q8:** as alternativas C e E são idênticas também na prova impressa (gabarito B, sem efeito).
- **2020.1 Q39 (Física):** o pipeline listou "sem gabarito" nos pendentes, mas o gabarito C está registrado e confere com o quadro oficial.

## Pendente
- Conferir com o Matheus as fotos sem legenda da P13621: Q44 (cinema) e Q37 (cidade em ruínas, retirada).
- U+F0F3 dos ids 8054/8055/8064.
- Edições FPS que não estão no catálogo atual (ex.: 2017.2, 2021, 2023.2, 2025.2) — não há PDF no pacote.

## Ferramentas (pasta `ferramentas_nuvem/fabrica/mutirao_fps/`)
`conferidas_lista34..41.py` (correções por prova), `classif_outros.py` (classificação à mão), `05_textos_ingles.py` (LIGA, STRIPIMG, DROPTB, NOVOS), `figuras/` (recortes), `audita_perdidas.py`. Roteiro: ver `docs/fabrica/FPS_MUTIRAO_ESTADO.md`.
