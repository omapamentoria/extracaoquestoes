import re
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
def rawm(o,motivo,pares,**kw):
    c=_carrega(L); e=c.get(o,{}); e.setdefault("statement_sub",[]).extend(pares); e.update(kw); e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13621 (FPS Medicina 2018.2 - dia 1; 52 questões: Inglês 1-10, Química 11-20, Biologia 21-36, História 37-44, Geografia 45-52)
ok("P13621-Q010",motivo="tirinha do Texto 2 (Glasbergen) conferida com a fala completa; a 'figura depois da alternativa E' era só o cabeçalho decorativo de Química da página 5")
# ---- Química
full(L,"P13621-Q018","Haletos orgânicos são compostos muito versáteis em síntese. Como exemplo, pode-se citar o bromocicloexano, que sofre reação de eliminação em meio básico sob aquecimento, de acordo com a equação abaixo:\n\n{{imgx:1}}\n\nÉ correto afirmar que o produto orgânico desta reação de eliminação é:",
     alts=["{{imgx:%d}}"%k for k in range(2,7)],remove=[1],extra=[FG+"P13621_Q018_eq.png"]+[FG+"P13621_Q018_%s.png"%x for x in "ABCDE"],
     motivo="a figura juntava a equação, a frase 'É correto afirmar...' e as 5 estruturas (a–e), e a questão ficou sem alternativas: equação e cada estrutura recortadas da página 8 (sem a letra) e a frase 'É correto afirmar...' devolvida ao enunciado")
raw("P13621-Q016","frase cortada em dois parágrafos no meio ('Sabendo que / o Kps'): emendada",statement_sub=[[r"Sabendo que\n\no Kps","Sabendo que o Kps"]])
raw("P13621-Q017","frase cortada em dois parágrafos no meio ('gás iodídrico / no equilíbrio'): emendada",statement_sub=[[r"gás iodídrico\n\nno equilíbrio","gás iodídrico no equilíbrio"]])
full(L,"P13621-Q019","Considerando, para cada substância, as interações intermoleculares mais fortes, numere a segunda coluna de acordo com a primeira.\n\n1) Ligações de hidrogênio intermoleculares  \n2) Forças de London  \n3) Interações dipolo-dipolo\n\n( ) Etanol  \n( ) Éter dietílico  \n( ) Acetona  \n( ) *n*-hexano  \n( ) Fenol\n\nA sequência correta, de cima para baixo, é:",
     motivo="as duas colunas (1) 2) 3) e Etanol...Fenol) estavam embaralhadas, com os parênteses fora do lugar: colunas refeitas como na página 8")
ok("P13621-Q020",motivo="conferida na página 8; a 'figura depois da alternativa E' era só o cabeçalho decorativo de Biologia da página 9")
# ---- Biologia
ok("P13621-Q021",motivo="quadro 'Seres vivos / Tipo de célula / Forma de nutrição' conferido na página 9: células e lacunas 1 a 6 certas")
raw("P13621-Q023","frase cortada em dois parágrafos no meio ('que não / possuem'): emendada",statement_sub=[[r"\*\*não\*\*\n\n\*\*possuem\*\*","**não possuem**"]])
raw("P13621-Q024","frase cortada em dois parágrafos no meio ('são / transportadas'): emendada",statement_sub=[[r"substâncias são\n\ntransportadas","substâncias são transportadas"]])
ok("P13621-Q025",motivo="conferida na página 10: o hífen de 'contra-febre-amarela' é parte do endereço (g1.globo.com), quebrado só no fim da linha")
full(L,"P13621-Q026","A falta de absorção de vitaminas pode causar diversas doenças carenciais. Relacione a segunda coluna (diferentes vitaminas) à primeira (doenças causadas pela ausência da absorção de um tipo de vitamina).\n\n1) Xeroftalmia  \n2) Escorbuto  \n3) Raquitismo  \n4) Beribéri\n\n( ) Tiamina  \n( ) Vitamina A  \n( ) Vitamina C  \n( ) Vitamina D\n\nA sequência correta, de cima para baixo, é:",
     motivo="as duas colunas estavam intercaladas linha a linha: refeitas como na página 10 (1 a 4 de um lado; Tiamina, Vitamina A, C e D do outro)")
