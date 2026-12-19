# Auditoria de gabarito — simulados Bernoulli (drive antigo)

*Rodada de 18/12/2026 (ordem do Matheus). Banco de partida: `Banco-de-questoes`, ramo `claude/busy-tesla-cibdm3`. PRs: #139 (2019) a #146 (2026), todos sem merge.*

## 1. Resposta curta

- **6.035 questões Bernoulli** estavam no banco (simulados 2019–2026, todas sem `prova_completa`). Reconferi o gabarito de todas contra a folha oficial da própria Bernoulli.
- **157 gabaritos estavam errados no banco** (2,6%). Em cada uma o comentário foi apagado (8 campos vazios), a questão continua publicada com o gabarito certo e entrou em `final/comentarios_a_refazer_2026-12_bernoulli.json` (um por PR).
- Gabarito conferido ao todo em **10.165 questões** (6.006 que já estavam no banco + as novas lidas do PDF). Só 22 não tinham folha de gabarito legível (ver seção 6).
- Dois achados estruturais que explicam boa parte dos erros: (a) **56 questões do simulado 5/2023 dia 2 (P3270) estavam com a folha do volume 6** (a folha do vol. 6 está arquivada na pasta do vol. 5 no drive e o catálogo ligou a prova à folha errada); (b) as provas curtas, extraídas pela metade na rodada rápida (P3297, P3291, P3208, P3279, P3285), tinham quase todos os gabaritos trocados.
- Outro achado: **todos os simulados 2024 e 2025 estavam rotulados `Simulado Bernoulli 3`** (`simulado_n = 3`), e 2026 `Simulado Bernoulli 1`; os rótulos foram corrigidos pelo nome da pasta (ex.: `Simulado Bernoulli 0`, `... 7`, `... extra`). Sem isso, nomes de prova completa colidiriam.

## 2. Como foi conferido (duas fontes oficiais + conteúdo)

1. **Folha de gabarito** (a página das bolinhas de cada PDF de gabarito/resolução da casa): lida por duas leituras independentes — vetores do PDF (`gab_bernoulli.py`, `le`) e pixels da página renderizada (`le_b`) — que têm de dar exatamente o mesmo resultado. Também lê "ANULADA" quando a linha traz esse selo.
2. A folha é escolhida pelo **ano + volume** (cabeçalho "VOLUME n" do próprio PDF, ou o nome da pasta), **não** pelo vínculo do catálogo, que troca dias e volumes em alguns casos. Folha do inglês/espanhol (questões 1–5) só vale para o idioma da questão.
3. **Resolução oficial** (o texto "QUESTÃO NN … Alternativa X Resolução: …" que vem no mesmo PDF): a letra do título da resolução tem de concordar com a folha. Dos 10.165 gabaritos, a resolução pôde ser lida automaticamente em 10.033 e a letra do título concorda com a folha em todos eles; 130 não têm texto de resolução legível (só a folha; 95 são do simulado 4/2023 dia 1, P3265, cuja resolução não tem texto) e 2 divergiram (abaixo). A leitura automática do texto da resolução às vezes sai da ordem das colunas; as 2 divergências que apareceram (P3149-Q004-ESP e P3149-Q040, simulado 2/2019) foram resolvidas lendo a resolução: valem C e B, iguais à folha.
4. **Conferência pelo conteúdo** dos gabaritos que mudaram: para cada um dos 157, 82 têm título e conclusão da resolução oficial coincidindo com a folha (leitura automática do corpo do texto) e os outros 75 eu li/resolvi à mão. Resolvi contas das exatas (ex.: 2023/5-d2 Q139 intervalo do preço = 15≤P≤25 (B); Q144 cebolas = 4 kg (C); Q153 Pitágoras 130 cm (B); Q163 140 cm² (D); Q166 escala 1:100 000 (C); Q173 14,4 nm (B); Q175 magnitude 5,0 (E); 2023/7-d2 Q120 dínamo → usina hidrelétrica (C); 2023/8-d2 Q150 escala 1:20 000 000 (E) e Q154 magnitude 7,08 (D); 2024/3 Q136 massa 4 925 g (B) e Q150 2,41 milhões (A); 2024/2 Q140 desvalorização 24,65% (D), Q159 R$ 150,00 (D), Q172 255 (E), Q174 11:24 (D)). Em todas a folha estava certa e o banco errado. Questões de língua: li o texto e a resolução (ex.: 2019/4 espanhol Q2 "exquisita comida" e ambiente → A; 2019/2 inglês Q1 celulares → E).
5. Nenhuma questão publicada recebeu gabarito de fonte não oficial. Questão sem folha legível **não foi publicada** (seção 6).

