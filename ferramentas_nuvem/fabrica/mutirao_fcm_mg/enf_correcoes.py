# Gera correcoes_parciais_fcm_mg/{P6236,P6239,P6245}.json (formato do corr.py). Idempotente: rode depois dos *_ajustes.py.
import json,re
R='/home/user/extracaoquestoes'; OUT=R+'/ferramentas_nuvem/fabrica/correcoes_parciais_fcm_mg/'
ALL=r"(?s)\A.*\Z"; E=re.escape
def ts(a,b): return [E(a),b]
C={'P6236':{},'P6239':{},'P6245':{}}
def add(pid,n,motivo,**k): C[pid][f'{pid}-Q{n:03d}']={'motivo':motivo,**k}
IMG6236=R+'/_banco/questoes/FCM-MG/2015/P6236/img/X_Q014_fig.png'
IMG6245=R+'/_banco/questoes/FCM-MG/2017/P6245/img/X_Q027_grade.png'
# ---------------- P6236
add('P6236',14,'figura conferida no recorte: inteira, mas sem as letras A-D (estavam fora da imagem e viraram texto solto); recortada da página com as letras; "Convergência/Evolutiva" juntado',
    statement_sub=[[ALL,"{{imgx:1}}\n\nOs animais acima apresentam em comum um mecanismo evolutivo conhecido como Convergência Evolutiva. Sobre eles, podemos afirmar:"]],remove_imagens=[1],imagens_extra=[IMG6236])
add('P6236',19,'linha partida no meio da frase juntada',texto_sub=[ts("população mundial e\n\nproteger","população mundial e proteger")])
add('P6236',27,'linha partida no meio da frase juntada',texto_sub=[ts("salvar animais\n\nameaçados","salvar animais ameaçados")])
add('P6236',30,'linhas partidas no meio da frase juntadas',texto_sub=[ts("criança e ao\n\nadolescente","criança e ao adolescente"),ts("Redução da\n\nMaioridade","Redução da Maioridade")])
add('P6236',11,'proposta de redação saiu do texto-base (não é questão); figura conferida')
add('P6236',21,'cabeçalho de seção "CONHECIMENTOS GERAIS" saiu do texto-base')
add('P6236',6,'charge conferida; "texto anterior" é o Texto 2: ligado também à questão 6')
add('P6236',7,'soneto com os versos restaurados (estrofes em linhas)')
add('P6236',8,'soneto com os versos restaurados (estrofes em linhas)')
# ---------------- P6239
add('P6239',11,'proposta de redação saiu do texto-base; figura conferida (completa); figura movida para depois do enunciado, como na prova',
    statement_sub=[[ALL,"Observando o desenho abaixo, podemos afimar que, após a conclusão de todas as etapas apresentadas, ocorrerá a formação de\n\n{{img:1}}"]])
add('P6239',12,'conferido na página: texto e alternativas iguais ao PDF; nada a mudar (semelhança com o banco é a mesma questão de outra edição)')
add('P6239',14,'linha partida no meio da frase juntada',texto_sub=[ts("Victoria, na\n\nColúmbria","Victoria, na Colúmbria")])
add('P6239',16,'rótulos soltos da figura (já aparecem dentro da imagem) removidos; figura conferida (completa)',texto_sub=[ts("\n\nósseas intestinal tireóide pulmão tozóide","")])
add('P6239',17,'linha partida no meio da frase juntada',texto_sub=[ts("pererecas com\n\nsecreções","pererecas com secreções")])
add('P6239',5,'itálico partido no meio da frase refeito',texto_sub=[ts("do* *tipo","do tipo")])
add('P6239',10,'marcação de itálico/negrito do trecho destacado refeita',texto_sub=[ts("*“****Como disse Montaigne há séculos****, ela cria milhares de deuses,* *mas não faz um rato.”*","*“**Como disse Montaigne há séculos**, ela cria milhares de deuses, mas não faz um rato.”*")])
add('P6239',21,'cabeçalho de seção "CONHECIMENTOS GERAIS" saiu do texto-base')
# ---------------- P6245
add('P6245',8,'conferido no recorte: "entender-me" é hífen de ênclise (não é quebra de linha); nada a mudar')
add('P6245',28,'imagem era só o quadro do jornal; transcrito como texto (conferido no recorte) e a imagem removida',
    statement_sub=[[ALL,"“ENZIMAS EM SACHÊ: Projeto torna leite bom para intolerantes.\n\nA estudante paranaense Maria Vitória Volato, 16, desenvolveu um sachê que torna o leite comum bom para o consumo de intolerantes à lactose. Com o projeto, ela tornou-se a finalista da feira de ciências do Google, com premiação final marcada para setembro, na sede da empresa, na California”.\n\n(*O Tempo*, 02 de agosto de 2016, p. 15.)\n\nA cápsula do sachê desenvolvido pela estudante possui uma enzima ausente nas pessoas com intolerância ao leite e seus derivados. O nome dessa enzima é:"]],remove_imagens=[1])
