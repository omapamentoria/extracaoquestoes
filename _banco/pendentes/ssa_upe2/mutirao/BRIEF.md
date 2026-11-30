# Instruções do mutirão (SSA UPE) — leia tudo antes de começar

Você corrige questões pendentes de um banco de questões de vestibular (SSA/UPE). Regra de ouro: **cópia fiel do PDF, nada inventado**. O que for realmente incerto vai em `_fora` com o motivo.

## Como trabalhar
1. Leia o arquivo do seu lote (`_banco/pendentes/ssa_upe2/mutirao/<lote>.md`): traz, por questão, o caminho do recorte PNG, os motivos e o texto extraído.
2. Para CADA questão, abra o recorte PNG com a ferramenta Read (é imagem; você a vê) e compare com o texto extraído. Só o recorte da questão; NÃO leia PDFs inteiros.
   (Se o recorte for insuficiente, o PDF da prova está em `_fabrica_tmp/ssa_pdfs/<PID>.pdf`; renderize só a página necessária: `pdftoppm -r 110 -f N -l N -png ARQ.pdf /tmp/x`.)
3. Escreva UM arquivo JSON de saída (caminho dado no seu prompt) com o formato abaixo. NÃO edite nenhum outro arquivo, NÃO rode roda_lote, NÃO mude gabarito.

## Formato (um objeto JSON; chave = origem, ex. "P4011-Q002")
```json
{"P4011-Q002": {"motivo": "o que você conferiu/leu no recorte",
                "statement_sub": [["regex que acha UM trecho do enunciado extraído", "texto certo"]],
                "alt_sub": {"B": ["regex", "texto certo"]},
                "alternativas": {"C": "texto inteiro da alternativa C"},
                "alternativas_lista": [["A","..."],["B","..."],["C","..."],["D","..."],["E","..."]],
                "remove_imagens": [2],
                "apos_alternativas": ""},
 "_fora": {"P4013-Q043": "motivo: só se for impossível ter certeza"},
 "_casa": {"P4073-Q004": [12345, "mesma questão que a do banco (id 12345), motivo"]}}
```
- `motivo` é OBRIGATÓRIO em toda questão. Se o texto extraído já está fiel ao recorte, escreva só `{"motivo": "recorte conferido: texto fiel"}` — isso libera a publicação.
- `statement_sub`: cada regex precisa casar EXATAMENTE 1 vez no enunciado extraído (use trecho curto e único; escape `( ) [ ] . * + ? { } | \ ^ $`). Para trocar o enunciado inteiro: `["(?s)\\A.*\\Z", "texto novo"]` (mantenha os marcadores `{{img:N}}` e `{{fonte:N}}` nos lugares certos). `alt_sub` idem por letra; `alternativas` troca o texto inteiro; `alternativas_lista` refaz as 5 (quando o extrator errou a divisão).
- Fórmulas e símbolos desenhados: LaTeX/KaTeX entre `\\( ... \\)` (em JSON, barra dupla). Subscrito `<sub>`, sobrescrito `<sup>`, negrito `**x**`, itálico `*x*`, sublinhado `<u>x</u>`.
- Texto copiado: mesmas palavras do PDF (sem corrigir o autor), pontuação e parágrafos como no recorte. Hífen no fim de linha: junte a palavra se for só quebra (ex.: "indi-\nvidual" → "individual"); mantenha se for hífen da palavra (guarda-chuva, ex-aluno).
- Figuras: `{{img:N}}` = N-ésima imagem extraída (arquivos em `_banco/pendentes/ssa_upe2/<origem>.json` → campo "imagens"). Confira se a figura certa está na questão certa; texto que faz parte da figura não precisa ser copiado.
- `_casa` (lotes de casamento): se o recorte mostra que é a MESMA questão do banco antigo (texto parecido, só diferenças de formatação/OCR), grave `[id_banco, motivo]` (o id vem no motivo do lote). Se é outra questão, não escreva nada para ela (fica como nova).
- Se algo não está no formato A–E (ex.: alternativas romanas), preserve como está no PDF.
- Ao terminar, responda em 3 linhas: quantas conferidas, quantas corrigidas, quantas `_fora` (com origem e motivo).
