# Mutirão puc_camp — tabela (4 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_camp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6597-Q011
- recorte: `_banco/pendentes/puc_camp/P6597-Q011.png`
- motivos: tabela transcrita automaticamente — conferir

```
ã para produzir 100 discos de pele reconstituída a partir de uma* *amostra, num processo que dura 6 semanas.*

*1<sup>a</sup> etapa: Com uma biópsia, extrai-se um pequeno pedaço* *de pele do voluntário.*

*2*<u>*<sup>a</sup>*</u> *etapa: Um braço robótico corta a pele em pedacinhos.*

*3<sup>a</sup> etapa: Com a ajuda de enzimas, uma máquina separa* *dois tipos de células: os queratinócitos, da superfície, e os fibroblas-* *tos, que compõem a parte interna da pele.*

*4<sup>a</sup> etapa: Os dois tipos são cultivados em biorreatores e se* *replicam. As células produzem colágeno, proteína que ajuda a unir e* *fortalecer os tecidos.*

*5*<u>*<sup>a</sup>*</u> *etapa: Os fibroblastos são despejados em frascos onde* *formam a derme. Nutrientes são adicionados para ajudar no pro-* *cesso.*

*6<sup>a</sup> etapa: Por cima da derme são acrescentados os querati-* *nócitos, que ajudam a formar a epiderme.*

*7*<u>*<sup>a</sup>*</u> *etapa: Fica tudo numa incubadora a 37* °*C até a pele* *adquirir a forma final. O resultado tem as mesmas camadas que for-* *mam o tecido humano: derme, epiderme e subdivisões.*

(Adaptado: **Revista Galileu**, julho de 2011, p. 47)

{{img:1}}

As *enzimas* são catalisadores naturais que, para atuação adequada, dependem do pH, como indica a tabela seguinte:

| **Enzima** | **Faixa de pH ideal de atuação** |
|---|---|
| pepsina | 2 a 4 |
| ptialina | 6 a 8 |
| tripsina | 8 a 10 |

A maior velocidade de reação no estômago humano decorre da atuação SOMENTE da
  (A) pepsina.
  (B) ptialina.
  (C) tripsina.
  (D) pepsina e da ptialina.
  (E) ptialina e da tripsina. ________________________________________________________________
```

## P6597-Q027
- recorte: `_banco/pendentes/puc_camp/P6597-Q027.png`
- motivos: tabela transcrita automaticamente — conferir

```
Nas *medusas* o principal excreta é a *amônia,* eliminada basicamente por difusão através da superfície das células. Outros animais possuem especializações para a excreção, além de eliminarem diferentes excretas nitrogenados. Analise a tabela:

| **Grupo** | **Especialização** | **Principal excreta** |
|---|---|---|
| I | rins | ácido úrico |
| II | metanefrídeos | amônia |
| III | rins | ureia |
| IV | túbulos de Malpighi | ácido úrico |

Para completar corretamente a tabela acima, I, II, III e IV devem ser substituídos, respectivamente, por
  (A) lagartos, moluscos, mamíferos e insetos.
  (B) anfíbios, nematelmintes, tartarugas e aranhas.
  (C) crustáceos, miriápodes, carnívoros e aves.
  (D) artrópodes, planárias, peixes ósseos e miriápodes.
  (E) anuros, esponjas, peixes cartilaginosos e anelídeos.
```

## P6657-Q029
- recorte: `_banco/pendentes/puc_camp/P6657-Q029.png`
- motivos: tabela transcrita automaticamente — conferir

```
Uma padaria produz bolos de três tamanhos utilizando ovos, farinha e açúcar nas quantidades indicadas na tabela. Ao final do dia constatou-se que para a produção de bolos foram gastos 186 ovos, 9,3 kg de farinha e 5,35 kg de açúcar.

| **Bolo** | **Ovos** | **Farinha (g)** | **Açúcar (g)** |
|---|---|---|---|
| Pequeno | 4 | 200 | 100 |
| Médio | 6 | 300 | 150 |
| Grande | 8 | 400 | 300 |

O número de bolos grandes produzidos nesse dia foi:
  (A) 10
  (B) 15
  (C) 7
  (D) 12
  (E) 8
```

## P6698-Q026
- recorte: `_banco/pendentes/puc_camp/P6698-Q026.png`
- motivos: tabela transcrita automaticamente — conferir

```
O quadro a seguir indica o número de enfermeiras e médicas que estão disponíveis para fazer plantão no fim de semana em um hospital.

| Enfermeiras | 34 |
|---|---|
| Médica Generalista | 12 |

O hospital necessita do serviço de 15 enfermeiras e 5 médicas, tanto no sábado quanto no domingo, sendo que o profissional que trabalha no sábado não pode trabalhar no domingo, e vice-versa.

O número máximo de grades de trabalho distintas que o hospital pode fazer para o fim de semana (sábado e domingo) com os profissionais que estão disponíveis é igual a
  (A) \(\frac{"\,∙\,\#*!\,∙\,!"!}{(!+!\,∙\,+!)5\,∙\,*!}\)
  (B) \(\frac{\#*!\,∙\,!"!}{(!+!\,∙\,+!)5\,∙\,*!\,∙\,"!}\)
  (C) \(\frac{*\,∙\,\#*!\,∙\,!"!}{*!\,∙\,"!}\)
  (D) \(\frac{"\,∙\,\#*!\,∙\,!"!}{*!\,∙\,"!}\)
  (E) \(\frac{\#*!\,∙\,!"!}{*!\,∙\,"!}\)
```
