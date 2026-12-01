# Gera ferramentas_nuvem/fabrica/correcoes/fema.json do zero (statement_sub não é idempotente). Rodar depois do 01.
import json
OUT='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/fema.json'
C={}
def add(k,motivo,**kw): C[k]=dict(motivo=motivo,**kw)
HIF='palavra dividida pelo fim da linha (hífen de quebra) unida; conferido no recorte'
def hif(k,*pares): add(k,HIF,texto_sub=[[a,b] for a,b in pares])
hif('P6271-Q031',('envelo-pados','envelopados')); hif('P6271-Q037',('imi-dacloprida','imidacloprida'))
hif('P6273-Q015',('concreti-zarão','concretizarão')); hif('P6273-Q021',('valo-rada','valorada')); hif('P6273-Q037',('media-nos','medianos'))
hif('P6277-Q029',('melhorado-res','melhoradores')); hif('P6277-Q034',('recaptu-ra','recaptura'))
hif('P6271-Q019',('ani-quilada','aniquilada'))
ROT='o texto "(www...)" é a fonte impressa sob a imagem (não é rótulo solto); conferido no recorte da página'
for k in ('P6271-Q029','P6273-Q016','P6273-Q018','P6273-Q020','P6277-Q022','P6277-Q024','P6277-Q025'): add(k,ROT)
add('P6273-Q027','figura inteira (pirâmide de energia) e texto conferidos no recorte; nada a mudar')
add('P6273-Q010','texto depois das alternativas era o editorial de inglês (Q11–15): virou texto-base; figura descartada é a proposta de redação/rodapé; conferido no recorte')
add('P6273-Q003','texto depois das alternativas era o excerto das Q04–05: virou texto-base; conferido no recorte')
add('P6273-Q008','texto depois das alternativas era o poema "Fractal" (Q09–10): virou texto-base; conferido no recorte')
add('P6275-Q005','texto depois das alternativas era a letra do samba-enredo (Q06–08): virou texto-base; conferido no recorte')
add('P6277-Q060','tabela de 2 linhas conferida célula por célula no recorte; proposta de redação (Textos 1–3) removida, não é questão')
add('P6271-Q033','faltava a frase "Os tubos de ensaio 1, 2 e 3 possuíam, respectivamente, as" antes de "secreções:"; tabela (imagem) conferida no recorte',
    statement_sub=[['secreções:','Os tubos de ensaio 1, 2 e 3 possuíam, respectivamente, as secreções:']])
add('P6271-Q044','a seta da reação ("→") era desenhada e sumiu do texto; conferido no recorte',
    statement_sub=[[r'\(\*aq\*\) Cu\(NO','(*aq*) → Cu(NO']])
add('P6271-Q053','alternativas são desenhos (setas e caixas "F = 2 N"): recortadas da página, uma imagem por alternativa; expoente da carga corrigido; conferido no recorte (A→, B↓, C⊙ 4 N, D↑, E⊗ 4 N)')
add('P6271-Q058','enunciado reescrito lendo o recorte (palavras fora de ordem, ângulo AÔB, ângulo APO e "fora de escala" desenhados)',
    statement_sub=[[r'(?s)\A.*\Z','Considere A e B dois pontos de uma circunferência de centro O e raio que mede 12 cm tais que o ângulo \\(A\\hat{O}B\\) seja reto. Sejam r e s retas concorrentes no ponto P, em que r é tangente à circunferência no ponto A e s passa pelo ponto O. Seja, ainda, Q a projeção ortogonal de B na reta s, conforme mostra a figura a seguir.\n\n{{img:1}}\n\n*fora de escala*\n\nAdmitindo \\(\\operatorname{sen}(A\\hat{P}O)=\\frac{3}{8}\\), a distância entre os pontos B e Q é igual a']])
add('P6271-Q060','enunciado reescrito lendo o recorte (linhas partidas, fração 1/3); proposta de redação removida (não é questão)',
    statement_sub=[[r'(?s)\A.*\Z','Considere uma sequência crescente de 21 números reais, d<sub>1</sub> ≤ d<sub>2</sub> ≤ ... ≤ d<sub>21</sub>, em que d<sub>21</sub> = 5 e d<sub>11</sub> – d<sub>10</sub> = 1. Sabe-se que, considerando todos os 21 termos, a mediana supera a média em \\(\\frac{1}{3}\\) e que, considerando os 20 primeiros termos, a mediana e a média coincidem. Nessas condições, a média dos 21 termos é igual a']])
add('P6273-Q039','alternativas (equações nucleares) eram texto desenhado: transcritas lendo o recorte',
    remove_imagens=[1,2,3,4,5],
    alternativas={'A':'\\(^{210}_{83}\\text{Bi} \\longrightarrow {}^{\\,0}_{-1}\\beta + {}^{210}_{84}\\text{Po}\\)',
                  'B':'\\(^{59}_{27}\\text{Co} + {}^{1}_{0}n \\longrightarrow {}^{60}_{27}\\text{Co}\\)',
                  'C':'\\(^{230}_{90}\\text{Th} \\longrightarrow {}^{4}_{2}\\alpha + {}^{226}_{88}\\text{Ra}\\)',
                  'D':'\\(^{239}_{94}\\text{Pu} + {}^{1}_{0}n \\longrightarrow {}^{139}_{54}\\text{Xe} + {}^{99}_{40}\\text{Zr} + 2\\,{}^{1}_{0}n\\)',
                  'E':'\\(^{2}_{1}\\text{D} + {}^{3}_{1}\\text{T} \\longrightarrow {}^{4}_{2}\\text{He} + {}^{1}_{0}n\\)'})
