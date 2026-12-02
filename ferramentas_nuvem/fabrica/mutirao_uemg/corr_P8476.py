CORR={
 "P8476-Q045": {
  "alt_sub": {
   "D": [
    "(?s)\\s*\\*\\*LEIA, COM ATENÇÃO.*\\Z",
    ""
   ]
  },
  "apos_alternativas": "",
  "motivo": "o texto depois da Q45 (democracia, Chauí) é texto-base das Q46 e Q47 (bases/P8476.json); a charge é da própria Q45"
 }
}

import sys; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_uemg"]
import lib
_ps,_al=lib.alts_img("P8476",20,[[144.7,361.5,239.0,429.1],[372.7,360.1,467.3,427.7],[143.9,482.9,238.3,550.8],[371.6,482.2,472.1,566.8]],"P8476_Q029")
CORR["P8476-Q029"]={"statement_sub":[["\\n\\n\\{\\{img:2\\}\\}\\n\\n\\{\\{img:3\\}\\}",""]],"alternativas":_al,"imagens_extra":_ps,"remove_imagens":[2,3,4,5],"motivo":"as quatro alternativas são gráficos (p×t, V×t, p×t, p×V); recortados da página 20 cada um com os seus eixos (as imagens soltas no enunciado eram as alternativas)"}
CORR["P8476-Q006"]={"motivo":"hífens conferidos no PDF e no texto: leitura-escrita e não-reais levam hífen"}
CORR["P8476-Q048"]={"motivo":"hífen conferido no PDF: mão-de-obra leva hífen"}
CORR["P8476-Q026"]={"motivo":"o 't' solto é o rótulo do eixo do gráfico (conferido na página); figura e texto corretos"}
CORR["P8476-Q035"]={"motivo":"figura conferida na página: os dois fios, os pontos A e B e as setas estão inteiros no recorte"}
CORR["P8476-Q044"]={"motivo":"a tabela 'Evolução econômica' fica como imagem (conferida: tabela inteira, com a fonte no enunciado)"}
