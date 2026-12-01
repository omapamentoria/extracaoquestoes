# Mutirão famema — hífen (2 questões)

Palavra dividida no fim da linha. Confira no recorte se o hífen é da palavra (guarda-chuva) ou só da quebra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famema.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7786-Q025
- recorte: `_banco/pendentes/famema/P7786-Q025.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
O reestabelecimento das relações comerciais e a distensão política entre a Venezuela e os Estados Unidos durante o governo Biden tem caracterizado uma reaproximação pragmática de ambas as partes. Do lado estadunidense, o pragmatismo é fruto da necessidade de realinhamento das posições e relações em níveis regional e global por conta da disputa por hegemonia com a China. Para a Venezuela, o pragmatismo retoma uma antiga tradição da política externa de se relacionar simultaneamente com grandes potências em disputa, a fim de otimizar a obtenção de benefícios, nesse caso, a redução das sanções, a ampliação do comércio e a entrada de investimentos. As relações entre Washington e Caracas nunca se restringiram ao interesse da política he-misférica e seus impactos na geopolítica global sempre foram importantes.

{{fonte:1}}

As relações entre os Estados Unidos e a Venezuela estão relacionadas à grande importância geopolítica do país sul- -americano devido
  (A) aos expressivos volumes de exportação de produtos agrícolas, o que lhe confere papel crucial na segurança alimentar global.
  (B) às vastas reservas de ouro e metais preciosos, o que o torna um centro global de mineração.
  (C) aos investimentos na produção de tecnologia avançada, o que o torna um líder global em inovação tecnológica.
  (D) à localização estratégica no oceano Pacífico, o que lhe confere o controle de rotas comerciais internacionais.
  (E) à presença de grandes reservas de petróleo, o que lhe confere um papel estratégico no setor energético global.
```

## P7791-Q029
- recorte: `_banco/pendentes/famema/P7791-Q029.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Em 1935, Luís Carlos Prestes regressou clandestinamente ao Brasil, acompanhado de Olga Benário, agente recruta-da no IV Departamento do Estado-Maior do Exército Vermelho — o serviço secreto militar soviético — para garantir sua segurança, e que acabaria por se tornar sua companheira. Entre dezembro de 1935 e março de 1936, a caçada policial chegou até os quadros da Internacional Comunista — e, em seguida, ao esconderijo de Prestes. Não escapou ninguém. Prestes seria mantido preso durante nove anos, parte desse período em completo isolamento. Olga Benário, judia e comunista, foi deportada, grávida, para a Alemanha nazista, entregue à Gestapo e morta numa câmara de gás, no campo de extermínio de Bernburg.

{{fonte:1}}

Os acontecimentos mencionados no excerto mostram
  (A) o encerramento dos movimentos de contestação comunistas na história brasileira.
  (B) a aproximação do governo brasileiro com o movimento da Aliança Nacional Libertadora.
  (C) a afinidade da política brasileira com o totalitarismo europeu na tensa conjuntura internacional.
  (D) a adesão brasileira à política internacional do imperialismo norte-americano.
  (E) o auge das perseguições políticas durante a ditadura do Estado Novo getulista.
```
