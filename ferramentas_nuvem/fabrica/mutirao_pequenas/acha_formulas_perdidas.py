# Heurística: enunciado com pontuação solta depois de preposição/verbo (fração ou fórmula que sumiu do texto). Uso: acha_formulas_perdidas.py <banco> <parte>...
import json,re,sys
for p in sys.argv[2:]:
    for x in json.load(open(f"{sys.argv[1]}/final/partes/banco_parte_{p}.json")):
        t=x["statement"]+" | "+" | ".join(a["texto"] for a in x["alternativas"])
        for m in re.finditer(r"(?<![\d)])\b(?:é|foi|era|sido|a|de|do|da|por|em|com|que|igual a|para)\s+(?:[.,;:](?!\d)|e\s)(?=\s|$)|\s,\s|\bexpres-?\s*\n|[=]\s*[.,]",t):
            s=t[max(0,m.start()-35):m.end()+25].replace("\n","|")
            if re.search(r"\s[,.;:]\s|[=]\s*[.,]|expres",s): print(p,x["number"],x["origem_texto"],repr(s))