## 3. Resultado por ano

| ano | PDFs | lidos | questões conferidas | já no banco | gabaritos errados no banco | destes, título+conclusão da resolução coincidem | PR |
|---|---|---|---|---|---|---|---|
| 2019 | 10 | 10 | 923 | 820 | **12** | 7 | #139 |
| 2020 | 8 | 8 | 739 | 629 | **1** | 1 | #140 |
| 2021 | 16 | 16 | 1479 | 1122 | **16** | 15 | #141 |
| 2022 | 16 | 16 | 1480 | 1211 | **10** | 7 | #142 |
| 2023 | 18 | 18 | 1665 | 1157 | **76** | 29 | #143 |
| 2024 | 13 | 13 | 1200 | 681 | **32** | 20 | #144 |
| 2025 | 16 | 15 | 1385 | 278 | **6** | 1 | #145 |
| 2026 | 16 | 14 | 1294 | 148 | **4** | 2 | #146 |

### Gabaritos errados por prova (maiores grupos)

| prova | ano | gabaritos errados | comentário |
|---|---|---|---|
| P3270 | 2023 | 56 | folha do vol. 6 usada no vol. 5 |
| P3297 | 2024 | 15 | prova curta no banco antigo, gabaritos trocados |
| P3291 | 2024 | 11 | prova curta no banco antigo |
| P3208 | 2021 | 9 | prova curta (9 questões) no banco antigo |
| P3157 | 2019 | 5 | idioma 1–5 e erros isolados |
| P3279 | 2023 | 5 | prova curta no banco antigo |
| P3285 | 2023 | 5 | prova curta no banco antigo |
| P3161 | 2019 | 4 | idioma 1–5 e erros isolados |
| P3205 | 2021 | 4 | idioma 1–5 e erros isolados |
| P3265 | 2023 | 4 | idioma 1–5 e erros isolados |
| P3388 | 2026 | 4 | idioma 1–5 e erros isolados |
| P3290 | 2024 | 3 | idioma 1–5 e erros isolados |

### Ids por ano (todos com comentário apagado)

- **2019 (12):** 104034, 104033, 104196, 104354, 104356, 104351, 104353, 104355, 104515, 104517, 104514, 104516
- **2020 (1):** 105362
- **2021 (16):** 107312, 107303, 107803, 107807, 107802, 107806, 107889, 107980, 107981, 107982, 107983, 107984, 107985, 107986, 107987, 107988
- **2022 (10):** 108477, 108476, 108618, 108617, 108766, 108765, 109240, 109239, 109392, 109391
- **2023 (76):** 110364, 110510, 110635, 110634, 110922, 110924, 110921, 110923, 111150, 111152, 111153, 111154, 111155, 111156, 111157, 111158, 111159, 111160, 111161, 111162, 111163, 111164, 111167, 111169, 111170, 111171, 111172, 111173, 111174, 111177, 111178, 111179, 111181, 111182, 111183, 111184, 111185, 111187, 111188, 111189, 111190, 111191, 111195, 111196, 111197, 111198, 111199, 111200, 111201, 111202, 111203, 111204, 111205, 111206, 111207, 111208, 111209, 111210, 111211, 111212, 111213, 111214, 111215, 111216, 111353, 111352, 111439, 111440, 111441, 111442, 111444, 111511, 111512, 111513, 111516, 111517
- **2024 (32):** 112485, 112484, 112490, 112560, 112562, 112564, 112565, 112566, 112567, 112569, 112570, 112571, 112572, 112573, 112580, 112654, 112655, 112657, 112658, 112659, 112660, 112661, 112662, 112663, 112664, 112665, 112666, 112667, 112668, 112669, 112674, 112673
- **2025 (6):** 113431, 113429, 113430, 113553, 113554, 113556
- **2026 (4):** 113666, 113668, 113670, 113672

## 4. Questões anuladas pela própria Bernoulli

A folha traz o selo ANULADA (ou deixa a linha sem marca e a resolução diz "Questão anulada / não possui gabarito"). Entram com gabarito `anulada` e nota em `final/notas_gabarito_bernoulli.json`: P3239-Q099 (2022/6 d2), P3287-Q116 (2024/0 d2), P3326-Q162 e P3336-Q157 (2025). Outras anuladas (ex.: P3239-Q145, P3173-Q174, P3330-Q118…) fazem parte de provas ainda com pendências e entram quando a prova fechar.

