# Barro Branco: tira as Q39-44 sem idioma (inglês e espanhol são refeitas em _banco/transcricoes/P7505.json). Rodar antes do roda_lote (sem --reextrai).
import json
p="/home/user/extracaoquestoes/_banco/questoes/BARRO BRANCO/2027/P7505/questoes.json"; qs=json.load(open(p))
json.dump([q for q in qs if not (39<=q["numero"]<=44 and not q.get("idioma"))],open(p,"w"),ensure_ascii=False,indent=1)
