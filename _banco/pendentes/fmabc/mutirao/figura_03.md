# Mutirão fmabc — figura (8 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fmabc.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6295-Q031
- recorte: `_banco/pendentes/fmabc/P6295-Q031.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Analise a tabela sobre a estrutura ocupacional do Engenho Sergipe em dois momentos, 1572 e 1591.

{{img:1}}

{{fonte:1}}

Tendo em vista a estrutura produtiva dos engenhos no litoral brasileiro, como o de Sergipe, durante o do século XVI, a tabela mostra
  (A) permanência da lógica de distribuição de trabalho entre indígenas e africanos escravizados.
  (B) centralidade da mão de obra africana na implementação do cultivo da cana-de-açúcar.
  (C) divisão arbitrária entre as funções dos escravizados indígenas e africanos na produção.
  (D) inaplicabilidade do ideal missionário de salvação da alma dos indígenas e dos africanos.
  (E) expressividade da escravização dos indígenas na implantação da produção açucareira colonial.
```

## P6295-Q033
- recorte: `_banco/pendentes/fmabc/P6295-Q033.png`
- motivos: texto curto solto junto da imagem (“(www.meisterdrucke.uk)”): pode ser rótulo da figura — conferir

```
{{img:1}}

(www.meisterdrucke.uk)

Produzida na década de 1880, a imagem representa uma parte do exército britânico na Índia e indica a
  (A) aliança pacífica entre britânicos e indianos no controle colonial.
  (B) inflexibilidade na composição da estrutura militar britânica.
  (C) livre atuação do exército britânico em suas colônias.
  (D) cooptação de indianos para garantir a dominação britânica.
  (E) igualdade hierárquica garantida pelos símbolos militares.
```

## P6295-Q060
- recorte: `_banco/pendentes/fmabc/P6295-Q060.png`
- motivos: texto curto solto junto da imagem (“(https://rakhman.net)”): pode ser rótulo da figura — conferir

```
Bicicletas existentes em academias utilizam um freio magnético com a finalidade de ajustar a intensidade da força que deve ser feita nos pedais para movimentar a roda da bicicleta. Esse freio consta de um disco metálico que gira no interior da região onde existe um campo magnético produzido por um ímã. A figura mostra a configuração desse tipo de freio.

{{img:1}}

(https://rakhman.net)

Quando a roda gira no interior do campo magnético, surge nela uma corrente elétrica que produz uma força que se opõe à rotação da roda, conforme a lei de
  (A) Coulomb.
  (B) Faraday.
  (C) Kirchhoff.
  (D) Ohm.
  (E) Lenz.
```

## P6295-Q067
- recorte: `_banco/pendentes/fmabc/P6295-Q067.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Analise a tabela que apresenta o uso de algumas substâncias presentes no cotidiano.

{{img:1}}

Considere essas substâncias em solução com a mesma concentração em mol/L. A solução com maior ponto de ebulição é a de
  (A) cloreto de cálcio.
  (B) cloreto de potássio.
  (C) nitrato de potássio.
  (D) etanol.
  (E) sacarose.
```

## P6297-Q028
- recorte: `_banco/pendentes/fmabc/P6297-Q028.png`
- motivos: texto curto solto junto da imagem (“(https://quotefancy.com. Adapted.)”): pode ser rótulo da figura — conferir

```
Read the quotation by Oprah Winfrey, an American media personality and philanthropist.

{{img:1}}

(https://quotefancy.com. Adapted.)

Among the quotes below, the one that expresses an idea most similar to Oprah Winfrey’s statement is:
  (A) “Patience is the companion of wisdom.”
  (B) “The wound is the place where the light enters you.”
  (C) “The beginning of wisdom is silence.”
  (D) “Wisdom begins in wonder.”
  (E) “Time heals all wounds.”
```

## P6297-Q037
- recorte: `_banco/pendentes/fmabc/P6297-Q037.png`
- motivos: texto curto solto junto da imagem (“(https://pt.climate-data.org)”): pode ser rótulo da figura — conferir

```
Analise os climogramas.

{{img:1}}

(https://pt.climate-data.org)

Os climogramas 1, 2 e 3 representam condições climáticas associadas, respectivamente, às seguintes formações vegetais:
  (A) Floresta Amazônica, Cerrado e Mata de Araucárias.
  (B) Mata Atlântica, Mata de Araucárias e Cerrado.
  (C) Cerrado, Floresta Amazônica e Campos Sulinos.
  (D) Campos Sulinos, Mata Atlântica e Caatinga.
  (E) Mata de Araucárias, Caatinga e Floresta Amazônica.
```

## P6297-Q054
- recorte: `_banco/pendentes/fmabc/P6297-Q054.png`
- motivos: texto curto solto junto da imagem (“(www.fortressofsolitude.co.za.)”): pode ser rótulo da figura — conferir

```
A figura mostra um quadro da cena do filme *Super-Homem,* *o Retorno*, de 2006, em que o herói usa sua força para segurar, sem qualquer apoio, um avião que estava caindo em queda livre.

{{img:1}}

(www.fortressofsolitude.co.za.)

Considere que as massas do avião e do Super-Homem sejam, respectivamente, 2,4 × 10<sup>5</sup> kg e 80 kg e que, no momento em que o Super-Homem toca o avião, a velocidade do avião era de 160 m/s. Considerando a lei de conservação da quantidade de movimento e que, no momento do contato entre o avião e o Super-Homem, eles tinham velocidades de mesma direção e sentidos opostos, para que o Super-Homem pudesse parar o avião no ar, o módulo da velocidade do herói deveria ser de
  (A) 3,0 × 10<sup>3</sup> m/s.
  (B) 9,6 × 10<sup>5</sup> m/s.
  (C) 4,8 × 10<sup>5</sup> m/s.
  (D) 1,5 × 10<sup>3</sup> m/s.
  (E) 1,2 × 10<sup>5</sup> m/s.
```

## P6297-Q080
- recorte: `_banco/pendentes/fmabc/P6297-Q080.png`
- motivos: figura na pág. 31 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Para idosos, o uso do reconhecime”): conferir se é desta questão

```
A figura representa o bojo de uma taça, que possui o formato de um cilindro circular reto com um cone reto acoplado em sua base inferior. O volume do bojo da taça é de 216π cm<sup>3</sup>.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

A área da superfície externa do bojo da taça é igual a:
  (A) 56\(\sqrt{3}\)π cm<sup>2</sup>
  (B) 58\(\sqrt{3}\)π cm<sup>2</sup>
  (C) 62\(\sqrt{3}\)π cm<sup>2</sup>
  (D) 54\(\sqrt{3}\)π cm<sup>2</sup>
  (E) 60\(\sqrt{3}\)π cm<sup>2</sup> **REDAÇÃO**
```
