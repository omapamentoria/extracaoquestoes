#!/usr/bin/env python3
# FAMINAS 2018/2019: correções do mutirão (refaz correcoes/faminas.json do zero; statement_sub não é idempotente).
# Texto-base que o extrator deixou depois das alternativas (apos_alternativas / colado na alternativa D) vai para as questões certas;
# cabeçalhos de seção (QUÍMICA, FÍSICA, MATEMÁTICA, LÍNGUA ESTRANGEIRA) e a Prova Discursiva (que veio colada na Q50) saem.
import json,re,os,sys
R="/home/user/extracaoquestoes"; CF=f"{R}/ferramentas_nuvem/fabrica/correcoes/faminas.json"
I={}
for pid in ("P6147","P6149"):
    for r in json.load(open(f"{R}/_fabrica_tmp/faminas/int_{pid}.json"))["novas"]: I[r["origem_texto"]]=r
C={"_fora":{},"_gabarito_decisao":{}}
def e(o): return C.setdefault(o,{})
def mot(o,m): x=e(o); x["motivo"]=(x["motivo"]+"; " if x.get("motivo") else "")+m
def inserir(alvo,bloco,fontes=None,imgs=None):
    x=e(alvo); x.setdefault("statement_sub",[]).insert(0,[r"\A",bloco.replace("\\","\\\\")+"\n\n"])
    if fontes: x["fontes"]=fontes
    if imgs: x["imagens_extra"]=imgs
def apos(o): return I[o]["apos_alternativas"].strip()
def sem_cab(t):   # tira "QUÍMICA" e "Tabela periódica..." do começo
    ps=t.split("\n\n"); return "\n\n".join(p for p in ps if not re.match(r"\*\*(QUÍMICA|FÍSICA|MATEMÁTICA|BIOLOGIA|Tabela periódica)",p))
def limpa_apos(o,m): e(o)["apos_alternativas"]=""; mot(o,m)
IMG="/home/user/extracaoquestoes/_banco/questoes/FAMINAS"
# ------------------------------------------------------------------ 2018 (P6147)
P="P6147"
# Q12/Q13: o conto "O vencedor" (texto-base da Q13) ficou depois da Q12, com a fonte dele em {{fonte:1}} da Q12
fonte_scliar=I[f"{P}-Q012"]["fontes"][0]
e(f"{P}-Q012").setdefault("statement_sub",[]).append([r"\n\n\{\{fonte:1\}\}",""]); e(f"{P}-Q012")["fontes"]=[]
limpa_apos(f"{P}-Q012","texto-base do conto 'O vencedor' (e a fonte dele) estava depois da Q12; levado para a Q13, que é a que usa")
inserir(f"{P}-Q013",apos(f"{P}-Q012")+"\n\n{{fonte:1}}",fontes=[fonte_scliar]); mot(f"{P}-Q013","texto-base (conto 'O vencedor') posto no começo, com a fonte (SCLIAR, p. 58-59)")
limpa_apos(f"{P}-Q015","só o título de seção 'LÍNGUA ESTRANGEIRA (INGLÊS)' estava depois da alternativa D")
limpa_apos(f"{P}-Q020-ING","depois da Q20 inglês vinha a prova de espanhol (transcrita à parte nas Q16–20 espanhol) e o título BIOLOGIA")
b=sem_cab(apos(f"{P}-Q030")); limpa_apos(f"{P}-Q030","texto-base das Q31–32 (e títulos QUÍMICA/Tabela periódica) estava depois da Q30")
for q in (31,32): inserir(f"{P}-Q0{q}",b)
e(f"{P}-Q031")["alternativas"]={
 "A":"CaCO<sub>3(s)</sub> + CO<sub>2(aq)</sub> → Ca(HCO<sub>3</sub>)<sub>(aq)</sub>.",
 "B":"CaCO<sub>2(s)</sub> + CO<sub>2(aq)</sub> → Ca(HCO<sub>3</sub>)<sub>(aq)</sub>.",
 "C":"CaCO<sub>3(s)</sub> + CO<sub>2(aq)</sub> + H<sub>2</sub>O<sub>(l)</sub> → Ca(HCO<sub>3</sub>)<sub>(aq)</sub> + H<sub>2</sub>O<sub>(l)</sub>.",
 "D":"CaCO<sub>3(s)</sub> + CO<sub>2(aq)</sub> + H<sub>2</sub>O<sub>(l)</sub> → HCO<sub>3(aq)</sub> + Ca<sub>(aq)</sub> + H<sub>2</sub>O<sub>(l)</sub>."}
