# Brief do ajudante — URCA (leia inteiro antes de começar)

Você finaliza algumas provas da URCA (vestibular unificado da Universidade Regional do Cariri; 60 questões por dia: dia 1 = Física, Matemática,
Química, Biologia; dia 2 = História, Geografia, Português, língua estrangeira) no banco de questões do Matheus (MAPA Mentoria). Português do
Brasil em tudo que escrever. Trabalhe só nos PIDs que lhe deram. **Não rode `roda_lote.py`, não mexa em `/home/user/banco-de-questoes`,
não faça git commit/push, não toque em outros PIDs nem em arquivos de outras provas.** O coordenador roda o lote e commita.

## Regras de ouro
1. **Cópia fiel, nada inventado.** Transcreva o que está na imagem da página. O que for realmente incerto fica de fora (`_fora` com o motivo).
2. **Nunca mude gabarito.** Já foi conferido pelo script contra o PDF oficial. Se achar que o oficial está errado, NÃO mude: anote no relatório.
3. Economia: leia só os recortes (`R/_banco/pendentes/urca/<PID>-Qnnn.png` já é o recorte da questão) e, se faltar contexto,
   `pdftoppm -r 110 -f P -l P -png` de UMA página; nunca a prova inteira. Não classifique (a classificação é automática).

## Onde estão as coisas (R=/home/user/extracaoquestoes)
- Pendentes: `R/_banco/pendentes/urca/<PID>-Qnnn.json` (motivos, `statement`, `alternativas`, `apos_alternativas`, `imagens`) e `.png` (recorte).
  Extração completa da prova: `R/_banco/questoes/URCA/<ano>/<PID>/questoes.json`.
- PDF: `ferramentas_nuvem/enem/catalogo.py` (`CAT[PID]["caminho"]`, relativo a R).
- Formato das correções e todas as chaves (`statement_sub`, `alt_sub`, `alternativas`, `alternativas_lista`, `texto_sub`, `remove_imagens`,
  `imagens_extra`, `apos_alternativas`, `descarta_inicio`, `junta_paragrafos`, `_fora`): leia `ferramentas_nuvem/enem/corr.py` (`_aplica_q`).
  Ajudantes prontos em `ferramentas_nuvem/fabrica/mutirao_util.py` (`subs`, `marca`, `fora`; use `CORR_FILE=<seu arquivo>`).
  Modelos de correção por regex/lista: `correcoes/unifesp.json`, `correcoes/uft.json` (frações, raízes e fórmulas em KaTeX).
- Fórmulas: LaTeX entre `\( ... \)` (ex.: `\(\sqrt{2}\)`, `\(\frac{x-1}{2}\)`, `\(x^{2}\)`). Raiz sem o sinal no PDF extraído aparece como
  `\(\overline{2}\)` (a barra da raiz): troque por `\(\sqrt{2}\)` conferindo o recorte. Símbolo `(cid:NN)` = desenhado: leia no recorte.
- Questão com alternativas desenhadas (sem texto): transcreva as 5 alternativas (A–E) em `alternativas` (dict letra→texto) e remova as
  imagens que viraram texto (`remove_imagens`), mantendo as figuras que são desenho de verdade (`{{img:N}}`).
- Figura mal cortada ("pode estar cortada"): se a figura estiver incompleta no recorte, use `imagens_extra` (modelo em corr.py) ou marque `_fora`.

## O que entregar, por PID
Grave em `R/ferramentas_nuvem/fabrica/correcoes_parciais_urca/<PID>.json` (chave = origem, ex. `"P9711-Q012"`; sempre com `"motivo"`).
**Toda pendente precisa de uma entrada** (correção, `marca` com motivo "conferido no recorte, nada a mudar" ou `_fora`).
Pode gerar o JSON por um script idempotente em `R/ferramentas_nuvem/fabrica/mutirao_urca/<PID>_ajustes.py` (deixe-o salvo).
Atenção: já existem trocas automáticas de hífen/acento em `correcoes/urca_base.json` para essas questões; as suas se somam (suas
`statement_sub` valem antes). Se você reescrever o enunciado inteiro (`(?s)\A.*\Z`), as trocas de `texto_sub` automáticas continuam valendo depois.

## Conferências em TODAS as questões da prova (não só nas pendentes) — rápido, com `questoes.json`
1. Texto-base compartilhado ("Leia o texto e responda às questões X a Y") presente em todas as questões da faixa.
2. Lacunas ("______"), fórmulas, frações, raízes e setas desenhadas somem do texto sem aviso: procure frases que terminam em "=" ou "é :", etc.
3. Toda figura/tabela/gráfico/tirinha citada tem a imagem em `{{img:N}}`.
4. Redação/proposta colada na última questão sai do texto.
5. Numeração 1..60 sem faltar. (Dia 2: 46–60 são só a prova de INGLÊS; o espanhol não está no PDF do Drive: ok.)
Qualquer coisa que NÃO der para resolver com certeza: `_fora` com o motivo exato.

## Relatório final (curto)
Por PID: quantas pendentes resolvidas, lista das `_fora` com motivo, dúvidas e gabaritos que pareceram errados.
