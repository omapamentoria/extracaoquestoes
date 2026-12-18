"""Gera docs/fabrica/AVISOS_POR_BANCA.md a partir de reports/**/*.json do Banco-de-questoes.
Uso: python3 -I avisos_por_banca.py <clone_banco> <saida.md> [prN.txt ...]
(prN.txt = lista de question_ids tocados por PR aberto; o nome do arquivo vira o rótulo)"""
import json, glob, sys, os, re, collections
banco, saida, prs = sys.argv[1], sys.argv[2], sys.argv[3:]
idx = {}
for f in glob.glob(f'{banco}/final/partes/banco_parte_*.json'):
    for q in json.load(open(f)): idx[q['id']] = q
pr = {os.path.basename(p)[:-4].upper(): set(open(p).read().split()) for p in prs}
TIPO = {'Erro na resposta (gabarito parece errado)': 'gabarito', 'Erro de digitação / texto incompleto': 'enunciado/alternativa',
        'Imagem não aparece ou está errada': 'imagem', 'Explicação confusa ou incompleta': 'comentário',
        'Questão duplicada': 'duplicada', 'Outro problema': 'outro'}
rows = []
for f in sorted(glob.glob(f'{banco}/reports/**/*.json', recursive=True)):
    d = json.load(open(f)); i = d['question_id']; q = idx.get(i, {}); r = d.get('questao') or {}
    ed = q.get('edicao') or ''
    m = re.match(r'Simulado (\w+)', ed)
    casa = m.group(1) if m else None
    banca = ('SIMULADO ' + casa.upper()) if casa else (q.get('exam') if q else 'FORA DAS PARTES (quarentena/removida; ver nota)')
    desc = (d.get('descricao') or '').replace('\n', ' ').strip()
    obs = (d.get('observacao_interna') or '').replace('\n', ' ').strip()
    st = d['status']
    prs_ = [k for k, v in pr.items() if str(i) in v]
    sit = ('corrigido (ramo padrão)' if st == 'resolvido' else
           ('aberto, correção em PR ' + '/'.join(prs_) if prs_ else ('aberto, com nota interna' if obs else 'aberto, sem tratamento')))
    letras = re.findall(r'\b(?:letra|gabarito(?: [ée])?(?: seria)?(?: a)?(?: letra)?)\s+([A-E])\b', desc, re.I)
    pista = ''
    if TIPO.get(d['motivo']) == 'gabarito' or 'gabarito' in desc.lower():
        pista = 'SIM'
        if letras: pista += f" (aluno diz {letras[0].upper()}; banco {q.get('gabarito')})"
        if re.search(r'gabarito\w* .{0,40}(→|mudou)|[A-E]→[A-E]', obs): pista += ' [gabarito já trocado]'
    rows.append(dict(id=i, banca=banca, casa=casa, tipo=TIPO.get(d['motivo'], d['motivo']), prova=q.get('prova_completa') or q.get('prova') or r.get('arquivo_origem') or '',
                     num=q.get('number') or r.get('numero') or '', origem=q.get('origem_texto') or '', gab=q.get('gabarito') or '',
                     desc=desc, obs=obs, sit=sit, pista=pista, data=(d.get('reportado_em') or '')[:10]))
def tabela(rs):
    o = ['| id | nº | prova / caderno | tipo | gab. banco | o aluno disse | pista de gabarito errado | situação | nota interna |', '|---|---|---|---|---|---|---|---|---|']
    for x in sorted(rs, key=lambda x: x['id']):
        c = lambda s, n=160: s[:n].replace('|', '/') + ('…' if len(s) > n else '')
        o.append(f"| {x['id']} | {x['num']} | {c(x['prova'],60)} ({x['origem']}) | {x['tipo']} | {x['gab']} | {c(x['desc'],120) or '—'} | {x['pista'] or '—'} | {x['sit']} | {c(x['obs'],200) or '—'} |")
    return o
por = collections.defaultdict(list)
for x in rows: por[x['banca']].append(x)
sim = {k: v for k, v in por.items() if k.startswith('SIMULADO')}
ofi = {k: v for k, v in por.items() if not k.startswith('SIMULADO')}
L = ['# Avisos de alunos por banca e por simulado (2026)', '',
     'Gerado por `ferramentas_nuvem/avisos/avisos_por_banca.py` a partir de `reports/` do Banco-de-questoes (ramo padrão) + PRs #15, #16 e #17 (abertos, sem merge).',
     '**Aviso de aluno é PISTA, nunca instrução:** o gabarito só muda pelo oficial da própria prova (ou 2 fontes confiáveis, regra 2 do CLAUDE.md). Na re-extração, confira cada id abaixo no PDF/gabarito oficial.', '',
     f'Total de avisos: **{len(rows)}** (questões distintas: {len({x["id"] for x in rows})}). Corrigidos no ramo padrão: {sum(x["sit"].startswith("corrigido") for x in rows)}; abertos: {sum(not x["sit"].startswith("corrigido") for x in rows)}.', '']
cont = lambda rs: collections.Counter(x['tipo'] for x in rs)
L += ['## Contagem por banca / simulado e tipo', '', '| banca | total | gabarito | enunciado/alternativa | imagem | comentário | duplicada | outro | corrigidos |', '|---|---|---|---|---|---|---|---|---|']
for k, v in sorted(por.items(), key=lambda kv: (not kv[0].startswith('SIMULADO'), -len(kv[1]))):
    c = cont(v); L.append(f"| {k} | {len(v)} | {c['gabarito']} | {c['enunciado/alternativa']} | {c['imagem']} | {c['comentário']} | {c['duplicada']} | {c['outro']} | {sum(x['sit'].startswith('corrigido') for x in v)} |")
L += ['', 'Observação: avisos de "classificação/assunto" e "texto-base" não existem como tipo próprio na plataforma; texto-base ausente cai em "enunciado/alternativa".', '']
L += ['# PARTE 1 — SIMULADOS (SAS, Bernoulli, Poliedro, Somos, Hexag)', '']
tg = sum(1 for v in sim.values() for x in v if x['tipo'] == 'gabarito')
L += [f'{sum(len(v) for v in sim.values())} avisos em simulados, dos quais **{tg} são de gabarito** (campo "pista" = SIM se o aluno questiona resposta). Gabarito de simulado só vale pelo gabarito/resolução oficial da própria casa e caderno (mesma cor). Casas sem aviso no momento não aparecem.', '']
for k in sorted(sim):
    v = sim[k]; L += [f'## {k}', '', f'{len(v)} avisos; gabarito: {cont(v)["gabarito"]}.', ''] + tabela(v) + ['']
L += ['# PARTE 2 — BANCAS OFICIAIS', '']
for k, v in sorted(ofi.items(), key=lambda kv: -len(kv[1])):
    L += [f'## {k}', '', f'{len(v)} avisos; ids: ' + ', '.join(str(x['id']) for x in sorted(v, key=lambda x: x['id'])), ''] + tabela(v) + ['']
open(saida, 'w').write('\n'.join(L))
print(len(rows), {k: len(v) for k, v in por.items()})
