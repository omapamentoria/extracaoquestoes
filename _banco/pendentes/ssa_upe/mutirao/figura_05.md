# Mutirão ssa_upe — figura (18 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/ssa_upe.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P9685-Q030
- recorte: `_banco/pendentes/ssa_upe/P9685-Q030.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; 3 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Leia os quadrinhos a seguir:

{{img:1}}

Eles retratam com bom humor as seguidas e frustradas tentativas de implantação de uma forma de governo no Brasil do século XIX.
  (A) o ciclo econômico e a imigração.
  (B) a escravidão e o parlamentarismo.
  (C) o federalismo e a centralização política.

e) a modernização e o desenvolvimento do
```

## P9685-Q034
- recorte: `_banco/pendentes/ssa_upe/P9685-Q034.png`
- motivos: texto curto solto junto da imagem (“(Fonte: EMBRAPA)”): pode ser rótulo da figura — conferir

```
Na imagem SRTM a seguir, um excelente instrumental para a análise físico-geográfica das paisagens, tem-se um panorama geral da compartimentação de relevo do Estado de Pernambuco. Observe-a!

{{img:1}}

(Fonte: EMBRAPA)

Os compartimentos 1, 2 e 3, respectivamente, correspondem às seguintes designações:
  (A) Planalto da Borborema, Bacia do Jatobá e Maciço Residual de Triunfo.
  (B) Planalto da Borborema, Depressão Sertaneja e Chapada do Araripe.
  (C) Depressão Sertaneja, Planície do São Francisco e Chapada da Borborema.
  (D) Colinas da Zona da Mata, Depressão Sertaneja e Chapada do Araripe.
  (E) Serra da Borborema, Maciços Residuais e Pediplano Mesozoico.
```

## P9685-Q035
- recorte: `_banco/pendentes/ssa_upe/P9685-Q035.png`
- motivos: texto curto solto junto da imagem (“(Fonte: INMET)”): pode ser rótulo da figura — conferir

```
Sobre o território brasileiro, atuam, ao longo do ano, diversos sistemas atmosféricos, que acarretam regimes de chuvas específicos e situações de estabilidade atmosférica, com diminuição de precipitações. Um desses sistemas aparece na imagem de satélite a seguir, delimitado por linhas amarelas. Analise-a!

{{img:1}}

(Fonte: INMET)

Com relação a esse sistema, é **CORRETO** afirmar que
  (A) ocasiona o regime de chuvas de verão-outono em boa parte do Nordeste brasileiro, submetida aos rigores da semiaridez.
  (B) é responsável pelos pesados aguaceiros verificados na primavera, no Sul da Bahia, na faixa superúmida.
  (C) responde pelo tempo estável verificado no verão do Ceará e do Piauí, por influência da Frente Polar Atlântica.
  (D) se desloca até o Norte do Espírito Santo, ocasionando chuvas de inverno e temperaturas elevadas acima de 35ºC.
  (E) influencia os vórtices ciclônicos de baixos níveis que atingem Pernambuco no inverno, provocando fortes aguaceiros na Região Metropolitana do Recife.
```

## P9690-Q004
- recorte: `_banco/pendentes/ssa_upe/P9690-Q004.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; semelhança 0.874 com a questão 9911 do banco

```
Leia o texto e a imagem a seguir:

Apesar da semelhança, o *Thylacosmilus atrox* não tem parentesco evolutivo  
com o *Smilodon fatalis*, o representante máximo dos mamíferos  
superpredadores. Na verdade, explica Wroe, o *Smilodon* é resultado de um  
de, pelo menos, cinco “experimentos” independentes registrados na história  
evolutiva dos dentes-de-sabre, no decorrer da Era dos Mamíferos, que se  
estende por cerca de 65 milhões de anos. “Essas duas espécies estão  
separadas por, pelo menos, 125 milhões de anos de evolução”, afirma  
Wroe. “Sabe-se hoje que, do ponto de vista evolutivo, os *T. atrox* têm os marsupiais como parentes mais próximos”.

{{img:1}}

{{fonte:1}}

{{fonte:2}}

O fenômeno descrito no texto para as duas espécies, cujas características semelhantes se desenvolveram de forma independente, é denominado de
  (A) adaptação.
  (B) analogia.
  (C) camuflagem.
  (D) convergência evolutiva.
  (E) reprodução diferencial.
