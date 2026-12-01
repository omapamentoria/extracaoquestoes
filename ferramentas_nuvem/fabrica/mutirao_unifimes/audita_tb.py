# UNIFIMES: compara os cabecalhos "Leia ... questoes de N a M" do PDF com os textos-base extraidos (faixa e inicio do texto).
import json,glob,re,subprocess,sys
R='/home/user/extracaoquestoes'
RX=re.compile(r'((?:Leia|Examine|Observe|Considere|Analise|Releia|Com base|Para responder|Utilize|Os textos|Texto)[^?]{0,400}?quest(?:ões|ão)\s+(?:de\s+)?\*{0,2}(\d{1,2})\*{0,2}\s*(?:a|e)\s*\*{0,2}(\d{1,2}))')
for D in sorted(glob.glob(R+'/_banco/questoes/UNIFIMES/*/P*')):
    p=D.split('/')[-1]; tbs=json.load(open(D+'/textos_base.json'))
    t=subprocess.run(['pdftotext','-raw',f'/tmp/claude-0/u/{p}.pdf','-'],capture_output=True,text=True).stdout.replace('\xad','')
    t=re.sub(r'-\n(?=[a-zà-ú])','',t); t=re.sub(r'\s+',' ',t)
    hs=[(m.group(1),int(m.group(2)),int(m.group(3))) for m in RX.finditer(t)]
    fx={tuple(x.get('faixa_questoes') or ()):x for x in tbs}
    print('==',p,'faixas tb:',sorted(fx))
    for h,lo,hi in hs:
        x=fx.get((lo,hi))
        ok=x and re.sub(r'[\s*]+','',h)[:30] in re.sub(r'[\s*]+','',x['texto'])
        print('  ','OK ' if ok else 'XX ',lo,hi,'|',h[:110],'|', (x['texto'][:60].replace('\n',' ') if x else 'SEM TB'))
