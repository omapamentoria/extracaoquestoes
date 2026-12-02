#!/usr/bin/env python3
# UNIMONTES: correcoes feitas lendo o recorte da pagina (formulas, tabelas, simbolos). Refaz correcoes/unimontes.json.
# Depois: roda_lote.py --lote unimontes (sem --reextrai), com NAO_CASA_ENTRE_PROVAS=1.
import json,os
R="/home/user/extracaoquestoes"; OUT=R+"/ferramentas_nuvem/fabrica/correcoes/unimontes.json"
C={}; ALL=r"(?s)\A.*\Z"
def put(o,motivo,**k): C[o]={"motivo":motivo,**k}
# ---- primeira questao de cada prova: o cabecalho da secao e o texto-base (antes da Q1) viraram texto-base, montado do layout do PDF
for p in ("P9608","P9609","P9610","P9611","P9612","P9613","P9614","P9615","P9619","P9622"):
    put(f"{p}-Q001","conferido: o aviso era sobre o cabeçalho da seção e o texto-base (antes da Q1), que agora é um texto-base ligado às questões; o enunciado e as alternativas conferem com o PDF")
# ---- Matematica / Fisica (Exatas e Sociais Aplicadas): simbolos desenhados lidos no recorte da pagina
d3=lambda a,b:f"\\(\\dfrac{{{a}}}{{{b}}}\\)"
put("P9610-Q032","conferido no recorte da página: texto e alternativas iguais ao PDF")
put("P9614-Q032","conferido no recorte da página: texto e alternativas iguais ao PDF")
E36=("A reta representada na figura a seguir toca o eixo Oy no ponto de ordenada 1 e tem uma inclinação de 30°. A equação reduzida dessa reta é\n\n{{img:1}}\n\n{{fonte:1}}")
r3=f"\\(y = \\dfrac{{\\sqrt{{3}}}}{{3}}x"
put("P9610-Q036","raiz e fração das alternativas lidas no recorte (A–D conferidas)",statement_sub=[[ALL,E36]],
    alternativas={"A":r3+" + 1\\).","B":r3+" - 1\\).","C":"\\(y = \\sqrt{3}x - \\sqrt{3}\\).","D":"\\(y = \\sqrt{3}x + 1\\)."})
put("P9614-Q036","raiz e fração das alternativas lidas no recorte (A–D conferidas)",statement_sub=[[ALL,E36]],
    alternativas={"A":"\\(y = \\sqrt{3}x + 1\\).","B":r3+" - 1\\).","C":"\\(y = \\sqrt{3}x - \\sqrt{3}\\).","D":r3+" + 1\\)."})
for p in ("P9610","P9614"):
    put(f"{p}-Q037","expoente (cid) lido no recorte: x³; texto e alternativas conferem",texto_sub=[[r"\(cid:2871\)","3"]])
    put(f"{p}-Q038","expoentes (cid) lidos no recorte: i³ e i⁷³; texto e alternativas conferem",texto_sub=[[r"\(cid:2871\)","3"]])
def q33(alt):
    return dict(statement_sub=[[r"(?s)\n\n\\\(\\frac.*\Z",""]],alternativas={L:f"sen θ = \\(\\dfrac{{\\sqrt{{5}}{s}1}}{{{d}}}\\)." for L,(s,d) in alt.items()})
put("P9611-Q033","frações das alternativas lidas no recorte (A–D conferidas); fração solta no fim do enunciado era a alternativa D",**q33({"A":("-",2),"B":("+",4),"C":("+",2),"D":("-",4)}))
put("P9615-Q033","frações das alternativas lidas no recorte (A–D conferidas); fração solta no fim do enunciado era uma alternativa",**q33({"A":("+",4),"B":("-",2),"C":("+",2),"D":("-",4)}))
for p,c in (("P9611","2 u.a"),("P9615","2 u.a.")):
    put(f"{p}-Q036","raiz e frações lidas no recorte (A–D conferidas)",statement_sub=[[r"raio \\\(\\overline\{√5,\}\\\)",r"raio \(\sqrt{5}\),"]],
        alternativas={"A":"\\(\\dfrac{\\sqrt{5}}{2}\\) u.a.","B":"\\(\\sqrt{5}\\) u.a.","C":c,"D":"\\(\\dfrac{1}{2}\\) u.a."})
