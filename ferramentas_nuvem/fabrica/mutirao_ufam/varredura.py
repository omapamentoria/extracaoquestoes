import json,re,sys,collections
B=sys.argv[1] if len(sys.argv)>1 else "/home/user/banco-de-questoes/final/partes/banco_parte_86.json"
D=json.load(open(B)); out=collections.defaultdict(list)
FIG=re.compile(r"\b(figura|imagem|gráfico|grafico|tirinha|charge|mapa|tabela|quadro|ilustra|foto|cartum|infográfico|esquema|diagrama|cartaz|tira)\b",re.I)
for q in D:
    o=q["origem_texto"]; st=q["statement"]; al=q["alternativas"]
    if len(al)!=5: out["alts!=5"].append(o)
    if any(not a["texto"].strip() for a in al): out["alt vazia"].append(o)
    if re.match(r"[a-zà-ú]",st.strip()): out["começa minúscula"].append(o)
    if FIG.search(st.split("\n\n")[-1]) and not q["imagens"] and "{{img" not in st: out["cita figura sem imagem(último parágrafo)"].append(o)
    if re.search(r"PROCESSO SELETIVO|COMPEC|Etapa\b|UNIVERSIDADE FEDERAL",st+json.dumps(al,ensure_ascii=False)): out["cabeçalho vazou"].append(o)
    if re.search(r"\b(LITERATURA|BIOLOGIA|QUÍMICA|FÍSICA|MATEMÁTICA|HISTÓRIA|GEOGRAFIA|LÍNGUA PORTUGUESA)\b",st+json.dumps(al,ensure_ascii=False)): out["nome de disciplina em maiúsculas"].append(o)
    if len(st)<25: out["enunciado curto"].append(o)
    if re.search(r"\w- \w",st): out["hífen-espaço"].append(o)
    if st.rstrip().endswith((":","e","de","que","a","o"))==False and not re.search(r"[.?:!)”\"»…]\**\s*$",st.strip()) : out["enunciado não termina em pontuação"].append(o)
    if re.search(r"[-]|\(cid:",st+json.dumps(al,ensure_ascii=False)): out["símbolo privado"].append(o)
    if len(set(a["texto"] for a in al))<len(al): out["alts iguais"].append(o)
    if q["apos_alternativas"].strip(): out["apos_alternativas preenchido"].append(o)
    if "QUESTÃO" in st.upper() and re.search(r"QUEST[ÃA]O \d+",st): out["'QUESTÃO N' no texto"].append(o)
    if "{{" in st and not q["imagens"]: out["marcador sem imagem"].append(o)
for k,v in out.items(): print(f"{k}: {len(v)}",[x.replace('P87','') for x in v[:25]])
