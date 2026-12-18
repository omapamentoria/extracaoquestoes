#!/usr/bin/env python3
# FPS (parte 136): gera _banco/catalogo_drive2/2136_fps_ajustes.json (um registro por prova de um dia, Tipo A/1, + gabaritos)
# PDFs: "DRIVE NOVO/FPS" -> clone do ramo fps-pdfs do repositorio privado (fora do git).
import json,subprocess,os
R="/home/user/extracaoquestoes"; B=R+"/DRIVE NOVO/FPS/"
def pg(f): 
    o=subprocess.run(["pdfinfo",B+f],capture_output=True,text=True).stdout
    return int([l for l in o.split("\n") if l.startswith("Pages:")][0].split()[1])
# (ed, grupo, dia, arquivo da prova, arquivo do gabarito, tipo no gabarito, nota)
# grupo: M=Medicina, O=Outros cursos (Grupo I), D=Odontologia. dia: numero do dia (Outros cursos = 1)
L=[
 ("2016.1","O",1,"2016.1/Provas/Grupo_I/GRUPO I.pdf","2016.1/Gabaritos/Grupo I.pdf",None),
 ("2016.1","M",1,"2016.1/Provas/Grupo_II/1º DIA - GRUPO II - TIPO A.pdf","2016.1/Gabaritos/Grupo II/1º DIA - GRUPO II - PROVA A.pdf","A"),
 ("2016.1","M",2,"2016.1/Provas/Grupo_II/2º DIA - GRUPO II - TIPO A.pdf","2016.1/Gabaritos/Grupo II/2º DIA - GRUPO II - PROVA A.pdf","A"),
 ("2017.1","O",1,"2017.1/PROVAS-GRUPO I.pdf","2017.1/GABARITO - GRUPO I.pdf",None),
 ("2017.1","M",1,"2017.1/1º DIA - GRUPO II - TIPO A.pdf","2017.1/GABARITO - 1º DIA - GRUPO II - PROVA A.pdf","A"),
 ("2017.1","M",2,"2017.1/2º DIA - GRUPO II - TIPO A.pdf","2017.1/GABARITO - 2º DIA - GRUPO II - PROVA A.pdf","A"),
 ("2018.1","O",1,"2018.1/grupo_i_area_saude.pdf","2018.1/gabarito_gropo_i_area_saude_domingo.pdf",None),
 ("2018.1","M",1,"2018.1/tipo_a_medicina_sabado.pdf","2018.1/gabarito_area_medicina_sabado.pdf","A"),
 ("2018.1","M",2,"2018.1/tipo_a_medicina_domingo.pdf","2018.1/gabarito_atualizado_area_medicina_domingo.pdf","A"),
 ("2018.2","O",1,"2018.2/prova_01_27.pdf","2018.2/gabarito_01_27.pdf",None),
 ("2018.2","M",1,"2018.2/prova_02_a_26.pdf","2018.2/gabarito_02_26.pdf","A"),
 ("2018.2","M",2,"2018.2/prova_02_a_27.pdf","2018.2/gabarito_02_27.pdf","A"),
 ("2019.1","O",1,"2019.1/prova_demais_cursos.pdf","2019.1/gabarito_area_saude_25_11_2018.pdf",None),
 ("2019.1","M",1,"2019.1/prova_a_dia1.pdf","2019.1/gabarito_area_medicina_24_11_2018.pdf","A"),
 ("2019.1","M",2,"2019.1/prova_a_dia2.pdf","2019.1/gabarito_area_medicina_25_11_2018.pdf","A"),
 ("2019.2","O",1,"2019.2/prova_area_saude_dia_16_jun_2019.pdf","2019.2/gabarito_area_saude_dia_16_jun_2019.pdf",None),
 ("2019.2","M",1,"2019.2/prova_area_medicina_tipo_a_dia_15_jun_2019.pdf","2019.2/gabarito_area_medicina_dia_15_jun_2019.pdf","A"),
 ("2019.2","M",2,"2019.2/prova_area_medicina_tipo_a_dia_16_jun_2019.pdf","2019.2/gabarito_area_medicina_dia_16_jun_2019.pdf","A"),
 ("2020.1","O",1,"2020.1/provas_grupo_01_area_saude.pdf","2020.1/gabarito_area_1_saude_dia_08_12.pdf",None),
 ("2020.1","M",1,"2020.1/01_medicina_07_12_19_a.pdf","2020.1/gabarito_area_2_medicina_dia_07_12_a_b_c_retificado.pdf","A"),
 ("2020.1","M",2,"2020.1/04_medicina_08_12_19_a.pdf","2020.1/gabarito_area_2_medicina_dia_08_12_a_b_c.pdf","A"),
 ("2020.1","D",1,"2020.1/01_odontologia_07_12_19_a.pdf","2020.1/gabarito_area_3_odontologia_dia_07_12_a_b_c_retificado.pdf","A"),
 ("2020.1","D",2,"2020.1/04_odontologia_08_12_19_a.pdf","2020.1/gabarito_area_3_odontologia_dia_08_12_a_b_c.pdf","A"),
 ("2022.2","O",1,"2022.2/prova_grupo_i.pdf","2022.2/gabarito_grupo_i.pdf",None),
 ("2022.2","M",1,"2022.2/1o_dia_grupo_ii_prova_tipo_1.pdf","2022.2/1o_dia_grupo_ii_gabarito_prova_tipo_1.pdf","1"),
 ("2022.2","M",2,"2022.2/2o_dia_grupo_ii_prova_tipo_1.pdf","2022.2/2o_dia_grupo_ii_gabarito_prova_tipo_1.pdf","1"),
 ("2023.1","M",1,"2023.1/prova_1o_dia_medicina_fps_2023_1_tipo_1_1.pdf","2023.1/gabarito_1o_dia_medicina_fps_2023_1_tipo_1.pdf","1"),
 ("2023.1","M",2,"2023.1/prova_2o_dia_medicina_fps_2023_1_tipo_1_1.pdf","2023.1/gabarito_2o_dia_medicina_fps_2023_1_tipo_1.pdf","1"),
 ("2024.1","M",1,"2024.1/fps_2024_1_dia_1.pdf","2024.1/gabarito_1_dia_2024_1.pdf","1"),
 ("2024.1","M",2,"2024.1/fps_2024_1_dia_2.pdf","2024.1/gabarito_2_dia_2024_1.pdf","1"),
 ("2024.2","M",1,"2024.2/fps_2024_2_dia_1.pdf","2024.2/gabarito_2024_2_dia_1.pdf","1"),
 ("2024.2","M",2,"2024.2/fps_2024_2_dia_2.pdf","2024.2/gabarito_fps_2024_2_dia_2.pdf","1"),
 ("2025.1","M",1,"2025.1/fps_2025_1_dia_1.pdf","2025.1/gabariti_dia_1_2025_1.pdf","1"),
 ("2025.1","M",2,"2025.1/fps_2025_1_dia_2.pdf","2025.1/gabarito_dia_2_2025_1.pdf","1"),
]
NOME={"M":"FPS MEDICINA","O":"FPS OUTROS CURSOS","D":"FPS ODONTOLOGIA"}
out=[]; n=13600; gabs={}
for ed,g,dia,fp,fg,tipo in L:
    n+=1; pid=f"P{n}"
    if fg not in gabs: n+=1; gabs[fg]=f"P{n}"
    gid=gabs[fg]; ano,s=ed.split("."); sem="1º semestre" if s=="1" else "2º semestre"
    base={"grupo":"FPS","vestibular":"FPS","topo":"Privadas","ano":ano,"fase_etapa":"","origem":"FPS-PDFS","conjunto":"DRIVE NOVO/FPS/"+ed,"texto":"ok","paginas_sem_texto":0,"edicao":sem,"duplicata_de":"","resolucao_ids":"","padrao_ids":""}
    out.append(dict(base,id=pid,status="a extrair",dia=str(dia),caderno="",papel="prova",gabarito_ids=gid,paginas=pg(fp),arquivo=os.path.basename(fp),
                    caminho="DRIVE NOVO/FPS/"+fp,prova_completa_nome=f"{NOME[g]} {ano} {sem} - dia {dia}",grupo_fps=g,tipo_fps=tipo,ed_fps=ed,
                    ano_banco_antigo={"2025.1":"2024"}.get(ed,"")))
    if not any(o["id"]==gid for o in out):
        out.append(dict(base,id=gid,status="apoio (usado com a prova)",dia=str(dia),caderno="",papel="gabarito",gabarito_ids="",paginas=pg(fg),arquivo=os.path.basename(fg),caminho="DRIVE NOVO/FPS/"+fg))
json.dump(out,open(R+"/_banco/catalogo_drive2/2136_fps_ajustes.json","w"),ensure_ascii=False,indent=1)
for o in out:
    if o["papel"]=="prova": print(o["id"],o["prova_completa_nome"],o["paginas"],o["gabarito_ids"],o["tipo_fps"])
