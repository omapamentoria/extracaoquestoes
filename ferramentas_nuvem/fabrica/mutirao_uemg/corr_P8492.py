CORR={
 "P8492-Q048": {
  "alt_sub": {
   "D": [
    "(?s)\\s*\\*\\*PROVA DE LÍNGUA INGLESA\\*\\*.*\\Z",
    ""
   ]
  },
  "statement_sub": [
   [
    "(\\n\\n\\{\\{fonte:(?:2|3)\\}\\})+",
    ""
   ]
  ],
  "fontes": [
   "BOLIGIAN, Levon e MARTINEZ, Garcia. *Geografia – Espaço e Vivência.* São Paulo: Ed. Saraiva, v.9 , p.19"
  ],
  "apos_alternativas": "",
  "motivo": "a prova de inglês (transcrita em separado) vinha colada depois da Q48: saem a sobra na alternativa D, o texto depois das alternativas e as fontes dela"
 }
}
import sys; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_uemg"]
import lib
CORR["P8492-Q012"]={**lib.alts_do_enunciado("P8492",12),"motivo":"as alternativas A–D estavam coladas no enunciado (e o título da prova de física depois); separadas e conferidas com a página"}
CORR["P8492-Q013"]={**lib.alts_do_enunciado("P8492",13),"motivo":"as alternativas A–D estavam coladas no enunciado; separadas e conferidas com a página"}
CORR["P8492-Q029"]={"statement_sub":[["(?s)\\A.*\\Z","Um arquiteto montou um projeto para construção de uma piscina, no formato de um hexágono regular, em um terreno disponível, com formato em semicírculo de raio \\(\\overline{OA}\\). Conforme mostra a figura abaixo, a medida de \\(\\overline{OA} = \\overline{OB} = 8\\,\\mathrm{m}\\), sendo que a parte hachurada será destinada ao plantio de grama.\n\n{{img:3}}\n\nSendo assim, a área reservada para o plantio da grama, em m<sup>2</sup>, corresponde a"]],"alternativas":{"A":"\\(8(8\\pi-3)\\).","B":"\\(8(\\pi-\\sqrt{3})\\).","C":"\\(64\\pi\\).","D":"\\(8(4\\pi-3\\sqrt{3})\\)."},"remove_imagens":[1,2,4,5],"motivo":"o enunciado tinha símbolos (segmentos OA e OB, raiz de 3) soltos ou perdidos; reescrito lendo a imagem da página; a figura do hexágono fica"}
CORR["P8492-Q033"]={"motivo":"a tabela de percentagens fica como imagem (conferida: tabela inteira dentro do recorte)"}
