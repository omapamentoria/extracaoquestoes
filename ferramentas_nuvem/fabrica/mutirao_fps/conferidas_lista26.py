def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
raw("P13663-Q032","o expoente de '1 kN = 10³ N' ficou sem sobrescrito (103): corrigido conforme a página",statement_sub=[[r"1 kN = 103 N","1 kN = 10<sup>3</sup> N"]])
raw("P13663-Q036","a temperatura de fusão é T com índice F (T_F) na página: índice reposto",statement_sub=[[r"temperatura de fusão do ouro TF =","temperatura de fusão do ouro T<sub>F</sub> ="]])
