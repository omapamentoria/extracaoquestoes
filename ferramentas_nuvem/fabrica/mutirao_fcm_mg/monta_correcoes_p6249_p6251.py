# Monta correcoes_parciais_fcm_mg/P6249.json e P6251.json (rodar DEPOIS de P6249_ajustes.py / P6251_ajustes.py).
import json,re,sys
R='/home/user/extracaoquestoes'
def inicia(pid,ano):
    D=f'{R}/_banco/questoes/FCM-MG/{ano}/{pid}'
    qs={q['numero']:q for q in json.load(open(D+'/questoes.json'))}; tbs={t['id']:t for t in json.load(open(D+'/textos_base.json'))}
    return pid,qs,tbs,{}
class C:
    def __init__(s,pid,ano): s.pid,s.qs,s.tbs,s.c=inicia(pid,ano)
    def e(s,n): 
        o=f'{s.pid}-Q{n:03d}'; return s.c.setdefault(o,{}),s.qs[n]
    def mot(s,n,m):
        e,_=s.e(n); e['motivo']=(e.get('motivo','')+'; ' if e.get('motivo') else '')+m
    def st(s,n,old,new,m=None):
        e,q=s.e(n); full='\n\n'.join([s.tbs[t]['texto'] for t in (q.get('textos_base_ids') or [])]+[q['enunciado']])
        k=full.count(old); assert k==1,(n,old,k)
        e.setdefault('statement_sub',[]).append([re.escape(old),new])
        if m: s.mot(n,m)
    def alt(s,n,L,old,new,m=None):
        e,q=s.e(n); a=[x for x in q['alternativas'] if x['letra']==L][0]
        atual=e.get('alternativas',{}).get(L,a['texto']); assert atual.count(old)==1,(n,L,old,atual)
        e.setdefault('alternativas',{})[L]=atual.replace(old,new)
        if m: s.mot(n,m)
    def junta(s,n,m='linha partida no meio da frase (parágrafo cortado pelo extrator): juntado'):
        e,_=s.e(n); e['junta_paragrafos']=True; s.mot(n,m)
    def tira_img(s,n,texto,m):
        """a imagem 1 é só um quadro de texto: vira texto"""
        s.st(n,'{{img:1}}',texto); e,_=s.e(n); e['remove_imagens']=[1]; s.mot(n,m)
    def marca(s,n,m): s.mot(n,m)
    def grava(s):
        json.dump(s.c,open(f'{R}/ferramentas_nuvem/fabrica/correcoes_parciais_fcm_mg/{s.pid}.json','w'),ensure_ascii=False,indent=1)

