# Depois do roda_lote.py: a grafia certa é "Claretiano" (o catálogo do Drive traz "Clarentiano"). Troca exam/vestibular, prova e prova_completa
# na parte publicada. Padrão: "CLARETIANO ANO regular - dia 1" (EXAME em maiúsculas, como nas demais bancas). Idempotente.
import json,sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/user/banco-de-questoes/final/partes/banco_parte_115.json'
d=json.load(open(f)); L=d if isinstance(d,list) else d['questoes']
for q in L:
    q['exam']=q['vestibular']='CLARETIANO'
    q['prova']=f"Claretiano Medicina 1º semestre {q['ano']} - prova objetiva"
    q['prova_completa']=f"CLARETIANO {q['ano']} regular - dia 1"
import unicodedata
def nfc(x):   # acento decomposto (i + U+0301) vira letra única
    if isinstance(x,str): return unicodedata.normalize('NFC',x)
    if isinstance(x,list): return [nfc(i) for i in x]
    if isinstance(x,dict): return {k:nfc(v) for k,v in x.items()}
    return x
d=nfc(d)
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print(len(L),'questões renomeadas')