```

## P9690-Q011
- recorte: `_banco/pendentes/ssa_upe/P9690-Q011.png`
- motivos: texto curto solto junto da imagem (“CH<sub>3</sub>”): pode ser rótulo da figura — conferir; texto curto solto junto da imagem (“(I)  
(II)  
(III)”): pode ser rótulo da figura — conferir; semelhança 0.947 com a questão 8289 do banco

```
**QUÍMICA**

A figura apresenta a estrutura química de alguns metabólitos presentes no plasma humano. Sabe-se que dois desses metabólitos são importantes biomarcadores da atividade renal. O primeiro deles tem um eixo de simetria, enquanto o outro se apresenta, também, na forma de enol estabilizado por ressonância.

CH<sub>3</sub>

{{img:1}}

{{img:2}}

(I)  
(II)  
(III)

(IV)

Assinale a alternativa que apresenta esses dois metabólitos.
  (A) (I) e (II)
  (B) (II) e (III)
  (C) (III) e (IV)
  (D) (I) e (III)
  (E) (II) e (IV)
```

## P9690-Q012
- recorte: `_banco/pendentes/ssa_upe/P9690-Q012.png`
- motivos: imagem 1 pode estar cortada (o desenho continua fora do recorte) — conferir; imagem 2 pode estar cortada (o desenho continua fora do recorte) — conferir

```
Durante o preparo de solução aquosa 1,0 M de cloreto de alumínio (AlCl<sub>3</sub>), o laboratorista desconfiou que adicionou água em excesso. Para determinar a concentração da solução preparada, ele usou o sistema representado na figura ao lado e observou que o voltímetro indicou uma diferença de potencial igual a 0,04 V.

{{img:1}}

{{img:2}}

Assinale a alternativa que apresenta a concentração molar da solução-problema.
  (A) 0,01 M
  (B) 0,04 M
  (C) 0,06 M
  (D) 0,10 M
  (E) 0,50 M
```

## P9690-Q016
- recorte: `_banco/pendentes/ssa_upe/P9690-Q016.png`
- motivos: texto curto solto junto da imagem (“10 atm”): pode ser rótulo da figura — conferir

```
O Ácido metanoico é comumente conhecido como ácido fórmico, por ser responsável pelo ardor e pela coceira sentida na região picada por formigas. Ele também é muito importante para a indústria, principalmente para a fixação de cores em tecidos e curtumes, possuindo uma especificidade que o torna quimicamente importante: é o único ácido carboxílico que reage com alquenos para formar ésteres formiato. Atualmente, a sua produção ainda segue a técnica de Berthelot, em duas etapas. A primeira começa a partir da reação entre o monóxido de carbono e o hidróxido de sódio, em alta temperatura e pressão elevada, formando um produto orgânico que, na segunda etapa, reage com o ácido sulfúrico, conforme representação a seguir:

200°C 1ª Etapa:

CO + NaOH

10 atm

{{img:1}}

{{img:2}}

OH + Na<sub>2</sub>SO<sub>4</sub>

Sobre esse processo, assinale a alternativa **CORRETA**.
  (A) O produto da 1ª etapa é um sal, nomeado metanoato de sódio, que forma, na 2ª etapa, o ácido fórmico por reação de hidrólise.
  (B) O produto da 1ª etapa é um sal, nomeado carbonato de sódio, que forma, na 2ª etapa, o ácido fórmico por reação de esterificação.
  (C) O produto da 1ª etapa é um intermediário instável, que, na presença do ácido sulfúrico, reage por substituição e forma o ácido fórmico.
  (D) O produto da 1ª etapa é um éster, nomeado metanoato de sódio, que forma, na 2ª etapa, o ácido fórmico por reação de transesterificação.
  (E) O produto da 1ª etapa é uma base orgânica, que é neutralizado devido à presença do ácido sulfúrico, formando um sal inorgânico e o ácido fórmico.
```

## P9690-Q058
- recorte: `_banco/pendentes/ssa_upe/P9690-Q058.png`
- motivos: figura na pág. 31 depois da alternativa E foi descartada (não faz parte da questão) — conferir

```
Observe a imagem a seguir:

{{fonte:1}}

{{fonte:2}}

