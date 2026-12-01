# UFJF 2023 PISM 3 (economia e humanas) dia 2 = P8766: Q9 (tabela e setas ⇌ lidas no recorte, alt. E vazia), Q7 (HCO3-), Q15 (ordem figura/texto),
# Q16 (extrator nao achou: "Questão 1 –" da pag. 13; alternativas C e D iguais no original; gabarito oficial = anulada), Q20 (aviso das discursivas), Q1/Q13 conferidas.
import re,sys,copy,fitz,warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,"/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufjf"); from util import *
qf,qs,por=prova("P8766"); D=os.path.dirname(qf)
q=por[9]
q["enunciado"]=q["enunciado"].replace("(cid:1)","⇌")
for a in q["alternativas"]: a["texto"]=a["texto"].replace("(cid:1)","⇌")
q["alternativas"][4]["texto"]="a reação Ce<sup>4+</sup> + Fe<sup>2+</sup> ⇌ Ce<sup>3+</sup> + Fe<sup>3+</sup> não é espontânea."
print(q["alternativas"][0],q["alternativas"][1]["texto"])
motivo("P8766",9,"tabela de potenciais, setas ⇌ e alternativa E lidas no recorte da pág. 6 (UFJF/04)")
q=por[7]; q["enunciado"]=q["enunciado"].replace("HCO<sup>-</sup><sub>3</sub>(aq)","HCO<sub>3</sub><sup>-</sup>(aq)"); motivo("P8766",7,"equilíbrio CO2/H2O conferido no recorte (UFJF/04)")
q=por[15]; e=q["enunciado"]; i=e.index("– Os gráficos"); q["enunciado"]=e[i:].strip()+"\n\n{{img:1}}\n\n{{fonte:1}}"
motivo("P8766",15,"figura (2 gráficos) conferida no recorte; texto e figura recolocados na ordem da prova (UFJF/04)")
q=por[20]; q["apos_alternativas"]=""; motivo("P8766",20,"imagem das Diretas Já conferida no recorte; aviso das questões discursivas apagado (UFJF/04)")
motivo("P8766",1,"só o título 'QUESTÕES OBJETIVAS' ficou solto; questão conferida (UFJF/04)")
motivo("P8766",13,"gráfico dos portos conferido no recorte; o '–' é o cabeçalho da questão (UFJF/04)")
if 16 not in por:
    n=copy.deepcopy(por[15]); pg=fitz.open(R+"/_norm/P8766.pdf")[12]
    os.makedirs(D+"/img",exist_ok=True); pg.get_pixmap(clip=fitz.Rect(85,197,510,436),dpi=150).save(D+"/img/Q016_img1.png")
    n.update(id="P8766-Q016",numero=16,paginas=[13],gabarito=None,anulada=False,alertas=[],recortes=[],
      enunciado="– Observe a imagem abaixo:\n\n{{img:1}}\n\n{{fonte:1}}\n\nSobre o Movimento Tenentista, é **CORRETO** afirmar:\n\nA charge evoca, simultaneamente, dois eventos da história recente do continente americano. A partir da charge, podemos afirmar que:",
      fontes=["Tenentismo. Reprodução. Disponível em: https://tab.uol.com.br/faq/o-que-foi-o-tenentismo-as-origens-as-lutas-as-consequencias.htm Acesso 22 ago. 2022."],
      imagens=[{"id":1,"arquivo":"img/Q016_img1.png","pagina":13,"bbox":[85,197,510,436]}],apos_alternativas="",
      alternativas=[{"letra":L,"texto":t} for L,t in zip("ABCDE",["O tenentismo, formado em sua maioria por tenentes e capitães do Exército, foi um movimento de contestação às oligarquias da Primeira República.","O movimento tenentista tinha como principal bandeira a oposição à participação do Brasil na Segunda Guerra Mundial.","O tenentismo, ocorrido durante a ditadura do Estado Novo, foi um movimento de sublevação de classes militares contra os altos salários de outros oficiais do Exército.","O tenentismo, ocorrido durante a ditadura do Estado Novo, foi um movimento de sublevação de classes militares contra os altos salários de outros oficiais do Exército.","O movimento tenentista defendeu a criação do Partido Tenentista Brasileiro, idealizado e liderado por Luís Carlos Prestes."])])
    qs.append(n); qs.sort(key=lambda x:x["numero"])
motivo("P8766",16,"questão que o extrator não achou ('Questão 1 –', pág. 13) transcrita lendo a página; alternativas C e D iguais no original; gabarito oficial anulada (UFJF/04)")
salva(qf,qs)
