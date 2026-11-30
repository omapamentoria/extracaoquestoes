# Mutirão humanitas — hífen (2 questões)

Palavra dividida no fim da linha. Confira no recorte se o hífen é da palavra (guarda-chuva) ou só da quebra.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/humanitas.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6438-Q021
- recorte: `_banco/pendentes/humanitas/P6438-Q021.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir

```
A derrubada do governo contou com a participação decisiva das forças armadas, as quais – a partir de meados de abril de 1964 – impuseram ao país uma nova ordem político-institucional com características crescentemente militarizadas.

{{fonte:1}}

Entre as características dessa “nova ordem político-institucional”, é correto citar
  (A) a modernização nas relações entre Estado e sindicatos e a abertura política.
  (B) a criação das primeiras leis trabalhistas e o fechamento do Congresso Nacional.
  (C) o populismo e a retomada do nacional-desenvolvimentismo.
  (D) o fim da dependência externa e a perda da autonomia administrativa dos estados.
  (E) a centralização política e a instituição de sistema bipar-tidário.
```

## P6452-Q025
- recorte: `_banco/pendentes/humanitas/P6452-Q025.png`
- motivos: palavra dividida no fim da linha com hífen incerto — conferir; palavra dividida no fim da linha com hífen incerto — conferir

```
**Representações cartográficas**

**1**  
**2**  
Escala grande  
Escala média Utilizadas quando há exi- São elaboradas com base gência de um detalhamento em levantamento aerofoto-minucioso do terreno, como, gramétricos e contém deta-por exemplo, rede de água, lhes planimétricos e altimé-

tricos.  
esgoto etc.

{{fonte:1}}

Os números 1 e 2, presentes na tabela, correspondem, respectivamente, a
  (A) mapa temático e croqui.
  (B) carta topográfica e bloco-diagrama.
  (C) planta e carta topográfica.
  (D) croqui e planta.
  (E) mapa de anamorfose e mapa temático.
```
