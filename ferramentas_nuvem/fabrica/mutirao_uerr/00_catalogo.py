#!/usr/bin/env python3
# UERR: ajusta a edicao das provas no catalogo (nome da prova_completa = "UERR <ano> <edicao> - dia 1").
#  P8679 = Vestibular de Inverno 2023, aplicado a distancia (EAD) em 18/06/2023 -> "inverno EAD" (nao confundir com o vestibular regular 2023, escaneado, fora desta rodada).
import json,copy,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
RAW={d["id"]:d for d in json.load(open(R+"/_banco/catalogo_drive2/drive2_uerr.json"))}
out=[]
for pid,ed in (("P8675","regular"),("P8683","regular"),("P8679","inverno EAD")):
    c=copy.deepcopy(RAW[pid]); c["edicao"]=ed; out.append(c)
json.dump(out,open(R+"/_banco/catalogo_drive2/2103_uerr_ajustes.json","w"),ensure_ascii=False,indent=1)
