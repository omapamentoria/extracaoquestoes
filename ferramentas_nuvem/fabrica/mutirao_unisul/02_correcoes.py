#!/usr/bin/env python3
# Grava ferramentas_nuvem/fabrica/correcoes/unisul.json (UNISUL parte 107). Rodar depois do 01_textos_base.py.
import json,re
W=r"(?s)\A.*\Z"
C={"_junta_linhas_global":True,"_remove_banner_imgs":True}
def ok(k,m,**kw): C[k]=dict(motivo=m,**kw)
ok("P7479-Q014","lido no recorte (p.6): f(x)=log2 x, g(x)=(1/2)^(x-k), 1<=x<=6; a imagem 1 era só a fórmula de g(x) (transcrita)",
 statement_sub=[[W,"A análise dos dados sobre 2 vírus diferentes, A e B, que estavam circulando em uma cidade, constatou que, em determinado momento, a contaminação pelo vírus A começou a aumentar de acordo com a função \\( f(x) = \\log_2 x \\) e que a contaminação pelo vírus B começou a diminuir de acordo com a função \\( g(x) = \\left(\\dfrac{1}{2}\\right)^{(x-k)} \\), sendo k > 0, f(x) e g(x) o número de infectados, em milhares, e x o número de semanas, com 1 ≤ x ≤ 6. Sabe-se que, na 2<sup>a</sup> semana, havia 1000 infectados com o vírus B, isto é, g(2) = 1, e que, durante todo o período analisado, nenhum infectado era portador dos 2 vírus.\n\nNessas condições, na 4<sup>a</sup> semana, o número de infectados com o vírus A, em relação ao número de infectados com o vírus B era"]],
 remove_imagens=[1])
ok("P7479-Q016","lido no recorte (p.6): f(x)=3-cos(kx), g(x)=2 sen(x/k), 0<k<=2; a imagem 1 era só a fórmula de g(x)",
 statement_sub=[[W,"Considere as funções trigonométricas \\( f(x) = 3 - \\cos(kx) \\) e \\( g(x) = 2\\,\\operatorname{sen}\\left(\\dfrac{x}{k}\\right) \\), com 0 < k ≤ 2. Se f(π) = 2, o valor de g(3π) é igual a"]],
 remove_imagens=[1])
ok("P7479-Q018","lido no recorte (p.7): alternativas 2√3, 3√3, 4√2, 3√2, 2√2 (raízes desenhadas); figura mantida como imagem",
 alternativas={"A":"\\( 2\\sqrt{3} \\)","B":"\\( 3\\sqrt{3} \\)","C":"\\( 4\\sqrt{2} \\)","D":"\\( 3\\sqrt{2} \\)","E":"\\( 2\\sqrt{2} \\)"})
ok("P7479-Q025","conferido na página 9: '(https://advambiental.com.br.)' é a fonte impressa da figura (mantida como legenda)")
ok("P7479-Q030","conferido: 'majo-ritárias' é hífen de fim de linha",texto_sub=[["majo-ritárias","majoritárias"]])
ok("P7479-Q040","conferido: 'dissi-pava' e 'dissipa-vam' são hífens de fim de linha; '(https://ciclovivo.com.br)' é a fonte da figura",
 texto_sub=[["dissi-pava","dissipava"],["dissipa-vam","dissipavam"]])
ok("P7488-Q001","tirinha (p.3); '(https://nanquim.com.br)' é a fonte impressa; a crônica que vinha depois das alternativas virou texto-base das Q2-Q5 (01_textos_base.py)")
ok("P7488-Q011","lido no recorte (p.6): figura do estacionamento mantida; alternativas 1/3, 2/3, 1/2, 3/4, 1/4 (frações desenhadas)",
 statement_sub=[[W,"{{img:1}}\n\nO estacionamento de uma loja possui quatro vagas e, inicialmente, todas estavam desocupadas. A probabilidade de que, após a chegada aleatória de três automóveis, a única vaga ainda disponível seja exatamente a indicada na figura acima é:"]] if False else {},
 alternativas={"A":"\\( \\dfrac{1}{3} \\)","B":"\\( \\dfrac{2}{3} \\)","C":"\\( \\dfrac{1}{2} \\)","D":"\\( \\dfrac{3}{4} \\)","E":"\\( \\dfrac{1}{4} \\)"},
 remove_imagens=[2,3,4,5,6])
C["P7488-Q011"].pop("statement_sub",None)
C["P7488-Q011"]["statement_sub"]=[[W,"O estacionamento de uma loja possui quatro vagas e, inicialmente, todas estavam desocupadas. A probabilidade de que, após a chegada aleatória de três automóveis, a única vaga ainda disponível seja exatamente a indicada na figura\n\n{{img:1}}\n\né:"]]
ok("P7488-Q013","conferido na página 6: '*fora de escala*' é a legenda impressa do gráfico (mantida)")
ok("P7488-Q018","lido no recorte (p.7): alternativas 800, 8000, 8000π, 8000/π², 8000/π (a E estava vazia); figura mantida",
 alternativas={"A":"800","B":"8000","C":"\\( 8000\\pi \\)","D":"\\( \\dfrac{8000}{\\pi^2} \\)","E":"\\( \\dfrac{8000}{\\pi} \\)"},remove_imagens=[2,3,4,5])
