import json,glob,re,pandas as pd
rows=[]
for f in sorted(glob.glob('/home/user/banco-de-questoes/final/partes/banco_parte_*.json')):
    n=int(re.findall(r'(\d+)\.json',f)[0])
    for q in json.load(open(f)):
        rows.append(dict(parte=n,id=q.get('id'),exam=q.get('exam'),prova=q.get('prova'),ano=q.get('ano'),number=q.get('number'),
          pc=q.get('prova_completa') or '',pco=q.get('prova_completa_ordem') or '',gab=q.get('gabarito') or '',img=q.get('tem_imagem'),
          orig=q.get('origem_texto') or '',vest=q.get('vestibular') or '',ed=q.get('edicao') or '',dia=q.get('dia') or '',fmt=q.get('formato') or '',tp=q.get('tipo_prova') or ''))
df=pd.DataFrame(rows);df.to_pickle('/tmp/claude-0/-home-user-extracaoquestoes/da4e667d-1df9-5a76-89ca-14870495c933/scratchpad/banco.pkl')
print(len(df));print(df.groupby(df.parte<=37).size());print((df.pc!='').sum())
print(df.exam.value_counts().head(30))
