# Mutirão ufgd — fórmula (2 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ufgd.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P8733-Q042
- recorte: `_banco/pendentes/ufgd/P8733-Q042.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição; alternativas C são texto desenhado no PDF (sem camada de texto): recortadas como imagem — precisam ser transcritas; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página

```
e comunicações e de televisão, que ficam em órbitas geoestacionárias a fim de permanecerem sempre sobre a mesma posição aparente e, desta forma, sempre poderem receber e transmitir dados para uma mesma região o tempo todo. Assim, uma antena terrestre pode permanecer fixa apontando sempre para uma dada direção do céu, sem necessitar ser redirecionada periodicamente. Para que um satélite permaneça sempre sobre um determinado ponto da superfície da Terra sem a necessidade de propulsão vertical e horizontal ele deve orbitar sempre a uma distância fixa de 35.786 km acima do nível do mar, no plano do equador da Terra. Isso é independente da massa do satélite.

{{fonte:1}}

Para que um satélite entre em órbita geoestacionária, é necessário que ele permaneça a uma certa altitude do equador terrestre com uma velocidade perpendicular à força gravitacional da Terra, pois assim não há realização de trabalho, logo o módulo da velocidade do satélite pode ser mantido constante por inércia. Nesse caso da órbita geoestacionária, o movimento orbital do satélite é circular (excentricidade igual a zero). Desprezando-se todos os atritos entre o satélite e o espaço sideral, sendo **G** a constante de gravitação universal, **M** a massa da Terra e **T** o período de rotação da Terra ao redor de seu próprio eixo, assinale a alternativa que indica a expressão para o raio **R** da órbita (distância entre o centro do satélite e o centro terrestre) de modo que o satélite entre em órbita geoestacionária.
  (A) {{img:1}}
  (B) {{img:2}}
  (C) {{img:3}}
  (D) {{img:4}}
  (E) {{img:5}}
```

## P8735-Q043
- recorte: `_banco/pendentes/ufgd/P8735-Q043.png`
- motivos: imagem 3 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:2}}

{{img:3}}

A Mostra Brasileira de Foguetes (MOBFOG) é realizada anualmente pela Universidade do Estado do Rio de Janeiro (UERJ), em parceria com a Agência Espacial Brasileira (AEB), entre alunos de todos os anos dos ensinos fundamental e médio em todo o território nacional. Em 2021, uma equipe participante realizou um lançamento oblíquo de foguete e obteve um alcance oficial de 200 metros. Como mostra a figura a seguir, a MOBFOG considera apenas o alcance da base de lançamento (ponto A) até o ponto B, onde a linha do alcance forma 90 graus com a linha do ponto de chegada do foguete. Para auxiliar no cálculo do valor X do deslocamento efetivo da sombra da trajetória do foguete, um estudante mediu a distância do ponto de chegada do foguete (C) até o ponto B e obteve 150 metros.

{{img:1}}

Tenha como base os dados apresentados e que a aceleração da gravidade é igual a sen45° = cos45° = . Despreze a resistência do ar e considere que o ângulo de lançamento do foguete foi projetado para obtenção do alcance máximo. Dessa forma, é correto afirmar que a velocidade10 m/s²,oblíquae quede lançamento desse foguete foi de, aproximadamente,
  (A) 45 km/h.
  (B) 50 km/h.
  (C) 158 km/h.
  (D) 161 km/h.
  (E) 180 km/h.
```
