#!/usr/bin/env python3
# UERR: regera ferramentas_nuvem/fabrica/correcoes/uerr.json (leituras feitas a olho nos recortes/paginas do PDF; cada entrada com "motivo").
import json
M=lambda s:s
C={}
def ok(o,motivo): C[o]={"motivo":motivo}
# ---------- 2021 (P8675)
ok("P8675-Q003","conferido no PDF: poema Epigrafe (texto-base B1 ligado a Q1-3); sem hifen incerto; texto apos as alternativas era o texto-base da Q4-6")
C["P8675-Q004"]={"motivo":"hifen de fim de linha: 'suspensó-rios' = 'suspensórios' (conferido no PDF, p.3)","texto_sub":[["suspensó-rios","suspensórios"]]}
ok("P8675-Q010","tira Calvin and Hobbes: imagem inteira conferida no recorte; '(www.gocomics.com)' e o credito da tira")
C["P8675-Q025"]={"motivo":"hifen de fim de linha: 'dispuser-mos' = 'dispusermos' (conferido no PDF)","texto_sub":[["dispuser-mos","dispusermos"]]}
ok("P8675-Q035","tabela da reacao (imagem) conferida no recorte: imagem completa, texto do enunciado igual ao PDF")
C["P8675-Q044"]={"motivo":"imagem 1 era so a raiz de 3 (indice de refracao da agua, no meio do texto): vira formula; imagem 2 = figura + tabela, conferida no recorte",
 "statement_sub":[["refração é \\.","refração é \\(\\sqrt{3}\\)."]],"remove_imagens":[1]}
ok("P8675-Q057","gravura 'Mercado da rua do Valongo' inteira no recorte; '(https://img.estadao.com.br)' e o credito da imagem")
C["P8675-Q058"]={"motivo":"hifen de fim de linha: 'ex-tremado' = 'extremado' (conferido no PDF)","texto_sub":[["ex-tremado","extremado"]]}
ok("P8675-Q071","mapa 'Migrantes na populacao total' com a legenda inteira no recorte; credito conferido")
C["P8675-Q072"]={"motivo":"o extrator juntou as fontes da redacao (2-4) e o tema da redacao; a questao tem 1 texto (Jornal da Unicamp) e alternativa E = 'biotecnologia.' (conferido na pag. 22)",
 "statement_sub":[["\\n\\n\\{\\{fonte:2\\}\\}\\n\\n\\{\\{fonte:3\\}\\}\\n\\n\\{\\{fonte:4\\}\\}",""]],"fontes":["(Silvio Anunciação. *Jornal da Unicamp*, 2015. Adaptado.)"],
 "alternativas":{"E":"biotecnologia."},"apos_alternativas":""}
# ---------- 2023 EAD (P8679)
C["P8679-Q003"]={"motivo":"resto de cabecalho '-- PROVA OBJETIVA --' colado na alternativa E (nao faz parte da questao)","alternativas":{"E":"poderia ser substituído por perante, sem prejuízo do sentido e da correção gramatical do texto."}}
ok("P8679-Q006","hifens conferidos: Hai-kai, piscava-me, vaga-lume sao palavras com hifen proprio")
FX="\\(f(x)=2.000+1.000\\times\\operatorname{sen}\\left(\\frac{\\pi}{6}x\\right)\\)"
CAB=("Em determinado estudo, uma população de camundongos foi observada por um período de 24 meses e, após esse período, modelada pela função\n\n"+FX+",\n\n"
 "em que \\(x\\) representa a quantidade de meses transcorridos desde o início do estudo, com \\(0\\leq x\\leq 24\\), e \\(f(x)\\) corresponde à quantidade de indivíduos dessa população, transcorridos \\(x\\) meses do início do estudo.")
