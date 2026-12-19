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
# Simulado Somos 2024 nº 1: arquivos com o dia trocado (P2952 "1º dia" traz as questoes 91+; P2953 "2º dia" traz as 1-90 com ingles/espanhol); a resolucao P2954 e do dia 1 e a P2955 do dia 2
CAT["P2952"].update(dia="2",gabarito_ids="P2955",resolucao_ids=""); CAT["P2953"].update(dia="1",gabarito_ids="P2954",resolucao_ids="")
# Simulado Somos 2021 nº 5: os gabaritos estao trocados no Drive (P2891 "dia 1" traz as respostas 91-180; P2892 "dia 2" traz as 1-90 com ingles/espanhol)
CAT["P2893"].update(gabarito_ids="P2892"); CAT["P2894"].update(gabarito_ids="P2891")
