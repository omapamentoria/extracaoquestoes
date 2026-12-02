# UEMA: monta ferramentas_nuvem/fabrica/correcoes/uema.json (leitura dos recortes das pendentes: tabelas, alternativas desenhadas, confirmações) e
# move a frase que ficou na alternativa E da Q17 de 2021/04-07 para o texto-base da Q18. Idempotente.
import json,glob,re
R="/home/user/extracaoquestoes"; F=R+"/ferramentas_nuvem/fabrica/correcoes/uema.json"
C={}
def L(s): return "\\("+s+"\\)"
def tab(cols,linhas): return {k:"; ".join(f"{c}: {v}" for c,v in zip(cols,l)) for k,l in zip("ABCDE",linhas)}
C["P8462-Q017"]={"motivo":"recorte: as alternativas a)–e) são as linhas de um quadro (Tipo de mapa / Característica-utilização); cada linha virou uma alternativa; imagens das linhas saem; a frase 'As rotas do narcotráfico… questão 18' abaixo da E é o início do texto-base da Q18",
 "alternativas":tab(["Tipo de mapa","Característica/utilização"],[
  ("Econômico","representa as atividades produtivas e financeiras com dados socioeconômicos para monitorar a pobreza, a fome, a distribuição das indústrias e de determinados tipos de serviços."),
  ("Histórico","representa o rústico, o envelhecido com traços da contemporaneidade para se compreender como as pessoas, em outros tempos, concebiam o seu espaço financeiro e a densidade demográfica."),
  ("Físico","representa os espaços naturais e econômicos de um ambiente para mapear informações atualizadas dos rios, do relevo, da vegetação e da população de uma dada região."),
  ("Político","representa a distribuição dos territórios nacionais e econômicos para delimitar as fronteiras entre os países e as divisas entre os estados, as cidades e o fluxo sociofinanceiro."),
  ("Demográfico","representa as populações e os ambientes naturais para abranger a concentração econômica de habitantes e de moradias, de agrupamentos étnicos, de densidade demográfica e de dinâmicas ambientais.")]),
 "remove_imagens":[1,2,3,4]}
