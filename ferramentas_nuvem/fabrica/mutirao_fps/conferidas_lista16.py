def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
raw("P13659-Q018","foto do tacômetro conferida; o endereço da fonte estava partido em dois parágrafos (hífen da própria URL); 1500 rpm = 25 Hz → T = 1/25 s",statement_sub=[[r"rpm-\n\ntacometro","rpm-tacometro"]])
