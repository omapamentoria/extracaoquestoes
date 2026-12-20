def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
# ---- P13601 (FPS Outros Cursos 2016.1 - Grupo I)
full(L,"P13601-Q022","A fórmula de Leffer para estimar o peso m, em quilogramas, de uma criança de zero a dez anos, em termos de sua idade i, é dada por:\n\n1) m = (i + 8)/2, se a criança tem menos de um ano e sua idade é de i meses;\n\n2) m = 2·i+10, se a criança tem um ano ou mais e sua idade é de i anos.\n\nConsiderando estas informações, assinale a afirmação **incorreta.**",
     motivo="o sinal de multiplicação (2·i+10) tinha sumido e sobrava um ponto solto no meio das fórmulas: relido na página")
raw("P13601-Q025","gráfico conferido; o ponto de multiplicação entre 0,57 e m (h = 73,96 + 0,57·m) tinha sumido: relido na página",statement_sub=[[r"0,57 m\.","0,57 · m."]])
raw("P13601-Q029","o sinal ≈ de 'ln(43/3) ≈ 2,70' e 'ln(1,2) ≈ 0,18' eram figurinhas pequenas e sumiram; a faixa 'FÍSICA' grudada depois da alternativa E (imagem solta) foi tirada: relido na página",
    statement_sub=[[r"ln\(43/3\)\s*(?:\S\s*)?2,70","ln(43/3) ≈ 2,70"],[r"ln\(1,2\)\s*(?:\S\s*)?0,18","ln(1,2) ≈ 0,18"],[r"do\s+obtido\.","do obtido."]],remove_imagens=[1],alternativas={"E":"19 anos"})
ok("P13601-Q031",motivo="figura da maçaneta conferida (F no ponto A, B a L/4)")
ok("P13601-Q032",motivo="θ e sen(θ) conferidos na página; expoentes 10^3 e m/s² corretos")
ok("P13601-Q034",motivo="gráfico da onda (0,05 s) conferido")
ok("P13601-Q035",motivo="gráfico temperatura × tempo conferido")
full(L,"P13601-Q039","Uma estudante deseja medir a variação no tempo do módulo de um campo magnético espacialmente uniforme. Para tanto, ela decide usar a lei de Faraday. Ela constrói uma espira plana circular de raio 1,0 cm e, com o plano da espira perpendicular à direção do campo magnético, mede uma ddp constante de 12,4 mV, onde 1 mV = 10<sup>−3</sup> V, entre os terminais da espira, durante um intervalo de tempo de 2,0 ms. Considerando π = 3,1, pode-se afirmar que a estudante obtém uma variação no módulo do campo magnético igual a:",
     motivo="'12,4 mV, onde 1 mV = 10⁻³ V' estava embaralhado (o expoente −3 ficou solto): relido na página")
raw("P13601-Q040","estruturas conferidas; legenda na ordem da página (Nadolol à esquerda, Propranolol à direita), como está impressa na prova",statement_sub=[[r"Propranolol\s+Nadolol","Nadolol          Propranolol"]])
full(L,"P13601-Q044","O isótopo radioativo \\(^{131}_{53}\\mathrm{I}\\), que possui meia-vida de oito dias, é utilizado no diagnóstico e no tratamento de problemas da tireoide. Se 10 mg de iodo-131 recém-produzido foi administrado a um paciente, quantos miligramas estarão ainda presentes no seu organismo após 32 dias?",
     motivo="o símbolo do isótopo (massa 131, número atômico 53) estava quebrado em linhas soltas: relido na página e escrito em KaTeX")
ok("P13601-Q049",motivo="tabela conferida: a imagem está completa, com a numeração 1) a 5) e as duas colunas")
raw("P13601-Q050","alternativas D e E: a marcação em negrito/itálico dos alelos “r” e “R” estava truncada; arrumada como na página",
    alternativas={"D":"ela não deve se preocupar, pois possui um alelo recessivo ***“r”.***","E":"ela deve se preocupar, pois possui um alelo dominante ***“R”.***"})
raw("P13601-Q052","palavra partida no fim da linha ('carbo-' / 'emoglobina') ligada: carboemoglobina",alt_sub={"B":[r"carbo-emoglobina","carboemoglobina"]})
raw("P13601-Q017-ESP","lista 1) a 5) com 1) e 2) na mesma linha: separada como na página",statement_sub=[[r"organismo\. 2\) controlar","organismo.\n\n2) controlar"],[r"proteínas\.\s*\n5\)","proteínas.\n\n5)"]])