E37=("O triângulo ABC representado na figura a seguir é equilátero, de lado unitário. Os vértices A e B estão sobre o eixo Ox, enquanto o vértice C está sobre o eixo Oy. A bissetriz relativa ao vértice A corta o eixo Oy no ponto de ordenada\n\n{{img:1}}\n\n{{fonte:1}}")
s3=lambda d:f"\\(\\dfrac{{\\sqrt{{3}}}}{{{d}}}\\)."
put("P9611-Q037","frações das alternativas lidas no recorte (A–D conferidas)",statement_sub=[[ALL,E37]],alternativas={"A":s3(6),"B":s3(2),"C":s3(3),"D":s3(4)})
put("P9615-Q037","frações das alternativas lidas no recorte (A–D conferidas)",statement_sub=[[ALL,E37]],alternativas={"A":s3(4),"B":s3(2),"C":s3(3),"D":s3(6)})
for p in ("P9611","P9615"):
    put(f"{p}-Q038","expoente (cid) lido no recorte: x³; texto e alternativas conferem",texto_sub=[[r"\(cid:2871\)","3"]])
    put(f"{p}-Q039","conferido no recorte da página: a tabela (idades A–H, com o valor ilegível ℵ) está igual ao PDF")
# ---- Biologia / Quimica
put("P9608-Q021","quadro (era imagem + texto solto) transcrito como tabela, lido no recorte",
    statement_sub=[[r"(?s)\{\{img:1\}\}\n\nII-.*?\{\{fonte:1\}\}","| Tipos de dispersão | Características |\n|---|---|\n| I- Autocoria | Expulsão pela planta-mãe |\n| II- Barocoria | Disseminação pelo peso do fruto |\n| III- Anemocoria | Dispersão pelo vento |\n| IV- Zoocoria | Difusão pela ação de animais |\n\n{{fonte:1}}"]],remove_imagens=[1])
put("P9608-Q023","conferido no recorte: a tabela (amostras 1–5, resultados e médias) fica como imagem, completa e legível")
put("P9608-Q032","setas das reações e quadro 'Dados' lidos no recorte",
    statement_sub=[[r"2Li \+ I<sub>2</sub> 2 LiI","2Li + I<sub>2</sub> → 2 LiI"],
                   [r"(?s)\{\{img:2\}\}\n\n- →\n\nDados: .*?\{\{fonte:1\}\}","{{img:2}}\n\nDados: Li<sup>+</sup> (aq) + e<sup>-</sup> → Li (s)   E<sup>0</sup> = -3,05 V\n\nI<sub>2</sub> (s) + 2e<sup>-</sup> → 2 I<sup>-</sup> (aq)   E<sup>0</sup> = + 0,54 V\n\n{{fonte:1}}"],
                   [r"↔  \nII- A semirreação de oxidação pode ser representada pela equação 2 Li<sup>\+</sup> \+ 2e<sup>-</sup> 2 Li\.","II- A semirreação de oxidação pode ser representada pela equação 2 Li<sup>+</sup> + 2e<sup>-</sup> → 2 Li."]])
put("P9609-Q025","conferido no recorte: o quadro dos grupos I–IV está igual ao PDF (só o hífen 'COVID- 19' foi corrigido para COVID-19)",texto_sub=[[r"COVID- 19","COVID-19"]])
put("P9609-Q031","equação (imagem) conferida; expoente 10³ lido no recorte",texto_sub=[[r"2 x 103 mols","2 x 10<sup>3</sup> mols"]])
put("P9609-Q038","setas das reações (→ e ↓ de precipitado) lidas no recorte",texto_sub=[["","→"],["","↓"]])
put("P9619-Q031","conferido: o hífen incerto era 'gram-negativa' (palavra composta), que está no texto-base da Q32 e foi mantido; esta questão está igual ao PDF")
put("P9619-Q038","conferido no recorte: a tabela de prótons, nêutrons e elétrons (I–IV) está igual ao PDF")
put("P9619-Q040","reação química (com subscritos e a seta de equilíbrio) lida no recorte; a imagem era só o '3(aq)' e a seta",
    statement_sub=[[r"(?s)\*\*HCl \+ Al \(OH\)\*\*\n\n\*\*AlCl \+ H O \(aq\)\*\*\n\n\*\*3\(aq\) 2 \(l\)\*\*\n\n\{\{img:2\}\}","\\(\\mathrm{HCl_{(aq)} + Al(OH)_{3(aq)} \\rightleftharpoons AlCl_{3(aq)} + H_2O_{(l)}}\\)"]],remove_imagens=[2])
put("P9622-Q013","conferido: o hífen de 'ex-mágico' (palavra composta) está correto e igual ao PDF")
json.dump(C,open(OUT,"w"),ensure_ascii=False,indent=1)
print(len(C),"correções em",OUT)
