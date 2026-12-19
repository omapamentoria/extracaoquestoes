# Texto-base 1 (e trecho 06-07 da P1332) nas questões de Linguagens 1..8 das 6 provas da USS que o extrator não trouxe.
# Só ACRESCENTA (insere \A na posição 0 de statement_sub); não duplica texto-base que já esteja na questão.
import os,sys,json,re
CF='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/oficiais_outras_uss.json'
os.environ['CORR_FILE']=CF
sys.path.insert(0,'/home/user/extracaoquestoes/ferramentas_nuvem/fabrica')
sys.path.insert(0,'/tmp/claude-0/s/304092147065/scratchpad')
import sim
def ld(): return json.load(open(CF))
def sv(c): json.dump(c,open(CF,'w'),ensure_ascii=False,indent=1)
c=ld(); CASA=set(c['_casa'])
def pre(alvo,texto,motivo,marca):
    """põe `texto` no começo do enunciado de `alvo`, a não ser que o trecho `marca` já esteja num \\A dele"""
    c=ld(); e=c.get(alvo,{})
    for a,b in e.get('statement_sub',[]):
        if a==r'\A' and marca in b: print('  já tem',alvo); return
    e.setdefault('statement_sub',[]).insert(0,[r'\A',texto+'\n\n'])
    e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+motivo
    if alvo in CASA: e['atualiza_texto']=True
    c[alvo]=e; sv(c)
def base_de(q,marca):
    for a,b in ld()[q]['statement_sub']:
        if a==r'\A' and marca in b: return b.rstrip('\n')
    raise SystemExit('sem base em '+q)
MOT='texto-base (Texto 1) citado no enunciado, que o extrator não trouxe, posto no começo da questão'
PLAN=[ # prova, questão-fonte do texto, marca, alvos
 ('P1332','P1332-Q009','DIVAGAÇÕES SOBRE AS ILHAS',[1,2,3,4,5,8]),
 ('P1334','P1334-Q007','O MENDIGO SEXTA-FEIRA',[1,2,3,4,5,6]),
 ('P1337','P1337-Q008','**O NAVEGADOR**',[1,2,3,4,5,6,7]),
 ('P1336','P1336-Q008','A AVÓ, A CIDADE E O SEMÁFORO',[1,2,3,4,5,6,7]),
 ('P1341','P1341-Q008','A PROFECIA DO COLAPSO',[1,2,3,4,5,6,7]),
 ('P1339','P1339-Q009','RAIVA HUMANA É PROBLEMA',[1,2,3,4,5,6,7,8]),
]
for pid,src,marca,alvos in PLAN:
    T=base_de(src,marca); print(pid,len(T))
    for n in alvos: pre(f'{pid}-Q{n:03d}',T,MOT,marca)
# P1332 Q06/Q07: trecho próprio ("COM BASE NO TRECHO ABAIXO, RESPONDA ÀS QUESTÕES 06 E 07.")
TR=('**COM BASE NO TRECHO ABAIXO, RESPONDA ÀS QUESTÕES 06 E 07.**\n\n'
    '**Inumano seria desejar, aqui, dos morros litorâneos, um cataclismo que sovertesse tão amena, repousante, discreta e digna forma natural, inventada para as necessidades do ser no momento exato em que se farta de seus espelhos, amigos como inimigos.** (l. 22-24)')
for n in (6,7): pre(f'P1332-Q{n:03d}',TR,'trecho-base das questões 06 e 07 (cabeçalho "Com base no trecho abaixo…"), que o extrator não trouxe, posto no começo da questão','COM BASE NO TRECHO ABAIXO')
# ---- lixo de cabeçalho de página colado no fim da alternativa D (e "QUESTÃO__" solto da P1339)
JUNK=re.compile(r'\s*(?:LINGUAGENS(?:\s+(?:ESPANHOL|INGLÊS))?|MATEMÁTICA|NATUREZA|HUMANAS)\s*\Z')
for pid in sim.ANO:
    fin=sim.final(pid); c=ld()
    for k,r in fin.items():
        for a in r['alternativas']:
            if JUNK.search(a['texto']):
                e=c.get(k,{}); cur=e.setdefault('alt_sub',{}).get(a['letra'])
                par=[JUNK.pattern,'']
                lst=([] if cur is None else (cur if isinstance(cur[0],list) else [cur]))+[par]
                e['alt_sub'][a['letra']]=lst if len(lst)>1 else par
                e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+'cabeçalho de página ("LINGUAGENS"/"MATEMÁTICA"/…) colado no fim da alternativa %s saiu'%a['letra']
                if k in CASA: e['atualiza_texto']=True
                c[k]=e
        if pid=='P1339' and 'QUESTÃO' in r['statement']:
            e=c.get(k,{}); e.setdefault('texto_sub',[]).append([r'QUESTÃO_+\s*',''])
            e['motivo']=(e['motivo']+'; ' if e.get('motivo') else '')+'"QUESTÃO__" solto do cabeçalho saiu do enunciado'
            if k in CASA: e['atualiza_texto']=True
            c[k]=e
    sv(c)
