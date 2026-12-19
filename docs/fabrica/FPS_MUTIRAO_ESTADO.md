# FPS — estado do mutirão (19/12/2026) e como continuar numa sessão nova

**Feito:** PR #138 (parte 140: 1.340 questões, 5 provas completas) e #191 (parte 1401: Medicina 2023.1 d1 e 2019.2 d2 completas). Completas hoje: Medicina 2016.1 d1/d2, 2017.1 d1, 2018.2 d2, 2019.2 d2, 2023.1 d1; Outros Cursos 2018.2.
**Faltam:** 27 provas (lista e motivos em `_banco/pendentes/fps/`, relatório `_banco/fabrica/fps/relatorio.md`).

## Kit (`ferramentas_nuvem/fabrica/mutirao_fps/`)
- PDFs: clone do ramo `fps-pdfs` (repo privado) em `/home/user/fps_pdfs_clone/repo`; `ln -s .../fps_pdfs "DRIVE NOVO/FPS"` na raiz do extracaoquestoes; `ln -sfn /home/user/extracaoquestoes /root/mnt/BM`; `pip install opencv-python-headless scikit-learn pdfplumber`.
- `roda_tudo.sh [PIDs]`: prepara (01_prepara.py), zera o clone do banco (final/ e imagens) e roda `roda_lote.py --lote fps`. Edite PARTE/ID_BASE (ID_FAIXA=1 faz pular ids usados). Rode SÓ os PIDs da prova em trabalho (rodar todas recria duplicatas). Antes: `git fetch` da base e `git checkout -B <ramo> origin/claude/busy-tesla-cibdm3` no clone do banco.
- `ver.py saida.png 13615-Q010 ...`: monta imagem com os recortes + imprime texto extraído. `figs.py`: `corta()` e `uniao()` recortam figura da página do PDF original. `03_imagens.py`: corta sobra de imagens extraídas.
- Correções: `conferidas_lista.py` (lote 1, refaz do zero com `02_conferidas.py`) e `conferidas_lista2.py` (acrescenta: `LISTA=conferidas_lista2.py python3 02_conferidas.py`; cuidado: não repetir entradas já gravadas em `correcoes/fps.json`). Funções: `ok()`, `subs()`, `ed()`, `full()` (com `extra=[png]` e `{{imgx:1}}`), `_casa`, `_nao_casa`.

## Lições
1. Tipos A/B/C: registro antigo parecido (sim 0.88–0.97) costuma ser de OUTRO tipo (alternativas em outra ordem): usar `_nao_casa`, nunca casar (corrompe gabarito).
2. Charges/tirinhas e figuras no PDF muitas vezes ficam sem `{{img}}` (imagem existe na página): recortar com `figs.corta`.
3. 2018.1 d1 (P13615): os TEXTOS em inglês (Text 1–3, Q1–10) estão na capa/pág. 2 e NÃO entraram como texto-base (Q1–6, Q8–10 sem texto!); Q19/Q20 (estruturas químicas) e Q31 (quadro) precisam de recorte por alternativa. Resolver o texto-base antes de publicar. Outras provas com capa "grudada" podem ter o mesmo defeito (conferir Q1 de cada uma).
4. 2024.1 d1 (P13657): Q11/Q15 com enunciado e alternativas misturados (colunas), tirinha Q26 sem imagem; texto de Q11 pede reescrita completa.
5. Dia 1/2 numerado pela ordem das datas (2018.1, 2018.2, 2019.2, 2020.1): aguarda confirmação do Matheus.

## Atualização (19/12, sessão 2 do mutirão)
- PR #193 (parte 1402): Medicina 2018.1 d1 completa (52/52) + textos-base ligados a toda a faixa em 2016.1 d1, 2017.1 d1, Medicina 2018.2 d2 e Outros Cursos 2018.2.
- Novos: `05_textos_ingles.py` (roda após o 01_prepara; NOVOS = texto lido na imagem em `textos/<PID>_T0.md`; LIGA = estende texto-base existente a uma faixa), `06_classif.py <banco>` (classificação à mão; rodar após o roda_tudo), `conferidas_lista3.py`.
- **NÃO rode `02_conferidas.py` com a lista 1** (refaz `correcoes/fps.json` do zero e precisa dos pendentes antigos): só `LISTA=conferidas_listaN.py`, com os pendentes da prova no `_banco/pendentes/fps/`.
- Rode `roda_tudo.sh` com poucas provas por vez (com 5 provas misturadas, a Outros 2018.2 deu falso erro); sempre `git checkout`/`clean` de `final` já está no script.
- `espacos.py` não insere mais espaço dentro de URL.
- Falta o mesmo conserto (texto-base só na 1ª questão da faixa) nas demais provas publicadas: conferir 2016.1 d2, 2019.2 d2, 2023.1 d1.
- PR #194 (parte 1403): Medicina 2024.1 d1 (54/54) e 2019.1 d2 (34/34) completas; classificação à mão em `06_classif.py` (tabela por prova). Listas de conferência novas: `conferidas_lista4.py` (2024.1 d1), `5` e `6` (2019.1 d2) — rodar com `LISTA=...` só uma vez cada (os `subs` não são idempotentes); precisam dos pendentes da prova em `_banco/pendentes/fps/` (git checkout deles se sumirem).
- Antes de cada PR: `git checkout -B ramo origin/claude/busy-tesla-cibdm3` no clone do banco, rodar o `roda_tudo.sh` (ids novos pulam os já usados, mas **só vê o que está na base atual** — se outro PR FPS foi mesclado, refaça o run no ramo novo).
- PR #195 (parte 1404): Medicina 2023.1 d2, 2020.1 d1 e d2 completas. Novos: `nao_casa_auto.py <banco> PIDs` (rode depois de uma rodada: marca `_nao_casa` os registros antigos com alternativas em outra ordem, evita "corrigir" gabarito certo), `conferidas_lista7.py` e `8`.
- **Defeito que o pipeline NÃO sinaliza** nas "prontas": fórmulas desenhadas somem (frases com ",", "é de resposta", "⁄"). Em Matemática/Física/Química conferir TODAS as questões contra a página (imagem), não só as pendentes. Texto-base em inglês Q1–8 também some (2020.1 d1).
- Pendências restantes (estimativa de pendentes): 2020.1 odontologia d1/d2 (P13643/45), 2017.1 d2 (P13611: 9), 2018.1 d2 (P13617: 11), 2022.2 d2 (P13651: 11), 2019.2 d1 (P13633: 14), 2024.1 d2 (P13659: 15), 2024.2 d1/d2, 2025.1 d1/d2, Grupo I (P13601/07/13/21/25/27/31/37/47/49).
