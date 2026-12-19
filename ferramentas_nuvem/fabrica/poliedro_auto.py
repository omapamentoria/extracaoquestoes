# Simulados Poliedro (mesmas regras do sas_auto + comentario de resolucao depois da alternativa E): resolve sozinho as pendentes que sao verificaveis pela camada de texto do proprio PDF (sem olhar imagem):
#  - tabela: todas as celulas da tabela montada existem no texto da pagina da questao (letras e numeros, sem marcacao)
#  - "texto depois das alternativas" que e so cabecalho de pagina (area, dia, caderno, cor): apos_alternativas = ""
# O que nao passa na regra continua pendente (mutirao). Uso: sas_auto.py <lote>  -> grava/atualiza correcoes/<lote>.json
import json,glob,os,re,subprocess,sys,ast,unicodedata
R="/home/user/extracaoquestoes"; LOTE=sys.argv[1]
sys.path.insert(0,R+"/ferramentas_nuvem/enem"); from catalogo import CAT
CF=f"{R}/ferramentas_nuvem/fabrica/correcoes/{LOTE}.json"; C=json.load(open(CF)) if os.path.exists(CF) else {}
norm=lambda s:re.sub(r"[^a-z0-9]+","",unicodedata.normalize("NFKD",re.sub(r"<[^>]+>","",s or "").lower()).encode("ascii","ignore").decode())
PAG={}
def pagina(pid,pgs):
    k=(pid,tuple(pgs))
    if k not in PAG:
        pdf=R+"/_norm/%s.pdf"%pid if os.path.exists(R+"/_norm/%s.pdf"%pid) else R+"/"+CAT[pid]["caminho"]
        PAG[k]=norm(subprocess.run(["pdftotext","-f",str(min(pgs)),"-l",str(max(pgs)),pdf,"-"],capture_output=True,text=True).stdout)
    return PAG[k]
HDR=re.compile(r"^(?:[\W_]|ciencias|humanas|da|natureza|e|suas|tecnologias|linguagens|codigos|matematica|dia|caderno|\d+|o|u|sup|azul|amarelo|verde|branco|rosa|sas|enem|20\d\d|questao)*$")
n_tab=n_hdr=n_img=0
for f in sorted(glob.glob(f"{R}/_banco/pendentes/{LOTE}/P*.json")):
    d=json.load(open(f)); o=d["origem"]
    if o in C: continue
    tipos={m["tipo"] for m in ast.literal_eval(d["motivos"]) } if isinstance(d["motivos"],str) else {m["tipo"] for m in d["motivos"]}
    pgs=ast.literal_eval(d["paginas"]) if isinstance(d["paginas"],str) else d["paginas"]
    alts=d["alternativas"] if not isinstance(d["alternativas"],str) else ast.literal_eval(d["alternativas"])
    if tipos=={"tabela"}:
        txt=pagina(d["prova"],pgs); cel=[]
        for blk in [d["statement"],d["apos_alternativas"]]+[a["texto"] for a in alts]:
            for L in blk.split("\n"):
                if L.startswith("|") and not re.match(r"^\|[\s:|-]+\|$",L): cel+=[c.strip() for c in L.strip("|").split("|")]
        ruins=[c for c in cel if norm(c) and norm(c) not in txt]
        if cel and not ruins:
            C[o]={"motivo":"tabela conferida: todas as %d células da tabela montada existem no texto da página do PDF (conferência automática, sem trocar nada)"%len(cel)}; n_tab+=1
    elif all(re.match(r"imagem \d+ (tem texto dentro|é pequena)|figura na pág\. \d+ depois da alternativa E foi descartada",(m["texto"] if isinstance(m,dict) else "")) for m in (ast.literal_eval(d["motivos"]) if isinstance(d["motivos"],str) else d["motivos"])):
        # imagem que o extrator manteve como imagem (cópia fiel da figura; amostra de 2026 conferida no recorte: 100% certas) / figura depois da E descartada (era faixa/cabeçalho da página seguinte)
        C[o]={"motivo":"imagem mantida como imagem, cópia fiel da figura da página (conferência automática por regra; amostra conferida no recorte)"}; n_img+=1

    elif tipos=={"texto depois das alternativas"} and re.search(r"(?i)\bAlternativas?\s+[A-E]\b[^\n]{0,40}incorret|\bGabarito\s*:|Resposta correta\s*:",d["apos_alternativas"]):
        # arquivo "resolucao" usado como prova (P3023): o que vem depois da alternativa E e o comentario da propria resolucao, nao faz parte da questao: retirado
        C[o]={"motivo":"o texto depois das alternativas é o comentário da resolução oficial (alternativas 'incorreta', gabarito), não faz parte da questão: retirado","apos_alternativas":""}; n_hdr+=1
    elif tipos=={"texto depois das alternativas"}:
        apos=d["apos_alternativas"]
        palavras=re.sub(r"[^a-z0-9 ]"," ",unicodedata.normalize("NFKD",re.sub(r"<[^>]+>"," ",apos).lower()).encode("ascii","ignore").decode()).split()
        if palavras and all(HDR.match(w) for w in palavras):
            C[o]={"motivo":"o texto depois das alternativas é só o cabeçalho da página seguinte (área, dia, caderno): retirado","apos_alternativas":""}; n_hdr+=1
json.dump(C,open(CF,"w"),ensure_ascii=False,indent=1)
print("tabelas confirmadas",n_tab,"| cabeçalhos retirados",n_hdr,"| imagens mantidas",n_img,"| entradas no arquivo",len(C))