C["P8679-Q017"]={"motivo":"funcao lida da pagina 5 (f(x) = 2.000 + 1.000 x sen(pi/6 x), 0 <= x <= 24)","enunciado_proprio":CAB+"\n\nConsiderando as informações do texto precedente, julgue os itens seguintes.\n\nI No início do estudo, a população de camundongos considerada era de 2.000 indivíduos.\n\nII Durante todo o estudo, a população de camundongos estudada sempre foi de, pelo menos, 2.000 indivíduos.\n\nIII A população máxima desses camundongos observada no decorrer do primeiro ano do estudo foi de 3.000 indivíduos.\n\nAssinale a opção correta."}
C["P8679-Q018"]={"motivo":"funcao lida da pagina 5 (mesma da Q17)","enunciado_proprio":CAB+"\n\nCom base nas informações desse texto, é correto concluir que, durante o segundo ano do estudo, a população máxima de camundongos ocorreu no"}
# ---------- 2024 (P8683)
for q in (2,3,4,5): ok(f"P8683-Q00{q}","poema 'O navio negreiro' (pag. 2) ligado como texto-base T1; linhas soltas que o extrator nao ligou ja estao no texto-base")
C["P8683-Q001"]={"motivo":"resto de cabecalho '-- PROVA OBJETIVA --' colado na alternativa E; poema ligado como texto-base","alternativas":{"E":"Realismo naturalista"}}
ok("P8683-Q013-ESP","texto depois das alternativas era o texto 1A4-II (ja ligado as questoes 14-17 em espanhol); apos_alternativas apagado")
ok("P8683-Q018-ING","texto depois das alternativas era o texto 1A4-I (ligado as questoes 10-13 em espanhol); apos_alternativas apagado")
C["P8683-Q019"]={"motivo":"formula da media ponderada lida da pagina 8 (N = (2P1+2,5P2+3P3+3,5P4)/11); alternativas B e E fracoes 33/7 e 55/3","apos_alternativas":"",
 "enunciado_proprio":"Na faculdade em que está matriculada, Isadora precisará fazer quatro provas como forma de avaliação dos conhecimentos adquiridos em determinada disciplina. Cada prova vale 10 pontos, e a nota final (N) é calculada pela média ponderada \\(N=\\frac{2\\cdot P_1+2{,}5\\cdot P_2+3\\cdot P_3+3{,}5\\cdot P_4}{11}\\), sendo \\(P_1\\), \\(P_2\\), \\(P_3\\) e \\(P_4\\) as notas da primeira, da segunda, da terceira e da quarta prova, respectivamente. Para ser aprovada, Isadora precisa obter nota final maior ou igual a 5,0 pontos. Na primeira, na segunda e na quarta prova, Isadora obteve, respectivamente, as seguintes pontuações: 3,0 pontos; 4,0 pontos; e 7,5 pontos.\n\nNessas condições, se Isadora passou na disciplina, então ela pode ter tirado na terceira prova uma nota mínima igual a",
 "alternativas":{"A":"4,25.","B":"\\(\\frac{33}{7}\\).","C":"5,5.","D":"5.","E":"\\(\\frac{55}{3}\\)."}}
C["P8683-Q020"]={"motivo":"alternativas com d e fracoes lidas da pagina 8","apos_alternativas":"","alternativas":{"A":"\\(d\\).","B":"\\(\\frac{\\sqrt{3}}{3}d\\).","C":"\\(\\frac{2\\sqrt{3}}{3}d\\).","D":"\\(\\sqrt{3}d\\).","E":"\\(\\left(\\frac{\\sqrt{3}}{3}+2\\right)d\\)."}}
C["P8683-Q021"]={"motivo":"alternativas com pi e fracoes lidas da pagina 8","apos_alternativas":"","alternativas":{"A":"\\(16\\pi\\) cm<sup>3</sup>.","B":"\\(\\frac{32\\pi}{3}\\) cm<sup>3</sup>.","C":"\\(\\frac{16\\pi}{3}\\) cm<sup>3</sup>.","D":"\\(\\frac{80\\pi}{3}\\) cm<sup>3</sup>.","E":"\\(\\frac{160\\pi}{3}\\) cm<sup>3</sup>."}}
C["P8683-Q023"]={"motivo":"o numero complexo do enunciado estava como imagem: transcrito (pag. 9); alternativas com raizes e fracoes lidas da pagina","apos_alternativas":"","remove_imagens":[1],
 "enunciado_proprio":"O número complexo \\(\\left(\\frac{\\sqrt{2}}{2}+\\frac{\\sqrt{2}}{2}i\\right)^{9}\\) é igual a",
 "alternativas":{"A":"\\(\\left(\\frac{\\sqrt{2}}{2}-\\frac{\\sqrt{2}}{2}i\\right)\\).","B":"\\(\\left(-\\frac{\\sqrt{2}}{2}+\\frac{\\sqrt{2}}{2}i\\right)\\).","C":"\\(\\left(-\\frac{\\sqrt{2}}{2}-\\frac{\\sqrt{2}}{2}i\\right)\\).","D":"\\(\\left(\\frac{9}{2}\\sqrt{2}+\\frac{9}{2}\\sqrt{2}i\\right)\\).","E":"\\(\\left(\\frac{\\sqrt{2}}{2}+\\frac{\\sqrt{2}}{2}i\\right)\\)."}}