add('P6273-Q049','a razão P/E (imagem pequena no começo) voltou para o lugar na frase; alternativas são gráficos (imagens) conferidos no recorte',
    remove_imagens=[2],
    statement_sub=[[r'\A\{\{img:2\}\}\n\n',''],[r'razão em função do tempo','razão \\(\\frac{P}{E}\\) em função do tempo']])
add('P6273-Q056','alternativas eram imagens de frações: transcritas lendo o recorte',remove_imagens=[1,2,3,4,5],
    alternativas={'A':'\\(\\frac{8}{27}\\)','B':'\\(\\frac{2}{27}\\)','C':'\\(\\frac{1}{9}\\)','D':'\\(\\frac{4}{81}\\)','E':'\\(\\frac{16}{81}\\)'})
add('P6273-Q057','alternativas eram imagens de frações: transcritas lendo o recorte (o gráfico fica como imagem)',remove_imagens=[2,3,4,5,6],
    alternativas={'A':'3','B':'\\(\\frac{12}{5}\\)','C':'2','D':'\\(\\frac{8}{5}\\)','E':'\\(\\frac{7}{3}\\)'})
add('P6273-Q059','enunciado perdeu o 1º parágrafo e os ângulos (imagem pequena); reescrito lendo o recorte',remove_imagens=[2],
    statement_sub=[[r'(?s)\A.*\Z','Considere o retângulo ABCD. No lado \\(\\overline{AD}\\), foram tomados os pontos G e H, e no lado \\(\\overline{BC}\\), foram tomados os pontos E e F, de modo que os segmentos \\(\\overline{GE}\\) e \\(\\overline{HF}\\) fossem paralelos ao lado \\(\\overline{AB}\\). O ponto X foi tomado no segmento \\(\\overline{HF}\\) e o ponto Y foi tomado no segmento \\(\\overline{GE}\\), conforme mostra a figura.\n\n{{img:1}}\n\n*fora de escala*\n\nSabe-se que BE = 3 cm, EF = 1 cm, FC = 2 cm e que os ângulos \\(B\\hat{Y}E\\), \\(Y\\hat{X}H\\) e \\(X\\hat{D}C\\) têm a mesma medida. Sabendo que HX = 5 cm, a área do retângulo ABCD é']])
add('P6273-Q060','alternativas (raízes) eram imagens: transcritas lendo o recorte; proposta de redação removida (não é questão)',remove_imagens=[2,3,4,5,6],
    alternativas={'A':'\\(\\frac{\\sqrt{35}}{2}\\) cm<sup>2</sup>','B':'\\(4\\sqrt{10}\\) cm<sup>2</sup>','C':'\\(8\\sqrt{5}\\) cm<sup>2</sup>','D':'\\(2\\sqrt{15}\\) cm<sup>2</sup>','E':'\\(\\sqrt{30}\\) cm<sup>2</sup>'})
add('P6275-Q060','enunciado perdeu "AE = 15 cm e a medida do lado AD igual à medida do lado CD"; reescrito lendo o recorte; proposta de redação removida',
    statement_sub=[[r'(?s)\A.*\Z','Considere o trapézio retângulo ABCD, com AB = 4 cm e BC = 12 cm, e o triângulo retângulo ADE, reto em A, com AE = 15 cm e a medida do lado \\(\\overline{AD}\\) igual à medida do lado \\(\\overline{CD}\\), conforme mostra a figura.\n\n{{img:1}}\n\nA área do triângulo ADE é igual a']])
add('P6277-Q048','a força \\(\\vec{F}\\) (desenhada) voltou ao texto; linhas partidas unidas; conferido no recorte',
    statement_sub=[[r'(?s)\A.*\Z','A figura mostra um bloco pressionado contra uma parede vertical por uma força \\(\\vec{F}\\) de direção horizontal. Esse bloco não desliza para baixo devido à força de atrito entre a sua superfície e a da parede.\n\n{{img:1}}\n\nSabe-se que a força \\(\\vec{F}\\) tem intensidade igual a 2,0 N e que o coeficiente de atrito estático entre as superfícies do bloco e da parede é igual a 0,4. O peso máximo que esse bloco pode ter para não deslizar para baixo é igual a']])
add('P6273-Q053','lacunas (linhas em branco do PDF) recolocadas no texto: 3 lacunas, conferido no recorte')
add('P6275-Q032','lacunas (linhas em branco do PDF) recolocadas: 2 lacunas, conferido no recorte')
add('P6275-Q051','lacunas (linhas em branco do PDF) recolocadas: 3 lacunas, conferido no recorte')
add('P6277-Q032','lacunas (linhas em branco do PDF) recolocadas: 2 lacunas, conferido no recorte')
add('P6275-Q052','as frações 6/k e -4/k (desenhadas) voltaram ao texto; conferido no recorte',
    statement_sub=[[r'(?s)\A.*\Z','Um ponto P e duas cargas elétricas puntiformes, Q<sub>1</sub> e Q<sub>2</sub>, de valores respectivamente iguais a \\(\\frac{6}{k}\\) coulombs e \\(-\\frac{4}{k}\\) coulombs estão posicionados sobre uma malha quadriculada em que o lado de cada quadrícula mede 1 m, como mostra a figura.\n\n{{img:1}}\n\nSendo k o valor da constante eletrostática do meio em que estão as cargas elétricas e admitindo que Q<sub>1</sub> e Q<sub>2</sub> são as únicas cargas elétricas na região, o potencial elétrico resultante em P vale']])
json.dump(C,open(OUT,'w'),ensure_ascii=False,indent=1); print(len(C),'entradas')