ok("P13621-Q029",motivo="cladograma dos fungos conferido na página 11 (números 1–4, 'Esporos com flagelos', 'Perda de flagelo', 'Corpo de frutificação'); 'www.sobiologia.com.br(adaptado)' é o crédito")
full(L,"P13621-Q030","As células humanas apresentam diversas formas e funções. Os tecidos são conjuntos de células que atuam de maneira integrada, desempenhando determinadas funções. Observe as figuras de células numeradas a seguir.\n\n{{img:1}}\n\nhttp://www.bioenciclopedia.com/la-celula-humana. Adaptado.\n\nRelacione os números da figura ao lado com os tipos de células da coluna abaixo.\n\n( ) Célula muscular  \n( ) Neurônio  \n( ) Glóbulo vermelho  \n( ) Espermatozoide  \n( ) Célula óssea\n\nAssinale a alternativa que apresenta a sequência correta, de cima para baixo.",
     motivo="a figura das células estava no começo do enunciado e a frase 'Assinale a alternativa...' estava depois do crédito: ordem refeita (enunciado, figura, crédito, lista, pergunta) como na página 12")
full(L,"P13621-Q032","A figura ao lado representa o sistema digestório de um mamífero. Considerando o sistema citado, assinale a alternativa correta.\n\n{{img:1}}\n\n{{fonte:1}}",
     motivo="a figura do sistema digestório estava antes do enunciado: movida para depois dele (a página tem o texto à esquerda e a figura à direita)")
full(L,"P13621-Q035","As bactérias são seres vivos unicelulares encontradas em uma diversidade de ambientes. A forma da célula bacteriana e seu tipo de agrupamento são características importantes na classificação desses organismos. Relacione as formas e agrupamentos das bactérias da primeira coluna às denominações listadas na segunda.\n\n1) Esférica  \n2) Oito cocos formando um cubo  \n3) Vírgula  \n4) Dois cocos unidos  \n5) Bastonete\n\n( ) Diplococos  \n( ) Bacilo  \n( ) Coco  \n( ) Vibrião  \n( ) Sarcina\n\nA sequência de números que preenche corretamente a segunda coluna, de cima para baixo, é:",
     motivo="as duas colunas estavam misturadas (itens 1–5 com os parênteses): refeitas como na página 13")
ok("P13621-Q036",motivo="conferida na página 13; a 'figura depois da alternativa E' era só o cabeçalho decorativo de História da página 14")
# ---- História
raw("P13621-Q037","a foto de cidade em ruínas (sem legenda, depois da alternativa E, nada a ver com o Iluminismo) estava ligada a esta questão: tirada daqui (dúvida de onde ela pertence anotada no relatório)",
    remove_imagens=[1],alt_sub={"E":[r"\s*\{\{img:1\}\}\s*$",""]})
raw("P13621-Q043","a foto do homem com câmera de cinema (sem legenda, depois da alternativa E) não tem relação com o golpe de 1964: tirada daqui e levada para a Q44 (Cinema Novo)",
    remove_imagens=[1],alt_sub={"E":[r"\s*\{\{img:1\}\}\s*$",""]})
full(L,"P13621-Q044","O Cinema Novo fez o Brasil se destacar e ganhar festivais internacionais. Um dos filmes mais analisados, Terra em Transe, tratava:\n\n{{imgx:1}}",
     extra=[FG+"P13621_Q044_foto.png"],
     motivo="a foto do homem com câmera de cinema (página 15, logo acima da Q44, sem legenda) estava na Q43, onde não faz sentido: recortada e posta aqui (a 'figura depois da alternativa E' da página 16 era só o cabeçalho de Geografia); ligação pelo assunto, conferir")
# ---- Geografia
rawm("P13621-Q045","crédito do texto cortado em dois parágrafos ('São Paulo. / São Paulo: Estudos Avançados'): emendado",[[r"\n\nSão Paulo: \*Estudos"," São Paulo: *Estudos"]])
raw("P13621-Q046","frase cortada em dois parágrafos ('característica / de uma determinada região'): emendada; foto da araucária conferida; '(Fonte: www.google.com.br)' é o crédito",
    statement_sub=[[r"característica\n\nde uma","característica de uma"]])
raw("P13621-Q047","crédito do texto cortado em dois parágrafos ('Legislação / Brasileira'): emendado",
    statement_sub=[[r"Legislação\*\n\n\*Brasileira\*","Legislação Brasileira*"]])
raw("P13621-Q048","'Centro- Oeste' (espaço depois do hífen de fim de linha) arrumado na alternativa C",alt_sub={"C":[r"Centro- Oeste","Centro-Oeste"]})
raw("P13621-Q049","mapa conferido na página 17: o 'Fonte: IBGE' já está dentro da figura, então a linha repetida em texto foi tirada",
    statement_sub=[[r"\n\nFonte: IBGE",""]])
raw("P13621-Q050","'Centro- Oeste' (espaço depois do hífen de fim de linha) arrumado no item 4",statement_sub=[[r"Centro- Oeste","Centro-Oeste"]])
raw("P13621-Q052","crédito da citação cortado em dois parágrafos ('Panorama Geográfico do Brasil. / São Paulo: Moderna'): emendado",
    statement_sub=[[r"Brasil\*\.\n\nSão Paulo: Moderna","Brasil*. São Paulo: Moderna"]])
