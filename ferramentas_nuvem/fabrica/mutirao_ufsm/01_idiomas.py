#!/usr/bin/env python3
# UFSM 2024-1 (Provas 1, 2 e 3): as questões 38–40 têm versão Espanhol (págs. do "ATENÇÃO: SE VOCÊ OPTOU POR LÍNGUA INGLESA...") e Inglês
# ("→ Língua Inglesa ←"). O extrator só guarda uma por número (a espanhola). Aqui: fatia o PDF sem as páginas do espanhol, extrai (PID U<n>E),
# e junta as 38–40 inglesas às extraídas (ids ...-ING; a espanhola vira ...-ESP, idioma marcado). Imagens/textos-base renomeados.
# Rodar DEPOIS de 06_extrair.py (NUM_SOZINHO=1) e ANTES do roda_lote.py. Idempotente (guarda questoes.orig.json).
import sys,os,re,json,glob,copy,shutil,subprocess
R="/home/user/extracaoquestoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
def pasta(pid): return glob.glob(f"{R}/_banco/questoes/UFSM/*/{pid}")[0]
def paginas(pdf):
    n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1))
    return [subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",pdf,"-"],capture_output=True,text=True).stdout for p in range(1,n+1)]
def faz(pid):
    c=CAT[pid]; pdf=R+"/"+c["caminho"]; T=paginas(pdf)
    esp=next(i for i,t in enumerate(T) if "OPTOU POR LÍNGUA INGLESA" in t)
    ing=next(i for i,t in enumerate(T) if re.search(r"Língua Inglesa\s*←",t))
    ing_ate=len(T)
    print(pid,"espanhol a partir da pág.",esp+1,"inglês a partir da pág.",ing+1,"de",len(T))
    EN=f"U{pid[1:]}E"; sl=f"{R}/_fabrica_tmp/ufsm/{EN}.pdf"; os.makedirs(os.path.dirname(sl),exist_ok=True)
    keep=[i+1 for i in range(len(T)) if not (esp<=i<ing)]
    subprocess.run(["qpdf",pdf,"--pages",".",",".join(map(str,keep)),"--",sl],check=True) if shutil.which("qpdf") else subprocess.run(["python3","-c",f"import pypdf;r=pypdf.PdfReader({pdf!r});w=pypdf.PdfWriter();[w.add_page(r.pages[i-1]) for i in {keep}];w.write({sl!r})"],check=True)
    return EN,sl,esp,ing
if __name__=="__main__":
    novos=[]
    for pid in sys.argv[1:]:
        EN,sl,esp,ing=faz(pid); novos.append({**CAT[pid],"id":EN,"caminho":os.path.relpath(sl,R),"papel":"prova","paginas":None})
    f=R+"/_banco/catalogo_drive2/9ufsm_slices.json"
    d={x["id"]:x for x in (json.load(open(f)) if os.path.exists(f) else [])}
    for n in novos: d[n["id"]]=n
    json.dump(list(d.values()),open(f,"w"),ensure_ascii=False,indent=1); print("catálogo das fatias atualizado")
