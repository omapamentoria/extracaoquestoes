# UNIFACEF: cabeçalhos "Leia… questões N a M" que o extrator cortou e hífens de quebra de linha em questões que já estavam prontas (rodar por último)
import json,re
F='/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unifacef.json'
c=json.load(open(F))
def sub(o,a,b,mot,alt=None):
    e=c.setdefault(o,{}); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+mot
    if alt: e.setdefault('alt_sub',{})[alt]=[re.escape(a),b]
    else: e.setdefault('statement_sub',[]).append([re.escape(a),b])
H1='Leia o trecho do romance *A pata da gazela*, de José de Alencar, para responder às questões de **61** a **64**.'
for n in (61,62,63,64): sub(f'P7391-Q0{n}','para responder às questões de **61** a **64**.',H1,'cabeçalho do texto-base, que o extrator cortou ("Leia o trecho do romance A pata da gazela, de José de Alencar,"), conferido no PDF')
H2='Leia o trecho intitulado “O trabalho de viver”, do livro *João Ternura* (1965), escrito pelo autor mineiro Aníbal Machado, para responder às questões de **63** a **66**.'
for n in (63,64,65,66): sub(f'P7393-Q0{n}','para responder às questões de **63** a **66**.',H2,'cabeçalho do texto-base, que o extrator cortou ("Leia o trecho intitulado “O trabalho de viver”, do livro João Ternura…"), conferido no PDF')
sub('P7393-Q036','conside-\n\nrando','considerando','hífen de quebra de linha')
for o in ('P7397-Q069','P7397-Q070'): sub(o,'<u>su-</u> <u>porta</u>','<u>suporta</u>','hífen de quebra de linha dentro do trecho sublinhado')
sub('P7397-Q068','<u>o monitoramento nacional de re-</u> cifes coralíneos','<u>o monitoramento nacional de recifes coralíneos</u>','hífen de quebra de linha dentro do trecho sublinhado',alt='E')
json.dump(c,open(F,'w'),ensure_ascii=False,indent=1)
