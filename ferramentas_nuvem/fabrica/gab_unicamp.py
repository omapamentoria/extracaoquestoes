# Leitor de gabarito oficial da UNICAMP (1a fase) POR CADERNO. O PDF do gabarito tem uma tabela para cada par de provas
# ("PROVAS Q e W", "PROVAS R e Z"...) ou uma tabela de 4 colunas (2016: "SeX QeZ ReY TeW"). Cada prova do Drive e de UM par;
# ler a primeira tabela dava o gabarito do caderno errado. "*" = questao anulada.
# Uso: gab_unicamp.py <gabarito.pdf> <par, ex.: RZ>   -> imprime numero:letra
import re,subprocess,sys
VERSAO={"P9573":"RZ","P9575":"SX","P9577":"QY","P9581":"QX","P9582":"QX","P9585":"EG","P9587":"QX","P9589":"QZ","P9591":"QY",
        "P9592":"QZ","P9599":"QX","P9600":"QY","P9578":"RZ",
        "P2102":"QZ","P2116":"QZ","P2140":"QX"}   # par de cadernos da prova (capa do PDF ou nome do arquivo)
def _v(x): return "anulada" if x.strip()=="*" else x[0]   # "*" sozinho = anulada; "D*" (2016, sem nota no PDF) = a letra D
def le(pdf,par):
    par="".join(sorted(par.upper())) if par else ""
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g={}
    # formato 2016: cabecalho "SeX QeZ ReY TeW" e linhas "n a b c d  m a b c d"
    h=re.search(r"^\s*((?:[A-Z]\s?e\s?[A-Z]\s+){3}[A-Z]\s?e\s?[A-Z])\s+(?:[A-Z]\s?e\s?[A-Z]\s+){3}[A-Z]\s?e\s?[A-Z]\s*$",t,re.M)
    if h:
        cols=["".join(sorted(re.sub(r"[^A-Z]","",c))) for c in re.findall(r"[A-Z]\s?e\s?[A-Z]",h.group(1))]
        if par not in cols: return {}
        i=cols.index(par)
        for L in t.split("\n"):
            m=re.match(r"^\s*(\d{1,2})\s+((?:[A-D]\*?\s+){3}[A-D]\*?)\s+(\d{1,2})\s+((?:[A-D]\*?\s+){3}[A-D]\*?)\s*$",L)
            if m:
                g[(int(m.group(1)),None)]=_v(m.group(2).split()[i]); g[(int(m.group(3)),None)]=_v(m.group(4).split()[i])
        return g
    # formato por pares: "PROVAS Q e W" + linhas "01 D 19 A 37 B ..."
    secs=re.split(r"PROVAS?\s+([A-Z])\s+e\s+([A-Z])",t)
    for k in range(1,len(secs),3):
        if "".join(sorted(secs[k]+secs[k+1]))!=par: continue
        for L in secs[k+2].split("\n"):
            if re.match(r"^\s*(\d{1,2}\s+[A-D*]\s*)+$",L):
                for n,v in re.findall(r"(\d{1,2})\s+([A-D*])",L): g.setdefault((int(n),None),_v(v))
    return g
if __name__=="__main__":
    g=le(sys.argv[1],sys.argv[2]); print(len(g),"questoes:"," ".join(f"{k[0]}{v[0] if v!='anulada' else '*'}" for k,v in sorted(g.items())))

# PDFs oficiais que nao estao ligados no catalogo (baixados do site da Comvest) e gabarito so em imagem (lido a olho, caderno R e Z)
EXTRA={"P9600":"/home/user/extracaoquestoes/_banco/gabaritos_unicamp/gabarito_2027_QY.pdf"}   # comvest.unicamp.br/wp-content/uploads/2026/10/gabarito_2027_QY.pdf
IMAGEM={"P9578":"BDDCCCBCAABBCBCADCACBADBDBCACABCDBDDBDABDCBDCBCABCAADBBABCCDCDDCBBBACBDBABDDBDABCCBCDAADCB"}   # 2018, R e Z (gabarito2018.pdf e so imagem)
assert all(len(v)==90 for v in IMAGEM.values())
def le_pid(pid,pdf):
    """gabarito oficial do caderno da prova <pid> (pdf = o PDF do catalogo; EXTRA/IMAGEM tem precedencia)"""
    if pid in IMAGEM: return {(i+1,None):c for i,c in enumerate(IMAGEM[pid])}
    return le(EXTRA.get(pid,pdf),VERSAO[pid])
