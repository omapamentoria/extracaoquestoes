# UFRGS 2024 dia 2 (P9165): alternativas em figura (Q23, Q34) reatribuidas as letras certas; Q44 tabela vira texto; Q28 e Q67 conferidas.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
qf,qs,por=prova("P9165")
q=por[23]; q["enunciado"]=q["enunciado"].replace("{{img:3}}\n\n",""); alts(q,{"A":"{{img:2}}","B":"{{img:3}}","C":"{{img:4}}","D":"{{img:5}}","E":"{{img:6}}"})
motivo("P9165",23,"figuras das alternativas A–E (imagens 2–6) conferidas no recorte da pág. 10 (UFRGS/01)")
q=por[34]; q["enunciado"]=q["enunciado"].replace("{{img:1}}\n\n",""); alts(q,{"A":"{{img:1}}","B":"{{img:2}}","C":"{{img:3}}","D":"{{img:4}}","E":"{{img:5}}"})
motivo("P9165",34,"estruturas de Lewis das alternativas A–E (imagens 1–5) conferidas no recorte da pág. 14 (UFRGS/01)")
q=por[44]; f=lambda a,b:f"NO<sub>2</sub> = {a}; N<sub>2</sub>O<sub>4</sub> = {b}"; e="2,0 × 10<sup>–4</sup>"
alts(q,{"A":f(e,e),"B":f("0,1",e),"C":f("0,1","0,05"),"D":f("0,05","1,0 × 10<sup>–4</sup>"),"E":f(e,"1,0 × 10<sup>–4</sup>")})
q["imagens"]=[]
motivo("P9165",44,"tabela das alternativas A–E transcrita do recorte da pág. 18; conferida com Kc=0,02 (alt. B) (UFRGS/01)")
motivo("P9165",28,"tabela conferida com o recorte da pág. 12 (UFRGS/01)")
motivo("P9165",67,"hífens de 'maçarico-de-papo-vermelho' são do nome da ave — conferido (UFRGS/01)")
salva(qf,qs)