# ---------------- P6249 (2018/1)
c=C('P6249',2018)
c.junta(3); c.junta(6); c.junta(15); c.junta(16); c.junta(21); c.junta(33); c.junta(35); c.junta(45); c.junta(47); c.junta(48)
c.junta(42)
M4='o termo destacado (“se”, sublinhado e em negrito no PDF) saiu como fórmula/sumiu nas alternativas: refeito'
c.alt(4,'A','\\(\\frac{se}{se}\\)','<u>**se**</u>',M4); c.alt(4,'B','“... deixam','“... <u>**se**</u> deixam'); c.alt(4,'C','\\(\\frac{se}{se}\\)','<u>**se**</u>'); c.alt(4,'D','“... dão','“... <u>**se**</u> dão')
c.st(20,'(oC)','(°C)','conferido no recorte: tabela correta; só “oC” (o sobrescrito) virou “°C”')
c.st(23,'(aq)** " **Cu','(aq)** → **Cu','seta da equação saiu como aspas; ℓ do líquido estava em negrito solto (conferido no PDF)')
c.st(23,'H<sub>2</sub>O(**l**)**','H<sub>2</sub>O(ℓ)**')
TX27='**MERGULHOS DE ALTA PROFUNDIDADE**\n\nAo contrário do que ocorre no alto das montanhas, onde as pressões são mais baixas, nas profundezas de rios, lagos e oceanos, devido ao peso de grandes volumes de água, as pressões tornam-se elevadas. No caso dos mergulhos de profundidade, a pressão acaba por exercer no corpo humano algumas alterações importantes. Dentre elas, a mais facilmente percebida diz respeito à diminuição do volume interno dos pulmões. Além disso, em ambientes hiperbáricos, o estado físico de alguns gases, como o nitrogênio, por exemplo, se altera de gasoso para líquido, fazendo com que o seu comportamento dentro do organismo também mude. (...)\n\nOutro problema apresentado nos mergulhos em alta profundidade diz respeito à descompressão rápida. Dependendo do tempo de mergulho e da profundidade, parte do nitrogênio presente no sangue do mergulhador passa a ficar em estado líquido. Caso o mergulhador suba rápido demais à superfície, esse nitrogênio muda de forma súbita novamente para o gasoso, formando bolhas (...)'
c.tira_img(27,TX27,'quadro de texto (imagem) transcrito como texto, conferido palavra por palavra com o PDF; a fonte (URL) continua como fonte')
c.st(28,'Com relação ao conjunto\n\n{{img:1}}\n\ncromossômico desses insetos, é **INCORRETO** afirmar:','Com relação ao conjunto cromossômico desses insetos, é **INCORRETO** afirmar:\n\n{{img:1}}','a figura dos cariótipos tinha caído no meio da frase: frase refeita e figura logo depois dela')
TX31='**“Tétis entrega as novas armas a seu filho Aquiles e cuida do corpo de Pátroclo”...**\n\n“Mãe, estas armas que Hefesto me enviou, dizem bem com os trabalhos  \ndos imortais; nenhum homem seria capaz de forjá-las.  \nVou para a luta aprontar-me, envergando-as; mas tenho receio  \nde que entrementes as moscas penetrem nas chagas abertas  \npelo cruel bronze no corpo do filho do claro Menécio (Pátroclo)  \ne criem larvas, afeando, dessa arte, o cadáver do amigo -  \nah, sem mais vida nenhuma - e estragando-lhe a bela aparência”.\n\n**ILÍADA** - Homero, Canto XIX, v. 21-7.'
c.tira_img(31,TX31,'quadro de texto (imagem) transcrito como texto, conferido com o PDF e com a imagem')
c.marca(43,'conferido no recorte: figura (imagem 1) e as quatro setas (imagens 2 a 5, na ordem A–D) corretas; nada a mudar')
c.st(44,'Aágua','A água','“Aágua” era “A água” (letra capitular colada); questão anulada no oficial, texto completo')
c.st(42,'(3 x 108 m/s)','(3 x 10<sup>8</sup> m/s)','expoentes (sobrescritos) tinham sumido do texto: conferido na página 24')
for L,o,n in [('A','3 x 1019','3 x 10<sup>19</sup>'),('B','5 x 1011','5 x 10<sup>11</sup>'),('C','12 x 1011','12 x 10<sup>11</sup>'),('D','16 x 1019','16 x 10<sup>19</sup>')]: c.alt(42,L,o,n)
c.grava()

