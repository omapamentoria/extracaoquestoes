# Famema 2022 (FGV): o gabarito definitivo tem uma tabela por curso e por tipo ("Medicina – Tipo 1", 2 linhas de 20 numeros,
# "*" = questao anulada). A prova do Drive e o Tipo 1 (BRANCA). Duas leituras independentes, que tem de dar igual:
#   le   : pdftotext -layout, linhas "numero" seguidas de linhas "letra"
#   le_b : pdfplumber, letra pela posicao (x) debaixo de cada numero
import re,subprocess
TIPO={"P7771":"Medicina – Tipo 1"}     # prova -> bloco do gabarito
def _blocos_texto(pdf):
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout.split("\n"); b={}; atual=None
    for L in t:
        m=re.match(r"^\s*(Enfermagem|Medicina)\s*[–-]\s*Tipo\s*(\d)\s*$",L)
        if m: atual=f"{m.group(1)} – Tipo {m.group(2)}"; b[atual]=[]; continue
        if atual: b[atual].append(L)
    return b
def le(pdf,cor=None,bloco=None):
    bloco=bloco or cor; g={}
    L=_blocos_texto(pdf)[bloco]; i=0
    while i<len(L)-1:
        nums=re.findall(r"\d+",L[i]); 
        if len(nums)==20 and all(re.fullmatch(r"\d+",x) for x in L[i].split()):
            let=L[i+1].split()
            if len(let)==20:
                for n,v in zip(nums,let): g[(int(n),None)]="anulada" if v=="*" else v
                i+=2; continue
        i+=1
    return g
def le_b(pdf,bloco="Medicina – Tipo 1"):
    import pdfplumber
    g={}; curso,tipo=bloco.split(" – Tipo "); 
    for pg in pdfplumber.open(pdf).pages:
        ws=pg.extract_words(); tit=[w for w in ws if w["text"]=="Tipo"]
        # linhas de titulo: "Medicina – Tipo N"
        for w in tit:
            lin=[x for x in ws if abs(x["top"]-w["top"])<2]; txt=" ".join(x["text"] for x in sorted(lin,key=lambda x:x["x0"]))
            if txt.replace("-","–")!=f"{curso} – Tipo {tipo}": continue
            abaixo=sorted({round(x["top"]) for x in ws if x["top"]>w["top"]+5})
            prox=[w2["top"] for w2 in tit if w2["top"]>w["top"]+5]; lim=min(prox) if prox else 1e9
            lins=[y for y in abaixo if y<lim][:4]
            for ynum,yl in ((lins[0],lins[1]),(lins[2],lins[3])):
                nums=[x for x in ws if round(x["top"])==ynum and x["text"].isdigit()]; lets=[x for x in ws if round(x["top"])==yl]
                for n in nums:
                    c=(n["x0"]+n["x1"])/2; l=min(lets,key=lambda x:abs((x["x0"]+x["x1"])/2-c)); g[(int(n["text"]),None)]="anulada" if l["text"]=="*" else l["text"]
    return g
