#!/usr/bin/env python3
# UEMS (PSV 2021-2024): gabarito DEFINITIVO oficial (Diario Oficial / edital PROE). Devolve {(numero, idioma|None): letra|"anulada"}.
#  - 2021 (P8520) e 2022 (P8522): paginas do Diario Oficial escaneadas (sem texto). Tabelas lidas a olho nas imagens, duas vezes
#    (pagina inteira a 80 dpi e recorte ampliado a 110 dpi): as duas leituras bateram. Ver GAB_IMG abaixo.
#  - 2023 (P8524): texto (pdftotext -layout), linhas "QUESTAO n n n.." + "GABARITO L L L..". Duas leituras: le (por linhas) e le_b (pdfplumber).
# Questoes 1-5: Lingua estrangeira. 1o grupo da tabela = espanhol, 2o grupo = ingles (ordem do cabecalho).
import re,subprocess,sys
def _g(esp,ing,resto):   # resto: letras das questoes 6..60 em ordem
    d={}
    for i,l in enumerate(esp.split()): d[(i+1,"espanhol")]=l
    for i,l in enumerate(ing.split()): d[(i+1,"inglês")]=l
    for i,l in enumerate(resto.split()): d[(i+6,None)]=("anulada" if l=="N" else l)
    return d
GAB_IMG={
 "P8520":_g("C C D B E","D B C E A","A D D E A  B A B B A  D A D A C  C B D B A  E C D B C  E D D A C  C E A A E  C D D D B  A B A B D  C D C B C  C B A E A"),
 "P8522":_g("C C B A E","A B E A A","A B E E D  C C E B B  C B C B D  A E E E A  A B C C B  D A B E E  B D E B A  A A D D E  B A C A D  B E D D C  B C B A D"),
}
def _pid(pdf):
    import os,json; R="/home/user/extracaoquestoes"
    sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
    from catalogo import CAT
    for k,v in CAT.items():
        if v.get("papel")=="gabarito" and v.get("vestibular")=="UEMS" and R+"/"+v["caminho"]==pdf: return k
def _tabela(t):
    g={}; nums=None; ng=0
    for L in t.split("\n"):
        s=re.sub(r"\s+"," ",L).strip()
        if re.match(r"^QUEST[ÃA]O \d",s): nums=[int(x) for x in s.split()[1:]]; continue
        if nums and re.match(r"^GABARITO ",s):
            ls=s.split()[1:]
            if len(ls)==len(nums):
                if nums[0]==1 and nums[-1]==5 or (len(nums)==10 and nums[:5]==nums[5:]):
                    for i,(n,l) in enumerate(zip(nums,ls)): g[(n,"espanhol" if i<5 else "inglês")]=("anulada" if l.startswith("ANUL") else l)
                else:
                    for n,l in zip(nums,ls): g[(n,None)]=("anulada" if l.startswith("ANUL") else l)
            nums=None
    return g
def le(pdf,cor=None):
    p=_pid(pdf)
    if p in GAB_IMG: return dict(GAB_IMG[p])
    t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
    g=_tabela(t)
    if len(g)<60: raise SystemExit("UEMS: gabarito sem texto/incompleto")
    return g
def le_b(pdf,cor=None):   # segunda leitura (pdfplumber, palavras por linha) so para 2023; 2021/2022 = imagem (duas leituras visuais, ver acima)
    p=_pid(pdf)
    if p in GAB_IMG: return dict(GAB_IMG[p])
    import pdfplumber
    L=[]
    with pdfplumber.open(pdf) as d:
        for pg in d.pages:
            ws=pg.extract_words(); rows={}
            for w in ws: rows.setdefault(round(w["top"]/4),[]).append(w)
            for k in sorted(rows): L.append(" ".join(w["text"] for w in sorted(rows[k],key=lambda w:w["x0"])))
    return _tabela("\n".join(L))
if __name__=="__main__":
    a=le(sys.argv[1]); b=le_b(sys.argv[1]); print(len(a),len(b),"iguais" if a==b else "DIFERENTES")