# ---------------- P6251 (2019/1)
c=C('P6251',2019)
for n in (3,13,18,20,26,33,46,50): c.junta(n)
for L,o,n in [('A','(“Vandalismo”) à Primeira','(“Vandalismo”) → Primeira'),('B','(“Insônia”) à Segunda','(“Insônia”) → Segunda'),('C','(“Barcarola”) à Terceira','(“Barcarola”) → Terceira'),('D','(“A Ideia”) à Quarta','(“A Ideia”) → Quarta')]: c.alt(11,L,o,n,'seta (→) tinha saído como “à”: conferido na página 7' if L=='A' else None)
c.st(18,'{{fonte:1}}\n\n{{img:1}}','{{img:1}}\n\n{{fonte:1}}','figura (mini-tabela periódica) antes da fonte, como no PDF')
c.marca(16,'conferido no recorte: tabela transcrita correta; nada a mudar')
M='quadro de texto (imagem) transcrito como texto, conferido palavra por palavra com o PDF'
c.tira_img(27,'Na sua teoria da trofobiose, Chaboussou (1985) explica que a suscetibilidade das plantas aos insetos e doenças por microorganismos é, acima de tudo, o resultado de um desequilíbrio nutricional. Um mal funcionamento da síntese de proteínas induz à acumulação, nos tecidos das plantas, de aminoácidos e açúcares redutores que são a base da alimentação dos insetos, fungos, bactérias e vírus.',M)
c.tira_img(28,'As moléculas maiores, como as gorduras e as ceras, e principalmente os polifenóis e a lignina, com os seus anéis aromáticos, disponibilizam mais devagar os minerais se comparados aos resíduos frescos ricos em açúcares, amidos, proteínas simples, considerando a relação carbono/nitrogênio.',M)
c.marca(30,'conferido no recorte: figura (3 cortes histológicos, imagem 1) e a URL logo abaixo corretas; nada a mudar')
c.marca(31,'conferido no recorte: gráfico (imagem 1) correto; URL abaixo é a fonte; nada a mudar')
c.marca(32,'conferido no recorte: esquema (imagem 1) correto; URL abaixo é a fonte; nada a mudar')
c.tira_img(34,'“Clarindo, ribeirinho de Rondônia, dizia: “Aqui tem duas qualidades de anta: a sapateira, que é essa anta cinza e grande que todo mundo conhece, mas tem uma pequena também que é preta. E Adalberto, indígena do Pará, confirmava: Aqui a gente caça dois tipos de anta: uma grande e uma pequena, que a gente chama de pretinha. E as duas não se cruzam.”\n\n(**Ciência Hoje**, v.53, n.316, 2014, p.53).',M)
c.tira_img(35,'Pesquisadores do Instituto de Pesquisas do Toque, na Universidade de Miami, descobriram que algumas poucas semanas de massoterapia podem reduzir os níveis excessivos de cortisol, em até 30%.\n\n(**Mente Cérebro**, ano XI, n.276, 2016, p.21)',M)
c.tira_img(36,'“Estudos envolvendo a utilização do sangue de cordão umbilical foram intensificados na última década, devido ao grande potencial que estas possuem nas pesquisas de transplantes e ontogenia celular. A investigação dos métodos para purificação e caracterização dessas células em diferentes animais pode aumentar a utilização destes como modelos experimentais para uma variedade de propostas científicas e terapêuticas.”',M)
c.tira_img(37,'Maria veio nos procurar porque tinha dois irmãos com distrofia de Duchenne uma doença neuromuscular progressiva e degenerativa que afeta o sexo masculino. Seu pai e sua mãe eram fenotipicamente normais. O teste genético revelou que Maria era portadora do gen para distrofia de Duchenne.\n\n(ZATZ, M. **Genética: escolhas que nossos avós não faziam**. São Paulo: Globo, 2011.)',M)
c.tira_img(40,'Na forma humana da doença da vaca louca, chamada Creutzfeldt-Jakob, o cérebro de uma pessoa normal se deteriora e literalmente desenvolve buracos que causam demência rapidamente progressiva. A condição é fatal em apenas um ano em 90% dos casos.\n\n(**Scientific American**, ano 14, n.163, 2015, p. 9)',M)
c.marca(47,'conferido no recorte e na página 25: tabela e infográfico numa só imagem (imagem 1), fiéis; nada a mudar')
for L,o,n in [('A','12,7 x 104 J.','12,7 x 10<sup>4</sup> J.'),('B','8,0 x 104 J.','8,0 x 10<sup>4</sup> J.'),('C','4,7 x 104 J.','4,7 x 10<sup>4</sup> J.'),('D','3,3 x 104 J.','3,3 x 10<sup>4</sup> J.')]: c.alt(44,L,o,n,'expoentes (sobrescritos) das alternativas tinham sumido: conferido na página 23' if L=='A' else None)
# Q48: símbolo ⊗ da operação (desenhado) e as imagens pequenas viram texto
e,q=c.e(48); s=q['enunciado']; print(repr(s))
c.st(48,'{{img:1}}\n\n{{img:2}}\n\n{{img:3}}\n\n','','símbolo ⊗ e expressões (imagens pequenas) devolvidos ao texto, conferido no PDF')
e['remove_imagens']=[1,2,3]
c.st(48,'e o símbolo uma relação','e o símbolo ⊗, uma relação'); c.st(48,'***x y***','***x ⊗ y***')
c.st(48,'o⨂,gasto','o gasto'); c.st(48,'brindes⨂ distribuídos','brindes distribuídos'); c.st(48,'***3 (2 4)***','***3 ⊗ (2 ⊗ 4)***')
c.grava()
