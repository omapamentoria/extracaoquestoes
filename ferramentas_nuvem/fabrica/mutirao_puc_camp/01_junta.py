#!/usr/bin/env python3
# Junta as correcoes do mutirao em correcoes/puc_camp.json: parciais/ (1a rodada, so provas que NAO tiveram a numeracao
# deslocada pela capa) + parciais2/ (2a rodada, vale para todas). Sempre refaz o arquivo do zero (statement_sub nao e idempotente).
import json,glob,os,shutil
R="/home/user/extracaoquestoes"; D=R+"/ferramentas_nuvem/fabrica/mutirao_puc_camp"
AFET={'P6589','P6597','P6602','P6657','P6686','P6695','P6698','P6701','P6704'}
out={}; fora={}; imgs=[]
def junta(f,filtra):
    d=json.load(open(f))
    for k,v in d.items():
        if k=="_fora":
            for o,m in v.items():
                if filtra and o.split('-')[0] in AFET: continue
                fora[o]=m
            continue
        if k.startswith("_"): continue
        if filtra and k.split('-')[0] in AFET: continue
        assert 'motivo' in v,(f,k)
        out[k]=v; fora.pop(k,None)
for f in sorted(glob.glob(D+"/parciais/*.json")): junta(f,True)
for f in sorted(glob.glob(D+"/parciais2/*.json")): junta(f,False)
for k in list(fora):
    if k in out: del fora[k]

# limpeza geral (texto_sub vale para enunciado, apos_alternativas e alternativas): traços "______" de separação depois da alternativa E e
# cabeçalho de página ("PUCCAMP-08-Língua Portuguesa", "ESPECÍFICAS") que ficou dentro do enunciado
import re
SUBS=[[r"\s*_{6,}\s*$",""],[r"PUCCAMP-\d\d-Língua Portuguesa[ \t]*\n*",""],[r"\*\*ESPECÍFICAS\*\*[ \t]*\n*",""]]
for f in glob.glob(R+"/_banco/questoes/PUC-Campinas/*/*/questoes.json"):
    for q in json.load(open(f)):
        pid=f.split("/")[-2]; o=f"{pid}-Q{q['numero']:03d}"
        txt=json.dumps([q.get("enunciado",""),q.get("apos_alternativas",""),[a["texto"] for a in q["alternativas"]]],ensure_ascii=False)
        t=json.loads(txt); todo=[]
        raw=" ".join([t[0],t[1]]+t[2])
        if re.search(r"_{6,}",raw) or "PUCCAMP-" in raw or "**ESPECÍFICAS**" in raw:
            e=out.setdefault(o,{"motivo":"limpeza: traços de separação após a alternativa E e/ou cabeçalho de página dentro do texto"})
            e["texto_sub"]=e.get("texto_sub",[])+SUBS

# substituicao do enunciado inteiro ("(?s)^.*$") vira "enunciado_proprio": troca so o texto da questao e mantem o texto-base ligado (integra.py)
def _inteiro(a): return bool(re.fullmatch(r"\(\?s\)(\^|\\A)\.\*(\$|\\Z)?",a))
for k,v in out.items():
    if k.startswith("_") or not v.get("statement_sub"): continue
    ss=v["statement_sub"]; idx=[i for i,x in enumerate(ss) if _inteiro(x[0])]
    if idx:
        i=idx[-1]; v["enunciado_proprio"]=ss[i][1]; v["statement_sub"]=ss[i+1:]
        if not v["statement_sub"]: del v["statement_sub"]
for k,v in out.items():   # "(cid:" nos textos-base ja e trocado por 02_textos_base.py: o statement_sub que o procurava vira texto_sub (tolerante, nao exige achar)
    if k.startswith("_") or "statement_sub" not in v: continue
    mov=[x for x in v["statement_sub"] if "cid:" in x[0] or x[0].startswith("(?s)\\A.*?(?=")]
    if mov: v["statement_sub"]=[x for x in v["statement_sub"] if "cid:" not in x[0] and not x[0].startswith("(?s)\\A.*?(?=")]; v["texto_sub"]=v.get("texto_sub",[])+mov

# ---- ajustes manuais depois da junção (texto-base ligado/figuras; ver 02_textos_base.py)
FIG="/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_puc_camp/parciais2/r2_dificeis_img/P6695_Q033_fig.png"
out["P6585-Q021"]["remove_imagens"]=[2]            # [1] era a figura propria; agora a figura do texto-base (ciclo do nitrogenio) vem antes
out["P6589-Q012"]["remove_imagens"]=[2]            # idem (figura cortada trocada por imagens_extra; a do texto-base fica)
e32=out["P6695-Q032"]["enunciado_proprio"]; fim="(Disponível em: **http://portal.virtual.ufpb.br**)"
base32=e32[:e32.index(fim)+len(fim)].replace("{{img:1}}","{{imgx:1}}")
out["P6695-Q032"]["enunciado_proprio"]=e32.replace("{{img:1}}","{{imgx:1}}"); out["P6695-Q032"]["imagens_extra"]=[FIG]
out["P6695-Q034"]["enunciado_proprio"]=base32+"\n\n"+out["P6695-Q034"]["enunciado_proprio"]; out["P6695-Q034"]["imagens_extra"]=[FIG]
out["P6695-Q034"]["motivo"]+=" | texto-base 32 a 34 e figura do neurônio repetidos aqui (o texto-base do extrator estava embaralhado pelo OCR)"
for k in ("texto_sub","statement_sub"):   # P6701E-Q004: o "(?s)\\A.*?(?=As doenças)" apagaria o texto-base ligado
    if k in out["P6701E-Q004"]: out["P6701E-Q004"][k]=[x for x in out["P6701E-Q004"][k] if "As doenças" not in x[0]]
for k in ("P6570-Q021","P6686-Q009"): out.pop(k,None)   # transcritas em _banco/transcricoes/<PID>.json (questao que o extrator nao achou)
out["_fora"]=fora
json.dump(out,open(R+"/ferramentas_nuvem/fabrica/correcoes/puc_camp.json","w"),ensure_ascii=False,indent=1)
print("correções:",len(out)-1,"_fora:",len(fora),sorted(fora))
