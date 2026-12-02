# Mutirão uft — tabela (7 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uft.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9314-Q006
- recorte: `_banco/pendentes/uft/P9314-Q006.png`
- motivos: tabela transcrita automaticamente — conferir; tabela transcrita automaticamente — conferir

```
Observe os quadros I e II para responder a **QUESTÃO 06**.

Quadro I.

Produção mundial de borracha - 1905-1922 (porcentagem)

| **Ano** | **Borracha de cultivo** | **Borracha nativa** |
|---|---|---|
| 1905 | 0,3 | 99,7 |
| 1912 | 29 | 71 |
| 1922 | 93,1 | 6,9 |

{{fonte:1}}

Quadro II.

Cotação de preço em dólar da borracha em Nova York - Preço por libra

| **Ano** | **Preço mínimo** | **Preço máximo** |
|---|---|---|
| 1905 | 1,18 | 1,33 |
| 1922 | 0,14 | 0,29 |

{{fonte:2}}

Assinale a alternativa **CORRETA**.

A produção mundial de borracha sofreu significativa mudança nas três primeiras décadas do século XX. As mudanças na proporção entre borracha de cultivo e a borracha nativa devem-se ao início da produção nas plantações
  (A) de Henry Ford na Amazônia em 1912, o que redimensionou a produção brasileira de borracha do extrativismo para o cultivo.
  (B) inglesas, na Ásia, construídas a partir de espécies amazônicas aclimatadas e que conseguiram reduzir significativamente os preços do produto.
  (C) de Henry Ford e Harvey Firestone, na Ásia, em 1912 que disponibilizaram ao mercado mundial um produto mais barato e com melhor qualidade.
  (D) Francesas, no Caribe, e norte americanas, na América Central, que produziram borracha a partir da aclimatação de espécies africanas de seringueira.
```

## P9314-Q022
- recorte: `_banco/pendentes/uft/P9314-Q022.png`
- motivos: tabela transcrita automaticamente — conferir

```
Na cozinha de um apartamento, existem três eletrodomésticos que funcionam a 200𝑉: geladeira, forno micro-ondas e fogão elétrico. Esses equipamentos estão ligados em paralelo, em um mesmo circuito, passando por um disjuntor. A potência de cada um dos equipamentos está no quadro seguinte:

| Aparelho | Potência (W) |
|---|---|
| Geladeira | 200 |
| Forno Micro-ondas | 2000 |
| Fogão Elétrico | 6000 |

Considere todos os equipamentos ligados ao mesmo tempo e despreze a resistência elétrica no circuito. A corrente elétrica que passa pelo disjuntor será de:
  (A) 10 𝐴
  (B) 30 𝐴.
  (C) 41 𝐴.
  (D) 53 𝐴.
```

## P9314-Q028
- recorte: `_banco/pendentes/uft/P9314-Q028.png`
- motivos: tabela transcrita automaticamente — conferir; texto curto solto junto da imagem (“Temperatura T<sub>2</sub>”): pode ser rótulo da figura — conferir

```
Um gás ideal está confinado em uma câmara fechada, onde o volume sofre variação, em processo isotérmico. Durante o processo, a relação entre a pressão (𝑃) e o volume (𝑉) foram medidas para duas temperaturas distintas T<sub>1</sub> e T<sub>2</sub>, sendo T<sub>1</sub> < T<sub>2</sub>. As tabelas a seguir ilustram os dados obtidos para as duas temperaturas.

Temperatura T<sub>1</sub>

| V (𝑐𝑚<sup>3</sup>) | 20 | 18 | 16 | 14 | 12 | 10 | 08 | 06 | 04 |
|---|---|---|---|---|---|---|---|---|---|
| P (10<sup>5</sup>𝑃𝑎) | 1,0 | 1,1 | 1,2 | 1,4 | 1,7 | 2,0 | 2,5 | 3,3 | 5,0 |

Temperatura T<sub>2</sub>

{{img:1}}

Com base nas tabelas, o gráfico **CORRETO** que corresponde ao comportamento 𝑃 × 𝑉 é:
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
```

## P9314-Q033
- recorte: `_banco/pendentes/uft/P9314-Q033.png`
- motivos: tabela transcrita automaticamente — conferir

```
Uma certa reação ocorre pela combinação de dois reagentes formando um único produto, de acordo com a reação:

A + B → C

Um conjunto de experimentos é conduzido para determinar a equação de velocidade desta reação obtendo-se os resultados demonstrados na tabela.

| Experimento | [A] mol.L<sup>-1</sup> | [B] mol.L<sup>-1</sup> | Velocidade da reação (mol.L<sup>-1</sup>.s<sup>-1</sup>) |
|---|---|---|---|
| 1 | 0,025 | 0,004 | 0,002 |
| 2 | 0,075 | 0,004 | 0,002 |
| 3 | 0,025 | 0,016 | 0,004 |

Sobre a equação de velocidade da reação, assinale a alternativa **CORRETA**.
  (A) A ordem global da reação é igual a 1/2.
  (B) A reação é de segunda ordem em relação ao reagente B.
  (C) A constante de velocidade da reação é igual a 0,02.
  (D) A reação é de primeira ordem em relação ao reagente A.
```

