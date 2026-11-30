# Mutirão uea — figura (21 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/uea.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7892-Q058
- recorte: `_banco/pendentes/uea/P7892-Q058.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Um terreno retangular ABCD, com 30 m de comprimento, será utilizado como espaço comunitário para aulas de artesanato. Nesse terreno, serão construídos um galpão, uma cozinha e banheiros (W). Os banheiros ocuparão uma área de 12 m<sup>2</sup> e a cozinha terá 24 m<sup>2</sup> de área.

{{img:1}}

*fora de escala*

A área destinada ao galpão será de
  (A) 333 m<sup>2</sup>.
  (B) 324 m<sup>2</sup>.
  (C) 342 m<sup>2</sup>.
  (D) 351 m<sup>2</sup>.
  (E) 360 m<sup>2</sup>.
```

## P7892-Q059
- recorte: `_banco/pendentes/uea/P7892-Q059.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Para sustentar uma prateleira, foi fixada na parede uma estrutura de metal no formato de um triângulo retângulo ABC, reto em A, com BC = 20 cm, AB = x cm e AC = 12 cm. A figura mostra o perfil dessa estrutura.

{{img:1}}

*fora de escala*

Sabendo que largura da prateleira, que ficará apoiada

\(\frac{a}{AB}\)

sobre o lado da estrutura de metal, tem 14 cm a mais do que o próprio lado AB, a medida da largura dessa prateleira é
  (A) 22 cm.
  (B) 25 cm.
  (C) 20 cm.
  (D) 28 cm.
  (E) 30 cm.
```