ok("P7488-Q021","conferido: 'integras-sem' é hífen de fim de linha",texto_sub=[["integras-sem","integrassem"]])
ok("P7488-Q022","conferido na página 9: '(https://estradas.com.br)' é a fonte impressa da figura (mantida)")
ok("P7488-Q029","conferido na página 11: '(https://imagohistoria.blogspot.com)' é a fonte impressa da figura (mantida)")
ok("P7493-Q016","lido no recorte (p.6): h(t) = 10 + 8·sen(π/12)·, exatamente como impresso (a variável t não aparece depois do ponto; o gabarito 2 m e 18 m não depende dela)",
 statement_sub=[[W,"Em uma roda gigante, as cabines acopladas à roda sobem e descem conforme ela gira, de modo que a altura h (em metros) do piso de uma das cabines em relação ao chão ao longo do tempo t (em minutos), é dada pela função\n\n\\( h(t) = 10 + 8 \\cdot \\operatorname{sen}\\left(\\dfrac{\\pi}{12}\\right) \\cdot \\)\n\n{{img:1}}\n\nAs alturas mínima e máxima do piso dessa cabine em relação ao chão, que poderão ser atingidas, são, respectivamente,"]])
ok("P7493-Q018","conferido: 'des-considerem' e 'inter-romperem' são hífens de fim de linha",texto_sub=[["des-considerem","desconsiderem"],["inter-romperem","interromperem"]])
ok("P7493-Q020","conferido na página 8: a tabela em imagem é a do caderno (mantida como imagem); alternativas 1010, 1101, 1001, 1100, 1111")
ok("P7479-Q008","conferido: 'pará-grafo' é hífen de fim de linha",texto_sub=[["pará-grafo","parágrafo"]])
ok("P7493-Q006","lido na página 3: o trecho sublinhado é o verso inteiro 'Onde me uni ao mar, ao vento e à lua.' (o extrator leu como fração e perdeu 'sublinhado é' e o 'ª' de 1ª)",
 statement_sub=[[r"(?s)Na passagem “Aquela praia extasiada<sub>a</sub>.*?o verso\s+uma oração","Na passagem “Aquela praia extasiada e nua, / <u>Onde me uni ao mar, ao vento e à lua.</u>” (1<sup>a</sup> estrofe), o verso sublinhado é uma oração"]])
ok("P7488-Q016","lido na página 7: a imagem 2 era a linha '1,7 < √3 < 1,75, a distância entre B e C é' (cortada do enunciado); transcrita",
 statement_sub=[[re.escape("{{img:1}}\n\n{{img:2}}\n\nSupondo que a trajetória da bola seja retilínea e utilizando"),"{{img:1}}\n\nSupondo que a trajetória da bola seja retilínea e utilizando \\( 1{,}7 < \\sqrt{3} < 1{,}75 \\), a distância entre B e C é"]],
 remove_imagens=[2])
ok("P7493-Q012","lido na página 5: alternativas são frações desenhadas (o extrator perdeu a barra); A 60·59·58·57·56·55; B esse produto sobre 6!; C 60^6 sobre 6!; D 60^6; E o produto sobre 6!·2!",
 alternativas={"A":"\\( 60 \\cdot 59 \\cdot 58 \\cdot 57 \\cdot 56 \\cdot 55 \\)","B":"\\( \\dfrac{60 \\cdot 59 \\cdot 58 \\cdot 57 \\cdot 56 \\cdot 55}{6!} \\)","C":"\\( \\dfrac{60^{6}}{6!} \\)","D":"\\( 60^{6} \\)","E":"\\( \\dfrac{60 \\cdot 59 \\cdot 58 \\cdot 57 \\cdot 56 \\cdot 55}{6! \\cdot 2!} \\)"})
ok("P7493-Q015","lido na página 6: f(x) = −x/4 + 3; alternativas g(x) = −x/4 − 3; 4x + 3; −4x + 3; x/4 − 3; x/4 + 3 (frações desenhadas embaralhadas pelo extrator)",
 statement_sub=[[re.escape("f(x) = − \\(\\frac{x}{4}\\) + 3 ,"),"\\( f(x) = -\\dfrac{x}{4} + 3 \\),"]],
 alternativas={"A":"\\( g(x) = -\\dfrac{x}{4} - 3 \\)","B":"\\( g(x) = 4x + 3 \\)","C":"\\( g(x) = -4x + 3 \\)","D":"\\( g(x) = \\dfrac{x}{4} - 3 \\)","E":"\\( g(x) = \\dfrac{x}{4} + 3 \\)"})
ok("P7493-Q017","conferido: o sinal de menos saía como '*–*' (itálico); coordenadas refeitas sem a marcação",
 texto_sub=[[r"\*–\*\s?","–"],[r"\(– 4","(–4"]])
json.dump(C,open("/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unisul.json","w"),ensure_ascii=False,indent=1)
