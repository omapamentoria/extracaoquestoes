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

## Atualização (19/12, fim da sessão 2)
- PRs abertos/mesclados nesta sessão: #193 (2018.1 d1 + textos-base), #194 (2024.1 d1, 2019.1 d2), #195 (2023.1 d2, 2020.1 d1/d2), #196 (2017.1 d2, 2018.1 d2), #197 (2022.2 d2 + Q32 de 2018.2 d2). **Completas hoje (Medicina):** 2016.1 d1/d2, 2017.1 d1/d2, 2018.1 d1/d2, 2018.2 d2, 2019.1 d2, 2019.2 d2, 2020.1 d1/d2, 2022.2 d2, 2023.1 d1/d2, 2024.1 d1; Outros Cursos 2018.2.
- **Faltam (Medicina):** 2019.1 d1 (P13627), 2019.2 d1 (P13633: ~14 pendentes), 2022.2 d1 (P13649), 2024.1 d2 (P13659: ~15), 2024.2 d1/d2 (P13661/63), 2025.1 d1/d2 (P13665/67), 2017.2/2025... ver `_banco/pendentes/fps/`. **Odontologia 2020.1** (P13643/45), **Grupo I / Outros Cursos** (P13601/07/13/21/25/31/37/47) e 2019.1 Outros (P13625).
- **Roteiro por prova (funciona):** (1) branch novo no clone do banco a partir da base ATUAL (`git fetch --depth=50` + `git checkout -B x origin/claude/busy-tesla-cibdm3`); (2) `PARTE=14NN bash roda_tudo.sh PIDs` (2–3 provas); (3) `ver.py` dos pendentes + ler página (pdftoppm -r 90) de TODAS as questões de Matemática/Física/Química (fórmulas somem sem alerta); (4) escrever `conferidas_listaN.py` (helper `raw()` para prontas) e rodar `LISTA=... 02_conferidas.py` UMA vez (os pendentes têm que existir em `_banco/pendentes/fps/`, e eles somem se rodar outra prova: refazer o roda_tudo da prova antes); (5) `05_textos_ingles.py` (NOVOS/LIGA/REPL) para textos-base; (6) `nao_casa_auto.py` e `06_classif.py` (tabela de classificação à mão por prova); (7) conferir `lista`: statements, ids únicos, caracteres \x00/(cid:; (8) commit, push, PR; PR só depois de o anterior mesclar (parte 140 é 1 linha: PRs simultâneos dão conflito).
- Quadro/gráfico/estrutura como alternativas: recortar com `figs.corta` + `{{imgx:N}}` (ver conferidas_lista11.py, Q14/Q36).

## Atualização (19/12, sessão 3)
- **PR #198** (partes 1407–1409): Medicina **2019.2 d1** (P13633), **2024.1 d2** (P13659), **2022.2 d1** (P13649) completas. Listas de conferência 13–17 (cada uma roda UMA vez com `LISTA=`; `conferidas_lista16/17` usam `raw()` que não precisa de pendente).
- Novidades do kit: `05_textos_ingles.py` agora tem `MOVE` (tira um texto-base de uma questão e prende a outra), pula provas não preparadas, e `P13633` em NOVOS/LIGA; `06_classif.py` ganhou tabelas P8–P10.
- **Prontas também têm defeito**: ao conferir uma prova, listar TODAS as questões (statement + alternativas) e comparar com a página: apareceram raízes sem radical (2022.2 d1 Q7/Q8), setas de reação trocadas de lugar (2024.1 d2 Q30/Q39), tirinha/mapa faltando (2022.2 d1 Q19/Q35), cabeçalho de seção e imagem de faixa dentro do enunciado (Q11, Q35). `full()`/`raw()` funcionam também em prontas.
- Recortes de alternativas em figura: achar caixas com `pdfplumber` (`page.rects`) ou vãos em branco; cortar com `figs.corta` e usar `alts=["{{imgx:N}}"...]`, `extra=[png...]`.
- Repositório do banco clonado em `/home/user/banco-de-questoes` (add_repo + clone raso); PDFs: ramo `fps-pdfs` está no **Banco-de-questoes** (não no extracaoquestoes), clone em `/home/user/fps_pdfs_clone/repo`.
- **Faltam:** 2019.1 d1 (P13627), 2024.2 d1/d2 (P13661/63), 2025.1 d1/d2 (P13665/67), Odontologia 2020.1 (P13643/45), Grupo I (P13601/07/13/21/25/31/37/47/49) e 2019.1 Outros (P13625); depois os caracteres quebrados. Próxima parte livre: 1410.

## Atualização (19/12, sessão 3 — parte 2)
- **PR #199** (mesclado): 2019.1 d1, 2024.2 d1/d2 (partes 1410–1412). **PR aberto "2025.1 d1/d2"** (partes 1413–1414).
- **Divisão de colunas** (`divide_colunas_fps.py`): a regra automática erra. `NAO_DIVIDE`/`FORCA_DIVIDE` por prova: P13661 (não dividir 5,7,10,11,12,18,19,20; dividir 14), P13663 (não dividir 3,4,12,14), P13665/P13667 (nunca dividir). Depois de mudar: `00_prepara_pdfs.sh`, apagar `_banco/questoes/FPS/<ano>/<PID>`, rodar `roda_lote.py --lote fps --reextrai <PID>` (com ID_BASE/PARTE/NAO_CASA_ENTRE_PROVAS/ID_FAIXA exportados), refazer `git checkout -- final; git clean -fd final` no clone do banco e só então `roda_tudo.sh`. **Conferir as próximas provas olhando as páginas** (miniaturas) antes de aceitar a divisão.
- **Palavras perdidas** (a, o, e, é…) em páginas divididas: `audita_perdidas.py <banco> <PID> <pdf>` mostra; `conserta_perdidas.py` reinsere (candidato único). Depois do roda_tudo. Falsos positivos: números e quebras de URL.
- Questões já mescladas em provas de duas colunas (2024.1 d1/d2, 2023.1, 2022.2 d2, 2020.1, 2019.1 d2, 2019.2 d1/d2, 2018.x, 2017.x, 2016.x) **ainda não foram auditadas** com `audita_perdidas.py`.
- `casa` duplicada: se `repetidas` apontar uma questão, fixe com `_casa` (ex.: P13665-Q029 → 8167). Matches com registro antigo de OUTRA questão: `_nao_casa`.
- **Faltam:** Odontologia 2020.1 (P13643/45), Grupo I / Outros Cursos (P13601/07/13/21/25/31/37/47/49), 2019.1 Outros (P13625); depois caracteres quebrados e auditoria de palavras perdidas nas provas antigas. Próxima parte livre: 1415.

## Atualização (19/12, sessão 3 — parte 3)
- **PR #200 mesclado** (2025.1 d1/d2, partes 1413–1414). **PR #201 aberto** (Odontologia 2020.1 d1/d2, parte 1415; todas as páginas dessas duas provas são de UMA coluna: NAO_DIVIDE no `divide_colunas_fps.py`).
- Listas 32–33 (P13643/P13645). Próxima parte livre: **1416**.
- **Faltam:** Grupo I / Outros Cursos (P13601/07/13/21/25/31/37/47/49) e 2019.1 Outros (P13625); depois caracteres quebrados e auditoria de palavras perdidas (`audita_perdidas.py`) nas provas antigas de duas colunas.

## Atualização (20/12, sessão 4)
- **Mesclados:** #202 (Outros 2016.1, 2017.1; parte 1416), #203 (2018.1, 2019.1; 1417), #204 (2019.2, 2020.1, 2022.2; 1418). **Aberto:** #205 (só texto: 128 caracteres Symbol/Wingdings → Unicode em 11 registros antigos; sobram U+F0F3 nos ids 8054/8055/8064).
- Grupo I / Outros Cursos: 9 provas completas (2022.2 tem 50 questões, sem Espanhol). Listas 34–40; `classif_outros.py` (classificação à mão por prova); `05_textos_ingles.py` ganhou STRIPIMG, DROPTB e LIGA para Outros.
- **P13621 feita (PR #206, parte 1419).** Notas antigas: o pipeline não liga o TEXT 1 (inglês, Q1–9) — texto lido do PDF em `textos/P13621_T0.md` (NOVOS no 05). Pendentes: Q10,18,20,21,25,29,36,44,46,49. Parte 1419 (branch `claude/fps-med2018-2-1419` no clone).
- Auditoria de palavras perdidas nas 22 provas antigas: `conserta_perdidas.py` propôs 8 inserções, todas erradas (não aplicadas); avisos restantes = falsos positivos. Não use a ferramenta sem revisar cada troca.
- Lições: `roda_tudo.sh` na 1ª vez de uma prova só extrai (01_prepara não tem _orig): rode DUAS vezes. Registros antigos casados precisam de `_casa` (id) quando o texto-base muda a semelhança. Faixas de cabeçalho ("Questões de 21 a 42", "INGLÊS") viram imagem/texto-base: use STRIPIMG/DROPTB. Subagentes funcionam bem para ler páginas e escrever `conferidas_listaN.py` (eu rodo o pipeline).
- Relatório final: `docs/fabrica/FPS_RELATORIO_FINAL.md`.

## Atualização (21/12/2026, sessão 5 — provas do SITE da FPS)
- PDFs oficiais baixados de fps.edu.br (lista em `FPS_SITE_PDFS.md`) para `DRIVE NOVO/FPS/<ed>/` (fora do git). Catálogo das novas: `ferramentas_nuvem/fabrica/mutirao_fps/00_catalogo_novas.py` (P13701–P13718, Tipo 1 de cada prova).
- **PR #207 (mesclado):** 2026.1 Medicina d1/d2 + Grupo 1 d2 (parte 1420). 63 soltas antigas reaproveitadas (mesmo id); 1 gabarito corrigido (id 7661 B→D; `final/comentarios_a_refazer_2026-12_fps_1420.json`). **#209 (mesclado):** 2026.2 (parte 1480; Medicina d2 Q33 anulada pelo gabarito final alterado). **#210:** 2027.1 (parte 1481).
- **Partes 1421–1465 já estão ocupadas por outras sessões** (confira `git ls-tree` da base antes de escolher PARTE). Próxima parte livre FPS: 1482.
- 2024.2: gabaritos publicados de Medicina d1 (54) e d2 (40) conferidos contra o DEFINITIVO Tipo 1 (R_GABARITO-2024-1-DIA… e GABARITO-2024-2-DIA…): 0 divergências. Páginas 2025.1/2024.1 do site só têm editais: nada a conferir.
- Lições novas: (1) cadernos com Redação/Questões Discursivas na frente: a lista numerada dos textos vira "questões" no extrator → cortar o PDF só nas páginas objetivas e pôr em `_norm/<PID>.pdf` (pdfseparate + pdfunite). (2) Textos-base em caixa (ex.: Text 9 da 2026.2 d1) podem sumir inteiros e a charge ir parar na questão vizinha: `05_textos_ingles.py` ganhou `UNLINK`, `IMGMOVE` e DROPTB/LIGA por prova; `textos/P13707_T9.md`. (3) `nao_casa_auto.py` dá falso positivo quando muda só o símbolo (⁰₀γ vs <sup>): conferir antes de aceitar. (4) Expoentes (10²) saem como "102": rodar `chk` (padrões `×10N`, `m2`, letras matemáticas em negrito) em todas as provas. (5) `classif_novas.py` (ajustes à mão da classificação das provas 2026+; chamado pelo 06_classif.py).
- Listas de conferência: `conferidas_lista42.py` (2026.1), `43` (2026.2), `44` (2027.1).