O escultor pernambucano Abelardo da Hora (1924-2014) foi um grande colaborador do Movimento de Cultura Popular de Pernambuco. Nessa escultura, o artista
  (A) criou uma nova maneira de apresentar o estilo de Candido Portinari.
  (B) destacou os diversos problemas morais e valores desconstruídos da estrutura social.
  (C) demonstrou as técnicas artísticas complexas dos escultores pernambucanos.
  (D) apresentou ao mundo técnica de cerâmica de Francisco Brennand.
  (E) denunciou a realidade socioeconômica da população brasileira.
```

## P9692-Q003
- recorte: `_banco/pendentes/ssa_upe/P9692-Q003.png`
- motivos: imagem 2 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
 que forma o saber histórico escolar, por meio da literatura didática, enfrenta o desafio colocado pela sociedade civil através da legislação e das políticas públicas. [...] Nossos resultados comprovaram que, mesmo após a exigência legal de presença da história e cultura indígena como constitutiva da história do Brasil, a narrativa presente na maioria dos livros didáticos não estabelece os indígenas como protagonistas e permanece reiterando certa memória histórica sobre a origem da nação. Memória pautada na correlação desigual entre atores, em que os portugueses são protagonistas de processos que se desenrolaram ao longo de nossa história e os indígenas são descritos como coadjuvantes exóticos, passivos e atemporais dessas ações. Percebe-se que a pretensão de substituição de uma memória da tradição por uma memória reivindicada pelos direitos recém-adquiridos precisa ir além da contribuição dos dispositivos legais e da produção historiográfica específica sobre a história indígena, reestruturando internamente a narrativa escolar sobre os personagens que construíram a história nacional em sua relação com a história mundial, de modo a propiciar a constituição de identidades contemporâneas que reconheçam a possibilidade de sua própria soberania, e não apenas a subjugação ao outro.

{{fonte:1}}

É verdade que um texto não se faz apenas de palavras, mas as palavras são um componente essencial para expressar

{{img:1}}

{{img:2}}

**Texto 6**, está alinhado à seguinte ideia do texto:

```

## P9692-Q025
- recorte: `_banco/pendentes/ssa_upe/P9692-Q025.png`
- motivos: imagem 2 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

{{img:2}}

Observe a foto a seguir, do Cemitério de Belém de São Francisco, no sertão pernambucano, e faça a leitura do texto que a requintadas que deixam os visitantes a imaginar como tais obras teriam sido erguidas em pleno sertão nordestino, tão carente de recursos (humanos, materiais e tecnológicos) no final do séc. XIX e início do XX.

{{fonte:1}}

{{fonte:2}}

A pesquisa histórica e arqueológica sobre esse patrimônio cultural constatou a
  (A) presença de estilos clássico, neogótico e eclético nas tumbas.
  (B) diversidade cultural, econômica e social do Vale do São Francisco.
  (C) hegemonia das práticas funerárias neoclássicas sobre as sertanejas.
  (D) influência protestante na construção de tumbas e catacumbas da necrópole.
  (E) pobreza relativa das práticas funerárias indígenas pré-coloniais.
```

## P9692-Q027
- recorte: `_banco/pendentes/ssa_upe/P9692-Q027.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Leia a seguir três trechos de poemas de Hesíodo (750 – 650 a.C.), um dos mais importantes poetas da literatura grega antiga.

{{img:1}}

que eram as melhores naqueles dias [...] e soltaram seus cintos [...] misturando-se aos deuses [...]” (*O catálogo das* *mulheres*).

Sobre esses trechos, assinale a alternativa **CORRETA**.
  (A) Todos eles representam mitos, ou seja, narrativas metafóricas da realidade.
  (B) A invocação às musas é um elemento indispensável à composição mitográfica.
  (C) A sociedade misógina da Grécia não aceitava mulheres em sua mitologia.
  (D) Mitos atêm-se à descrição do surgimento dos seres divinos, a chamada teogonia.
  (E) Só o último trecho é um mito, pois há efetiva interação entre deuses e humanos.
```

## P9692-Q030
- recorte: `_banco/pendentes/ssa_upe/P9692-Q030.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Observe imagem a seguir e leia o texto que a acompanha.

{{img:1}}

{{fonte:1}}

Entre 1509 e 1510, ao desenhar Mértola para o seu Livro das Fortalezas, Duarte de Armas, escudeiro da casa real de Dom Manuel I, fez uma anotação curiosa junto do edifício da Igreja

