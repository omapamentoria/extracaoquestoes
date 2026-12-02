import sys; sys.path[:0]=["/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_uemg"]
import lib
CORR={
 "P8480-Q001":{"motivo":"o texto-base (Recado ao senhor 903, Rubem Braga) entra como texto-base das Q1–Q6 (bases/P8480.json)"},
 "P8480-Q013":{"motivo":"o 't' solto é o rótulo do eixo do gráfico; figura e texto conferidos na página"},
 "P8480-Q024":{"apos_alternativas":"","motivo":"o texto depois das alternativas era só número de página e título da próxima prova; a linha 'Fonte: www.uol.com.br/angeli' é o crédito da charge"},
 "P8480-Q048":{"statement_sub":[["(\\n\\n\\{\\{fonte:\\d+\\}\\})+",""]],"fontes":[],"remove_imagens":[1,2,3],"apos_alternativas":"","motivo":"a prova de inglês (transcrita em separado) vinha colada depois da Q48: saem o texto depois das alternativas, as fontes e as figuras dela (nenhuma era da Q48)"},
}
