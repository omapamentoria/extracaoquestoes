# Brief do ajudante — UERJ (leia inteiro antes de começar)

Você finaliza provas da UERJ (Exame de Qualificação, 4 alternativas A–D) no banco do Matheus (MAPA Mentoria). Escreva em português do Brasil.
Trabalhe só nos PIDs que lhe deram. **Não rode `roda_lote.py`, não mexa em `/home/user/banco-de-questoes`, não faça git commit/push,
não toque em outros PIDs.** O coordenador roda o lote e commita. R=/home/user/extracaoquestoes.

## Regras de ouro
1. **Cópia fiel, nada inventado.** Incerto de verdade → `_fora` (com motivo), questão por questão.
2. **Nunca mude gabarito.** Já foi conferido. Se achar que está errado, só anote no relatório final.
3. Economia: veja só o recorte PNG de cada pendente (`R/_banco/pendentes/uerj/<origem>.png`, use Read na imagem) e o `.json` ao lado
   (texto extraído, alternativas, motivos). Não leia a prova inteira. Questões `-FRA` (francês) NÃO são para tratar (já estão fora).
4. O layout UERJ: número grande da questão na margem; alternativas (A)…(D); texto-base compartilhado já foi ligado pelo script.

## O que fazer
Para CADA pendente do seu PID (arquivos `R/_banco/pendentes/uerj/<PID>-Q*.json`, sem os `-FRA`), olhe o PNG e o JSON e decida:
- **Figura com texto dentro / recorte "pode estar cortada" / rótulo solto junto da imagem / imagens desencontradas**: confira se a figura
  (mapa, gráfico, tabela, charge) está inteira no recorte e na posição certa; o texto de legenda que ficou solto no enunciado deve estar
  no lugar certo (ou sair, se já está dentro da imagem). Se estiver tudo certo: só confirme (entrada com `motivo`). Se a figura saiu
  cortada ou faltando e não dá para consertar com as chaves abaixo → `_fora`.
- **Trecho desenhado / símbolo / "transcrever lendo a imagem"**: leia a imagem e corrija o texto com `statement_sub`/`alt_sub`
  (fórmulas em LaTeX `\( ... \)`, como nas outras bancas; potências `10<sup>3</sup>` quando o texto já usa assim — veja como as vizinhas fazem).
- **Alternativas faltando/vazias ("1 alternativas encontradas", "alternativa vazia", alternativas em imagem)**: complete lendo o recorte
  (`alternativas` {letra:texto} ou `alternativas_lista`; alternativa que é uma figura usa `imagens_extra`/`{{img:N}}` já existente).
- **"linha da página N não entrou em nenhuma questão: TEXTO BASE"** (Q001): é só o rótulo "TEXTO BASE" do rodapé da página: confirme
  que o texto-base e a Q001 estão completos e sem o rótulo.
- **Gabarito/ordem**: não mexa.
Toda pendente precisa de uma entrada (mesmo "conferido no recorte, nada a mudar"): sem entrada ela continua pendente.

## Formato (arquivo `R/ferramentas_nuvem/fabrica/correcoes_parciais_uerj/<PID>.json`)
Um objeto JSON `{ "<origem>": {...} }`, chave = origem (ex. `"P8576-Q003"`; com idioma: `"P8576-Q021-ESP"`). Sempre com `"motivo"` (frase curta
do que conferiu/mudou). Chaves aceitas (veja `R/ferramentas_nuvem/enem/corr.py`): `statement_sub` [[regex,troca],…] (cada regex casa EXATAMENTE
1 trecho do enunciado), `alt_sub` {"A":[regex,troca]}, `texto_sub` (troca em todo o texto, ok se não achar), `alternativas` {"B":"texto"},
`alternativas_lista`, `remove_imagens` [índices 1-based], `imagens_extra`, `apos_alternativas`, `junta_paragrafos`, e globais `"_fora":
{"<origem>":"motivo"}`. Entrada só com `motivo` = confirmado. Para testar sua correção sem rodar o lote: `python3 -c` aplicando
`corr.aplica` é trabalhoso; prefira escrever regex simples e únicos, copiados do texto do `.json` do pendente.
Termine com um relatório curto: PID, nº de pendentes, quantas só confirmadas, quantas corrigidas, quais `_fora` e por quê.
