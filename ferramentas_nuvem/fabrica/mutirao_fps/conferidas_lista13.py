FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13633 (Medicina 2019.2 dia 1)
ok("P13633-Q010",motivo="conferido no recorte: o quadro 'QUÍMICA' abaixo é divisória da prova, não faz parte da questão")
full(L,"P13633-Q011","“Prezados senhores, o rótulo deste álcool possui a informação de que se trata de substância pura. Entretanto, verificou-se que o conteúdo do frasco é uma mistura racêmica dos dois isômeros opticamente ativos.” Esse foi o trecho de um e-mail enviado a uma indústria que vende produtos químicos. O álcool a que a comunicação se refere pode ser:",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4,5,6],extra=[FG+"P13633_Q011_%s.png"%x for x in "ABCDE"],
     motivo="as 5 alternativas são fórmulas de estrutura (extraídas em pedaços e fora de ordem): recortadas nítidas da página 4, uma por alternativa")
full(L,"P13633-Q015","O último elétron distribuído no subnível mais energético de um átomo neutro X possui o seguinte conjunto de números quânticos: \\(n = 3;\\ l = 2;\\ m = -2;\\ s = +1/2\\).\n\nConsiderando que o primeiro elétron de um orbital tem spin (\\(s\\)) igual a -1/2, é correto afirmar que o elemento X:",
     motivo="enunciado misturado pela extração (fórmula dos números quânticos); lido no recorte e transcrito. O registro antigo (7955) tem as mesmas alternativas na mesma ordem e o mesmo gabarito E")
full(L,"P13633-Q016","O gráfico mostra a variação do pH durante uma titulação ácido-base.\n\n{{img:1}}\n\nSabendo que S é o ponto estequiométrico, também chamado de ponto de equivalência, indique entre as alternativas a que melhor representa a titulação associada ao gráfico.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[2],extra=[FG+"P13633_Q016_%s.png"%x for x in "ABCDE"],
     motivo="as 5 alternativas são desenhos de bureta/erlenmeyer (extraídos num bloco só): recortados um a um da página 6; gráfico mantido")
ok("P13633-Q017",motivo="tabela dos isótopos conferida no recorte (valores e unidades batem)")
ok("P13633-Q020",motivo="gráfico da série do urânio-238 conferido; o quadro 'BIOLOGIA' abaixo é divisória, descartado")
ok("P13633-Q026",motivo="esquema da fotossíntese conferido; 'Adaptado de' é o crédito")
ok("P13633-Q031",motivo="'livre-natantes' é hífen de verdade (palavra composta)")
full(L,"P13633-Q032","Os vírus são acelulares e necessitam de células para sua replicação. Portanto, são parasitas intracelulares obrigatórios. Os bacteriófagos, ou simplesmente fagos, são vírus que atacam bactérias. Em relação à ordem das etapas do ciclo de um bacteriófago e de suas características, observe o quadro abaixo e assinale a alternativa correta.\n\n| Etapas | Ordem das etapas | Características |\n|---|---|---|\n| (A) Maturação | 4 | Novos vírions são montados na célula bacteriana. |\n| (B) Liberação | 3 | A célula bacteriana rompe-se liberando novos vírions. |\n| (C) Biossíntese | 5 | O RNA viral determina a síntese dos componentes virais. |\n| (D) Adesão | 2 | O vírion adere à célula hospedeira. |\n| (E) Penetração | 1 | O vírion perfura a célula bacteriana e injeta seu DNA. |",
     alts=["Maturação – etapa 4: novos vírions são montados na célula bacteriana.","Liberação – etapa 3: a célula bacteriana rompe-se liberando novos vírions.","Biossíntese – etapa 5: o RNA viral determina a síntese dos componentes virais.","Adesão – etapa 2: o vírion adere à célula hospedeira.","Penetração – etapa 1: o vírion perfura a célula bacteriana e injeta seu DNA."],
     remove=[1,2,3],motivo="as alternativas são as linhas de um quadro (extração pegou só 4, em imagens): quadro transcrito do recorte e cada linha virou uma alternativa")
full(L,"P13633-Q033","As células são unidades morfofisiológicas dos organismos. Analise as figuras abaixo e assinale qual célula pertence ao reino Animalia.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1],extra=[FG+"P13633_Q033_%s.png"%x for x in "ABCDE"],
     motivo="as 5 alternativas são figuras de células (vinham numa imagem só, antes do enunciado): recortadas uma a uma da página 11")
ok("P13633-Q036",motivo="conferido; o quadro 'HISTÓRIA' abaixo é divisória, descartado")
ok("P13633-Q044",motivo="conferido; o quadro 'GEOGRAFIA' abaixo é divisória, descartado")
ok("P13633-Q052",motivo="ilustração da chuva convectiva conferida; 'Fonte' é o crédito; o quadro 'CÁLCULOS' abaixo é divisória")
_c=_carrega(L); _c.setdefault("_casa",{}).update({"P13633-Q015":[7955,"mesma questão do banco antigo (alternativas na mesma ordem, gabarito E); enunciado refeito no recorte"]}); _grava(L,_c)
