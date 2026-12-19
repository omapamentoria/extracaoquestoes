import json,sys,glob
for f in sorted(glob.glob(sys.argv[1]+"-Q*.json")):
    d=json.load(open(f))
    print("=====",d['origem'],d['gabarito'],"imgs:",d['imagens'])
    print("MOT:"," | ".join(m['texto'][:110] for m in d['motivos']))
    print("ST:",d['statement'][:900])
    for a in d['alternativas']: print(" ",a['letra'],a['texto'][:160])
    if d['apos_alternativas']: print("APOS:",d['apos_alternativas'][:300])
