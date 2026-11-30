# Mutirão unimes — figura (2 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/unimes.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7316-Q024
- recorte: `_banco/pendentes/unimes/P7316-Q024.png`
- motivos: texto curto solto junto da imagem (“(www.remessaonline.com.br)”): pode ser rótulo da figura — conferir

```
O Estreito de Ormuz está localizado entre o Irã e a Península de Musandam, um território de Omã. Esse estreito conecta o Golfo Pérsico ao Golfo de Omã, que, por sua vez, abre-se para o Mar da Arábia e para o Oceano Índico.

{{img:1}}

(www.remessaonline.com.br)

Ao longo das últimas décadas, em situações de conflito, o governo iraniano ameaça fechar o Estreito de Ormuz. O fechamento desse estreito teria impacto global, especialmente no que se refere
  (A) ao transporte marítimo de petróleo e de gás, encarecendo os custos de produção e das cadeias de suprimentos globais.
  (B) à circulação de informações e tecnologias relacionadas ao enriquecimento de urânio, isolando o Oriente Médio do restante do mundo.
  (C) ao fluxo migratório das populações do entorno, produzindo crises humanitárias e sociais em diversas partes do mundo.
  (D) ao controle da proliferação de armas nucleares na região, aumentando a instabilidade política entre as potências.
  (E) à elevação da inflação global, intensificando conflitos comerciais e gerando colapso das negociações de acordos de livre-comércio.
```

## P7316-Q040
- recorte: `_banco/pendentes/unimes/P7316-Q040.png`
- motivos: figura na pág. 15 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** O Serviço Militar consiste no exe”): conferir se é desta questão

```
No circuito da figura, feito com fios e ligações ideais, quando  
a chave Ch está aberta, o amperímetro indica a passagem de  
uma corrente elétrica de intensidade 50 mA.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Uma vez fechada a chave, o amperímetro passará a indicar  
uma corrente elétrica de intensidade
  (A) 80 mA.
  (B) 10 mA.
  (C) 20 mA.
  (D) 60 mA.
  (E) 40 mA. **rEDaÇÃo**
```