C["P8462-Q036"]={"motivo":"recorte: alternativas A, C, D, E eram texto desenhado (raízes); transcritas lendo o recorte; B é 35","alternativas":{"A":L(r"35\sqrt{3+2\sqrt{2}}"),"C":L(r"35\sqrt{2+2\sqrt{2}}"),"D":L(r"35\sqrt{3-2\sqrt{2}}"),"E":L(r"35\sqrt{2-2\sqrt{2}}")},"remove_imagens":[2,3,4,5]}
C["P8464-Q033"]={"motivo":"recorte: a alternativa E está impressa como 'd) 12/85' (erro de rótulo da própria prova, que repete d); é a quinta alternativa","alternativas":{"D":"5/188","E":"12/85"}}
C["P8464-Q035"]={"motivo":"recorte: alternativas eram fórmulas desenhadas (bloco de imagem); transcritas lendo o recorte; a figura da caixa fica","alternativas":{"A":L(r"\frac{32r^3(6-\pi)}{3}"),"B":L(r"\frac{4r^3(48-\pi)}{3}"),"C":L(r"\frac{8r^3(3-4\pi)}{3}"),"D":L(r"\frac{4r^3(6-\pi)}{3}"),"E":L(r"\frac{32r^3(3-\pi)}{3}")},"remove_imagens":[2]}
C["P8464-Q042"]={"motivo":"recorte: alternativas a)–e) são os cinco gráficos de entalpia, na ordem das imagens 1 a 5","alternativas":{k:"{{img:%d}}"%i for i,k in enumerate("ABCDE",1)}}
C["P8468-Q041"]={"motivo":"recorte: alternativas c), d), e) com raiz: 2√5/3, 2√5/9, 3√20; imagem pequena era a raiz","alternativas":{"C":L(r"\frac{2\sqrt{5}}{3}"),"D":L(r"\frac{2\sqrt{5}}{9}"),"E":L(r"3\sqrt{20}")},"remove_imagens":[1]}
C["P8468-Q049"]={"motivo":"recorte: alternativas são linhas de um quadro (percentuais e total arrecadado); o quadro de preços no enunciado confere com o recorte; a foto do ferry boat fica","alternativas":tab(["Percentuais de passageiros e de veículos","Total arrecadado"],[("41,50% e 50%","R$ 6.670,00"),("55% e 51%","R$ 6.402,00"),("41% e 55,71%","R$ 6.802,00"),("54,5% e 45%","R$ 6.527,00"),("50% e 56,70%","R$ 6.930,00")]),"remove_imagens":[2,3,4,5]}
C["P8468-Q056"]={"motivo":"recorte: alternativas são linhas de um quadro (Formação / Justificativa); o extrator juntou tudo na A","alternativas":tab(["Formação","Justificativa"],[("maltose e frutose","Polissacarídeo formado pelas pentoses solúveis em água."),("glicose e maltose","Dissacarídeo formado por uma hexose e uma pentose, respectivamente."),("frutose e lactose","Polissacarídeo formado por monossacarídeos solúveis em água."),("glicose e frutose","Dissacarídeo formado pela ligação glicosídica entre os dois monossacarídeos."),("lactose e maltose","Dissacarídeo formado pelos dois monossacarídeos insolúveis em água.")])}
C["P8470-Q032"]={"motivo":"recorte: alternativas são linhas de um quadro (intensidade, direção, sentido); enunciado diz 'vale 10 π cm' (o π tinha se perdido)","statement_sub":[["vale 10 cm","vale 10 π cm"]],"alternativas":tab(["Intensidade","Direção","Sentido"],[("30.10<sup>-7</sup> T","Perpendicular à folha","apontando para fora da folha"),("130.10<sup>-7</sup> T","Perpendicular à folha","apontando para fora da folha"),("100.10<sup>-7</sup> T","Perpendicular à folha","apontando para dentro da folha"),("70.10<sup>-7</sup> T","Perpendicular à folha","apontando para dentro da folha"),("0,7.10<sup>-7</sup> T","Perpendicular à folha","apontando para fora da folha")]),"remove_imagens":[2,3,4,5]}
C["P8470-Q044"]={"motivo":"recorte: quadro de experimentos confere; o título 'PROVA DE PRODUÇÃO TEXTUAL' que grudou na alternativa E é o início da redação (não entra)","alternativas":{"E":"2"}}
C["P8472-Q057"]={"motivo":"recorte: quadro de materiais confere; alternativas são linhas de um quadro (Material / Tipo de reação)","alternativas":tab(["Material","Tipo de Reação"],[("Sabão","precipitação"),("Sabão","neutralização"),("Carbonato de sódio","precipitação"),("Suco de limão","precipitação"),("Suco de limão","neutralização")]),"remove_imagens":[1,2,3,4]}
CONF={ # conferidos no recorte: nada a mudar
 "P8472-Q046":"recorte: quadro e figura conferem",
 "P8462-Q008":"recorte: 'encantar-me' e 'meia-água' são palavras com hífen mesmo","P8470-Q036":"recorte: 'papel-cartão' e 'situação-problema' têm hífen mesmo","P8472-Q029":"recorte: 'inter-relações' e 'bumba-meu-boi' (quebra de linha em 'bumba-meu-/boi') estão certos",
 **{o:"recorte: a figura está inteira e a linha solta era a fonte/crédito da imagem (virou fonte)" for o in ['P8462-Q013','P8462-Q025','P8462-Q029','P8464-Q025','P8466-Q013','P8466-Q014','P8466-Q024','P8466-Q034','P8468-Q025','P8468-Q026','P8468-Q031','P8468-Q043','P8470-Q015','P8470-Q028','P8472-Q021','P8472-Q024','P8472-Q040','P8472-Q044']},
 "P8468-Q015":"recorte: a charge da Q15 está no texto-base; a imagem depois da E é o texto-base em figura da Q16 (inglês), refeito em 01_linguas.py",
 "P8462-Q019":"recorte: a frase abaixo da E é o cabeçalho do texto da Q20, movida para o texto-base","P8466-Q004":"recorte: o texto abaixo da E é o texto-base das questões 05 a 08, movido","P8468-Q003":"recorte: o texto abaixo da E é a introdução do texto-base das questões 04 e 05, movido","P8472-Q015":"recorte: o texto abaixo da E é o texto em inglês das questões 16 e 17, refeito em 01_linguas.py",
 "P8468-Q060":"recorte: as figuras depois da E são da proposta de redação (não entra)","P8472-Q060":"recorte: a figura depois da E é da proposta de redação (não entra)",
}
for o,m in CONF.items(): C.setdefault(o,{"motivo":m})
json.dump(C,open(F,"w"),ensure_ascii=False,indent=1)
# frase da Q17 -> texto-base da Q18 (P8462-T7)
d=glob.glob(R+"/_banco/questoes/UEMA/*/P8462")[0]; tbs=json.load(open(d+"/textos_base.json"))
t=[x for x in tbs if x["id"]=="P8462-T7"][0]; fr="As rotas do narcotráfico organizaram-se, essencialmente, em torno de eixos centro-americanos e caribenhos, buscando os vastos mercados norte-americano e europeu. Leia os textos a seguir para responder à questão 18."
if not t["texto"].startswith(fr): t["texto"]=fr+"\n\n"+t["texto"]; json.dump(tbs,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
print(len(C),"entradas")