C["P8683-Q027"]={"motivo":"funcao L(n) = 8n - n^2/325 lida da pagina 9","apos_alternativas":"",
 "enunciado_proprio":"Considere que o lucro líquido mensal \\(L\\), em reais, de um vendedor de brigadeiros seja calculado pela função quadrática \\(L(n)=8n-\\frac{n^{2}}{325}\\), em que \\(n\\) é a quantidade de unidades produzidas. Nesse caso, a quantidade de brigadeiros que devem ser produzidos para maximizar o lucro e o lucro máximo que o vendedor poderá obter são, respectivamente, iguais a"}
C["P8683-Q039"]={"motivo":"equacoes x = a + b t lidas da pagina 12 (grafico: 40 m em t=0 e 420 m em t=20 s)","apos_alternativas":"",
 "enunciado_proprio":"{{img:1}}\n\nO gráfico precedente representa a função horária da posição \\(x\\) de um móvel que está realizando um movimento uniforme em trajetória retilínea. Com base nesse pressuposto, assinale a opção que expressa a posição \\(x\\) do móvel, em metros, em função do tempo \\(t\\), em segundos.",
 "alternativas":{"A":"\\(x=40+19t\\)","B":"\\(x=20+38t\\)","C":"\\(x=10+38t\\)","D":"\\(x=40+38t\\)","E":"\\(x=10+19t\\)"}}
C["P8683-Q041"]={"motivo":"simbolo sigma e equacoes lidos da pagina 13","apos_alternativas":"",
 "enunciado_proprio":"Considere que um novo termômetro, com uma escala termométrica denominada sigma (\\(\\sigma\\)), tenha sido criado com as seguintes convenções: ponto de fusão da água igual a 5 °\\(\\sigma\\) e ponto de ebulição da água igual a 60 °\\(\\sigma\\). Nesse caso, assinale a opção que apresenta a equação correta de conversão de uma temperatura medida na escala \\(\\sigma\\) (\\(T_{\\sigma}\\)) para a escala Celsius (\\(T_{C}\\)).",
 "alternativas":{"A":"\\(T_{\\sigma}=\\frac{55}{100}T_{C}+10\\)","B":"\\(T_{\\sigma}=0{,}55T_{C}+100\\)","C":"\\(T_{\\sigma}=\\frac{3}{5}T_{C}+5\\)","D":"\\(T_{\\sigma}=0{,}8T_{C}+10\\)","E":"\\(T_{\\sigma}=5\\left(\\frac{11}{100}T_{C}+1\\right)\\)"}}
C["P8683-Q042"]={"motivo":"ohms e fracoes das alternativas lidos da pagina 13 (conferido em zoom)","apos_alternativas":"",
 "enunciado_proprio":"{{img:1}}\n\nO circuito precedente é composto de uma bateria com diferença de potencial de 12 V conectada aos terminais de uma combinação em paralelo de dois resistores com resistências \\(2R\\ \\Omega\\) e \\(3R\\ \\Omega\\). Nesse circuito, percorre uma corrente elétrica contínua \\(I\\) expressa por",
 "alternativas":{"A":"\\(I=\\frac{10}{R}\\) A.","B":"\\(I=\\frac{5}{6}R^{2}\\) A.","C":"\\(I=\\frac{R}{100}\\) A.","D":"\\(I=\\frac{6}{5}R\\) A.","E":"\\(I=\\frac{100}{R^{2}}\\) A."}}
