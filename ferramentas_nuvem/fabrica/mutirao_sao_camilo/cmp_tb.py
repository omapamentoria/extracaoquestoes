import json,re,sys,difflib;sys.path.insert(0,'.'); import sc
def norm(s): return re.sub(r'[^a-zà-ú0-9]','',re.sub(r'\{\{[^}]*\}\}|\*|\xad|<[^>]*>','',s.lower()))
for pid in sys.argv[1:]:
    T=json.load(open(f'{sc.R}/_fabrica_tmp/sao_camilo_tb/{pid}.json'))
    I={r['origem_texto']:r for r in json.load(open(f'{sc.R}/_fabrica_tmp/sao_camilo/int_{pid}.json'))['novas']}
    for t in T:
        a=t['faixa'][0]; q=I.get(f"{pid}-Q{a:03d}")
        L=sc.regiao(pid,t['linhas']); mine=sc.formata(pid,L)
        # tira cabeçalho, fonte
        n=norm(mine); e=norm(q['statement']) if q else ''
        i=e.find(n[40:80]); 
        if i<0: print(pid,a,'NÃO ACHEI começo'); continue
        sm=difflib.SequenceMatcher(None,n[40:],e[i:i+len(n)-40+60],autojunk=False)
        r=sm.ratio(); print(pid,t['faixa'][0],'-',t['faixa'][-1],'ratio %.3f'%r, len(n))
        if r<0.99:
            for op,a1,a2,b1,b2 in sm.get_opcodes():
                if op!='equal': print('    ',op,repr(n[40:][a1:a2][:60]),'->',repr(e[i:][b1:b2][:60]))
