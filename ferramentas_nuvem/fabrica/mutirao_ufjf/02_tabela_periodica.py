# UFJF: a Tabela Periodica (imagem no alto da pagina de Quimica, "Questoes de NN a MM") o extrator descartou. Vira texto-base
# (imagem recortada da pagina) ligado a todas as questoes da faixa. Idempotente. Uso: 02_tabela_periodica.py PID...
import json,glob,re,sys,fitz,warnings,os; warnings.filterwarnings("ignore")
R="/home/user/extracaoquestoes"; sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT
for pid in sys.argv[1:]:
    qf=glob.glob(R+f"/_banco/questoes/UFJF/*/{pid}/questoes.json")[0]; D=os.path.dirname(qf); tf=D+"/textos_base.json"
    qs=json.load(open(qf)); tbs=json.load(open(tf)) if os.path.exists(tf) else []
    tid=pid+"-TTP"
    if any(t["id"]==tid for t in tbs): print(pid,"já feito"); continue
    d=fitz.open(R+"/"+CAT[pid]["caminho"]); ach=None
    for pg in d:
        for i in pg.get_image_info():
            b=i["bbox"]
            if 500<b[2]-b[0]<530 and 280<b[3]-b[1]<315 and "QUÍMICA" in pg.get_text().upper(): ach=(pg,fitz.Rect(b))
    if not ach: print(pid,"sem tabela"); continue
    pg,r=ach; m=re.search(r"Quest[õo]es\s+de\s+0*(\d+)\s+a\s+0*(\d+)",pg.get_text()); a,b=int(m.group(1)),int(m.group(2))
    os.makedirs(D+"/img",exist_ok=True); pg.get_pixmap(clip=r,dpi=150).save(D+"/img/TTP_img1.png")
    ids=[x["id"] for x in qs if a<=x["numero"]<=b]
    tbs.append({"id":tid,"texto":"Utilize a tabela periódica abaixo para responder às questões de %02d a %02d.\n\n{{img:1}}"%(a,b),"fontes":[],
      "imagens":[{"id":1,"arquivo":"img/TTP_img1.png","pagina":pg.number+1,"bbox":[round(r.x0,1),round(r.y0,1),round(r.x1,1),round(r.y1,1)]}],"alertas":[],"paginas":[pg.number+1],"faixa_questoes":[a,b],"questoes":ids,"recortes":[]})
    for x in qs:
        if x["id"] in ids: x["textos_base_ids"]=(x.get("textos_base_ids") or [])+[tid]; x["texto_base_id"]=x.get("texto_base_id") or tid
    json.dump(tbs,open(tf,"w"),ensure_ascii=False,indent=1); json.dump(qs,open(qf,"w"),ensure_ascii=False,indent=1); print(pid,"tabela p.",pg.number+1,"questões",a,"a",b)
