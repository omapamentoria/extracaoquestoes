# Auditoria de imagens do Banco (só relatório, nada foi alterado no banco)

Banco: `omapamentoria/Banco-de-questoes`, ramo `claude/busy-tesla-cibdm3`. Data: 2026-12-02.

## Como é o formato real
- Cada questão tem `tem_imagem` ("sim"/"nao") e `imagens` (lista de nomes de arquivo, ex.: `133_n1.webp`, `7647_19_8c49efe0_fig1.png`). O nome é o mesmo que está em `imagens/` no GitHub, sem pasta.
- No texto aparecem marcas `{{img:N}}` (imagem) e `{{fonte:N}}` (fonte do texto, NÃO é imagem).
- Esperado = os nomes da lista `imagens`. Comparado com `git ls-tree` do ramo (30.971 arquivos).

## Resultado geral
| Item | Quantidade |
|---|---|
| Questões no banco | 65.543 |
| Questões com imagem (`tem_imagem=sim`) | 22.630 |
| (a) Com imagem e NENHUM arquivo existente | **796** (1.118 nomes de arquivo distintos faltando) |
| (b) Com parte dos arquivos faltando | **0** |
| (c) Arquivos órfãos (nenhuma questão usa) | 3.665 (2.135 png de "contexto/fig/recorte" + 1.530 webp) |
| (d) `tem_imagem=nao` mas com marca `{{img}}` ou lista de imagens | **0** |
| (d2) `tem_imagem=sim` com lista `imagens` vazia | **0** |
| (e) Nomes com maiúscula, espaço ou caractere problemático | **0** (nem no repo, nem na lista). Sem nomes duplicados só por maiúscula/minúscula |

Extensões no repo: 28.567 `.webp` e 2.404 `.png` (todos minúsculos). A plataforma deve aceitar png também.

Nenhum dos 1.118 arquivos faltantes existe com outra extensão (ex.: .png no lugar de .webp), então não é troca de extensão: a imagem realmente não está no GitHub.

## (a) Questões que ficariam escondidas para sempre (796)
| Banca | Questões | Provas mais afetadas |
|---|---|---|
| ENEM | 652 | "1- Segundo dia.pdf" (53), "[PROVA DIA 2] QUARTO SAS 2023.pdf" (52), "1-Primeiro dia.pdf" (44), "enem 2024 - dia 2 - caderno azul" (41), "5-Primeiro dia.pdf" (33), "2 dia - berno 5.pdf" (32) |
| USS | 79 (100% das 79 com imagem) | 2019.1, 2019.2, 2020.1, 2020.1 2ED, 2021-2 |
| Unifesp | 55 (100% das 55 com imagem) | "Prova Teste" 2017, 2018, 2019 |
| UNICAMP | 10 | — |

As 5 piores bancas em número de questões sem imagem: **ENEM (652), USS (79), Unifesp (55), UNICAMP (10)**; as demais bancas (≈90) têm 0. Obs.: "Unifesp" e "UNIFESP" aparecem como duas bancas diferentes no campo `exam` (só a primeira tem o problema).

Todas as outras bancas com imagem (SSA, FPS, UERJ, FUVEST, etc.) estão 100% completas.

## (d) Marcas × lista (234 questões, informativo)
Em 234 questões o número de marcas `{{img:N}}` no texto é diferente do tamanho da lista `imagens`: FPS 110 e SSA 108 (marcas a menos que imagens, provavelmente imagens de apoio dentro de alternativas/figuras sem marca), UERJ 4, UFU 2, e 10 outras com 1 cada. Todas têm os arquivos existentes; só vale conferir se a plataforma coloca as imagens na posição certa. Lista: `_banco/auditoria_imagens/marcas_difere_da_lista.csv`.

## Recomendações (nenhuma aplicada)
1. As 796 questões do item (a) só devem aparecer na plataforma depois que as imagens forem recuperadas (re-extrair dos PDFs, principalmente ENEM, USS e Unifesp). Enquanto isso, o filtro "todas as imagens existem" as esconde, o que é o comportamento seguro. Alternativa: tratá-las como pendentes de reextração, sem trocar `tem_imagem`.
2. Não há correção óbvia de `tem_imagem` a fazer: o campo está coerente com `imagens` em todas as questões.
3. Órfãos (3.665) não atrapalham; basta não copiá-los para o Storage ou copiar tudo sem problema (nomes seguros).

## Arquivos (pasta `_banco/auditoria_imagens/`)
- `a_sem_nenhum_arquivo.csv` — 796 ids (id, banca, prova, n_imagens, n_faltando, n_marcas)
- `b_parcial.csv` — vazio
- `d_tem_imagem_inconsistente.csv` — vazio
- `marcas_difere_da_lista.csv` — 234 ids
- `orfaos.csv` — 3.665 arquivos
- `por_banca.csv` — contagens por banca; `por_prova_problema.csv` — provas com falta
