import json
c={
"P7435-Q005":{"motivo":"conferido no recorte: o texto solto é só a fonte da tirinha (Hagar); nada a mudar","texto_sub":[]},
"P7435-Q027":{"motivo":"hífen de quebra de linha desfeito (conferido no recorte): des-vairamento → desvairamento","texto_sub":[["des-vairamento","desvairamento"]]},
"P7435-Q040":{"motivo":"o extrator colou à Q40 os 3 textos de apoio e a folha da redação (Prova II discursiva, fora do banco) e a palavra REDAÇÃO na alternativa E; removidos (conferido no recorte da página 17)",
  "texto_sub":[["\\n\\n\\{\\{fonte:1\\}\\}\\n\\n\\{\\{fonte:2\\}\\}\\n\\n\\{\\{fonte:3\\}\\}",""]],
  "alt_sub":{"E":["\\s*\\*\\*REdaçÃO\\*\\*",""]},"apos_alternativas":"","fontes":[]},
"P7437-Q015":{"motivo":"conferido no recorte: o texto solto é só o endereço da tirinha (Armandinho); nada a mudar","texto_sub":[]},
}
json.dump(c,open("/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unifev.json","w"),ensure_ascii=False,indent=1)
