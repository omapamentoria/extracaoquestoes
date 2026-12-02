# UEMA: texto depois das alternativas (apos_alternativas) = texto-base da(s) questao(oes) seguinte(s) (ou proposta de redacao, que nao entra).
# Monta o texto-base de verdade, liga as questoes certas e limpa a questao de origem. Idempotente (so age se ainda houver apos). Rodar depois do 01_linguas.py.
import json,re,glob,sys
R="/home/user/extracaoquestoes"
sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
# acao por prova/questao-de-origem:
#  drop: apos some (proposta de redacao)   |  prefixo: (tb_existente_numero_da_questao) -> apos entra antes do texto desse tb
#  novo: {cobre:[numeros], cab_alt:regex que tira da ultima alternativa e vira cabecalho do tb, fonte:True move fontes da origem, antes:True liga antes dos tb que a questao ja tem}
CASOS={
 'P8462':{5:{'novo':{'cobre':[6,7],'fonte_idx':[1]}},19:{'prefixo':20},44:{'drop':1}},
 'P8464':{4:{'novo':{'cobre':[5,6],'antes':1}},44:{'drop':1}},
 'P8466':{4:{'prefixo':5},44:{'drop':1}},
 'P8468':{3:{'prefixo':4},5:{'novo':{'cobre':[6]}},
          6:{'novo':{'cobre':[7,8],'cab_alt':r"\s*(O di[áa]logo a seguir serve de base[^\n]*)$",'fonte':1}},
          10:{'novo':{'cobre':[11],'cab_alt':r"\s*(\*A Escrava\*, de Maria Firmina dos Reis[^\n]*)$",'fonte':1}},60:{'drop':1}},
 'P8470':{44:{'drop':1}},
 'P8472':{2:{'novo':{'cobre':[3],'cab_alt':r"\s*(O trecho a seguir, retirado de Alegrias de Joana[^\n]*)$"}},
          5:{'novo':{'cobre':[6],'fonte':1}},
          6:{'novo':{'cobre':[7,8,9],'cab_alt':r"\s*(O conto a seguir serve de base[^\n]*?\*\*Entre as folhas do Verde O\*\*)\s*$",'fonte':1}},
          9:{'novo':{'cobre':[10,11,12],'antes':1}},
          12:{'novo':{'cobre':[13,14,15],'fonte':1}},
          15:{'dropfonte':1},60:{'drop':1}},
}
def run(pid):
    d=glob.glob(f'{R}/_banco/questoes/UEMA/*/{pid}')[0]
    qs=json.load(open(d+'/questoes.json')); tbs=json.load(open(d+'/textos_base.json'))
    por={q["numero"]:q for q in qs if not q.get("idioma")}; msg=[]
    prox=max([int(t["id"].split("-T")[1]) for t in tbs]+[0])+1; prox=max(prox,70)
    for n,ac in CASOS[pid].items():
        q=por[n]; apos=(q.get("apos_alternativas") or "").strip()
        if "dropfonte" in ac:
            q["fontes"]=[]; q["enunciado"]=re.sub(r"\{\{fonte:\d+\}\}\s*","",q["enunciado"]).strip(); q["apos_alternativas"]=""; continue
        if not apos: continue
        if "drop" in ac: q["apos_alternativas"]=""; q["alertas"]=[a for a in q.get("alertas",[]) if "depois das alternativas" not in a]; msg.append(f"Q{n}: apos descartado"); continue
        if "prefixo" in ac:
            alvo=por[ac["prefixo"]]; t=[x for x in tbs if x["id"]==alvo["textos_base_ids"][0]][0]
            t["texto"]=apos+"\n\n"+t["texto"]; q["apos_alternativas"]=""; msg.append(f"Q{n}: apos -> prefixo de {t['id']}"); continue
        nv=ac["novo"]; cab=""
        if nv.get("cab_alt"):
            E=q["alternativas"][-1]; m=re.search(nv["cab_alt"],E["texto"],re.S); assert m,(pid,n,"cab_alt")
            cab=m.group(1).strip(); E["texto"]=E["texto"][:m.start()].rstrip()
        fontes=[]
        if nv.get("fonte"):
            fontes=list(q["fontes"]); q["fontes"]=[]; q["enunciado"]=re.sub(r"\{\{fonte:\d+\}\}\s*","",q["enunciado"]).strip()
        for k in nv.get("fonte_idx",[]):   # fonte especifica (ex.: a 2a fonte da questao e a do poema)
            fontes.append(q["fontes"][k]); q["fontes"].pop(k)
            q["enunciado"]=re.sub(r"\{\{fonte:%d\}\}\s*"%(k+1),"",q["enunciado"]); q["enunciado"]=re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%d}}"%(int(m.group(1))-1 if int(m.group(1))>k+1 else int(m.group(1))),q["enunciado"]); q["enunciado"]=q["enunciado"].strip()
        texto=(cab+"\n\n" if cab else "")+apos+"".join("\n\n{{fonte:%d}}"%i for i in range(1,len(fontes)+1))
        tid=f"{pid}-T{prox}"; prox+=1
        tbs.append({"id":tid,"texto":texto,"fontes":fontes,"imagens":[],"alertas":[],"paginas":q["paginas"],"caixas":{},"faixa_questoes":[min(nv["cobre"]),max(nv["cobre"])],"questoes":[],"recortes":[]})
        for c in nv["cobre"]:
            x=por[c]; ids=x.get("textos_base_ids") or []
            x["textos_base_ids"]=([tid]+ids) if nv.get("antes") or True else ids+[tid]; x["texto_base_id"]=x["textos_base_ids"][0]; tbs[-1]["questoes"].append(x["id"])
        q["apos_alternativas"]=""; q["alertas"]=[a for a in q.get("alertas",[]) if "depois das alternativas" not in a]
        msg.append(f"Q{n}: apos -> {tid} cobre {nv['cobre']}")
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); json.dump(tbs,open(d+"/textos_base.json","w"),ensure_ascii=False,indent=1)
    return pid+": "+"; ".join(msg)
if __name__=="__main__":
    for p in (sys.argv[1:] or CASOS): print(run(p))