## P9314-Q035
- recorte: `_banco/pendentes/uft/P9314-Q035.png`
- motivos: tabela transcrita automaticamente — conferir

```
A Tabela a seguir contém alguns dos ácidos graxos mais comuns e seus respectivos valores de ponto de fusão:

| **Ácido Graxo** | **Estrutura** | **Ponto de Fusão (ºC)** |
|---|---|---|
| Ácido mirístico | CH(CH) COH 3 212 2 | 54 |
| Ácido palmítico | CH(CH) COH 3 214 2 | 63 |
| Ácido esteárico | CH(CH) COH 3 216 2 | 70 |
| Ácido oleico | CH(CH)CHCH(CH)COH 3 27 27 2 | 4 |
| Ácido linoleico | CH(CH)CHCHCHCHCH(CH)COH 3 24 2 27 2 | -5 |
| Ácido linolênico | CHCHCHCHCHCHCHCHCHCH(CH)COH 3 2 2 2 27 2 | -11 |

Analise as afirmativas a seguir em relação aos dados contidos na Tabela.

I. Os ácidos graxos apresentados são formados por moléculas com uma extremidade polar contendo o grupamento ácido carboxílico e por uma cadeia carbônica apolar.

II. Os ácidos oleico, linoleico e linolênico são isômeros constitucionais.

III. Os ácidos mirístico, palmítico e esteárico são ácidos graxos saturados e os ácidos oleico, linoleico e linolênico são ácidos graxos insaturados.

IV. Quando comparamos ácidos graxos com o mesmo número de átomos de carbono, quanto maior o grau de instauração, menor o ponto de fusão.

V. Ácidos graxos saturados mostrados na Tabela são líquidos à temperatura ambiente (25ºC).

Assinale a alternativa **CORRETA.**
  (A) Todas as afirmativas estão corretas.
  (B) Apenas as afirmativas I, III e IV estão corretas.
  (C) Apenas as afirmativas I, II, IV e V estão corretas.
  (D) Apenas as afirmativas I, II, III, e IV estão corretas.
```

## P9321-Q012
- recorte: `_banco/pendentes/uft/P9321-Q012.png`
- motivos: tabela transcrita automaticamente — conferir

```
No ano de 2025, o Prêmio Melhor Escolha, no Estado do Tocantins, deu destaque para a melhor internet banda larga com cobertura estadual. Durante o período de apuração foram identificados os seguintes dados:

**Velocidade Média de Downloads**

| **Operadora** | **Download** |
|---|---|
| Aranet | 132 Mega |
| Claro | 76 Mega |
| Conectam | 117 Mega |
| Oi | 155 Mega |
| Pronto Fibra | 129 Mega |
| Vivo | 177 Mega |

{{fonte:1}}

De acordo com os dados apresentados na tabela, assinale a afirmativa **CORRETA**.
  (A) A soma dos Mega das três últimas colocadas é maior que o dobro de Mega da primeira colocada.
  (B) A soma dos Mega das três últimas colocadas é igual ao dobro de Mega da primeira colocada.
  (C) A soma dos Mega das três últimas colocadas é menor que o dobro de Mega da primeira colocada.
  (D) A diferença entre os Mega da primeira colocada e da última é um valor menor que 50 Mega.
```

## P9322-Q014
- recorte: `_banco/pendentes/uft/P9322-Q014.png`
- motivos: tabela transcrita automaticamente — conferir

```
De acordo com o Censo do IBGE 2022, o Brasil possui um total de 5.570 municípios e 203.062.512 de população residente no país. Observe a tabela abaixo que apresenta informações sobre a faixa da população municipal, o número de municípios e a população residente.

| **FAIXA DA POPULAÇÃO MUNICIPAL/HABITANTES** | **NÚMERO DE MUNICÍPIOS** | **POPULAÇÃO RESIDENTE** |
|---|---|---|
| mais de 500 mil | 41 | 58.876.980 |
| de 100 mil a 500 mil | 278 | 56.768.154 |
| de 50 mil a 100 mil | 337 | 23.417.569 |
| de 20 mil a 50 mil | 1.053 | 31.986.964 |
| de 10 mil a 20 mil | 1.366 | 19.228.533 |
| de 5 mil a 10 mil | 1.171 | 8.341.946 |
| até 5 mil | 1.324 | 4.442.366 |

Analise as seguintes afirmativas:

I. Apesar de o maior número de municípios estar na faixa de até 5 mil habitantes, é também nela que se encontra a menor população residente. II. A maior população residente do país está concentrada em apenas 41 municípios.

III. A maioria dos municípios brasileiros possui população de até 50 mil habitantes.

Assinale a alternativa **CORRETA**:
  (A) Apenas a alternativa I e II estão corretas.
  (B) Apenas a alternativa I e III estão corretas.
  (C) Apenas a alternativa II e III estão corretas.
  (D) Totas as alternativas estão corretas.
```
