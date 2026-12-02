IMG="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/uemg_img/"
CORR={
 "P8504-Q009":{"apos_alternativas":"","motivo":"o texto depois das alternativas é a chamada das questões 10 a 12 (vira texto-base delas), não faz parte da Q9"},
 "P8504-Q038":{"statement_sub":[["I\\n\\nII\\n\\nIII\\n\\n\\{\\{img:1\\}\\}","{{imgx:1}}"]],"remove_imagens":[1],"imagens_extra":[IMG+"P8504_Q038.png"],"motivo":"os rótulos I, II, III das gerações ficavam fora do recorte do heredograma; recorte refeito da página 41 incluindo-os"},
 "P8504-Q048":{"statement_sub":[["\\A\\{\\{fonte:1\\}\\}\\n\\n\\{\\{fonte:2\\}\\}\\n\\n",""]],"fontes":[],"remove_imagens":[1,2,3,4,5],"apos_alternativas":"","motivo":"depois da Q48 vinha a prova de inglês e de espanhol (transcritas em separado) e o rascunho do cartão; nada disso é da Q48 (fontes e figuras do inglês também saem)"},
}
CORR["P8504-Q001"]={"motivo":"o texto-base (crônica 'Diário alienígena', páginas 9–10) ficou fora da questão; entra como texto-base das Q1 e Q2 (monta_transcricoes.py, mutirao_uemg/bases/P8504.json)"}
