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
    c=CAT[pid]
    if c.get("instituicao")=="Poliedro": return poli_n(pid)
    m=_re.search(r"(?:Simu|S4S)\s*0?(\d{1,2})\s*-\s*(\d{4})",c.get("caminho",""))
    return str(int(m.group(1))) if m else str(int(c["simulado_n"])) if str(c.get("simulado_n","")).strip().isdigit() else ""
# Simulado SAS 2023 nº 2: os arquivos do Drive estao com o dia trocado (o proprio PDF traz "2o DIA" em P3447 e "1o DIA" em P3448; a resolucao de cada dia confirma)
CAT["P3447"].update(dia="2",gabarito_ids="P3450"); CAT["P3448"].update(dia="1",gabarito_ids="P3449")
# Simulado SAS 2020 nº 1: arquivos com o dia trocado (P3874 "primeiro dia" traz as questoes 91+; P3875 traz as 1-90)
CAT["P3874"].update(dia="2",gabarito_ids="P3873"); CAT["P3875"].update(dia="1",gabarito_ids="P3872")

# Simulados Poliedro: numero do simulado pelo nome da pasta ("SIMU 1", "Simu 01-2021", "poly 01-2024", "P0LY - 01 - 2025", "01 - 2026"); sem numero na pasta: o do catalogo
def poli_n(pid):
    c=CAT[pid]; pasta=c.get("caminho","").split("/")[-2] if "/" in c.get("caminho","") else ""
    m=_re.search(r"(?<![A-Za-z0-9])0*(\d{1,2})(?![A-Za-z0-9])",pasta)
    if m: return str(int(m.group(1)))
    return str(int(c["simulado_n"])) if str(c.get("simulado_n","")).strip().isdigit() and int(c["simulado_n"])>0 else ""
# Simulados Poliedro: arquivos com nome/vinculo trocado no Drive (confirmado pelo conteudo do proprio PDF: area, dia e numeracao)
if "P3010" in CAT:
    CAT["P3010"].update(dia="1",gabarito_ids="P3008")   # "3- Segundo dia.pdf" (2018, simulado 3) e a prova do DIA 1 (Linguagens/Humanas); a resolucao dela e P3008 (90 pag., "Resposta correta")
    CAT["P3008"].update(papel="resolucao",status="apoio (usado com a prova)")
    CAT["P3034"].update(gabarito_ids="P3032"); CAT["P3035"].update(gabarito_ids="P3033")   # 2021 simulado 2: resolucoes com os nomes de dia trocados (P3032 = CN/dia 2, P3033 = LC/dia 1)
    CAT["P3079"].update(papel="prova",status="a extrair",questoes_estimadas=90,gabarito_ids="P3081",resolucao_ids="")   # 2024 simulado 2 dia 2: "resolucao d2" (32 pag.) e a PROVA; "prova d2" (91 pag.) e a resolucao
    CAT["P3081"].update(papel="resolucao",status="apoio (usado com a prova)",gabarito_ids="",resolucao_ids="")
# Simulado Poliedro FUVEST: o proprio PDF diz "SIMULADO FUVEST 2023 / periodo de aplicacao 10/04/2023"; o catalogo (pasta "simulados fuvest 2024") esta com o ano errado
if "P1225" in CAT: CAT["P1225"].update(ano="2023")