C["P8683-Q044"]={"motivo":"o final do 1o paragrafo ('a seguir, e e valida unicamente...') tinha ficado de fora; ponto entre N e m2 e fonte lidos da pagina 14","apos_alternativas":"",
 "enunciado_proprio":"A lei de Coulomb é uma lei da física que descreve a interação eletrostática entre partículas eletricamente carregadas. Formulada e publicada pela primeira vez em 1783 pelo físico francês Charles Augustin de Coulomb, foi essencial para o desenvolvimento do estudo da eletricidade. Essa lei diz respeito à interação eletrostática (atração ou repulsão) entre duas cargas elétricas, conforme ilustra a figura a seguir, e é válida unicamente para um sistema de duas cargas pontuais, ou seja, duas partículas com carga concentrada em uma região muito pequena do espaço.\n\nInternet: <ufrgs.br> (com adaptações).\n\n{{img:1}}\n\nInternet: <preparaenem.com>.\n\nTendo como referência o texto e a imagem anteriormente apresentados, assinale a opção correta.",
 "alt_sub":{"B":["N\\s*[\uf000-\uf8ff]\\s*m<sup>2</sup>\\s*∙\\s*C<sup>−2</sup>","N · m<sup>2</sup> · C<sup>−2</sup>"]}}
C["P8683-Q045"]={"motivo":"angulo, seno e alternativas lidos da pagina 15","apos_alternativas":"",
 "enunciado_proprio":"Um próton de carga \\(1{,}6\\times10^{-19}\\) C apresenta uma trajetória que faz um ângulo de 45° com a direção de um campo magnético igual a \\(2\\times10^{-3}\\) T. Por isso, o próton experimenta uma força magnética de \\(1{,}6\\times10^{-16}\\) N.\n\nConsiderando as condições descritas anteriormente, e assumindo que \\(\\operatorname{sen}(45^{\\circ})=\\frac{\\sqrt{2}}{2}\\), conclui-se que o valor da velocidade do próton é igual a",
 "alternativas":{"A":"\\(\\frac{2}{\\sqrt{2}}\\times10^{6}\\) m/s.","B":"\\(\\sqrt{2}\\times10^{-6}\\) m/s.","C":"\\(\\frac{1}{\\sqrt{2}}\\times10^{6}\\) m/s.","D":"\\(\\frac{\\sqrt{2}}{2}\\times10^{-6}\\) m/s.","E":"\\(\\frac{\\sqrt{2}}{2}\\times10^{6}\\) m/s."}}
C["P8683-Q053"]={"motivo":"alternativas C e D coladas (a D ficou dentro da C); lidas do PDF, pag. 16","alternativas":{"C":"O tecido muscular desempenha principalmente funções de reserva energética e de isolamento térmico.","D":"O tecido nervoso se caracteriza pela presença da condronectina, que forma os axônios."}}
C["P8683-Q072"]={"motivo":"alternativa E tinha colado o cabecalho e os temas da prova discursiva (fora do escopo); apos_alternativas apagado","alternativas":{"E":"xenofobia."},"apos_alternativas":""}
# ---------- limpeza: "Espaço livre" (rodape da pagina) e texto/imagem de outra questao colados na alternativa E
for o in ("P8683-Q018-ESP","P8683-Q043","P8683-Q055","P8683-Q064","P8679-Q010","P8679-Q012","P8679-Q016"):
    C[o]={"motivo":"rodape 'Espaço livre' da pagina colado no fim da alternativa E: retirado","texto_sub":[["\\s*Espaço livre",""]]}
C["P8683-Q009"]={"motivo":"alternativa E tinha colado 'Espaço livre' e o texto-base 1A3-I (infografico da Q10-12) com a imagem: retirados","alternativas":{"E":"rejeição ao nacionalismo."},"remove_imagens":[1]}
C["P8683-Q012-ING"]={"motivo":"alternativa E tinha colado o texto 1A3-II inteiro (ja e texto-base das Q13-18): retirado","alternativas":{"E":"helps you to be more indifferent."}}
C["P8683-Q017-ESP"]={"motivo":"alternativa E tinha colado o infografico 'Para el año 2050' (texto-base da Q18 em espanhol): retirado","alternativas":{"E":"raramente hablar sobre ese asunto."},"remove_imagens":[1]}
json.dump(C,open("/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/uerr.json","w"),ensure_ascii=False,indent=1)
print(len(C),"correcoes")
