# UFRGS 2023 dia 2 (P9161): Q25 raizes; Q26 tabela conferida; Q27 vetores E e B; Q37 estruturas (recortadas); Q41 tabela conferida; Q43 diagramas (imagens 1-5 reordenadas A..E).
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufrgs"); from util import *
qf,qs,por=prova("P9161")
q=por[25]; q["enunciado"]=q["enunciado"].replace("{{img:1}}\n\n",""); q["imagens"]=[]; q["alternativas"]=[{"letra":L,"texto":t} for L,t in zip("ABCDE",["\\(\\sqrt{2}\\).","\\(\\sqrt{3}\\).","2.","3.","3/2."])]
q["enunciado"]=q["enunciado"].replace("raio Re a esfera","raio \\(R\\) e a esfera").replace("raio 2R.","raio \\(2R\\).")
motivo("P9161",25,"raízes das alternativas A–E e símbolos R/2R conferidos no recorte da página (UFRGS/09)")
motivo("P9161",26,"tabela e circuito conferidos no recorte da página (UFRGS/09)")
q=por[27]; q["enunciado"]=q["enunciado"].replace("campo elétrico uniforme ,","campo elétrico uniforme \\(\\vec{E}\\),").replace("campo magnético uniforme , ortogonal a e com","campo magnético uniforme \\(\\vec{B}\\), ortogonal a \\(\\vec{E}\\) e com")
assert "\\vec{B}" in q["enunciado"]
motivo("P9161",27,"vetores E e B (desenhados no PDF) transcritos do recorte da página (UFRGS/09)")
q=por[37]; q["imagens"]=[]; q["enunciado"]=q["enunciado"].replace("{{fonte:1}}\n\n","",1) if q["enunciado"].startswith("18") or "{{fonte:1}}" in q["enunciado"][:40] else q["enunciado"]
q["alternativas"]=[]
for L,box in zip("ABCDE",[(150,140,300,350),(100,400,300,620),(120,665,290,840),(495,140,640,430),(430,500,700,640)]):
    n=recorta_png("P9161",37,box,f"Q037_alt{L}.png",q=q); q["alternativas"].append({"letra":L,"texto":"{{img:%d}}"%n})
motivo("P9161",37,"estruturas das alternativas A–E recortadas da pág. 19 (UFRGS/09)")
motivo("P9161",41,"tabela de solubilidade conferida no recorte da página (UFRGS/09)")
q=por[43]; ordem={"A":1,"B":3,"C":5,"D":2,"E":4}; q["alternativas"]=[{"letra":L,"texto":"{{img:%d}}"%ordem[L]} for L in "ABCDE"]
motivo("P9161",43,"diagramas A–E = imagens 1,3,5,2,4 (posição na página), conferidos no recorte (UFRGS/09)")
salva(qf,qs)