## P7892-Q063
- recorte: `_banco/pendentes/uea/P7892-Q063.png`
- motivos: texto curto solto junto da imagem (“(https://canoadetolda.org.br)”): pode ser rótulo da figura — conferir

```
A fotografia mostra um barco de massa 140 kg conduzido, em um rio, por um pescador de massa 80 kg.

{{img:1}}

(https://canoadetolda.org.br)

Considere que, no instante em que a fotografia foi tirada, o barco estava com aceleração de 0,50 m/s<sup>2</sup>. Nesse instante, a intensidade da resultante das forças que atuavam sobre esse barco era de
  (A) 440 N.
  (B) 30 N.
  (C) 40 N.
  (D) 110 N.
  (E) 90 N.
```

## P7892-Q076
- recorte: `_banco/pendentes/uea/P7892-Q076.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Lixo eletrônico é o termo utilizado para designar qualquer equipamento eletrônico descartado e que não tem mais utilidade. O quadro apresenta características de alguns metais empregados na fabricação de equipamentos eletrônicos.

{{img:1}}

Considerando as informações descritas na tabela, os metais cuja recuperação apresenta relevância econômica são:
  (A) ouro e cobre.
  (B) ouro e ferro.
  (C) chumbo e ferro.
  (D) alumínio e cobre.
  (E) alumínio e chumbo.
```

## P7895-Q019
- recorte: `_banco/pendentes/uea/P7895-Q019.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; sem gabarito; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
Observe a tabela com dados da exportação brasileira de borracha entre 1822 e 1860.

{{img:1}}

{{fonte:1}}

O crescimento verificado nessas exportações a partir dos dados de 1850 é explicado pela
  (A) independência das colônias britânicas na Ásia, que deixaram de fornecer borracha para as fábricas inglesas.
  (B) criação da borracha asfáltica e pelo avanço dos projetos urbanísticos de recapeamento das vias de rodagem.
  (C) eclosão da Guerra de Secessão, que provocou a redução da exportação norte-americana de borracha.
  (D) invenção do processo de galvanização da borracha e pelo desenvolvimento da indústria de veículos.
  (E) anexação do Acre, o que permitiu a intensificação das atividades de extração do látex na região amazônica.
```

## P7895-Q037
- recorte: `_banco/pendentes/uea/P7895-Q037.png`
- motivos: texto curto solto junto da imagem (“Considere as matrizes”): pode ser rótulo da figura — conferir

```
{{img:1}}

Considere as matrizes

e C = BA, em que m é um

número real.

Sabendo que c<sub>23</sub> = 4, o valor de m é
  (A) 2.
  (B) 3.
  (C) 4.
  (D) 5.
  (E) 6.
```

## P7898-Q031
- recorte: `_banco/pendentes/uea/P7898-Q031.png`
- motivos: texto curto solto junto da imagem (“(http://cifonauta.cebimar.usp.br)”): pode ser rótulo da figura — conferir

```
A imagem ilustra estruturas do sistema ambulacral de alguns animais aquáticos.

{{img:1}}

(http://cifonauta.cebimar.usp.br)

O filo ao qual pertence o animal ilustrado na imagem e a função das estruturas do sistema ambulacral indicadas pelas setas são, respectivamente,
  (A) equinodermos – atuar na locomoção.
  (B) protocordados – atuar na digestão.
  (C) artrópodes – atuar na respiração.
  (D) cnidários – atuar na excreção.
  (E) platelmintos – atuar na circulação.
```

## P7904-Q014
- recorte: `_banco/pendentes/uea/P7904-Q014.png`
- motivos: texto curto solto junto da imagem (“(www.umsabadoqualquer.com)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 14**

Analise a tirinha de Carlos Ruas.

{{img:1}}

(www.umsabadoqualquer.com)

Historicamente, a transformação retratada na tirinha está associada
  (A) à preservação das narrativas míticas como principal referência para a interpretação dos fenômenos naturais.
  (B) ao fortalecimento da participação dos cidadãos nos debates públicos das cidades-Estado.
  (C) à valorização das tradições ancestrais como critério predominante para a produção do conhecimento.
  (D) à difusão de crenças segundo as quais os acontecimentos da natureza dependiam da vontade dos deuses.
  (E) à elaboração de explicações racionais para compreender os fenômenos da natureza e a realidade humana.
```

## P7904-Q017
- recorte: `_banco/pendentes/uea/P7904-Q017.png`
- motivos: texto curto solto junto da imagem (“(www.uffizi.it)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 17**

Analise a obra “O nascimento de Vênus”, pintada pelo renascentista Sandro Botticelli em 1485.

{{img:1}}

(www.uffizi.it)

A temática dessa obra demonstra que, no Renascimento,
  (A) os artistas rejeitavam qualquer manifestação cultural de sociedades que os antecederam.
  (B) a produção artística voltou-se principalmente para a representação do amor cortês dos trovadores medievais.
  (C) a valorização de figuras estilizadas de expressões rígidas dispensava as noções de anatomia do corpo humano.
  (D) o interesse pela cultura greco-romana contribuiu para a retomada de temas da mitologia clássica.
  (E) os pintores abandonaram as representações da figura humana em favor de símbolos religiosos.
```

## P7904-Q019
- recorte: `_banco/pendentes/uea/P7904-Q019.png`
- motivos: texto curto solto junto da imagem (“(www.vidadesuporte.com.br)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 19**

Analise a tirinha de André Farias.

{{img:1}}

(www.vidadesuporte.com.br)

Sobre a ética, a tirinha representa
  (A) o respeito às normas institucionais como fundamento das condutas individuais.
  (B) a importância da empatia para o convívio harmonioso entre estudantes.
  (C) a incoerência entre o tema da avaliação e a conduta adotada pelo estudante.
  (D) a relevância dos princípios éticos independentemente das condutas individuais.
  (E) o reconhecimento das relações democráticas presentes nas instituições de ensino.
```

## P7904-Q049
- recorte: `_banco/pendentes/uea/P7904-Q049.png`
- motivos: texto curto solto junto da imagem (“(https://amazonasatual.com.br)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 49**

Como os rios do Amazonas podem eventualmente ter pouca profundidade, o melhor propulsor mecânico para uma canoa é a rabeta longa, apresentada na imagem.

{{img:1}}

(https://amazonasatual.com.br)

Um pescador fez uma viagem com sua canoa mecanizada para visitar um amigo. Durante essa viagem, que levou 1h, o trajeto percorrido pela canoa ao longo do rio foi retilíneo. O gráfico mostra as velocidades desenvolvidas por essa canoa em relação às margens do rio.

{{img:2}}

A distância percorrida durante essa viagem foi de
  (A) 10 km.
  (B) 12 km.
  (C) 15 km.
  (D) 16 km.
  (E) 18 km.
```

## P7904-Q056
- recorte: `_banco/pendentes/uea/P7904-Q056.png`
- motivos: texto curto solto junto da imagem (“(www.museudafarmaciadeniteroi.com.br)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 56**

Analise a propaganda publicada em 1914 na *Revista Careta*, anunciando uma pastilha que apresentava substâncias que promoviam o alívio de dores de garganta.

{{img:1}}

(www.museudafarmaciadeniteroi.com.br)

A antisepsia volátil anunciada na propaganda sugere que substâncias aromáticas presentes nas pastilhas evaporavam facilmente e atingiam a garganta por meio de seus vapores.

A maior volatilidade dessas substâncias está relacionada ao fato de que suas moléculas apresentam
  (A) ligações covalentes de alta intensidade.
  (B) interações intermoleculares fracas.
  (C) massas moleculares elevadas.
  (D) temperaturas de ebulição elevadas.
  (E) polaridades elevadas.
```

## P7905-Q013
- recorte: `_banco/pendentes/uea/P7905-Q013.png`
- motivos: texto curto solto junto da imagem (“(www.acaricatura.com.br)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 13**

Analise a charge do cartunista Toni D´Agostinho.

{{img:1}}

(www.acaricatura.com.br)

A crítica presente na charge faz referência à
  (A) vinculação da expansão ultramarina à política de acumulação mercantil.
  (B) organização das relações coloniais segundo princípios de livre comércio.
  (C) ampliação das economias coloniais por meio das manufaturas.
  (D) transferência da administração comercial para as elites coloniais.
  (E) redução da dependência econômica entre colônias e metrópoles.
```

## P7905-Q023
- recorte: `_banco/pendentes/uea/P7905-Q023.png`
- motivos: texto curto solto junto da imagem (“(https://educa.ibge.gov.br)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 23**

Analise o gráfico que apresenta a proporção da população residente no Brasil, segundo grupos de idade (%), de 1980 a 2022.

{{img:1}}

{{img:2}}

(https://educa.ibge.gov.br)

Com base nos dados do gráfico e em conhecimentos acerca da população brasileira, no período retratado, houve
  (A) redução do número de jovens, resultado de políticas de controle de natalidade.
  (B) redução do número de jovens, resultado das baixas taxas de mortalidade infantil.
  (C) aumento do número de idosos, resultado das melhores condições higiênico-sanitárias.
  (D) aumento do número de adultos, resultado das mudanças nos padrões de consumo.
  (E) aumento do número de adultos, resultado das baixas taxas de natalidade.
```

## P7905-Q045
- recorte: `_banco/pendentes/uea/P7905-Q045.png`
- motivos: texto curto solto junto da imagem (“pré-industrial (1850-1900)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 45**

O gráfico mostra que, em 2024, a temperatura média global da Terra ultrapassou a marca simbólica de 1,5 ºC acima da temperatura média do período pré-industrial.

Temperatura média global por ano, comparada com a média

pré-industrial (1850-1900)

{{img:1}}

{{fonte:1}}

Os valores em graus Celsius das variações da temperatura, apresentadas na coluna à esquerda do gráfico, convertidas em graus Fahrenheit e em ordem crescente são
  (A) 0,4; 0,8 e 1,2.
  (B) 0,6; 1,2 e 1,8.
  (C) 0,9; 1,8 e 2,7.
  (D) 1,2; 2,4 e 3,2.
  (E) 1,5; 3,0 e 4,5.
```

## P7905-Q057
- recorte: `_banco/pendentes/uea/P7905-Q057.png`
- motivos: texto curto solto junto da imagem (“(http:\\static.even3.com)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 57**

Em uma competição entre alunos para o lançamento de foguetes construídos com garrafas PET, foi proposta uma construção representada no esquema da figura.

{{img:1}}

(http:\\static.even3.com)

Nessa proposta de foguete, o propulsor deveria ter a pressão gerada por uma reação química entre o ácido acético (CH<sub>3</sub>COOH) contido no vinagre e o bicarbonato de sódio (NaHCO<sub>3</sub>).

O alcance do foguete depende, entre outros fatores, da pressão gerada pela produção do dióxido de carbono, conforme a reação a seguir.

CH<sub>3</sub>COOH (aq) + NaHCO<sub>3</sub> (s)

CH<sub>3</sub>COONa (aq) + CO<sub>2</sub> (g) + H<sub>2</sub>O (ℓ)

Considerando que a massa de bicarbonato de sódio e o volume de vinagre utilizados pelos competidores sejam os mesmos, o foguete que atingirá mais rapidamente a pressão interna necessária para o lançamento será o construído pelo competidor que utilizar
  (A) vinagre previamente resfriado.
  (B) vinagre previamente aquecido.
  (C) bicarbonato de sódio em cristais maiores.
  (D) bicarbonato de sódio previamente dissolvido em água.
  (E) garrafa PET com maior capacidade volumétrica.
```

## P7905-Q060
- recorte: `_banco/pendentes/uea/P7905-Q060.png`
- motivos: figura na pág. 22 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 22 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 22 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 23 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T 1** **exTo** Meteram-me a mim e a mais trezent”): conferir se é desta questão

```
**QuEsT ãO 60**

Em um experimento sobre termoquímica, um professor preparou o seguinte roteiro:

– Colocar uma ponta de espátula de permanganato de

potássio (KMnO<sub>4</sub>) sobre uma tela de amianto;  
– Pingar 5 gotas de glicerina (C<sub>3</sub>H<sub>8</sub>O<sub>3</sub>) sobre o permanganato

de potássio;  
– Afastar-se.

A figura ilustra o experimento.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

Considerando que o experimento utiliza um sal oxidante que pode manchar a pele e que a reação produz uma chama roxa e vapores potencialmente irritantes, além do uso de avental de mangas compridas, os equipamentos de proteção individual (EPI) que os alunos devem utilizar são
  (A) luvas de látex e extintor de incêndio.
  (B) luvas de látex e máscara de proteção respiratória.
  (C) óculos de proteção e extintor de incêndio.
  (D) máscara de proteção respiratória e sistema de ventilação.
  (E) óculos de proteção e sistema de ventilação. **REDAÇãO T 2 exTo**
```

## P7906-Q012
- recorte: `_banco/pendentes/uea/P7906-Q012.png`
- motivos: texto curto solto junto da imagem (“(www.climatecentral.org)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 12**

Leia o infográfico publicado pelo site Climate Central, uma organização sem fins lucrativos que analisa e divulga informações sobre ciência climática.

{{img:1}}

(www.climatecentral.org)

O objetivo principal do infográfico é
  (A) alertar sobre o impacto das alterações climáticas no crescimento físico das crianças.
  (B) descrever os riscos enfrentados por crianças durante desastres climáticos.
  (C) denunciar a falta de abrigos públicos para crianças durante desastres climáticos.
  (D) propor condutas para acolher crianças em situações de desastres climáticos.
  (E) incentivar a participação de crianças em ações ambientais.
```

## P7906-Q018
- recorte: `_banco/pendentes/uea/P7906-Q018.png`
- motivos: texto curto solto junto da imagem (“(www.facebook.com)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 18**

Analise a charge da espanhola Flavia Álvarez-Pedrosa, publicada no contexto da Copa do Mundo de Futebol de 2026.

{{img:1}}

(www.facebook.com)

A charge faz alusão à
  (A) substituição das fronteiras nacionais por formas de integração baseadas em eventos esportivos internacionais.
  (B) dificuldade de conciliar a realização de competições globais com a preservação das identidades nacionais.
  (C) flexibilização de políticas migratórias para promover a circulação de trabalhadores entre os países durante as competições mundiais.
  (D) coexistência entre eventos esportivos mundiais e mecanismos de vigilância e controle das migrações.
  (E) importância dos grandes eventos esportivos na redução das desigualdades entre diferentes regiões do planeta.
```

## P7906-Q026
- recorte: `_banco/pendentes/uea/P7906-Q026.png`
- motivos: texto curto solto junto da imagem (“(https://atlasescolar.ibge.gov.br.)”): pode ser rótulo da figura — conferir

```
**QuEsT ãO 26**

Examine o mapa-múndi que apresenta as alianças regionais em diferentes continentes.

{{img:1}}

(https://atlasescolar.ibge.gov.br.)

Essas alianças regionais cartografadas no mapa correspondem
  (A) à união multilateral entre os países do G20, que possuem a função de debater o fortalecimento da econômica global.
  (B) ao Grupo dos Sete, que compartilham ações de segurança e proteção mútua entre os países-membros.
  (C) aos entrepostos comerciais, que se constituem como importantes centros logísticos para dinamizar os fluxos de bens e mercadorias pelo globo.
  (D) aos blocos econômicos, que estabelecem relações de cooperação para o comércio e para o desenvolvimento econômico entre os países-membros.
  (E) às zonas de união monetária, que estabelecem as áreas geográficas onde os países-membros compartilham uma mesma moeda oficial.
```

## P7906-Q060
- recorte: `_banco/pendentes/uea/P7906-Q060.png`
- motivos: figura na pág. 22 depois da alternativa E foi descartada (não faz parte da questão) — conferir; figura na pág. 23 depois da alternativa E foi descartada (não faz parte da questão) — conferir; há texto depois das alternativas (“**T** **1** **exTo** O uso de álcool e drogas entr”): conferir se é desta questão

```
**QuEsT ãO 60**

A nafta é um dos derivados do petróleo utilizados como matéria-prima da indústria petroquímica. Nessa indústria, hidrocarbonetos presentes na nafta são transformados em moléculas menores, como eteno e propeno, que atuam como monômeros na produção de polímeros, como o polietileno e o polipropileno, empregados na fabricação de embalagens plásticas para alimentos.

{{fonte:1}}

{{fonte:2}}

{{fonte:3}}

A transformação da nafta em moléculas menores é realizada por meio do processo denominado
  (A) destilação fracionada.
  (B) polimerização.
  (C) craqueamento.
  (D) isomerização.
  (E) alquilação. **REDAÇãO**
```