” – escreveu. Não escapou ao observador uma característica vital do templo cristão que domina a vila alentejana. É um dos documentais mais antigos da prática, certamente comum, de conversão de templos religiosos islâmicos.

{{fonte:2}}

A estrutura da igreja e a descrição feita pelo autor seiscentista testemunham a/o
  (A) carência de vestígios físicos da dominação moura em Portugal.
  (B) incorporação pacífica do Islam pelo Catolicismo português vitorioso.
  (C) fato de as formas arquitetônicas islâmicas não servirem às necessidades cristãs.
  (D) processo de perseguição religiosa e ressignificação de espaços sagrados.
  (E) eliminação do Islam e dos bens materiais durante a Reconquista.
```

## P9692-Q041
- recorte: `_banco/pendentes/ssa_upe/P9692-Q041.png`
- motivos: texto curto solto junto da imagem (“L”): pode ser rótulo da figura — conferir

```
L

{{img:1}}

No estamento — e ainda mais no elã familiar — este fato permanece oculto. Por exemplo, um nobre é sempre um nobre, um plebeu é sempre um plebeu, independentemente de qualquer outra relação que tenha. É uma qualidade inseparável de sua individualidade. A diferença entre o indivíduo e o indivíduo como um membro de uma classe, a causalidade da condição de vida do indivíduo, acontece apenas com o aparecimento da classe, que é, por sua vez, um produto da burguesia.

{{fonte:1}}

Assinale a alternativa que corresponda à **CORRETA** interpretação da passagem.
  (A) A classe, que é uma articulação da burguesia, corresponde, no mundo medieval, ao que era o plebeu.
  (B) O plebeu é uma figura social e, com o aparecimento da classe, torna-se explorado pela burguesia.
  (C) Produto da modernidade, a classe simboliza a cisão entre indivíduo particular e sua figura social.
  (D) Não obstante o advento da modernidade, a classe e o indivíduo particular permanecem inseparáveis.
  (E) A classe, produto do mundo moderno, transforma plebeus em burgueses durante o período medieval.
```

## P9694-Q007
- recorte: `_banco/pendentes/ssa_upe/P9694-Q007.png`
- motivos: texto curto solto junto da imagem (“***Prateleira 3***”): pode ser rótulo da figura — conferir

```
Latas de conserva nos tamanhos pequeno, médio e grande estão acomodadas em três prateleiras, como aparece representado na figura a seguir. Numa avaliação do peso contido em cada prateleira, Alice concluiu que

tem 1,8 kg na primeira, 2,2 kg na segunda e 1,7 kg na terceira prateleira.

***Prateleira 1***

***Prateleira 2***

***Prateleira 3***

{{img:1}}

Qual é a massa, em gramas, da lata de conserva de tamanho médio?
  (A) 250 g
  (B) 300 g
  (C) 350 g
  (D) 400 g
  (E) 450 g
```

## P9698-Q014
- recorte: `_banco/pendentes/ssa_upe/P9698-Q014.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
{{img:1}}

Um *drone*, partindo de um ponto A, deslocou-se na direção nordeste e,  
em seguida, na direção sudeste. Esses dois deslocamentos estão

```

## P9700-Q006
- recorte: `_banco/pendentes/ssa_upe/P9700-Q006.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Texto para as questões 6 e 7.

Alfred Nobel (1833 – 1896) talvez seja um dos cientistas mais citados do mundo, de forma indireta. Sim, porque cientistas da atualidade buscam ganhar o prêmio que leva seu nome, o Prêmio Nobel. Ele desenvolveu o trinitrotolueno, conhecido também como TNT. Tal invenção possibilitou diversos avanços, como na área da construção, na abertura de túneis, mas também apresentou uma faceta, sendo eventualmente usada para fins não positivos.

{{img:1}}

Leia o texto a seguir.

Provavelmente a Floresta Amazônica agora também esteja contribuindo para o aquecimento do Planeta, segundo análise inédita realizada por mais de 30 cientistas.

Durante anos, pesquisadores vêm expressando preocupação com o fato de que o aumento das temperaturas, a estiagem e o desmatamento estão reduzindo a capacidade da maior floresta tropical do mundo de absorver dióxido de carbono da atmosfera, contribuindo para a redução da quantidade existente no local em decorrência das atividades humanas.

{{fonte:1}}

Na tabela a seguir, estão as causas e efeitos relacionados ao agravamento do processo citado no texto.

