# Brief do ajudante — FCM-MG (leia inteiro antes de começar)

Você finaliza UMA ou mais provas da FCM-MG (vestibular de Medicina/Enfermagem/Odontologia de Belo Horizonte) no banco de questões
do Matheus (MAPA Mentoria). Português do Brasil em tudo que escrever. Trabalhe só nos PIDs que lhe deram. **Não rode `roda_lote.py`,
não mexa em `/home/user/banco-de-questoes`, não faça git commit/push, não toque em outros PIDs nem em arquivos de outras provas.**
O coordenador roda o lote e commita.

## Regras de ouro
1. **Cópia fiel, nada inventado.** O que for realmente incerto fica de fora (`_fora` com o motivo, questão por questão).
2. **Nunca mude gabarito.** Ele vem do PDF oficial e já foi conferido pelo script. Se achar que o gabarito oficial está errado,
   NÃO mude: anote no relatório final.
3. Economia: leia só recortes de página (`pdftotext -layout -f P -l P` e `pdftoppm -r 110 -f P -l P -x -y -W -H -png`,
   depois o Read na imagem); nunca a prova inteira de uma vez.

## Onde estão as coisas (R=/home/user/extracaoquestoes)
- Extração da prova: `R/_banco/questoes/FCM-MG/<ano>/<PID>/questoes.json` (lista de questões: `numero`, `enunciado`, `alternativas`
  [{letra,texto}], `apos_alternativas`, `fontes`, `imagens`, `gabarito`, `idioma`, `textos_base_ids`, `alertas`, `paginas`, `caixas`)
  e `textos_base.json` na mesma pasta (lista de `{id, ..., questoes:[ids]}`; o texto compartilhado por várias questões).
- PDF da prova: caminho em `ferramentas_nuvem/enem/catalogo.py` (`CAT[PID]["caminho"]`, relativo a R); para P6237 e P6247 (escaneadas)
  o extrator leu `R/_ocr/<PID>.pdf` (PDF com camada de OCR, ruim: confira TUDO olhando a imagem da página).
- Pendentes (o que o script não conseguiu publicar sozinho): `R/_banco/pendentes/fcm_mg/<PID>-Qnnn.json` (motivos, texto lido,
  alternativas, gabarito) e `.png` (recorte da página). As que NÃO são pendentes também precisam das conferências abaixo.
- Gabarito oficial: ligado no catálogo; só consulte se precisar entender uma questão.
- Modelos de como as outras bancas foram resolvidas: `ferramentas_nuvem/fabrica/mutirao_santa_marcelina/` (`01_textos_base.py`,
  `00_liga_faixas.py`, `03_insere_questao.py`, `audita_textos_base.py`), `mutirao_fmabc/`, `mutirao_humanitas/`, `ferramentas_nuvem/fabrica/mutirao_util.py`
  (funções `subs`, `marca`, `fora`) e `ferramentas_nuvem/enem/corr.py` (todas as chaves aceitas em uma correção: `statement_sub`,
  `alt_sub`, `alternativas`, `alternativas_lista`, `texto_sub`, `remove_imagens`, `imagens_extra`, `apos_alternativas`, `fontes`,
  `descarta_inicio`, `junta_paragrafos`, `_fora`, `_casa`, `marca` (só confirma)). Leia o que precisar com `grep`/`head`.

## O que entregar, por PID
Grave tudo em `R/ferramentas_nuvem/fabrica/correcoes_parciais_fcm_mg/`:
- `<PID>.json`: correções no formato do `corr.py` (chave = origem da questão, ex. `"P6249-Q012"`; sempre com `"motivo"`; entradas
  globais `_fora`, `_casa`). Para usar `mutirao_util`, exporte `CORR_FILE=<esse arquivo>` (crie com `{}` antes).
  **Toda questão pendente precisa de uma entrada** (correção ou `marca` com motivo "conferido no recorte, nada a mudar", ou `_fora`).
  "Estava certo" sem entrada não sai da lista de pendentes.
- `<PID>_classif.txt`: uma linha por questão da prova (TODAS, publicadas ou não): `P6249-Q012 CODIGO_SUBASSUNTO`.
  Classifique lendo enunciado E alternativas (o vizinho automático erra ~40%). Taxonomia: `R/unificacao/classif/taxonomia.txt`
  (código exato, ex. `A064-01`; use `grep` para achar a matéria/assunto; instruções em `R/unificacao/classif/INSTRUCOES.md`:
  classifique pelo conhecimento cobrado, não pelo assunto do texto de apoio; inglês/espanhol vão para a matéria da língua).
- Se precisar editar a extração (`questoes.json`/`textos_base.json`) — por exemplo ligar texto-base — faça por um script idempotente
  `R/ferramentas_nuvem/fabrica/mutirao_fcm_mg/<PID>_ajustes.py` (modelo: `mutirao_santa_marcelina/01_textos_base.py`), rode-o e deixe-o salvo.
  Edite só a pasta do seu PID. Não use `--reextrai`.
- Relatório final (curto, em texto na sua resposta): por PID, quantas questões ficam publicáveis, lista das `_fora` com motivo,
  dúvidas, gabaritos que pareceram errados, quantas classificações você mudou em relação ao vizinho (veja `R/_banco/fabrica/fcm_mg/classificacao.json`).

## Conferências obrigatórias em TODAS as questões (não só nas pendentes)
1. **Texto-base**: texto, poema, tirinha, tabela, figura ou gráfico compartilhado ("Leia o texto a seguir e responda às questões X a Y",
   "Para responder às questões 01 a 06") deve estar presente em TODAS as questões da faixa (via `textos_base.json`/`textos_base_ids`
   ou repetido no enunciado). O extrator costuma ligar só à primeira questão da faixa, deixar o texto depois da alternativa E da questão
   anterior (`apos_alternativas`) ou colar o cabeçalho "Leia ... questões X a Y" na alternativa E. Texto/figura antes da Q1 pode sumir.
   Confira cada faixa contra a página do PDF.
2. **Lacunas** ("______") e fórmulas/frações/raízes/setas desenhadas somem do texto sem aviso: varra "lacuna", "preench", "= ,", parágrafos
   que começam em minúscula, linhas partidas no meio da frase; palavra partida por hífen em dois parágrafos; ℓ perdido (`H2O (ℓ)`, `Aℓ`).
3. **Figuras**: toda referência a figura/tabela/gráfico/charge/tirinha tem a imagem correta em `{{img:N}}` (e as imagens existem);
   alternativas só em desenho precisam de recorte (`imagens_extra`).
4. **Redação/Prova discursiva** colada na última questão (propostas, "REDAÇÃO", rascunho) sai do enunciado/alternativa E.
5. **Língua estrangeira (Inglês/Espanhol)**: se a prova tem as duas versões (questões 51–55 ou 61–70 repetidas, uma por idioma),
   as DUAS versões devem existir como questões separadas com `idioma` = `"inglês"` / `"espanhol"` (minúsculo, com acento) e o
   gabarito de cada uma (o script usa chave (número, idioma)). Se só uma versão foi extraída, extraia a outra do PDF
   (modelo `03_insere_questao.py`), com o gabarito oficial correspondente (pdftotext do PDF oficial; coluna Espanhol à direita).
6. Questão anulada no gabarito oficial: o script já marca `anulada`; confirme que a questão está publicável (texto completo).
7. Numeração: 1..N sem faltar nem repetir (repetição só nas versões de idioma).

Qualquer coisa que NÃO der para resolver com certeza: `_fora` com o motivo exato (o coordenador decide com o Matheus).
