#!/usr/bin/env python3
# Mapa de uma prova (layout do PDF): para cada linha de rotulo/instrucao ("As questoes N a M referem-se", "INSTRUÇÃO", "Leia ... para responder", "TEXTO")
# mostra o numero da linha e as 2 linhas seguintes, e onde ficam os cabecalhos QUESTÃO NN. Serve para escrever bases/<PID>.json.
import sys,re
R="/home/user/extracaoquestoes"; sys.path[:0]=[R+"/ferramentas_nuvem/fabrica/mutirao_uemg",R+"/ferramentas_nuvem/fabrica",R+"/ferramentas_nuvem/enem"]
import bases as B
L=B.layout(sys.argv[1]); ate=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
RX=re.compile(r"(?i)(quest[õo]es?\W+\(?\d+\)?\W+(a|e|à|,)\W*\(?\d+|refere-?m-?se|INSTRU[ÇC][ÃA]O|para responder|^\s*TEXTO\b|^\s*Texto [IVX0-9]+\b|PROVA DE |^\s*QUEST[ÃA]O\s+0?\d+\s*$|^\s*0?\d+\.\s)")
out=[]
for i,l in enumerate(L):
    if re.match(r"^\s*QUEST[ÃA]O\s+(\d+)\s*$",l):
        n=int(re.match(r"^\s*QUEST[ÃA]O\s+(\d+)",l).group(1))
        if n>ate: break
        out.append(f"{i}: [Q{n}]")
    elif RX.search(l) and l.strip() and not re.match(r"^\s*[a-d]\)",l): out.append(f"{i}: {l.strip()[:100]}")
print("\n".join(out))
