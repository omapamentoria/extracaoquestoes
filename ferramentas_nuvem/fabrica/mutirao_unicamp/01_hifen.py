# Mutirão UNICAMP, passo 1: hífens. Cada palavra foi julgada à mão (a heurística do PDF não serve: palavra composta que cai no fim da linha
# parece quebra). Aqui: só as quebras de linha CERTAS (sílaba solta tipo "celibatá-rio"); o resto (ênclise, composto) fica como está.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica'); import mutirao_util as U
L='unicamp'; M='hífen de quebra de linha: '; OK='hífens conferidos: todos são da palavra (ênclise, composto, nome, endereço ou grafia do autor)'
FIX={
 'P9589-Q001':[('Anas-tas','Anastas'),('Gus-mões','Gusmões')],
 'P9589-Q008':[('celibatá-rio','celibatário')],
 'P9589-Q018':[('embelezan-do-a','embelezando-a')],
 'P9589-Q023':[('rea-comodação','reacomodação')],
 'P9589-Q061':[('amassa-deira','amassadeira')],
 'P9591-Q009':[('convi-vas','convivas'),('viti-mou','vitimou')],
 'P9591-Q010':[('anteven-do','antevendo')],
 'P9591-Q015':[('obri-gasse','obrigasse')],
 'P9591-Q044':[('biossinté-ticas','biossintéticas')],
 'P9592-Q021':[('vul-nerabilities','vulnerabilities')],
 'P9592-Q029':[('robusteci-mento','robustecimento')],
 'P9592-Q039':[('ma-ceta','maceta')],
 'P9592-Q042':[('manipan-sos','manipansos')],
 'P9592-Q064':[('dime-tilsulfóxido','dimetilsulfóxido')],
 'P9592-Q066':[('xe-rófita','xerófita')],
 'P9599-Q007':[('ideo-logical','ideological')],
 'P9599-Q017':[('zo-nobiomas','zonobiomas')],
 'P9599-Q018':[('endorrei-cos','endorreicos')],
 'P9599-Q025':[('heteropa-triarcal','heteropatriarcal'),('anarcofeminis-ta','anarcofeminista')],
 'P9599-Q028':[('complemen-tava','complementava')],
 'P9599-Q059':[('ir-reverentes','irreverentes')],
 'P9599-Q069':[('tetraperoxotitana-to','tetraperoxotitanato')],
 'P9600-Q004':[('agrobio-diversidade','agrobiodiversidade')],
 'P9600-Q007':[('Mag-navox','Magnavox')],
 'P9600-Q009':[('nanocu-bos','nanocubos')],
 'P9600-Q036':[('cum-pliciada','cumpliciada')],
 'P9600-Q037':[('re-pugnado','repugnado')],
 'P9600-Q050':[('tecno-poder','tecnopoder')],
 'P9600-Q060':[('exploi-tative','exploitative')],
 'P9600-Q072':[('Dus-sel','Dussel')],
}
MARCA=['P9573-Q005','P9573-Q054','P9575-Q018','P9575-Q083','P9578-Q025','P9578-Q026','P9582-Q011','P9582-Q018','P9585-Q010','P9587-Q032','P9591-Q071','P9592-Q021x']
for o,p in FIX.items(): U.subs(L,o,p,M+', '.join(b for a,b in p)+' (conferido: sílaba solta; ênclise/composto mantidos)')
for o in MARCA:
    if o.endswith('x'): continue
    U.marca(L,o,OK)
