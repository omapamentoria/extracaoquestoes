# Mutirão ssa_upe — hífen (2 questões)

Palavra dividida no fim da linha. Confira no recorte se o hífen é da palavra (guarda-chuva) ou só da quebra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9708-Q017
- recorte: `_banco/pendentes/ssa_upe/P9708-Q017.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
{{img:1}}

Edulcorantes são substâncias utilizadas em produtos alimentícios com a finalidade de substituir o açúcar, mantendo o sabor adocicado, sem aumentar a glicemia nos consumidores. No entanto, é preciso muito cuidado na escolha do edulcorante a ser utilizado, pois ele pode acarretar outros tipos de problemas. Por exemplo, o consumo de ciclamato e sacarina podem elevar o nível sérico de sódio. Se considerarmos massas iguais de ciclamato e sacarina, a maior quantidade de sódio ingerida será observada no uso de sacarina. O aspartame, por sua vez, pode sofrer hidrólise do

Disponível em: grupo éster, produzindo metanol, enquanto o consumo

https://www.tnh1.com.br/noticia/ excessivo de sorbitol, que tem quatro carbonos quirais, pode

nid/oms-alerta-quais-adocantes-voce-nao-ter efeitos diuréticos, causando perda de eletrólitos

deve-usar-veja-a-lista/. Acesso em: 4 set. 2023. importantes para a manutenção da vida.

A seguir, são apresentadas as fórmulas estruturais das substâncias mencionadas:

{{img:2}}

Considerando que você pretende usar apenas dois dos quatro edulcorantes mencionados, tendo feito a opção pelo poliol quiral e ciclamato, para evitar a produção de metanol e resultar em menor consumo de sódio, assinale a alternativa que apresenta esses dois edulcorantes.

Dado: Massas molares (g/mol) – H =1, C =12, N = 14, O =16, Na = 23, S =32.
  (A) I e III
  (B) I e IV
  (C) II e III
  (D) II e IV
  (E) III e IV
```

## P9708-Q044
- recorte: `_banco/pendentes/ssa_upe/P9708-Q044.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
Observe as informações da imagem a seguir sobre a produção de energia.

{{img:1}}

{{fonte:1}}

Para que os investimentos nesse ramo sejam realizados, é necessária uma série de fatores, entre eles o ambiental, que, devido a uma determinada estabilidade atmosférica, traz maior segurança para instalação das torres eólicas. Essa condição ambiental, que favorece majoritariamente um percentual da população brasileira, ocorre devido à
  (A) conjunção de centros de ação positivos, como os Anticiclones dos Açores e o Semifixo do Atlântico Sul, que aumentam a circulação atmosférica no seu entorno.
  (B) atuação dos ventos alísios de nordeste, oriundos da evaporação das águas do Oceano Atlântico Sul, em associação com as chuvas de origem litorânea e sertaneja.
  (C) ação da Zona de Convergência Intertropical junto com as manifestações sazonais dos Doldrums, que se originam na subsidência andina em direção leste-nordeste.
  (D) dinâmica da Zona de Convergência do Atlântico Sul em conjunto com as influências do El Niño, que provoca chuvas no Sudeste e aumenta a seca no Nordeste.
  (E) manifestação de importantes células atmosféricas, como a Hadley, a Ferrel e a de Walker, que são responsáveis pela mecânica da circulação atmosférica

global.
```
