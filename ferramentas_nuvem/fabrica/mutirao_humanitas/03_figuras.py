# Figuras conferidas uma a uma no recorte da página (a legenda/fonte solta junto da imagem é só a fonte impressa; nada a mudar)
# e as poucas que precisaram de ajuste. Grava em correcoes/humanitas.json (idempotente).
import json
F='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/humanitas.json'; C=json.load(open(F))
fr=lambda a,b:"\\(\\frac{%s}{%s}\\)"%(a,b)
ALL=r"(?s)\A.*\Z"
def add(q,motivo,**kw): C[q]=dict({"motivo":motivo},**kw)
OK={'P6438-Q023':"cartum com a fonte (www.irancartoon.ir) logo abaixo, impressa assim; figura inteira",
 'P6438-Q031':"a tabela do código genético é uma figura inteira (colunas giradas), mantida como imagem; a sequência de bases está no texto",
 'P6441-Q016':"gráfico completo e legível; 'Essa função possui' é o começo da pergunta, não rótulo",
 'P6441-Q025':"'Alfabetização' é o título impresso acima do mapa; mapa completo e fonte ligada",
 'P6444-Q021':"charge com duas cenas e a fonte (blogdolute) abaixo; figura inteira",
 'P6452-Q028':"três fotografias e a fonte abaixo; figura inteira",
 'P6455-Q001':"tirinha completa; a fonte (www.folha.uol.com.br) vem abaixo, como impresso",
 'P6455-Q025':"mapa interativo completo; fonte abaixo",
 'P6455-Q037':"foto completa; fonte abaixo",
 'P6458-Q001':"cartum completo; fonte abaixo",
 'P6458-Q030':"fotografia completa; fonte abaixo",
 'P6458-Q035':"questão de inglês: texto, fonte e cartum completos (idioma já marcado pelo extrator)",
 'P6461-Q021':"mapa completo com legenda; fonte abaixo",
 'P6461-Q024':"gráfico de barras completo; fonte abaixo",
 'P6464-Q019':"figura da jarra e do copinho completa; '*fora de escala*' é o rótulo impresso sob a figura (já está dentro da imagem)",
 'P6464-Q035':"figura 'Coronavirus' completa; fonte abaixo",
 'P6469-Q001':"imagem da campanha completa; fonte abaixo",
 'P6474-Q013':"pirâmide etária completa; fonte abaixo",
 'P6474-Q027':"pintura completa; fonte abaixo",
 'P6474-Q036':"foto do ventilador com 'Extremidade de uma pá' e 'Centro de rotação' dentro da imagem; completa",
 'P6482-Q037':"foto do caminhão na caixa de retenção completa; fonte abaixo",
 'P6496-Q025':"logo da ONU completo; fonte abaixo",
 'P6496-Q030':"panfleto completo (a tradução fica dentro da imagem); fonte abaixo",
 'P6501-Q030':"charge completa; fonte abaixo",
 'P6501-Q035':"cartaz em inglês completo; fonte abaixo"}
for q,m in OK.items(): add(q,"figura conferida no recorte da página: "+m)
add('P6438-Q021',"hífen de quebra de linha desfeito: bipar-tidário → bipartidário; 'político-institucional' e 'nacional-desenvolvimentismo' são palavras compostas e ficam",texto_sub=[["bipar-tidário","bipartidário"]])
add('P6444-Q012',"enunciado completado pelo recorte: i = √−1 (era imagem solta no começo)",remove_imagens=[1],
    statement_sub=[[ALL,"Sendo "+"\\(i=\\sqrt{-1}\\)"+" a unidade imaginária e dado o polinômio p(x) = x<sup>4</sup> + 5x<sup>3</sup> + 7x<sup>2</sup> + 5x + 6, observe que p(i) = 0. Esse polinômio tem duas raízes reais que pertencem ao conjunto dos números"]])
add('P6444-Q017',"fim do enunciado completado pelo recorte: 'Dados os valores de tg α = 2/5 e tg β = 2/3, a área do triângulo ABC é'",
    statement_sub=[["\\n\\nABC é\\Z","\\n\\nDados os valores de tg α = "+fr(2,5)+" e tg β = "+fr(2,3)+", a área do triângulo ABC é"]])
add('P6452-Q025',"tabela 'Representações cartográficas' (duas colunas: escala grande e escala média) remontada pelo recorte; palavras partidas e colunas misturadas desfeitas",
    statement_sub=[[ALL,"**Representações cartográficas**\\n\\n| 1 | 2 |\\n|---|---|\\n| Escala grande | Escala média |\\n| Utilizadas quando há exigência de um detalhamento minucioso do terreno, como, por exemplo, rede de água, esgoto etc. | São elaboradas com base em levantamento aerofotogramétrico e contêm detalhes planimétricos e altimétricos. |\\n\\n{{fonte:1}}\\n\\nOs números 1 e 2, presentes na tabela, correspondem, respectivamente, a"]])
add('P6496-Q039',"'50,0 cm' é rótulo de medida que já está dentro da figura: sai do texto",statement_sub=[["\\n\\n50,0 cm(?=\\n\\n\\{\\{img:1\\}\\})",""]])
add('P6501-Q028',"tabela de exportações do Brasil colonial (9 produtos e total) transcrita do recorte como tabela de texto; imagem solta retirada",remove_imagens=[1],
    statement_sub=[["\\{\\{img:1\\}\\}","| Produto | Valor (libras esterlinas) |\\n|---|---:|\\n| Açúcar | 300 000 000 |\\n| Ouro e diamantes | 170 000 000 |\\n| Couros | 15 000 000 |\\n| Pau-brasil e outras madeiras | 15 000 000 |\\n| Tabaco | 12 000 000 |\\n| Algodão | 12 000 000 |\\n| Arroz | 4 500 000 |\\n| Café | 4 000 000 |\\n| Cacau, especiarias e outras drogas | 3 500 000 |\\n| **Total** | **536 000 000** |"]])
add('P6501-Q038',"fórmula D = (n−1)/R conferida no recorte (sinal de menos com espaços finos trocado por '-'); figura da lente mantida",texto_sub=[["n\\\\,−\\\\,1","n-1"]])
json.dump(C,open(F,'w'),ensure_ascii=False,indent=1)
