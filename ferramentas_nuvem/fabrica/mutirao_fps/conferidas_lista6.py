def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
raw("P13629-Q033","frase partida em parágrafos e figura no meio da frase: figura posta depois do enunciado",statement_sub=[[r"homem\n\nde 1,80 m","homem de 1,80 m"],[r"altura, em frente a esse espelho, possa ver sua imagem completa\. Dê sua resposta\n\nem cm","altura, em frente a esse espelho, possa ver sua imagem completa. Dê sua resposta em cm"],[r"fosse\n\n\{\{img:1\}\}\n\npossível\.","fosse possível.\n\n{{img:1}}"]])
