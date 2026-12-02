# UEMA: linha solta de credito/URL junto da figura ("**https://...**", "Wikimedia Commons") vira fonte ({{fonte:N}}); fonte que sobrou de outra questao sai.
# Idempotente. Rodar depois do 02_textos_base.py.
import json,re,glob,sys
R="/home/user/extracaoquestoes"
LISTA=['P8462-Q013','P8462-Q025','P8462-Q029','P8464-Q025','P8466-Q013','P8466-Q014','P8466-Q024','P8466-Q034','P8468-Q025','P8468-Q026','P8468-Q031','P8468-Q043','P8470-Q015','P8470-Q028','P8472-Q021','P8472-Q024','P8472-Q040','P8472-Q044']
SOLTA=re.compile(r"^\**\s*(https?://\S+|www\.\S+|Wikimedia Commons|beduka\.com\S*)\s*\**$")
SEM_FONTE=['P8468-Q015']   # a fonte (MALLOTE) pertence ao texto-base em figura da questão 16 em inglês
def renum(q):
    ordem=[int(x) for x in dict.fromkeys(re.findall(r"\{\{fonte:(\d+)\}\}",q["enunciado"]))]
    resto=[k for k in range(1,len(q["fontes"])+1) if k not in ordem]
    ordem+=resto; mp={k:i for i,k in enumerate(ordem,1)}
    q["enunciado"]=re.sub(r"\{\{fonte:(\d+)\}\}",lambda m:"{{fonte:%d}}"%mp[int(m.group(1))],q["enunciado"]); q["fontes"]=[q["fontes"][k-1] for k in ordem]
def run(pid):
    d=glob.glob(f'{R}/_banco/questoes/UEMA/*/{pid}')[0]; qs=json.load(open(d+"/questoes.json")); n=0
    for q in qs:
        if q["id"] in SEM_FONTE and q["fontes"]:
            q["fontes"]=[]; q["enunciado"]=re.sub(r"\{\{fonte:\d+\}\}\s*","",q["enunciado"]).strip(); n+=1
        if q["id"] not in LISTA: continue
        ps=q["enunciado"].split("\n\n"); novo=[]
        for p in ps:
            if SOLTA.match(p.strip()):
                q["fontes"].append(re.sub(r"^\**|\**$","",p.strip())); novo.append("{{fonte:%d}}"%len(q["fontes"])); n+=1
            else: novo.append(p)
        q["enunciado"]="\n\n".join(novo); renum(q)
    json.dump(qs,open(d+"/questoes.json","w"),ensure_ascii=False,indent=1); return f"{pid}: {n} ajustes"
if __name__=="__main__":
    for p in ['P8462','P8464','P8466','P8468','P8470','P8472']: print(run(p))
