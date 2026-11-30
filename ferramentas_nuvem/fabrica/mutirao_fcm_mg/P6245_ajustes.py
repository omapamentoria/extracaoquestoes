# P6245 (FCM-MG 2017 Enfermagem): tira redacao (T4) da Q16 e cabecalho CONHECIMENTOS GERAIS (T5) da Q31; junta linhas partidas
# no texto 1 e devolve os versos aos poemas (T2, T3). Idempotente.
import sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_fcm_mg')
from aj_enf import *
D,qs,tbs=abre('P6245'); T={t['id']:t for t in tbs}
tira_base(qs,tbs,'P6245-T4'); tira_base(qs,tbs,'P6245-T5')
for a,b in [("chove\n\nna roseira","chove na roseira"),("é complexo e\n\nestamos","é complexo e estamos"),("com o sucesso\n\nde alguém","com o sucesso de alguém"),("é uma\n\naventura","é uma aventura")]: troca(T['P6245-T1'],a,b)
T['P6245-T2']['texto']=("Para responder às questões **09**, **10** e **11**, leia o poema “Ilusões da vida”, de Francisco Otaviano.\n\n"
"Quem passou pela vida em branca nuvem  \nE em plácido repouso adormeceu;  \nQuem não sentiu o frio da desgraça,  \nQuem passou pela vida e não sofreu,  \nFoi espectro de homem - não foi homem,  \nSó passou pela vida - não viveu.\n\n"
"(http://www.antoniomiranda.com.br/Iberoamerica/brasil/francisco_otaviano.html. Acesso em 07/07/2016.)")
T['P6245-T3']['texto']=("Para responder às questões **12**, **13** e **14,** leia o poema “Gesso”, de Manuel Bandeira.\n\n"
"Esta minha estatuazinha de gesso, quando nova  \n- O gesso muito branco, as linhas muito puras –  \nMal sugeria imagem da vida  \n(Embora a figura chorasse).  \nHá muitos anos tenho-a comigo.  \nO tempo envelheceu-a, carcomeu-a, manchou-a de  \n[pátina amarelo-suja.  \nOs meus olhos, de tanto a olharem,  \nImpregnaram-na de minha humanidade irônica de tísico.  \nUm dia mão estúpida  \nInadvertidamente a derrubou e partiu.  \nEntão ajoelhei com raiva, recolhi aqueles tristes fragmentos,  \n[recompus a figurinha que chorava.  \nE o tempo sobre as feridas escureceu ainda mais o sujo  \n[mordente da pátina...  \nHoje este gessozinho comercial  \nÉ tocante e vive, e me fez agora refletir  \nQue só é verdadeiramente vivo o que já sofreu.\n\n"
"(BANDEIRA, Manuel. *Poesia completa e prosa.* R.J.: José Aguilar Editora, 1974, p.193.)")
salva(D,qs,tbs); print('P6245 ajustes ok')
