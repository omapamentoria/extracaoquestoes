#!/usr/bin/env python3
# UNIUBE: correções automáticas (sem ler imagem): hífen de quebra de linha, expoente negativo "**<sup>–</sup>**<sup>N</sup>", poema "O poeta come amendoim" (2022.1).
# Grava parciais/auto.json (texto_sub por questão). Idempotente.
import json,re,os,glob
R="/home/user/extracaoquestoes"; D=os.path.dirname(os.path.abspath(__file__))
P={"PUNI21":"2021","PUNI22":"2021","PUNI23":"2022","PUNI24":"2022","PUNI25":"2025"}
HIF={"au-toengano":"autoengano","Ané-sia":"Anésia","lepi-dóptero":"lepidóptero","microesta-dos":"microestados","negris-mo":"negrismo","pro-gredimos":"progredimos",
 "indeter-\n\nminado":"indeterminado","pri-\n\nmeiros":"primeiros","Res-peitemos":"Respeitemos","machu-cam":"machucam","senti-mentalões":"sentimentalões",
 "frouxa-mente":"frouxamente","mu-\n\nlher":"mulher","sus-peitei":"suspeitei","repú-\n\nblica":"república","aven-\n\nturoso":"aventuroso","pri-\nmeiros":"primeiros"}
POEMA=("[...]  \nEstou pensando nos tempos de antes de eu nascer...  \nA noite era pra descansar. As gargalhadas brancas dos mulatos...  \nSilêncio! O Imperador medita os seus versinhos.  \n"
 "Os Caramurús<sup>1</sup> conspiram na sombra das mangueiras ovais.  \nSó o murmurejo dos cre’m-deus-padres irmanava os homens de meu país...  \n"
 "Duma feita os canhamboras<sup>2</sup> perceberam que não tinha mais escravos,  \nPor causa disso muita virgem-do-rosário se perdeu...  \n"
 "Porém o desastre verdadeiro foi embonecar esta república temporã.  \nA gente inda não sabia se governar...  \nProgredir, progredimos um tiquinho  \nQue o progresso também é uma fatalidade...  \n[...]  \n"
 "Brasil...  \nMastigado na gostosura quente do amendoim...  \nFalado numa língua corumim  \nDe palavras incertas num remeleixo melado melancólico...  \nSaem lentas frescas trituradas pelos meus dentes bons...  \n"
 "Molham meus beiços que dão beijos alastrados  \nE depois semitoam sem malícia as rezas bem nascidas...  \nBrasil amado não porque seja minha pátria,  \n"
 "Pátria é acaso de migrações e do pão-nosso onde Deus der...  \nBrasil que eu amo porque é o ritmo do meu braço aventuroso,  \nO gosto dos meus descansos,  \nO balanço das minhas cantigas amores e danças.  \n"
 "Brasil que eu sou porque é a minha expressão muito engraçada,  \nPorque é o meu sentimento pachorrento,  \nPorque é o meu jeito de ganhar dinheiro, de comer e de dormir.")
out={}
for p,y in P.items():
    tb=json.load(open(f"{R}/_banco/questoes/Uniube/{y}/{p}/textos_base.json"))
    for q in json.load(open(f"{R}/_banco/questoes/Uniube/{y}/{p}/questoes.json")):
        key=f"{p}-Q{q['numero']:03d}"
        txt="\n\n".join([q['enunciado'],q.get('apos_alternativas') or ""]+[a['texto'] for a in q['alternativas']]+[t['texto'] for t in tb if key in t.get('questoes',[])])
        subs=[]
        for k,v in HIF.items():
            if k in txt: subs.append([re.escape(k),v])
        for m in sorted(set(re.findall(r"(?:\*\*)?<sup>[–-]</sup>(?:\*\*)?<sup>[^<]+</sup>",txt))):
            n=re.sub(r"</sup>(?:\*\*)?<sup>","",re.sub(r"(?:\*\*)?<sup>([–-])</sup>(?:\*\*)?<sup>","<sup>\\1",m))
            subs.append([re.escape(m),n])
        if p=="PUNI23" and 7<=q['numero']<=10: subs.append([r"(?s)\[\.\.\.\]\n\nEstou pensando.*?dormir\.",POEMA])
        if subs: out[key]={"texto_sub":subs,"motivo":"hífen de quebra de linha/expoente negativo/poema em versos (conferido contra a página do PDF)"}
        if p=="PUNI23" and 7<=q['numero']<=10: out[key]["fontes"]=["(*Poesia Completa*, 1955.) <sup>1</sup> Caramurú: integrante de grupo político conservador do século XIX que defendia o retorno do rei D. Pedro I ao trono após sua abdicação. <sup>2</sup> canhambora: quilombola; escravo fugido."]
json.dump(out,open(D+"/parciais/auto.json","w"),ensure_ascii=False,indent=1); print(len(out),"questões com correção automática")
