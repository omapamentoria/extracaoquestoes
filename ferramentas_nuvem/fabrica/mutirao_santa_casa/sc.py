# Ajudantes do mutirão da Santa Casa: grava correções em correcoes/santa_casa.json (sempre com "motivo")
import json,os,re
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/santa_casa.json'
def _l(): return json.load(open(CF)) if os.path.exists(CF) else {}
def add(origem,**kw):
    c=_l(); c.setdefault(origem,{}).update(kw); json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def addsub(origem,motivo,*pares):
    c=_l(); e=c.setdefault(origem,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
    e.setdefault('texto_sub',[]); [e['texto_sub'].append([a,b]) for a,b in pares if [a,b] not in e['texto_sub']]
    json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
def fora(origem,motivo):
    c=_l(); c.setdefault('_fora',{})[origem]=motivo; json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
import glob,subprocess
def pasta(pid): return glob.glob(f'{R}/_banco/questoes/Santa Casa/*/{pid}')[0]
def pdf(pid):
    import sys; sys.path[:0]=[R+'/ferramentas_nuvem/enem']
    from catalogo import CAT
    for alt in (f'{R}/_ocr/{pid}.pdf',f'{R}/_norm/{pid}.pdf'):
        if os.path.exists(alt): return alt
    return R+'/'+CAT[pid]['caminho']
def crop(origem,box,nome,dpi=200):
    """box=(x0,y0,x1,y1) em pixels do recorte (110 dpi) da questão `origem`; devolve o caminho do PNG (em img/ da prova)."""
    pid=origem.split('-')[0]; D=pasta(pid)
    q=[x for x in json.load(open(D+'/questoes.json')) if x['id']==origem][0]
    s=110/72; off=0; alvo=None
    for pg,cx in sorted(q['caixas'].items(),key=lambda kv:int(kv[0])):
        if not cx: continue
        x0=max(0,min(b[0] for b in cx)-6); y0=max(0,min(b[1] for b in cx)-6); x1=max(b[2] for b in cx)+6; y1=max(b[3] for b in cx)+6
        h=int((y1-y0)*s)+4
        if off<=box[1]<off+h: alvo=(pg,x0,y0,off); break
        off+=h
    pg,x0,y0,off=alvo
    px0=box[0]/s+x0; py0=(box[1]-off)/s+y0; px1=box[2]/s+x0; py1=(box[3]-off)/s+y0
    k=dpi/72; out=f'{D}/img/{nome}'; base=out[:-4]
    subprocess.run(['pdftoppm','-r',str(dpi),'-f',pg,'-l',pg,'-x',str(int(px0*k)),'-y',str(int(py0*k)),'-W',str(int((px1-px0)*k)),'-H',str(int((py1-py0)*k)),'-png','-singlefile',pdf(pid),base],check=True)
    return out
ALL=r"(?s)\A.*\Z"
def ok(o,m='figura conferida com o recorte: confere (o texto solto é a fonte/legenda da figura)'): add(o,motivo=m)
def croppg(pid,pagina,box60,nome,dpi=200):
    """recorta a página `pagina` do PDF; box60=(x0,y0,x1,y1) em pixels de uma prévia a 60 dpi (pdftoppm -r 60)."""
    D=pasta(pid); s=72/60; k=dpi/72; x0,y0,x1,y1=[v*s for v in box60]; out=f'{D}/img/{nome}'
    subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(pagina),'-l',str(pagina),'-x',str(int(x0*k)),'-y',str(int(y0*k)),'-W',str(int((x1-x0)*k)),'-H',str(int((y1-y0)*k)),'-png','-singlefile',pdf(pid),out[:-4]],check=True)
    return out
def addst(origem,motivo,*pares,**kw):
    """acrescenta pares (regex, texto) ao statement_sub (na ordem) e outros campos."""
    c=_l(); e=c.setdefault(origem,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
    e.setdefault('statement_sub',[]); [e['statement_sub'].append([a,b]) for a,b in pares]
    e.update(kw); json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
