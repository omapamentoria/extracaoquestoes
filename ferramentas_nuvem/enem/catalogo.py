# Catalogo de PDFs: o antigo (_banco/catalogo_debug.json) + o do Drive novo, um arquivo por ano em _banco/catalogo_drive2/
import json,glob,os
R="/home/user/extracaoquestoes"
CAT={d["id"]:d for d in json.load(open(R+"/_banco/catalogo_debug.json"))}
# drive2_*.json (catálogo automático) primeiro; os <ano>.json (feitos à mão pelas sessões) valem por cima
for _f in sorted(glob.glob(R+"/_banco/catalogo_drive2/*.json"),key=lambda f:(os.path.basename(f)[0].isdigit(),f)): CAT.update({d["id"]:d for d in json.load(open(_f))})
# Drive antigo: o catalogo_debug.json nao traz drive_id; completa pelo mapa_drive.json (pid -> id do Drive)
try:
    for _m in json.load(open(R+"/ferramentas_nuvem/mapa_drive.json")):
        if _m["pid"] in CAT and not CAT[_m["pid"]].get("drive_id"): CAT[_m["pid"]]["drive_id"]=_m["id"]
except Exception: pass
# Simulados SAS: numero do simulado pela pasta ("Simu 01-2021", "S4S 03 - 2026"); "S4S" e a sigla da casa, nao o numero 4
import re as _re
def sas_n(pid):
    c=CAT[pid]; m=_re.search(r"(?:Simu|S4S)\s*0?(\d{1,2})\s*-\s*(\d{4})",c.get("caminho",""))
    return str(int(m.group(1))) if m else str(int(c["simulado_n"])) if str(c.get("simulado_n","")).strip().isdigit() else ""
# Simulado SAS 2023 nº 2: os arquivos do Drive estao com o dia trocado (o proprio PDF traz "2o DIA" em P3447 e "1o DIA" em P3448; a resolucao de cada dia confirma)
CAT["P3447"].update(dia="2",gabarito_ids="P3450"); CAT["P3448"].update(dia="1",gabarito_ids="P3449")
# Simulado SAS 2020 nº 1: arquivos com o dia trocado (P3874 "primeiro dia" traz as questoes 91+; P3875 traz as 1-90)
CAT["P3874"].update(dia="2",gabarito_ids="P3873"); CAT["P3875"].update(dia="1",gabarito_ids="P3872")
# Simulados Hexag ENEM (drive antigo, 2019-2023): dia (pelo nome do arquivo: "Primeiro/Segundo dia", "ENEM1"/"ENEM2") e a resolucao oficial DO MESMO DIA
# (o catalogo ligava as duas resolucoes a cada prova, e 2019 sim 6 dia 2 ao gabarito do sim 1). prova -> (dia, resolucao)
HEXAG_GAB={"P2770":(1,"P2768"),"P2771":(2,"P2769"),"P2775":(1,"P2772"),"P2774":(2,"P2773"),"P2779":(1,"P2776"),"P2778":(2,"P2777"),"P2783":(1,"P2780"),"P2782":(2,"P2781"),"P2786":(1,"P2784"),"P2787":(2,"P2785"),
 "P2790":(1,"P2791"),"P2793":(2,"P2792"),"P2796":(1,"P2794"),"P2797":(2,"P2795"),"P2800":(1,"P2798"),"P2801":(2,"P2799"),"P2806":(1,"P2807"),"P2809":(2,"P2808"),"P2812":(1,"P2810"),"P2813":(2,"P2811"),
 "P2816":(1,"P2815"),"P2817":(2,"P2814"),"P2820":(1,"P2818"),"P2821":(2,"P2819"),"P2824":(1,"P2823"),"P2825":(2,"P2822"),"P2828":(1,"P2827"),"P2829":(2,"P2826"),
 "P2833":(1,"P2832"),"P2831":(2,"P2830"),"P2837":(1,"P2836"),"P2835":(2,"P2834"),"P2841":(1,"P2840"),"P2839":(2,"P2838"),
 "P2847":(1,"P2848"),"P2846":(2,"P2845"),"P2851":(1,"P2850"),"P2852":(2,"P2849")}
for _p,(_d,_g) in HEXAG_GAB.items():
    if _p in CAT: CAT[_p].update(dia=str(_d),gabarito_ids=_g,resolucao_ids="")
