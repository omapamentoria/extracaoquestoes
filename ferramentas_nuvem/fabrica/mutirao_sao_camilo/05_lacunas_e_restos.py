# Mutirão São Camilo, passo 5: (a) lacunas (traços "____") que o extrator perdeu nos enunciados "preencha as lacunas" (conferidas no recorte);
# (b) restos de página na alternativa E (título "redação", "RASCUNHO", "classificação periódica") e imagem solta que vinha com eles.
import json,re,glob,sys
R='/home/user/extracaoquestoes'; CF=R+'/ferramentas_nuvem/fabrica/correcoes/sao_camilo.json'
C=json.load(open(CF)); B='______________'
def sub(o,*pares,motivo='lacunas (traços em branco) que o extrator perdeu, restauradas lendo o recorte da página'):
    e=C.setdefault(o,{}); e.setdefault('statement_sub',[])
    for a,b in pares: e['statement_sub'].append([a,b])
    e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+motivo
sub('P7108-Q031',(r'contém\s+mol',f'contém {B} mol'),(r'substância\s+em água',f'substância {B} em água'))
sub('P7125-Q028',(r'no conflito\s*\.',f'no conflito {B}.'),(r'século XIX,\s*, quando\s*\.',f'século XIX, {B}, quando {B}.'))
sub('P7139-Q030',(r'função orgânica\s*, e a reação que ocorre com o cobre é de\s*\.',f'função orgânica {B}, e a reação que ocorre com o cobre é de {B}.'))
sub('P7139-Q038',(r'mais de\s+empresas por mês',f'mais de {B} empresas por mês'),(r'com apenas\s+empresas',f'com apenas {B} empresas'))
sub('P7144-Q001',(r'do termo\s+e recorre à\s*\.',f'do termo {B} e recorre à {B}.'))
sub('P7144-Q033',(r'cada ciclo é\s+e que',f'cada ciclo é {B} e que'),(r'transformações\s*\.',f'transformações {B}.'))
sub('P7144-Q029',(r'eletrodo de\s+e o potencial-padrão de redução da semirreação II é\s*\.',f'eletrodo de {B} e o potencial-padrão de redução da semirreação II é {B}.'))
sub('P7146-Q029',(r'exemplo o\s*, e visa a',f'exemplo o {B}, e visa a'),(r'temperatura\s+de 419,5',f'temperatura {B} de 419,5'),(r'banho de imersão é\s*\.',f'banho de imersão é {B}.'))
sub('P7154-Q023',(r'filo dos\s+e são\s*\. Sua',f'filo dos {B} e são {B}. Sua'),(r'no\s+humano\.',f'no {B} humano.'))
sub('P7156-Q026',(r'orgânicas identificadas é a\s*\. Dentre',f'orgânicas identificadas é a {B}. Dentre'),(r'são as de\s*\.',f'são as de {B}.'))
sub('P7165-Q025',(r'movimento de\s+do músculo diafragma entre\s+e\s+segundos',f'movimento de {B} do músculo diafragma entre {B} e {B} segundos'))
sub('P7151-Q021',(r'espécies de\s+que liberam',f'espécies de {B} que liberam'),(r'dentre eles,\s+no ambiente',f'dentre eles, {B} no ambiente'),(r'denominada\s*\.',f'denominada {B}.'))
sub('P7139-Q018',motivo='')   # placeholder removido abaixo
del C['P7139-Q018']
# (b) restos na alternativa E: lê o banco publicado
C.setdefault('P7111-Q056',{}).update(alternativas={'E':'{{img:6}}'},motivo='alternativa E é o gráfico (img 6); "RASCUNHO" era o título da página, retirado')
for f in sorted(glob.glob(R+'/_fabrica_tmp/sao_camilo_snap/int_P*.json')):
    for q in json.load(open(f))['novas']:
        E=q['alternativas'][-1]['texto']; n=re.sub(r'\s*\*\*(?:redação|R A S C U N H O|classificação PERiÓDica REDação|REDação|Redação|REDAÇÃO)\*\*\s*(\{\{img:\d+\}\})?\s*$','',E,flags=re.I)
        o=q['origem_texto']
        if n!=E and 'E' not in C.get(o,{}).get('alternativas',{}):
            e=C.setdefault(o,{}); e.setdefault('alternativas',{})['E']=n.rstrip()
            im=re.search(r'\{\{img:(\d+)\}\}\s*$',E)
            if im: e['remove_imagens']=sorted(set(e.get('remove_imagens',[]))|{int(im.group(1))})
            e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+'título da próxima seção da prova (redação/rascunho) que veio grudado na alternativa E retirado'
json.dump(C,open(CF,'w'),ensure_ascii=False,indent=1)
