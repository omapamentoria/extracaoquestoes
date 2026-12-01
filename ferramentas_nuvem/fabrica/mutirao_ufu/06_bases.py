# Texto-base que o extrator deixou no fim ("apos_alternativas") da questão anterior: copia para as questões que o usam.
import json,re,sys; sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/mutirao_ufu')
from ufuh import *
HDR=r"(Biologia|Física|FÍSICA|Química|QUÍMICA|Matemática|MATEMÁTICA|História|HISTÓRIA|Geografia|GEOGRAFIA|Sociologia|SOCIOLOGIA|Filosofia|FILOSOFIA|Literatura|LITERATURA|Língua Portuguesa|LÍNGUA PORTUGUESA|Língua Estrangeira|LÍNGUA ESTRANGEIRA|Página \d+|Inglês|Espanhol|INGLÊS|ESPANHOL)"
def limpa(a):
    a=a.strip()
    for _ in range(6):
        b=re.sub(r"^[\*_\s]*"+HDR+r"[\*_]*[ \t]*(\n|$)\s*","",a)
        b=re.sub(r"^[\*_\s]*"+HDR+r"[\*_]*[ \t]+(?=\S)","",b) if b==a else b
        if b==a: break
        a=b
    for _ in range(6):
        b=re.sub(r"\s*[\*_]*"+HDR+r"[\*_]*\s*$","",a)
        if b==a: break
        a=b
    return a.strip()
# (pid, ano, número da questão que carrega o texto, [questões que o usam])
PLANO=[('P9324',2009,30,range(31,41)),('P9333',2010,30,range(31,41)),('P9339',2011,30,range(31,41)),
       ('P9345',2011,30,range(31,41)),('P9345',2011,40,[41,42]),('P9351',2012,30,range(31,41)),('P9374',2016,36,[37,38]),('P9374',2016,40,[41,42])]
if __name__=="__main__":
    dry='--dry' in sys.argv; c=load()
    for pid,ano,n,alvos in PLANO:
        pa=f'_banco/questoes/UFU/{ano}/{pid}'; qs=json.load(open(R+'/'+pa+'/questoes.json')); x=[q for q in qs if q['numero']==n and not q.get('idioma')][0]
        base=limpa(x['apos_alternativas']); imgs=sorted({int(k) for k in re.findall(r"\{\{img:(\d+)\}\}",base)}); fts=sorted({int(k) for k in re.findall(r"\{\{fonte:(\d+)\}\}",base)})
        print(pid,n,'->',list(alvos)[0],list(alvos)[-1],len(base),'imgs',imgs,'fontes',fts,'|',repr(base[:60]),'...',repr(base[-60:]))
        if dry: continue
        extra=[f"{pa}/{x['imagens'][k-1]['arquivo']}" for k in imgs]; nbase=base
        for j,k in enumerate(imgs,1): nbase=nbase.replace("{{img:%d}}"%k,"{{imgx:%d}}"%j)
        assert not fts,(pid,n,fts)
        o=f'{pid}-Q{n:03d}'; d=c.setdefault(o,{}); d['apos_alternativas']=''; d.setdefault('motivo','texto-base movido para as questões que o usam')
        if imgs: d['remove_imagens']=sorted(set(d.get('remove_imagens') or [])|set(imgs))
        for t in alvos:
            ot=f'{pid}-Q{t:03d}'; dt=c.setdefault(ot,{}); dt.setdefault('motivo','conferido')
            if 'texto-base copiado' not in dt['motivo']: dt['motivo']+=f' | texto-base copiado da questão {n} (estava colado no fim dela)'
            subs=[s for s in dt.get('statement_sub',[]) if s[0]!=r"\A"]+[[r"\A",nbase+"\n\n"]]; dt['statement_sub']=subs
            if extra: dt['imagens_extra']=extra
    if not dry: save(c)
