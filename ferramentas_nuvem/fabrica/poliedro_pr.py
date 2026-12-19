# Commit + push + PR de um ano Poliedro no Banco-de-questoes. Uso: poliedro_pr.py <ano> <parte>
import json,subprocess,sys,os,re,glob
ano,parte=sys.argv[1:3]; B="/home/user/banco-de-questoes"; R="/home/user/extracaoquestoes"
rel=json.load(open(f"{R}/_banco/fabrica/poliedro{ano}/relatorio.json"))["provas"]
pr=sum(len(v.get("prontas") or []) for v in rel.values())
pf=f"{B}/final/partes/banco_parte_{parte}.json"; novas=len(json.load(open(pf))) if os.path.exists(pf) else 0
rf=f"{B}/final/comentarios_a_refazer_2026-12_poliedro_{ano}.json"; ref=json.load(open(rf)) if os.path.exists(rf) else []
nf=f"{B}/final/notas_gabarito_poliedro_{ano}.json"; notas=json.load(open(nf)) if os.path.exists(nf) else {}
pend=sum(len(v.get("pendentes") or {}) for v in rel.values())
import re as _re
comp=[m.group(1) for m in _re.finditer(r"^\| (P\d+) \|.*\| sim \|\s*$",open(f"{R}/_banco/fabrica/poliedro{ano}/relatorio.md").read(),_re.M)]
verm=[(p,v.get("motivo")) for p,v in rel.items() if v.get("estado")!="verde"]
def sh(*a,**k): return subprocess.run(a,capture_output=True,text=True,cwd=B,**k)
sh("git","add","--sparse","final","imagens")
msg=f"Simulados Poliedro {ano}: {novas} questões novas (parte {parte}), gabarito oficial conferido; {len(ref)} gabaritos do banco corrigidos\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01LaGmkVZbZYhYbkhBsnmri2"
print(sh("git","-c","user.name=Claude","-c","user.email=noreply@anthropic.com","commit","-qm",msg).stdout)
print(sh("git","-c","push.negotiate=true","push","-q","--force-with-lease","-u","origin",f"claude/fabrica-simulado-poliedro-{ano}").stderr[-300:])
corp=f"""## Simulados Poliedro {ano}

- **{novas} questões novas** (parte `banco_parte_{parte}.json`) + questões do banco antigo atualizadas no lugar (mesmo id, texto, imagem e classificação), todas com gabarito conferido pela resolução/gabarito oficial da própria Poliedro (duas leituras independentes do PDF que têm de dar o mesmo resultado; mesma cor/caderno da prova).
- **Dias com prova completa (selo `prova_completa`):** {len(comp)} ({', '.join(comp) or 'nenhum'}). Os demais ficaram sem o selo porque restam **{pend} questões pendentes** (símbolo/figura/fórmula que o extrator não traduz com segurança, ou cabeçalho não encontrado): **não foram publicadas** (cópia fiel, nada inventado).
- **Gabaritos do banco antigo errados:** {len(ref)} (comentário apagado, questão continua publicada com o gabarito certo; ids em `final/comentarios_a_refazer_2026-12_poliedro_{ano}.json`).
- Questões anuladas pela casa: {len(notas)} (notas em `final/notas_gabarito_poliedro_{ano}.json`). Gabarito de fonte não oficial: nenhum.
{('- Provas que ficaram fora: '+'; '.join(f'{p} ({m})' for p,m in verm)) if verm else ''}

Relatório geral: `docs/fabrica/AUDITORIA_GABARITO_Poliedro.md` (repositório extracaoquestoes, ramo `claude/fabrica-simulado-poliedro-ferramentas`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01LaGmkVZbZYhYbkhBsnmri2
"""
open("/tmp/prbody.md","w").write(corp)
EXIST=subprocess.run(["gh","api",f"repos/omapamentoria/Banco-de-questoes/pulls?head=omapamentoria:claude/fabrica-simulado-poliedro-{ano}","--jq",".[0].number"],capture_output=True,text=True).stdout.strip()
if EXIST: o=subprocess.run(["gh","api","-X","PATCH",f"repos/omapamentoria/Banco-de-questoes/pulls/{EXIST}","-F","body=@/tmp/prbody.md","--jq",".html_url"],capture_output=True,text=True)
else: o=subprocess.run(["gh","api","repos/omapamentoria/Banco-de-questoes/pulls","-f",f"title=Simulados Poliedro {ano}: {novas} questões novas, {len(ref)} gabaritos corrigidos (parte {parte})","-f",f"head=claude/fabrica-simulado-poliedro-{ano}","-f","base=claude/busy-tesla-cibdm3","-F","body=@/tmp/prbody.md","--jq",".number,.html_url"],capture_output=True,text=True)
print(o.stdout,o.stderr[-300:])
print(json.dumps({"ano":ano,"novas":novas,"prontas":pr,"pendentes":pend,"completas":comp,"corrigidos":len(ref),"ids":[x["id"] for x in ref]}))
