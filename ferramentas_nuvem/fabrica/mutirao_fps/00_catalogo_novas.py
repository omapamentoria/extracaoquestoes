#!/usr/bin/env python3
# FPS (21/12/2026): provas novas do SITE da FPS (2026.1, 2026.2, 2027.1). Um tipo de caderno (Tipo 1) por prova.
# PDFs em "DRIVE NOVO/FPS/<ed>/" (baixados de fps.edu.br, lista em docs/fabrica/FPS_SITE_PDFS.md). Gera _banco/catalogo_drive2/2137_fps_novas.json
import json,subprocess,os,sys
R="/home/user/extracaoquestoes"
sys.path.insert(0,R+"/ferramentas_nuvem/enem")
from catalogo import CAT
def pg(f):
    o=subprocess.run(["pdfinfo",R+"/DRIVE NOVO/FPS/"+f],capture_output=True,text=True).stdout
    return int([l for l in o.split("\n") if l.startswith("Pages:")][0].split()[1])
# (ed, grupo, dia, prova, gabarito)   grupo: M=Medicina, O=Outros cursos (Grupo 1)
L=[
 ("2026.1","M",1,"2026.1/FPS_26-1_Caderno_Grupo-2_Medicina_1_DIA_Tipo_01.pdf","2026.1/FPS_26-1_Grupo-2_Medicina_1dia_Gab_01.pdf"),
 ("2026.1","M",2,"2026.1/FPS_26-1_Caderno_Grupo-2_Medicina_2_DIA_Tipo01.pdf","2026.1/FPS_26-1_Grupo-2_Medicina_2dia_Gab_01.pdf"),
 ("2026.1","O",2,"2026.1/FPS_26-1_Caderno_Grupo-1_2_DIA_Tipo01.pdf","2026.1/FPS_26-1_Grupo_1_2dia-_Gab.pdf"),
 ("2026.2","M",1,"2026.2/Caderno-Medicina-1o-DIA_VestFPS_2026-2_Tipo1.pdf","2026.2/GabaritoMedicina_1dia_VestFPS_Tipo1_2026_2.pdf"),
 ("2026.2","M",2,"2026.2/Caderno-Medicina-2o-DIA_VestFPS_2026-2_Tipo1.pdf","2026.2/GabaritoFinalAlterado_Medicina_2dia_VestFPS2026_2_Tipo1.pdf"),
 ("2026.2","O",2,"2026.2/Caderno-Grupo1_2o-DIA_VestFPS_2026-2_Tipo1.pdf","2026.2/GabaritoGrupo1_2dia-_VestFPS_Tipo1_2026_2.pdf"),
 ("2027.1","M",1,"2027.1/CadernoProvaTipo1VestFPS2027.1G2Medicina_1dia-1.pdf","2027.1/GabaritoTipo1VestFPS2027.1G2Medicina_1dia.pdf"),
 ("2027.1","M",2,"2027.1/CadernoProvaTipo1VestFPS2027.1G2Medicina_2dia-1.pdf","2027.1/GabaritoTipo1VestFPS2027.1G2Medicina_2dia.pdf"),
 ("2027.1","O",2,"2027.1/CadernoProvaTipo1VestFPS2027.1G1_2dia-1.pdf","2027.1/GabaritoTipo1VestFPS2027.1G1_2dia.pdf"),
]
NOME={"M":"FPS MEDICINA","O":"FPS OUTROS CURSOS"}
out=[]; n=13700
for ed,g,dia,fp,fg in L:
    n+=1; pid=f"P{n}"; n+=1; gid=f"P{n}"
    assert pid not in CAT and gid not in CAT, pid
    ano,s=ed.split("."); sem="1º semestre" if s=="1" else "2º semestre"
    base={"grupo":"FPS","vestibular":"FPS","topo":"Privadas","ano":ano,"fase_etapa":"","origem":"FPS-SITE","conjunto":"DRIVE NOVO/FPS/"+ed,"texto":"ok","paginas_sem_texto":0,"edicao":sem,"duplicata_de":"","resolucao_ids":"","padrao_ids":""}
    out.append(dict(base,id=pid,status="a extrair",dia=str(dia),caderno="",papel="prova",gabarito_ids=gid,paginas=pg(fp),arquivo=os.path.basename(fp),
                    caminho="DRIVE NOVO/FPS/"+fp,prova_completa_nome=f"{NOME[g]} {ano} {sem} - dia {dia}",grupo_fps=g,tipo_fps="1",ed_fps=ed,ano_banco_antigo=""))
    out.append(dict(base,id=gid,status="apoio (usado com a prova)",dia=str(dia),caderno="",papel="gabarito",gabarito_ids="",paginas=pg(fg),arquivo=os.path.basename(fg),caminho="DRIVE NOVO/FPS/"+fg))
json.dump(out,open(R+"/_banco/catalogo_drive2/2137_fps_novas.json","w"),ensure_ascii=False,indent=1)
for o in out:
    if o["papel"]=="prova": print(o["id"],o["prova_completa_nome"],o["paginas"],o["gabarito_ids"])
