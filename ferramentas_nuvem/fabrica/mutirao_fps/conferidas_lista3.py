FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13615 (Medicina 2018.1 dia 1)
ok("P13615-Q010",motivo="a figura que vem depois da alternativa E (pág. 6) é do enunciado da questão seguinte, não desta; texto e alternativas conferidos")
ok("P13615-Q040",motivo="o mapa depois da alternativa E (pág. 15) pertence à questão seguinte (Q41); texto e alternativas conferidos")
ok("P13615-Q049",motivo="o esboço geológico depois da alternativa E (pág. 18) pertence à questão seguinte (Q50); texto e alternativas conferidos")
full(L,"P13615-Q019","Todos os pares de estruturas abaixo representam o mesmo composto, EXCETO:",alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4],
     extra=[FG+"P13615_Q019_%s.png"%x for x in "ABCDE"],motivo="alternativas A–E são pares de estruturas desenhadas: recortadas nítidas da página 8 (a A não tinha sido extraída); caixa 'CÁLCULOS' tirada do enunciado")
full(L,"P13615-Q020","Álcoois são substratos muito comuns em síntese orgânica e a oxidação desses compostos é utilizada com frequência. Abaixo temos a representação esquemática da oxidação do 2-pentanol:\n\n{{img:1}}\n\nAssinale a alternativa que indica corretamente a estrutura do produto formado.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[2,3,4,5,6,7],extra=[FG+"P13615_Q020_%s.png"%x for x in "ABCDE"],
     motivo="as 5 estruturas das alternativas recortadas da página 8 (a extração só tinha 3 alternativas, com o rótulo 'BIOLOGIA' e o cabeçalho colados); esquema da reação (imagem 1) mantido")
full(L,"P13615-Q031","Considerando o quadro abaixo, assinale a alternativa cujos agentes etiológicos e grupos taxonômicos estão em <u>desacordo</u> com a respectiva doença.\n\n(Colunas do quadro: Doença; Agente etiológico; Grupo taxonômico. Cada alternativa é uma linha do quadro.)",
     alts=["Malária; Espécies de *Plasmodium*; Protista","Sífilis; *Treponema pallidum*; Protista","Meningite epidêmica; *Neisseria meningitidis*; Procarionte, Domínio Bacteria","Coqueluche; *Bordetella pertussis*; Procarionte, Domínio Bacteria","Hanseníase; *Mycobacterium leprae*; Procarionte, Domínio Bacteria"],remove=[1],
     motivo="quadro lido no recorte da página 12: cada linha do quadro é uma alternativa (antes saía como imagem única); gabarito oficial B (Treponema é bactéria) bate")
full(L,"P13615-Q032","Quanto às relações entre seres vivos, analise o quadro abaixo e assinale a alternativa que apresenta corretamente o tipo de interação correspondente a cada organismo.\n\n(Colunas do quadro: Abelhas; Líquens; Corais. Cada alternativa é uma linha do quadro.)",
     alts=["Colônia; Sociedade; Mutualismo","Sociedade; Mutualismo; Colônia","Sociedade; Sociedade; Colônia","Colônia; Colônia; Mutualismo","Colônia; Mutualismo; Sociedade"],remove=[1],
     motivo="quadro lido no recorte da página 12: cada linha do quadro é uma alternativa; gabarito oficial B (abelhas: sociedade; líquens: mutualismo; corais: colônia) bate")
