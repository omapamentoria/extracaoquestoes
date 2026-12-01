# Mutirão puc_sp — fórmula (3 questões)

Uma imagem pequena no meio do texto pode ser fórmula ou símbolo. Se for, troque {{img:N}} pela fórmula em KaTeX e liste N em remove_imagens.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_sp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7030-Q049
- recorte: `_banco/pendentes/puc_sp/P7030-Q049.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
**Mineiro que é mineiro sabe: um “uai” bem colocado resolve muita coisa. E foi com esse jeitinho que os novos validadores de passagem do transporte metropolitano da Grande BH conquistaram os passageiros.**

**[...] Os ônibus ganharam uma comunicação mais leve e descontraída nos visores dos aparelhos, incluindo o uso de emojis, cores e expressões tipicamente mineiras, como o famoso**

{{img:1}}

**“Uai deu erro” – mensagem exibida quando há falha na leitura do cartão de passagem.**

**A novidade viralizou nas redes sociais nos últimos meses, gerando um sentimento imediato de identificação entre os passageiros. De acordo com o Sintram (Sindicato das Empresas de Transporte de Passageiros Metropolitano), a proposta é simples: tornar o dia a dia de quem pega ônibus mais leve e próximo, fortalecendo a relação de confiança entre empresas e usuários.**

**“Queremos que a experiência de quem usa o transporte metropolitano seja cada vez mais acolhedora. E nada mais mineiro do que o ‘uai’ para reforçar essa proximidade, trazendo um tom mais humano até para as mensagens mais técnicas [...]”, afirma Rubens Lessa, presidente do Consórcio Ótimo e do Sintram.**

{{fonte:1}}

**Segundo o texto, o emprego de elementos da variedade linguística mineira em situações sociais comuns tem por objetivo principal**
  (A) apreciar as variedades linguísticas diversas do território nacional.
  (B) extinguir a formalidade de mensagens técnicas no transporte público.
  (C) gerar um sentimento de identificação entre regiões distintas da cidade.
  (D) tornar a comunicação mais receptiva aos usuários do transporte público.
  (E) incentivar a impessoalidade entre as empresas de transporte e os usuários.
```

## P7034-Q002
- recorte: `_banco/pendentes/puc_sp/P7034-Q002.png`
- motivos: imagem 1 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
{{img:1}}

**Você provavelmente já usou seus pés para medir a distância entre dois pontos – como o tamanho da trave improvisada no futebol de rua, por exemplo – mas talvez não saiba que esta prática está longe de ser novidade. Usado como forma de medição de distância desde, no mínimo, a Grécia Antiga, a unidade de medida pé equivale a 0,3038 metros (ou 12 polegadas) e é bastante utilizado em países como Estados Unidos e Inglaterra.**

**A polegada (ou** ***inch*****, em inglês) é uma das unidades usuais do sistema de medições utilizado nos Estados Unidos. A palavra inglesa deriva do latim** ***uncia*****, que significa “a duodécima parte” (ou**

**“um doze avos”) e define bem a unidade de medida: uma polegada corresponde a de um pé, ou seja, 2,54 centímetros.**

{{fonte:1}}

{{fonte:2}}

**As duas conversões para a polegada apresentadas no texto resultam em valores distintos. A diferença entre esses valores é, aproximadamente,**
  (A) 0,01 cm.
  (B) 0,08 cm.
  (C) 0,91 cm.
  (D) 0,99 cm.
  (E) 2,23 cm.
```

## P7034-Q004
- recorte: `_banco/pendentes/puc_sp/P7034-Q004.png`
- motivos: imagem 4 é pequena (pode ser fórmula ou símbolo no meio do texto) — conferir a posição

```
**Durante um experimento, um pesquisador apoia um recipiente na forma de um cone circular reto de 20 centímetros de altura e raio da base de 10 centímetros e enche com água até metade da altura do recipiente,**

{{img:1}}

**Em seguida, o pesquisador inverte a posição do recipiente, apoiando-o sobre o vértice, conforme a próxima figura.**

{{img:2}}

**Em ambas as situações, o eixo do cone fica perpendicular ao plano de apoio.**

**A distância após a inversão, em centímetros, do nível da água ao vértice do cone é de**
  (A) 5.
  (B) 10.
  (C) 10 \(\overline{.}\)
  (D) 5 .

{{img:3}}
  (E) 10 \(\overline{.}\)

{{img:4}}
```
