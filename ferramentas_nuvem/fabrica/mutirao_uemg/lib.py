# ajudantes para as correcoes da UEMG
import subprocess,os,sys
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/enem"]
from catalogo import CAT
IMG=R+"/ferramentas_nuvem/fabrica/correcoes/uemg_img/"
def corta(pid,pagina,bbox,nome,dpi=170,margem=(0,0,0,0)):
    """recorta a regiao bbox (pontos da pagina) do PDF e devolve o caminho absoluto do PNG; margem=(esq,topo,dir,base)"""
    os.makedirs(IMG,exist_ok=True); s=dpi/72
    x0,y0,x1,y1=bbox[0]-margem[0],bbox[1]-margem[1],bbox[2]+margem[2],bbox[3]+margem[3]; x0=max(0,x0); y0=max(0,y0)
    base=IMG+nome
    subprocess.run(["pdftoppm","-r",str(dpi),"-f",str(pagina),"-l",str(pagina),"-x",str(int(x0*s)),"-y",str(int(y0*s)),"-W",str(int((x1-x0)*s)),"-H",str(int((y1-y0)*s)),"-png","-singlefile",R+"/"+CAT[pid]["caminho"],base],check=True)
    return base+".png"
def alts_img(pid,pagina,bboxes,prefixo,margem=(30,14,12,20)):
    """uma imagem por alternativa (A,B,C,D na ordem dada); devolve (lista de caminhos, dict alternativas {'A':'{{imgx:1}}',...})"""
    ps=[corta(pid,pagina,b,f"{prefixo}_{L}",margem=margem) for L,b in zip("ABCDE",bboxes)]
    return ps,{L:"{{imgx:%d}}"%(k+1) for k,L in enumerate("ABCDE"[:len(ps)])}
import json,re
def alts_do_enunciado(pid,num):
    """alternativas A) B) C) D) que o extrator deixou dentro do enunciado: devolve {"statement_sub":[...],"alternativas_lista":[...]} para a correcao"""
    c=CAT[pid]; q=[x for x in json.load(open(f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}/questoes.json")) if x["numero"]==num][0]
    e=q["enunciado"]; i=e.index("\n\nA) "); tail=re.sub(r"\n*\*\*PROVA DE [^*]+\*\*\s*\Z","",e[i:]).strip()
    partes=re.split(r"\n\n(?=[A-E]\) )",tail.strip()); alts=[]
    for p in partes:
        m=re.match(r"([A-E])\) (.*)",p,re.S); alts.append([m.group(1),re.sub(r"\s*\n+\s*"," ",m.group(2)).strip()])
    return {"statement_sub":[["(?s)\\n\\nA\\) .*\\Z",""]],"alternativas_lista":alts}
def sem_titulo(pid,num):
    """alt_sub que tira o titulo '**PROVA DE X**' colado no fim da ultima alternativa (so se existir)"""
    c=CAT[pid]; q=[x for x in json.load(open(f"{R}/_banco/questoes/UEMG/{c['ano']}/{pid}/questoes.json")) if x["numero"]==num][0]
    a=q["alternativas"][-1]
    return {"alt_sub":{a["letra"]:["\\s*\\*\\*PROVA DE [^*]+\\*\\*\\s*\\Z",""]}} if re.search(r"\*\*PROVA DE [^*]+\*\*\s*\Z",a["texto"]) else {}
