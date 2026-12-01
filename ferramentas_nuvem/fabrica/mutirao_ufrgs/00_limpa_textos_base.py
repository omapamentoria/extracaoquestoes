# Textos-base que sao so um numero (numero de pagina/linha que o extrator pegou) saem das questoes. Uso: 00_limpa_textos_base.py PID...
# Cada prova tambem pode ter textos-base de residuo listados em EXTRA (id -> motivo).
import sys,json,glob,re
EXTRA_INI={"P9082":"(g) <sup>24</sup><sub>11</sub> Na"}   # texto-base de residuo (resto da tabela da Q23, ja transcrita na Q23)
for pid in sys.argv[1:]:
    qf=glob.glob(f"/home/user/extracaoquestoes/_banco/questoes/UFRGS/*/{pid}/questoes.json")[0]; tf=qf.replace("questoes.json","textos_base.json")
    qs=json.load(open(qf)); tb=json.load(open(tf))
    ruim={t["id"] for t in tb if re.fullmatch(r"\s*\d{1,3}\s*",t["texto"]) or t["texto"].startswith(EXTRA_INI.get(pid,"\0"))}
    for x in qs:
        x["textos_base_ids"]=[i for i in (x.get("textos_base_ids") or []) if i not in ruim]
        if x.get("texto_base_id") in ruim: x["texto_base_id"]=(x["textos_base_ids"] or [None])[0]
    json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1); json.dump([t for t in tb if t["id"] not in ruim],open(tf,"w"),ensure_ascii=False,indent=1)
    print(pid,"removidos",len(ruim))