mot(f"{P}-Q031","setas das equações (símbolo que o PDF não traduz) e '(l)' lidos no recorte da página; texto-base das Q31–32 posto no começo")
# Q32 -> Q33/Q34: base com a molécula (serotonina)
b=apos(f"{P}-Q032").replace("{{img:1}}","{{imgx:1}}"); ser=[f"{IMG}/2018/{P}/img/Q032_img1.png"]
limpa_apos(f"{P}-Q032","texto-base e figura (serotonina) das Q33–34 estavam depois da Q32"); e(f"{P}-Q032")["remove_imagens"]=[1]
for q in (33,34): inserir(f"{P}-Q0{q}",b,imgs=ser)
limpa_apos(f"{P}-Q034","texto-base das Q35–36 estava depois da Q34")
for q in (35,36): inserir(f"{P}-Q0{q}",apos(f"{P}-Q034"))
limpa_apos(f"{P}-Q037","texto-base das Q38–39 estava depois da Q37")
for q in (38,39): inserir(f"{P}-Q0{q}",apos(f"{P}-Q037"))
e(f"{P}-Q040")["alternativas"]={"D":"Em ambientes frios o organismo gasta menos energia para manter o metabolismo em equilíbrio, por isso há reação para perda de gordura."}; mot(f"{P}-Q040","título FÍSICA tirado da alternativa D")
limpa_apos(f"{P}-Q045","só o título MATEMÁTICA estava depois da alternativa D")
e(f"{P}-Q050")["alternativas"]={"D":"Linha comparativa."}; limpa_apos(f"{P}-Q050","a Prova Discursiva (orientações, questões e figuras) veio colada na Q50: fica de fora, assim como as figuras 2 e 3"); e(f"{P}-Q050")["remove_imagens"]=[2,3]
# ------------------------------------------------------------------ 2019 (P6149)
P="P6149"
e(f"{P}-Q002")["alternativas"]={"A":"*“Seu diretor de Ensino e Pesquisa, Luiz Reis, explica [...]”* (4º§)"}; mot(f"{P}-Q002","'(4º§)' estava como fórmula (chapéu); é texto")
mot(f"{P}-Q008","a Q9 (texto-base Lispector + enunciado) tinha vindo para dentro da Q8; Q9 transcrita à parte e Q8 limpa")
al=I[f"{P}-Q015"]["alternativas"][3]["texto"]; assert al.endswith("**LÍNGUA ESTRANGEIRA (INGLÊS)**")
e(f"{P}-Q015")["alternativas"]={"D":"II e III."}
alz=apos(f"{P}-Q015").replace("mid- 60s","mid-60s")
limpa_apos(f"{P}-Q015","título LÍNGUA ESTRANGEIRA (INGLÊS) saiu da alternativa D e o texto-base (Alzheimer) levado para as Q16–20 inglês")
for q in range(16,21): inserir(f"{P}-Q0{q}-ING",alz)
limpa_apos(f"{P}-Q020-ING","só o título LÍNGUA ESTRANGEIRA (ESPANHOL) estava depois da alternativa D")
x=e(f"{P}-Q021"); x.setdefault("statement_sub",[]).append([r"(?s)\A.*?(?=\*\*“Atividade humana)",""]); x["fontes"]=[]; mot(f"{P}-Q021","o texto-base de espanhol (Q16–17) tinha sido colado no começo desta questão (com as 2 fontes dele); removido")
b=sem_cab(apos(f"{P}-Q030")); limpa_apos(f"{P}-Q030","texto-base das Q31–32 (e títulos QUÍMICA/Tabela periódica) estava depois da Q30")
for q in (31,32): inserir(f"{P}-Q0{q}",b)
ciscato=I[f"{P}-Q033"]["fontes"][0]
x=e(f"{P}-Q033"); x.setdefault("statement_sub",[]).append([r"\A\{\{fonte:1\}\}\n\n",""]); x["fontes"]=[]
limpa_apos(f"{P}-Q033","texto-base das Q34–35 (e a fonte Ciscato & Pereira) estava depois da Q33; levado para elas")
for q in (34,35): inserir(f"{P}-Q0{q}",apos(f"{P}-Q033")+"\n\n{{fonte:1}}",fontes=[ciscato])
al=I[f"{P}-Q038"]["alternativas"][3]["texto"]; k=al.index("**O trecho a seguir contextualiza as questões** <u>**39**"); bb=al[k:].replace("{{img:1}}","{{imgx:1}}")
e(f"{P}-Q038")["alternativas"]={"D":al[:k].strip()}; e(f"{P}-Q038")["remove_imagens"]=[1]; mot(f"{P}-Q038","texto-base e figura das Q39–40 estavam colados na alternativa D; levados para as Q39–40")
for q in (39,40): inserir(f"{P}-Q0{q}",bb,imgs=[f"{IMG}/2019/{P}/img/Q038_img1.png"])
limpa_apos(f"{P}-Q040","só o título FÍSICA estava depois da alternativa D"); limpa_apos(f"{P}-Q045","só o título MATEMÁTICA estava depois da alternativa D")
e(f"{P}-Q050")["alternativas"]={"D":"\\(\\frac{4}{12}\\)."}; limpa_apos(f"{P}-Q050","a Prova Discursiva (orientações, questões e figuras) veio colada na Q50: fica de fora, assim como as figuras 2 a 10"); e(f"{P}-Q050")["remove_imagens"]=list(range(2,11))