add('P6245',27,'anagrama: a grade estava sem os números 1-9 e as dicas ficaram desordenadas; grade recortada da página com os números e dicas transcritas',
    statement_sub=[[ALL,"Resolva o Anagrama abaixo:\n\n{{imgx:1}}\n\n1. Doença causada pelo *Tripanosoma cruzi*.\n\n2. Doença transmitida pela fêmea do *Anopheles*. Causa febre.\n\n3. Verme conhecido como lombriga, comum em crianças de lugares onde não há saneamento básico.\n\n4. Forma de resistência das Amebas encontradas nas fezes.\n\n5. Nome comum do molusco hospedeiro do verme causador da “Xistose”.\n\n6. Anemia típica das pessoas com Nematelmintos parasitas intestinais que se alimentam de sangue.\n\n7. Doença virótica associada à microcefalia fetal.\n\n8. Substância usada na prevenção de determinadas doenças, atuando através da produção de anticorpos.\n\n9. Sigla de uma doença virótica que interfere na capacidade imunológica do indivíduo.\n\nCom relação à palavra destacada, podemos afirmar que:"]],remove_imagens=[1],imagens_extra=[IMG6245])
add('P6245',24,'enunciado: negrito quebrado em "NÃO"; texto movido para antes da figura, como na prova',
    statement_sub=[[ALL,"**NÃO** é uma característica em comum aos dois microorganismos abaixo representados.\n\n{{img:1}}"]])
add('P6245',3,'linha partida no meio da frase juntada',texto_sub=[ts("e o\n\noutono","e o outono")])
add('P6245',4,'itálico partido no meio da frase refeito',texto_sub=[ts("proteger* *de","proteger de"),ts("sejamos* *contaminados","sejamos contaminados")])
add('P6245',19,'hífen de quebra de linha: "Recém-Nascido"',texto_sub=[ts("Recém- Nascido","Recém-Nascido")])
add('P6245',23,'linha partida no meio da frase juntada',texto_sub=[ts("ocorridas no\n\ninterir","ocorridas no interir")])
add('P6245',25,'linha partida no meio da frase juntada',texto_sub=[ts("um fungo\n\ndenominado","um fungo denominado")])
add('P6245',34,'linha partida no meio da frase juntada',texto_sub=[ts("aquela que\n\nestá","aquela que está")])
add('P6245',32,'título em inglês estava colado: "Technology and Society"',texto_sub=[ts("**TechnologyandSociety**","**Technology and Society**")])
add('P6245',40,'espaço faltando: "Estupro. A palavra"',texto_sub=[ts("Estupro.Apalavra","Estupro. A palavra")])
add('P6245',20,'figura conferida; movida para depois do enunciado, como na prova',statement_sub=[[ALL,"O desenho abaixo refere-se a um tipo de mutação cromossômica conhecida como:\n\n{{img:1}}"]])
add('P6245',22,'figura conferida; movida para depois do enunciado, como na prova',statement_sub=[[ALL,"O esquema abaixo representa:\n\n{{img:1}}"]])
add('P6245',16,'proposta de redação saiu do texto-base; figura conferida e movida para depois do enunciado, como na prova',statement_sub=[[ALL,"O esquema abaixo representa:\n\n{{img:1}}"]])
add('P6245',31,'cabeçalho de seção "CONHECIMENTOS GERAIS" saiu do texto-base')
add('P6245',1,'texto 1: linhas partidas no meio das frases juntadas (parágrafos 1º, 3º, 4º e 5º)')
add('P6245',9,'poema com os versos restaurados')
add('P6245',12,'poema com os versos restaurados')
for pid,d in C.items(): json.dump(d,open(OUT+pid+'.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in C.items()})
