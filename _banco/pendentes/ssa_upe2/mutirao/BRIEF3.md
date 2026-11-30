# Prova inteira em imagem (sem texto no PDF) — transcrever questão por questão

Leia `_banco/pendentes/ssa_upe2/mutirao/BRIEF.md` (regras de fidelidade) e `BRIEF2.md` (recorte de figuras, `_novas`). Estas provas (P9924 = SSA 3 de 2025, 1º dia; P9934 = SSA 2 de 2026, 2º dia; PDFs em `_fabrica_tmp/ssa_pdfs/<PID>.pdf`, 32 páginas) têm o texto desenhado (sem camada de texto): é preciso LER as páginas como imagem. Nenhuma questão foi extraída ainda.

Como: `python3 ferramentas_nuvem/fabrica/recorta.py ver <PID> <página> 100` e abra o PNG com Read (uma página por vez; o enunciado, as alternativas e as figuras aparecem). Ache em quais páginas estão as questões do seu intervalo (a capa/redação ocupam as primeiras páginas; as questões vêm numeradas "01.", "02."… no gabarito oficial a numeração do dia vai de 1 a 45 (3ª fase: também 46–50 no 2º dia)).

Para CADA questão do seu intervalo grave em um arquivo JSON de saída (`_banco/pendentes/ssa_upe2/mutirao/out/novas_<PID>_<ini>_<fim>.json`):
```json
{"_novas": {"1": {"area": "LINGUAGENS E SUAS TECNOLOGIAS", "enunciado": "texto-base (se houver, completo, com título/autor/fonte em itálico) + pergunta", "alternativas": {"A":"..","B":"..","C":"..","D":"..","E":".."}, "imagens": [{"id":1,"arquivo":"img/<nome>.png"}], "nota": "transcrita lendo a imagem da página"}}}
```
- Chave = número da questão no gabarito oficial. Língua estrangeira (questões em que há versão Inglês e Espanhol, ex. 18 a 23 no 1º dia): crie uma entrada por versão, chave `"18-ING"` / `"18-ESP"` com `"idioma": "inglês"` ou `"espanhol"` (minúsculo, com acento) além de `"area"`.
- `area` = o cabeçalho do bloco em que a questão está (ex.: "LINGUAGENS E SUAS TECNOLOGIAS", "CIÊNCIAS HUMANAS E SOCIAIS APLICADAS", "MATEMÁTICA E SUAS TECNOLOGIAS", "CIÊNCIAS DA NATUREZA E SUAS TECNOLOGIAS").
- Texto-base comum a várias questões ("Os textos 1 e 2 servem de base às questões 4 e 5"): copie o texto-base COMPLETO no começo do enunciado de cada questão que o usa.
- Figuras/gráficos/tabelas desenhadas: recorte com `recorta.py corta` (nome único `ssa3_<PID>_Q<nn>_<x>.png`) e use `{{img:N}}` no lugar certo do texto, listando em `imagens` com `"arquivo": "img/<nome>.png"` (o recorte é gravado na pasta img da prova). Tabelas simples podem ser transcritas em texto. Fórmulas: KaTeX `\\( ... \\)`.
- Alternativas que são figuras: `"A": "{{img:2}}"` etc.
- NÃO escreva gabarito (vem do PDF oficial). Questão ilegível/incerta: não a invente; liste-a no relatório final.
- Responda ao final em 4 linhas: quantas transcritas, quais ficaram de fora e por quê.