**Causa**  
I - áreas de várzeas secas e compactação do  
solo devido à exploração madeireira  
II - produção de gado de corte em pastagem III - incêndios florestais  
IV - desmatamento e diminuição da área de floresta

Relacione as colunas e assinale a alternativa **CORRETA**:
  (A) I – C; II – B; III – D; IV – A
  (B) I – B; II – C; III – A; IV – D
  (C) I – A; II – D; III – C; IV – B
  (D) I – B; II – A; III – D; IV – C
  (E) I – D; II – C; III – B; IV – A
```

## P9700-Q008
- recorte: `_banco/pendentes/ssa_upe/P9700-Q008.png`
- motivos: texto curto solto junto da imagem (“**A**”): pode ser rótulo da figura — conferir

```
Num diagrama climático, são apresentadas informações sobre o clima de uma determinada região ou bioma. As informações contidas, como temperatura e precipitação, são importantes para fornecer subsídios que ajudarão as pessoas a compreenderem melhor as condições do meio. Em estudos de Ecologia, os dados climáticos são fundamentais para analisar a dinâmica populacional de espécies vegetais e animais e as características dos ecossistemas, quanto à estrutura da comunidade.

Observe os diagramas a seguir.

**A**

{{img:1}}

{{fonte:1}}

Que biomas e tipos de vegetação esses diagramas indicam?
  (A) Em A, bioma Mata Atlântica com floresta tropical pluvial e, em B, bioma Amazônia com floresta tropical pluvial.
  (B) Em A, bioma Pantanal com mosaico de matas, cerradões e savanas e, em B, bioma Cerrado com floresta estacional e campo.
  (C) Em A, bioma Amazônia com floresta tropical pluvial e, em B, bioma Caatinga com vegetação com poucas folhas e adaptadas para os períodos de secas.
  (D) Em A, bioma Pantanal com mosaico de matas, cerradões e savanas e, em B, bioma Mata Atlântica com floresta tropical pluvial.
  (E) Em A, bioma Caatinga com vegetação com poucas folhas e adaptadas para os períodos de secas e, em B, bioma Cerrado com floresta estacional e campo.
```

## P9708-Q014
- recorte: `_banco/pendentes/ssa_upe/P9708-Q014.png`
- motivos: texto curto solto junto da imagem (“Fonte: *Braindead Brocolli*”): pode ser rótulo da figura — conferir

```
O Jogo “Punhos de Repúdio”, da *BrainDead* *Broccoli*, foi lançado recentemente para várias plataformas. Nele, existe uma pandemia fictícia, provocada por um vírus para o qual não existe cura. Cientistas do mundo inteiro buscam encontrar uma vacina eficaz. No entanto, na ânsia de retomar antigos estilos de vida, algumas pessoas passam a defender um tratamento não comprovado cientificamente, com base em uma substância fictícia denominada “Nucleoroquina”, usada na Medicina Nuclear para outra finalidade.

{{img:1}}

Fonte: *Braindead Brocolli*

Na imagem usada para divulgação do jogo na internet, a “Nucleoroquina” é apresentada como a “Verdadeira Cura” e tem, na sua embalagem, o símbolo trifólio, que indica a ocorrência de emissões radioativas. O mau uso da radioatividade, como no caso apresentado, pode causar sérios prejuízos à saúde. Daí, a necessidade de ter uma sociedade cientificamente alfabetizada para evitar esse tipo de exploração indevida.

Diante do exposto, assinale a alternativa **CORRETA**.
  (A) O trifólio usado na embalagem indica que a “Nucleoroquina” emite radiações gama, que são letais aos vírus, mas benéficas para o ser humano.
  (B) A “Nucleoroquina” foi cientificamente testada para outra doença e, portanto, é seguro seu uso para tratar a doença que se transformou em pandemia.
  (C) A ideia central dos adeptos do uso de “Nucleoroquina” está associada ao fato de a radioatividade ser amplamente empregada como vermífugo.
  (D) A utilização do trifólio na embalagem indica que a “Nucleoroquina” emite partículas alfa, que têm alto poder de penetração, matando o vírus causador da pandemia.
  (E) O uso do trifólio, que é um símbolo reconhecido, induz as pessoas a pensarem que a “Nucleoroquina” é um medicamento que tem eficácia cientificamente comprovada.
```
