#!/usr/bin/env python3
# SSA da UPE, provas que faltavam (pasta "SSA FALTANTES" do Matheus no Drive, 30/11/2026): catalogo + baixa.
# Grava _banco/catalogo_drive2/2027_ssa_upe_faltantes.json e _banco/fabrica/ssa_upe/edicoes2.json
import json,subprocess,os,re
R="/home/user/extracaoquestoes"; SRC="/home/user/ssa_falt"
L={x["path"]:x["id"] for x in json.load(open("/tmp/ssa_falt.json"))}
T=json.load(open(R+"/_banco/catalogo_drive2/drive2_upe.json"))[1]   # molde
# (ano, ssa, dia, prova, gabarito)
E=[(2022,1,1,"CADERNO-DE-PROVAS-SSA1-1DIA-29-10.pdf","GABARITO-PRELIMINAR-SSA1-1DIA.pdf"),
(2022,1,2,"CADERNO-DE-PROVAS-SSA1-2-DIA27-10_ok.pdf","GABARITO-PRELIMINAR-SSA1-2DIA.pdf"),
(2023,2,2,"CADERNO-DE-PROVAS-SSA2-2DIA (2).pdf","GABARITO-DEFINITIVO-SSA2-2-DIA (2).pdf"),
(2024,1,1,"SSA1-1DIA-CADERNO-DE-PROVAS.pdf","GABARITO-DEFINITIVO-SSA1-1DIA-27-12.pdf"),
(2024,1,2,"SSA1-2DIA-CADERNO-DE-PROVAS.pdf","GABARITO-DEFINITIVO-SSA1-2DIA-27-12.pdf"),
(2024,2,1,"SSA2-1DIA-CADERNO-DE-PROVAS.pdf","GABARITO-DEFINITIVO-SSA2-1DIA-27-12.pdf"),
(2024,2,2,"SSA2-2DIA-CADERNO-DE-PROVAS.pdf","GABARITO-DEFINITIVO-SSA2-2DIA-27-12.pdf"),
(2025,3,1,"CADERNO_DE_PROVAS_-_SSA_3_2025_-_1_DIA_20241117.pdf","GABARITO_DEFINITIVO_-_SSA_3_1_DIA_-_2025_20241211.pdf"),
(2025,3,2,"CADERNO_DE_PROVAS_-_SSA_3_2025_-_2_DIA_20241124.pdf","GABARITO_DEFINITIVO_-_SSA_3_2_DIA_-_2025_20241211.pdf"),
(2026,1,1,"202512071528_-_CADERNO_DE_PROVAS_-_SSA_1_-_1_DIA.pdf","202601051300_-_GABARITO_DEFINITIVO_-_SSA_1_1_DIA-2026.pdf"),
(2026,1,2,"202512141523_-_CADERNO_DE_PROVAS_-_SSA_1_-_2_DIA.pdf","202601051303_-_GABARITO_DEFINITIVO-SSA1_2_DIA-2026.pdf"),
(2026,2,1,"202512072000_-_CADERNO_DE_PROVAS_-_SSA_2_-_1_DIA.pdf","202601051305_-_GABARITO_DEFINITIVO_-_SSA_2_-_1_DIA_-_2026.pdf"),
(2026,2,2,"202512141958_-_CADERNO_DE_PROVAS_-_SSA_2_-_2_DIA.pdf","202601051307_-_GABARITO_DEFINITIVO_SSA_2_2_DIA_-_2026.pdf"),
(2026,3,1,"provas-ssa-3-2026-dia-1.pdf","gabarito-preliminar-ssa-3-2026-dia-1.pdf"),
(2026,3,2,"provas-ssa-3-2026-dia-2.pdf","gabarito-preliminar-ssa-3-2026-dia-2.pdf"),
(2027,3,1,"upe-ssa-3-2027-prova-dia-1.pdf","upe-ssa-3-2027-gabarito-preliminar-dia-1.pdf"),
(2027,3,2,"upe-ssa-3-2027-prova-dia-2.pdf","upe-ssa-3-2027-gabarito-preliminar-dia-2.pdf")]
cat=[]; ed=[]; n=9910
os.makedirs(R+"/_fabrica_tmp/ssa_pdfs",exist_ok=True)
for ano,s,d,pf,gf in E:
    for f,papel in ((pf,"prova"),(gf,"gabarito")):
        pid=f"P{n}"; n+=1
        if papel=="prova": pp=pid
        else: gp=pid
        dst=f"{R}/_fabrica_tmp/ssa_pdfs/{pid}.pdf"; subprocess.run(["cp",f"{SRC}/{f}",dst])
        pg=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",dst],capture_output=True,text=True).stdout).group(1))
        x=dict(T,id=pid,status="a extrair" if papel=="prova" else "apoio (usado com a prova)",grupo="SSA",vestibular="SSA",ano=str(ano),dia=str(d),fase_etapa=f"SSA {s}",edicao=f"SSA {s}",
               papel=papel,gabarito_ids=(gp if False else ""),duplicata_de="",paginas=pg,drive_id=L[f],arquivo=f,caminho=f"_fabrica_tmp/ssa_pdfs/{pid}.pdf",conjunto="SSA FALTANTES (Drive do Matheus)",
               questoes_estimadas=0,questoes_faixa="")
        for k in ("ja_no_drive_antigo","gabarito_confere","cor_triagem","triagem_motivos","md5","tamanho_mb","texto","paginas_sem_texto"): x.pop(k,None)
        cat.append(x)
    cat[-2]["gabarito_ids"]=gp
    ed.append(dict(ano=ano,ssa=s,dia=d,pid=pp,gab=gp,origem="faltantes"))
json.dump(cat,open(R+"/_banco/catalogo_drive2/2027_ssa_upe_faltantes.json","w"),ensure_ascii=False,indent=1)
json.dump(ed,open(R+"/_banco/fabrica/ssa_upe/edicoes2.json","w"),ensure_ascii=False,indent=1)
for e in ed: print(e)