# ------------------------------------------------------------------ ajustes finos (lidos nas páginas / comparados com o texto do PDF)
def troca_tudo(o,novo,m):
    x=e(o); x["statement_sub"]=[[r"(?s)\A.*\Z",novo]]+[y for y in x.get("statement_sub",[]) if False]; mot(o,m)
# 2018 Q17 inglês usa o mesmo texto-base da Q16 (International Research Journals) e o extrator só o ligou à Q16
q16=I["P6147-Q016-ING"]; b16=q16["statement"].rsplit("\n\n",1)[0]
inserir("P6147-Q017-ING",b16,fontes=q16["fontes"]); mot("P6147-Q017-ING","texto-base das Q16–17 (International Research Journals) posto também na Q17")
# 2018 Q20 inglês: as 2 fontes eram do texto de espanhol (Clarín / JACOBI), o do inglês já traz a sua no texto
x=e("P6147-Q020-ING"); x.setdefault("statement_sub",[]).append([r"\n\n\{\{fonte:1\}\}\n\n\{\{fonte:2\}\}",""]); x["fontes"]=[]; mot("P6147-Q020-ING","as duas fontes ligadas a esta questão eram do texto de espanhol; removidas")
# 2018 Q23: fonte do trecho vinha antes dele
st=I["P6147-Q023"]["statement"].replace("{{fonte:1}}\n\n","",1).rstrip()+"\n\n{{fonte:1}}"
troca_tudo("P6147-Q023",st,"a fonte (Amabis e Martho) vem depois do trecho, não antes")
# 2018 Q46: a função (imagem) vem depois da pergunta
st=I["P6147-Q046"]["statement"]; assert st.startswith("{{img:1}}\n\n")
troca_tudo("P6147-Q046",st[len("{{img:1}}\n\n"):]+"\n\n{{img:1}}","a fórmula da função (imagem) vem depois de 'o maior domínio que se pode ter é:', como na prova")
# 2019 Q8: a segunda fonte (Lispector) é da Q9
x=e("P6149-Q008"); x.setdefault("statement_sub",[]).append([r"\n\n\{\{fonte:2\}\}",""]); x["fontes"]=I["P6149-Q008"]["fontes"][:1]
# 2019 Q11: poema com os versos em linhas (e a fonte depois dele)
st=I["P6149-Q011"]["statement"]; ini,poema=st.split("\n\n",1)
versos=[v.strip() for v in re.split(r"\n+",poema.replace("{{fonte:1}}","")) if v.strip()]
troca_tudo("P6149-Q011",ini+"\n\n"+"  \n".join(versos)+"\n\n{{fonte:1}}","poema reorganizado em versos (um por linha); a fonte (MELO NETO) estava no meio do último verso")
# 2019 Q44: lacuna partida em dois parágrafos
e("P6149-Q044").setdefault("statement_sub",[]).append([re.escape("<u>**____**</u>\n\n<u>**________.”**</u>"),"<u>**____ ________.”**</u>"]); mot("P6149-Q044","lacuna do sentido da corrente estava partida em dois parágrafos")
# linhas partidas em dois parágrafos (extrator): junta quando o de cima é longo e não termina frase
for o in I: e(o)["junta_paragrafos"]=True

json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1); print("ok",len(C))
