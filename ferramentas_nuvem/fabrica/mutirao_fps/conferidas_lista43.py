# FPS 2026.2 (P13707 Medicina d1, P13709 Medicina d2, P13711 Grupo 1 d2)
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
ok("P13707-Q009",motivo="tabela de pontuações (média, mediana, moda, desvio-padrão, amplitude) conferida na página")
raw("P13707-Q040","endereço (URL) do crédito quebrado em dois parágrafos no hífen: emendado",statement_sub=[[r"2026-\n\n1776163401","2026-1776163401"]])
ok("P13707-Q044",motivo="capa da revista O Immigrante conferida; 'Disponível em' é o crédito")
ok("P13711-Q026",motivo="conferida na página; o hífen é do endereço (URL) quebrado no fim da linha")
ok("P13709-Q003",motivo="quadro das doenças e esquema do cromossomo 1 (PCSK9, MYOC, USH2A) conferidos na página")
full(L,"P13709-Q004","Em algumas regiões do Oriente Médio, onde as fontes de água doce potável são escassas, vários países desenvolveram tecnologias para produzir a dessalinização da água do mar. Dentre tais tecnologias, está a osmose reversa, na qual é aplicada uma pressão para forçar a passagem de água salgada através de uma membrana semipermeável, a qual remove 99% dos solutos, sais e outras impurezas. Considere a imersão de células humanas, como esta ilustrada abaixo, em água que foi submetida ao processo de osmose reversa, no qual houve 100% de eficiência.\n\n{{img:1}}\n\nNessa situação, em qual das opções abaixo o transporte de moléculas através da membrana citoplasmática está corretamente representado?",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[2,3,4,5,6],extra=[FG+"P13709_Q004_%s.png"%x for x in "ABCDE"],
     motivo="as 5 figuras das alternativas estavam soltas e desordenadas (3 alternativas só): cada figura recortada da página 9 (sem a letra) e posta na sua alternativa")
full(L,"P13709-Q014","No ano de 2025, o atleta acreano de fisiculturismo Ramon Dino se tornou o primeiro brasileiro a vencer o Mr. Olympia, na categoria Classic Physique. Considerando o intenso trabalho para ganho de massa muscular realizado pelo atleta, analise a ilustração da fibra muscular abaixo.\n\n{{imgx:1}}\n\nCom base na ilustração acima, assinale a afirmativa correta.",
     remove=[1],extra=[FG+"P13709_Q014_fig.png"],
     motivo="os números 1 e 2 das duas figuras (citados nas alternativas) estavam soltos no texto: figura recortada da página 11 com os números ao lado")
full(L,"P13709-Q021","Próteses ortopédicas podem ser utilizadas para substituir articulações (do quadril ou do joelho, por exemplo). É comum o uso de materiais poliméricos devido à sua resistência ao desgaste, biocompatibilidade e capacidade de absorver impactos. Um dos materiais amplamente utilizados é o polietileno de alta densidade (PEAD). O PEAD é obtido a partir da polimerização de adição do eteno, o que resulta em longas cadeias carbônicas sem ramificações. Considerando essas informações, assinale a alternativa que traz a representação correta da estrutura do PEAD.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3],extra=[FG+"P13709_Q021_%s.png"%x for x in "ABCDE"],
     motivo="as estruturas das alternativas estavam soltas antes do enunciado: cada estrutura recortada da página 14 (sem a letra) e posta na sua alternativa")
# ---- correções lidas na página (2026.2)
raw("P13709-Q017","frases cortadas em parágrafos no meio ('tipo / de ligação', 'estão / associadas'): emendadas",junta_paragrafos=True)
raw("P13709-Q019","expoente de 10⁴ e índice do SnO₂ perdidos ('1,40 x 104 mol', 'SnO2'): corrigidos conforme a página 13",
    statement_sub=[[r"1,40 x 104 mol","1,40 x 10<sup>4</sup> mol"],[r"quantidades de SnO2\.","quantidades de SnO<sub>2</sub>."]])
