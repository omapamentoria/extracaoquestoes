CORR={
 "P8474-Q001": {
  "motivo": "o texto-base (Boato forte, Peter Burke) entra como texto-base das Q1–Q6 (bases/P8474.json)"
 },
 "P8474-Q018": {
  "apos_alternativas": "",
  "motivo": "o texto depois das alternativas é o fragmento de 'Os Componentes da Banda', texto-base da Q19 (bases/P8474.json)"
 },
 "P8474-Q020": {
  "apos_alternativas": "",
  "motivo": "a chamada das questões 21 a 24 vira texto-base delas (bases/P8474.json)"
 },
 "P8474-Q044": {
  "alt_sub": {
   "D": [
    "(?s)\\s*\\*\\*AS QUESTÕES 45 E 46.*\\Z",
    ""
   ]
  },
  "apos_alternativas": "",
  "motivo": "o texto depois da Q44 (cidadania, Carvalho) é texto-base das Q45 e Q46 (bases/P8474.json); a charge é da própria Q44"
 }
}

import sys; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_uemg"]
import lib
_ps,_al=lib.alts_img("P8474",18,[[106.6,221.0,193.7,313.9],[333.0,221.0,420.5,313.9],[110.1,359.3,207.4,464.7],[334.0,359.3,426.2,465.9]],"P8474_Q029")
CORR["P8474-Q029"]={"alternativas":_al,"imagens_extra":_ps,"remove_imagens":[1,2,3,4],"motivo":"as quatro alternativas são gráficos (p×T e V×T); recortados da página 18 cada um com o seu rótulo e eixos"}
_p=lib.corta("P8474",19,[223.9,533.5,345.6,614.9],"P8474_Q032",margem=(15,32,50,4))
CORR["P8474-Q032"]={"statement_sub":[["\\n\\nsem lente\\n\\n\\{\\{img:1\\}\\}","\\n\\n{{imgx:1}}"]],"remove_imagens":[1],"imagens_extra":[_p],"motivo":"o rótulo 'sem lente' e a seta fazem parte da figura; recorte refeito da página 19 incluindo-os"}
