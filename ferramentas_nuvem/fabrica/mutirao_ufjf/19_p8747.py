# UFJF 2022 PISM 3 dia 1 = P8747: Q10 (alternativas em versos), texto da Covid como texto-base da Q11, Lira XIX também nas Q9-10, Matemática Q16, Q17, Q19, Q20.
import sys; sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8747"); tf=os.path.dirname(qf)+"/textos_base.json"
q=por[10]; ap=q["apos_alternativas"]; fon=q["fontes"][0].replace("*","").replace("- estudo","-estudo").strip()
q["enunciado"]=q["enunciado"].split("\n\n{{fonte:1}}")[0]; q["fontes"]=[]; q["apos_alternativas"]=""
for a,t in zip(q["alternativas"],["Repara, como cheia de ternura  \nEntre as asas ao filho essa ave  \naquenta,","Que prazer não terão os pais ao verem  \nCom as mães um dos filhos  \nabraçados;","Enquanto pasta alegre o manso gado,  \nMinha bela Marília, nos sentemos  \nÀ sombra deste cedro levantado.","Atende, como aquela vaca preta  \nO novilhinho seu dos mais separa,  \nE o lambe, enquanto chupa a lisa teta.","Disser consigo: É esta  \nDe teu querido pai a mesma barba,  \nA mesma boca, e testa."]): a["texto"]=t
salva(qf,qs)
texto_base("P8747","T11",ap.strip()+"\n\n*"+fon+"*",(11,11),[11])
tb=json.load(open(tf)); t4=[t for t in tb if t["id"]=="P8747-T4"][0]; t4["questoes"]=["P8747-Q008","P8747-Q009","P8747-Q010"]; t4["faixa_questoes"]=[8,10]; json.dump(tb,open(tf,"w"),ensure_ascii=False,indent=1)
qf,qs,por=prova("P8747")
for n in (9,10): por[n]["textos_base_ids"]=["P8747-T4"]; por[n]["texto_base_id"]="P8747-T4"
por[15]["apos_alternativas"]=""
for q in qs:
    for a in q["alternativas"]: a["texto"]=re.sub(r"\s*\*\*(Questões de \d+ a \d+|MATEMÁTICA|QUÍMICA|FÍSICA|BIOLOGIA|GEOGRAFIA|HISTÓRIA)\*\*\s*$","",a["texto"]).strip()
q=por[16]; q["enunciado"]="- Considere a circunferência cuja equação, no plano cartesiano, seja dada por:\n\n\\(C: x^{2} - 6x + 9 + y^{2} - 4 = 0\\)\n\nSobre a circunferência \\(C\\), é **correto** afirmar que"
q=por[17]; q["enunciado"]="- Considere as retas \\(r_{1}\\) e \\(r_{2}\\) no plano cartesiano cujas equações são:\n\n\\(r_{1}: y = a_{1}x + b_{1}\\) e \\(r_{2}: y = a_{2}x + b_{2}\\),\n\ncom \\(a_{1}, a_{2}, b_{1}\\) e \\(b_{2}\\) números reais diferentes de zero.\n\nSobre as retas \\(r_{1}\\) e \\(r_{2}\\), é **correto** afirmar que"
for a,t in zip(q["alternativas"],["se \\(b_{1} \\neq b_{2}\\) e \\(a_{1} = a_{2}\\) então \\(r_{1}\\) e \\(r_{2}\\) possuem exatamente um ponto em comum.","se \\(a_{1} = 2a_{2}\\) e \\(b_{1} = 2b_{2}\\) então \\(r_{1}\\) e \\(r_{2}\\) possuem mais de um ponto em comum.","se \\(b_{1} = b_{2}\\) e \\(a_{1} \\neq a_{2}\\) então \\(r_{1}\\) e \\(r_{2}\\) possuem exatamente um ponto em comum.","se \\(a_{1} \\times a_{2} = 1\\) então \\(r_{1}\\) e \\(r_{2}\\) são perpendiculares.","se \\(a_{1} + a_{2} = -1\\) então \\(r_{1}\\) e \\(r_{2}\\) são perpendiculares."]): a["texto"]=t
q=por[20]; q["apos_alternativas"]=""; q["enunciado"]="- Ao final de um dia de trabalho, os garçons João, Antônio e Paulo dividiram entre si, R$ 300,00 em gorjetas. Antônio trabalhou por um período maior de tempo, e por isso, ele recebeu \\(\\frac{2}{3}\\) da soma das gorjetas obtidas por Paulo e João. Paulo recebeu R$ 40,00 a menos que João.\n\nO valor que João recebeu no final do dia foi"
salva(qf,qs)
for n,t in ((10,"alternativas em versos lidas no recorte; texto da Covid movido para texto-base da Q11"),(15,"questão conferida; letreiro 'Questões de 16 a 20' tirado"),(16,"equação da circunferência lida no recorte"),(17,"retas r1, r2 e alternativas lidas no recorte"),(19,"coordenadas e alternativas conferidas no recorte"),(20,"fração 2/3 recolocada no lugar certo; aviso das discursivas apagado")): motivo("P8747",n,t+" (UFJF/19)")