## 5. Provas completas

Ver o PR de cada ano. Um simulado só vale como completo com os dois dias. Fechado nesta rodada: **Bernoulli 2022 simulado 2 (dia 1 e dia 2)**. Dia 1 fechado (sem nenhuma pendente) em vários outros simulados; os dias 2 têm de 8 a 25 questões pendentes cada (fórmula/figura/tabela a conferir no recorte) — custo medido: cerca de 1 leitura de recorte por questão.

## 6. Ficaram de fora (e por quê)

| PDF | motivo |
|---|---|
| P3210, P3211, P3212, P3213 (2021, simulado 8) | categoria E: sem gabarito oficial no drive (regra das duas fontes não aplicada nesta rodada) |
| P3308, P3312, P3313 (2024, simulados 5 e 6) | categoria E: PDF escaneado/sem texto → lista "fora – OCR depois" |
| P3321 (2025, simulado 1 dia 1) | a folha de gabarito (P3323) é imagem escaneada; só o dia 2 foi lido. OCR depois |
| P3363 (2026, simulado 0 dia 2) | a folha/resolução (P3360) não está no drive (sem ID); fora |
| P3376 (2026, simulado 4 dia 1) | a folha de gabarito (P3377) é escaneada; fora (OCR depois) |

## 7. Arquivos desta rodada

- Ferramentas: `ferramentas_nuvem/fabrica/mutirao_bernoulli/` (`gab_bernoulli.py`, `folhas.py`, `resolucao.py`, `bern_gab.py`, `audita_banco.py`, `lista_corrigidos.py`, `lote.sh`…). `roda_lote.py`, `verifica_lote.py`, `integra.py` e `publica.py` ganharam um ramo "Bernoulli".
- Dados: `_banco/fabrica/bernoulli/` (`audita_banco.json`, `corrigidos.json` com a evidência da resolução de cada correção) e `_banco/fabrica/bernoulli_<ano>/relatorio.{md,json}`.
- PRs no Banco: #139–#146. Faixa de ids: 2110000–2149999; partes 138 (2019–2022) e 139 (2023–2026). Como os PRs dividem as partes 138/139, o merge de mais de um exige `junta_json.py` por id.
- **Lote do Gemini** (`comentarios-gemini`, `refazer_2026-12`) ainda não foi gerado: só depois da aprovação dos PRs, para não escrever em outro ramo antes da hora.

## 8. Mutirão das pendentes (atualização de 19/12)

Só por recorte da página, sem OCR de página inteira; PRs pequenos sobre a base atual, cada um com parte própria.

| PR | o que fecha | questões novas | pendentes conferidas |
|---|---|---|---|
| #142 / #147 (consolidado) | Bernoulli 2022 nº 2 (dias 1 e 2) | — | 8 |
| #190 (mesclado) | 2022 nº 3, 2024 nº 2, 2025 nº 2 | 49 (parte 1391, ids 2146000–2146048) | 49 |
| #192 | 2024 nº 4, 2026 nº 3 (+ dias 1 de 2021 nº 4 e 2022 nº 4) | 36 (parte 1392, ids 2146100–2146135) | 36 |

- **Simulados inteiros (2 dias) já entregues: 6** (2022 nº 2 e nº 3, 2024 nº 2 e nº 4, 2025 nº 2, 2026 nº 3). Provas-dia completas: 24.
- **Pendentes que sobram: cerca de 1.660**, em ~50 simulados (média de 17–25 por dia 2). Os mais baratos já foram feitos; os que restam têm mais gráficos como alternativa, fórmulas e figuras com legenda.
- Custo medido: tabela simples ~0,7 mil tokens; gráfico/figura com legenda, fórmula ou alternativa em diagrama 3–6 mil tokens por questão.
- Método de conferência: toda pendente passou pelo recorte; tabelas simples só de texto e números foram conferidas por amostragem (as ~45 conferidas bateram 100% com a página); figuras que perdiam título/eixo/legenda foram trocadas por recorte da página; alternativas em gráfico ganharam um recorte por letra.
- Como retomar: `roda_lote.py --lote bernoulli_pendN --banco <clone> <PIDs>` (ID_FAIXA=1, ID_BASE=2146200, PARTE=1393…), ver `_banco/pendentes/<lote>/`, escrever `ferramentas_nuvem/fabrica/correcoes/<lote>.json` (modelos em `bernoulli_pend1.json` e `bernoulli_pend2.json`; recortes com `mutirao_bernoulli/recorta.py`).