raw("P13709-Q024","a alternativa E vinha com o começo da Q25 colado ('A formação de cálculos renais…'): tirado; gama (γ) do item 3 conferido",
    alt_sub={"E":[r"(?s)\s*A formação de cálculos.*\Z",""]})
raw("P13709-Q025","o começo do enunciado ('A formação de cálculos renais… oxalato de') estava na alternativa E da Q24: devolvido à Q25 (página 15)",
    statement_sub=[[r"\Acálcio \(CaC₂O₄\)","A formação de cálculos renais está frequentemente associada à precipitação de sais pouco solúveis, como o oxalato de cálcio (CaC₂O₄)"]])
raw("P13709-Q026","o começo do enunciado ('A 7-hidroxifenoxazona é o principal componente… tornassol, utilizado como') tinha ficado de fora: devolvido (página 15)",
    statement_sub=[[r"\Aindicador de pH\.","A 7-hidroxifenoxazona é o principal componente responsável pela mudança de cor do papel de tornassol, utilizado como indicador de pH."]])
raw("P13709-Q027","frases cortadas em parágrafos no meio ('no / pH sanguíneo', 'relacionadas, / por exemplo'): emendadas; expoente 10⁵ da alternativa B corrigido",
    junta_paragrafos=True,alt_sub={"B":[r"hidrogeniônica 105 vezes","hidrogeniônica 10<sup>5</sup> vezes"]})
raw("P13709-Q029","números e unidades em letras matemáticas em negrito (𝟏𝟎 𝑾, 𝟐𝟓𝟎𝟎 𝒌𝒄𝒂𝒍, 𝟏 𝒄𝒂𝒍 ≈ 𝟒 𝑱) trocados por texto comum, igual ao da página 16",
    statement_sub=[[r"aproximadamente 𝟏𝟎 𝑾","aproximadamente 10 W"],[r"fornece 𝟐𝟓𝟎𝟎 𝒌𝒄𝒂𝒍","fornece 2500 kcal"],[r"que 𝟏 𝒄𝒂𝒍 ≈ 𝟒 𝑱","que 1 cal ≈ 4 J"]])
raw("P13709-Q033","expoentes das alternativas (×10³) tinham saído como '×103': corrigidos (questão anulada pelo gabarito final)",
    alternativas={"A":"1,2 × 10<sup>3</sup> Hz","B":"6,8 × 10<sup>3</sup> Hz","C":"1,0 × 10<sup>3</sup> Hz","D":"3,4 × 10<sup>3</sup> Hz","E":"2,0 × 10<sup>3</sup> Hz"})
raw("P13711-Q034","fórmula do mármore CaCO₃ com índice solto: corrigida",statement_sub=[[r"\(CaCO3\)","(CaCO<sub>3</sub>)"]])
raw("P13711-Q038","unidade da gravidade (m/s²) tinha o expoente solto numa linha acima: refeita como na página",statement_sub=[[r"\n\n2 Dados: Aceleração da gravidade g = 10 m/s \.","\n\nDados: Aceleração da gravidade g = 10 m/s<sup>2</sup>."]])
raw("P13711-Q039","expoentes das alternativas (×10², 10³…10⁶) tinham saído como '102', '103'…: corrigidos",
    alternativas={"A":"1,0 x 10<sup>2</sup> J","B":"2,0 x 10<sup>3</sup> J","C":"3,0 x 10<sup>4</sup> J","D":"4,0 x 10<sup>5</sup> J","E":"5,0 x 10<sup>6</sup> J"})
raw("P13711-Q040","E = hν escrito em letras matemáticas em negrito: trocado por texto comum",
    statement_sub=[[r"𝑬 = 𝒉𝝂","E = hν"],[r"onde 𝜈 é","onde ν é"],[r"e 𝒉 é a constante","e h é a constante"]])
raw("P13707-Q031","a chamada 'Answer question 32 according to TEXT 10' e a charge (Texto 10) vinham coladas depois das alternativas desta questão: pertencem à Q32 (página 12)",apos_alternativas="",alt_sub={"E":[r"(?s)\s*\*\*Answer question 32.*\Z",""]})
