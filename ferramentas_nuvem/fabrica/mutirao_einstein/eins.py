# Ajudantes do mutirão do Einstein: grava correções em correcoes/einstein.json e recorta figuras da página do PDF (200 dpi).
import json,os,glob,subprocess,re
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/einstein.json'
def pasta(pid): return glob.glob(f'{R}/_banco/questoes/Einstein/*/{pid}')[0]
def add(origem,**kw):
    c=json.load(open(CF)); c.setdefault(origem,{}).update(kw); json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def fora(origem,motivo):
    c=json.load(open(CF)); c.setdefault('_fora',{})[origem]=motivo; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def pdf(pid):
    from catalogo import CAT
    for alt in (f'{R}/_ocr/{pid}.pdf',f'{R}/_norm/{pid}.pdf'):
        if os.path.exists(alt): return alt
    return R+'/'+CAT[pid]['caminho']
def crop(origem,box,nome,pagina=None,dpi=200):
    """box=(x0,y0,x1,y1) em pixels do recorte (110 dpi) da questão `origem` (ex.: P6101-Q039); devolve o caminho do PNG."""
    pid=origem.split('-')[0]; D=pasta(pid)
    q=[x for x in json.load(open(D+'/questoes.json')) if x['id']==origem][0]
    s=110/72; off=0; alvo=None
    for pg,cx in sorted(q['caixas'].items(),key=lambda kv:int(kv[0])):
        if not cx: continue
        x0=max(0,min(b[0] for b in cx)-6); y0=max(0,min(b[1] for b in cx)-6); x1=max(b[2] for b in cx)+6; y1=max(b[3] for b in cx)+6
        h=int((y1-y0)*s)+4
        if pagina is None and off<=box[1]<off+h or pagina==int(pg): alvo=(pg,x0,y0,off); break
        off+=h
    pg,x0,y0,off=alvo
    px0=box[0]/s+x0; py0=(box[1]-off)/s+y0; px1=box[2]/s+x0; py1=(box[3]-off)/s+y0
    k=dpi/72; out=f'{D}/img/{nome}'; base=out[:-4]
    subprocess.run(['pdftoppm','-r',str(dpi),'-f',pg,'-l',pg,'-x',str(int(px0*k)),'-y',str(int(py0*k)),'-W',str(int((px1-px0)*k)),'-H',str(int((py1-py0)*k)),'-png','-singlefile',pdf(pid),base],check=True)
    return out
