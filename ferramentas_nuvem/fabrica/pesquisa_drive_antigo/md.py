import pandas as pd,numpy as np
S='/tmp/claude-0/-home-user-extracaoquestoes/da4e667d-1df9-5a76-89ca-14870495c933/scratchpad/'
R=pd.read_pickle(S+'R2.pkl'); R['falta']=R.falta.astype(float)
R['grp']=np.where(R.tipo=='simulado','Simulado '+R.inst.fillna('?'),R.banca); R.loc[(R.tipo!='simulado')&(R.banca=='ENEM'),'grp']='ENEM (oficial)'
R['ok_agora']=R.tem_gabarito_cat&(R.motivoE=='')
def md(df,idx=True):
    df=df.reset_index() if idx else df
    return '| '+' | '.join(map(str,df.columns))+' |\n|'+'---|'*len(df.columns)+'\n'+'\n'.join('| '+' | '.join(str(v) for v in r)+' |' for r in df.values)
tot=R.groupby('cat').agg(provas=('pid','size'),q_esperadas_catalogo=('N_catalogo','sum'),q_ja_no_banco=('numeros_distintos','sum'),q_que_faltam=('falta','sum'),provas_N_desconhecido=('N_catalogo',lambda s:s.isna().sum())).astype(int)
nome={'A':'A completa (PDF do drive antigo)','B':'B fragmentada','C':'C ausente do banco','D':'D completa pela fábrica v2 (PDF do drive novo)','E':'E impossível por ora'}
tot.insert(0,'situação',[nome[k] for k in tot.index]); tot.loc['A','q_que_faltam']=0
T=R.pivot_table(index='grp',columns='cat',values='pid',aggfunc='count',fill_value=0)
for k in 'ABCDE':
    if k not in T: T[k]=0
T['total']=T[list('ABCDE')].sum(axis=1)
T['faltam (B+C)']=R[R['cat'].isin(['B','C'])].groupby('grp').falta.sum().reindex(T.index).fillna(0).astype(int)
T['faltam (E)']=R[R['cat']=='E'].groupby('grp').falta.sum().reindex(T.index).fillna(0).astype(int)
T=T.sort_values('faltam (B+C)',ascending=False)
def sim_tab(inst):
    h=R[(R.tipo=='simulado')&(R.inst==inst)]
    t=h.groupby('ano').agg(PDFs=('pid','size'),B=('cat',lambda s:(s=='B').sum()),C=('cat',lambda s:(s=='C').sum()),E=('cat',lambda s:(s=='E').sum()),q_esperadas=('N_catalogo','sum'),q_no_banco=('numeros_distintos','sum'),faltam=('falta','sum')).astype(int)
    return t
sas=R[(R.tipo=='simulado')&(R.inst=='SAS')]; ber=R[(R.tipo=='simulado')&(R.inst=='Bernoulli')]
def sumi(h): 
    b=h[h['cat']=='B']; c=h[h['cat']=='C']
    return b,c
enem=R[R.grp=='ENEM (oficial)']
et=enem.groupby(['ano','cat']).size().unstack(fill_value=0)
enemp=enem[enem['cat'].isin(['B','C','E'])][['pid','ano','edicao','dia','caderno','N_catalogo','numeros_distintos','cat','motivoE','arquivo']].fillna('').astype(str)
sim=R[R.tipo=='simulado']
fsim=int(sim[sim['cat'].isin(['B','C'])].falta.sum())
top=T.head(10)
out=f"""# Pesquisa — provas do drive antigo: quais estão completas na plataforma?

*Rodada de pesquisa (02/12/2026). Nada foi extraído nem publicado. Tudo calculado por script a partir do banco publicado
(`Banco-de-questoes`, ramo `claude/busy-tesla-cibdm3`, `final/partes/`, 65.543 questões) e do catálogo do drive antigo.*

## 1. Como li os dados (e o que é "drive antigo")

- **Drive antigo** = os 4.237 PDFs de `_banco/catalogo.csv` (`origem` DRIVE = pasta "DRIVE ENEM + VEST - SIGAM @WAGNERNAMED", 3.543; `origem` MAPA = "O Mapa Mentoria", 694).
  **Drive novo (drive2)** = `_banco/catalogo_drive2/` (códigos P4238 em diante). 420 PDFs do drive novo já trazem o campo `ja_no_drive_antigo` (ligação exata com o PDF antigo).
- **Unidade de contagem = 1 PDF de prova objetiva** do catálogo antigo (`papel = prova`, `status = a extrair`): **1.154 PDFs**
  (698 de prova oficial + 456 de simulado). Duplicatas, gabaritos, resoluções e "sem questões" ficaram fora. Um PDF de ENEM/simulado é **um dia**.
- **Ligação PDF ↔ banco:** pelo código `Pxxxx` que cada questão guarda em `origem_texto` (27.204 das 28.090 questões das partes 1–37 têm esse código; as 886 restantes são FPS, SSA e ENEM antigo, sem código, e não entram na conta).
- **Prova completa (A/D)** = todas as questões da prova com `prova_completa` e `prova_completa_ordem` sem buracos (1..N; ENEM dia 2 começa em 91; idioma inglês/espanhol repete ordem).
- **N esperado** = `questoes_estimadas` do catálogo (estimativa do 1º passe, não confere cada PDF). Quando não há, escrevi **"N desconhecido"**.
- **Limites desta pesquisa (sem abrir PDFs):** o N do catálogo pode errar para mais ou para menos; "fragmentada" = menos números distintos no banco do que o N estimado;
  o cruzamento banca+ano do item D "média" é por **aproximação** (não prova que o PDF antigo e o novo são o mesmo caderno) — ver nota abaixo.

## 2. Totais (PDFs de prova objetiva do drive antigo)

{md(tot)}

- **A + D = {int(tot.loc[['A','D'],'provas'].sum())} provas já completas** na plataforma (A = {tot.loc['A','provas']}, SSA; D = {tot.loc['D','provas']}, das quais {int((R.conf.str.startswith('alta')).sum())} com ligação exata ao PDF do drive novo e {int(((R['cat']=='D')&R.conf.str.startswith('média')).sum())} por correspondência banca+ano[+dia], confiança média).
- **Ainda dá para completar (B + C, com gabarito e texto legível): {int(R[R['cat'].isin(['B','C'])&R.ok_agora].shape[0])} PDFs, ≈ {int(R[R['cat'].isin(['B','C'])&R.ok_agora].falta.sum()):,} questões** (a maior parte são simulados: ≈ {fsim:,} questões em {len(sim[sim['cat'].isin(['B','C'])])} PDFs).
- Em B há **{int(R[R['cat']=='B'].numeros_distintos.sum()):,} questões que já estão no banco** mas **sem a marca de prova completa** (extração rápida do drive antigo): elas serão reaproveitadas, não refeitas do zero.
- **E (impossível por ora): {int(tot.loc['E','provas'])} PDFs** — motivos: sem gabarito/resolução no catálogo, discursiva/redação/2ª fase, escaneada ou texto corrompido. Detalhe no CSV (coluna `motivoE`).
- `N desconhecido`: {int(tot.provas_N_desconhecido.sum())} PDFs sem estimativa; não somados em "q que faltam".

> **Nota sobre D "média":** para provas que a fábrica v2 extraiu do drive novo sem ligação formal ao PDF antigo, usei banca + ano (+ dia; no ENEM, regular × PPL). Em UERJ, UFU, UNICAMP e FUVEST pode haver mais de um caderno/fase no mesmo ano, então vale **conferir esses D antes de dar como fechados** (coluna `conf` e `grupo_banco` no CSV).

## 3. Por banca

{md(T.reset_index().rename(columns={'grp':'banca / grupo'}),idx=False)}

*A=completa (antigo), B=fragmentada, C=ausente, D=completa pela v2, E=impossível. "faltam" = questões esperadas menos as que já existem (só somando PDFs com N conhecido).*

### Top 10 por questões a completar (B+C)
{md(top.reset_index().rename(columns={'grp':'banca / grupo'})[['banca / grupo','B','C','faltam (B+C)']],idx=False)}

## 4. SAS e Bernoulli (simulados do drive antigo) — o caso que você citou

**Resposta curta: nenhum dos dois tem simulado completo na plataforma.** As questões extraídas na rodada rápida entraram no banco sem `prova_completa`, e quase todas as provas estão faltando 15–30% das questões.

| | SAS | Bernoulli |
|---|---|---|
| PDFs de simulado (dias) | {len(sas)} ({sas.ano.min()}–{sas.ano.max()}) | {len(ber)} ({ber.ano.min()}–{ber.ano.max()}) |
| Fragmentados (B) | {int((sas['cat']=='B').sum())} | {int((ber['cat']=='B').sum())} |
| Ausentes do banco (C) | {int((sas['cat']=='C').sum())} | {int((ber['cat']=='C').sum())} |
| Impossíveis (E) | {int((sas['cat']=='E').sum())} | {int((ber['cat']=='E').sum())} |
| Completos (A/D) | 0 | 0 |
| Questões já no banco (em B) | {int(sas[sas['cat']=='B'].numeros_distintos.sum()):,} de {int(sas[sas['cat']=='B'].N_catalogo.sum()):,} esperadas | {int(ber[ber['cat']=='B'].numeros_distintos.sum()):,} de {int(ber[ber['cat']=='B'].N_catalogo.sum()):,} esperadas |
| Questões que faltam (B+C) | {int(sas[sas['cat'].isin(['B','C'])].falta.sum()):,} | {int(ber[ber['cat'].isin(['B','C'])].falta.sum()):,} |
| Com gabarito no catálogo | {int(sas.tem_gabarito_cat.sum())}/{len(sas)} | {int(ber.tem_gabarito_cat.sum())}/{len(ber)} |

**SAS por ano**
{md(sim_tab('SAS'))}

**Bernoulli por ano**
{md(sim_tab('Bernoulli'))}

Observações:
- Cada simulado ENEM = 2 PDFs (dia 1 e dia 2) de ~90 questões; o simulado só vira "completo para o aluno" quando os **dois dias** estão completos. No total do catálogo há {sim.groupby(['inst','ano','simulado_n']).ngroups} simulados (SAS 56, Bernoulli 45, Poliedro 31, Somos 34, Hexag 21, Farias Brito 3, Objetivo 3).
- Nos PDFs B, o dia 2 está mais incompleto que o dia 1 (mediana do esperado já no banco: SAS 74% × 84%; Bernoulli 68% × 89%).
- Bernoulli ausente (C) são os simulados 2024–2026; SAS ausente (C) está espalhado de 2019 a 2026.
- Lista PDF a PDF: `_banco/pesquisa_drive_antigo/provas_drive_antigo.csv` (filtre `tipo=simulado`, `inst`).

## 5. ENEM (oficial) — separado, regras próprias de caderno/cor

Regra: cada **dia × cor** do ENEM é uma prova; o gabarito tem que ser **da mesma cor**. O ENEM tem 90 questões por dia (+5 de idioma no dia 1, inglês/espanhol). A fábrica v2 completou o ENEM pelo drive novo, numa cor que nem sempre é a do PDF antigo (várias vezes amarelo no PDF antigo × azul no banco), então um PDF do drive antigo de outra cor aparece como **D por correspondência ano+dia (a cor do banco está na coluna `conf`)** — o aluno tem a prova inteira, só não na mesma cor do PDF antigo.

Contagem ENEM oficial: {len(enem)} PDFs: A=0, D={int((enem['cat']=='D').sum())}, B={int((enem['cat']=='B').sum())}, C={int((enem['cat']=='C').sum())}, E={int((enem['cat']=='E').sum())}. Falta ≈ {int(enem[enem['cat'].isin(['B','C'])].falta.sum())} questões.

PDFs de ENEM que **não** estão completos (B/C/E):

{md(enemp,idx=False)}

Pendências já conhecidas em `docs/PENDENCIAS_BANCO.md` (PPL 2019, 2021, 2022, espanhol 2020 digital) coincidem com esta lista.

## 6. Ordem de prioridade sugerida (retorno por esforço)

1. **Simulados ENEM fragmentados (B) — SAS e Bernoulli primeiro.** Retorno máximo: {int(sim[sim['cat']=='B'].shape[0])} PDFs (SAS 57, Bernoulli 87, Poliedro 31, Somos 33, Hexag 15) onde 60–80% das questões já existem; falta ≈ {int(sim[sim['cat']=='B'].falta.sum()):,} questões e o selo de prova completa. É o que o aluno pediu (simulado inteiro). Fazer **SAS e Bernoulli completos primeiro** (simulados inteiros = os 2 dias).
2. **Simulados ausentes (C) com gabarito:** SAS (77), Poliedro (36), Somos (30), Hexag (29), Bernoulli (26) — ≈ {int(sim[sim['cat']=='C'].falta.sum()):,} questões. Mesma esteira, só que do zero.
3. **ENEM oficial B/C** (PPL e 2009–2012/2017–2019): ~{int(enem[enem['cat'].isin(['B','C'])].falta.sum())} questões, alto valor para o aluno e esteira já pronta (`ferramentas_nuvem/enem/`).
4. **Vestibulares com muitos C:** FUVEST (43 PDFs), UNEMAT (26), UNICAMP (20), UFU, ENCCEJA (22), FATEC (28 em B; só 61% das questões esperadas já no banco), UFGD. Verificar primeiro os D "média" desses grupos.
5. **Deixar para depois (E):** discursivas, sem gabarito (seguir a regra de duas fontes confiáveis), escaneadas (OCR caro, ~US$ 2/prova).

> Estimativa de custo (referência do HANDOFF: ~US$ 2 por prova, medido em outro lote; pode variar muito para simulados): os {int(sim[sim['cat'].isin(['B','C'])].shape[0])} PDFs de simulado dariam ≈ US$ {int(sim[sim['cat'].isin(['B','C'])].shape[0]*2):,}; é preciso decidir o orçamento antes de começar.

## 7. Arquivos desta pesquisa
- `_banco/pesquisa_drive_antigo/provas_drive_antigo.csv` — 1 linha por PDF de prova (cat A–E, N do catálogo, questões no banco, questões que faltam, motivo E, confiança, caminho do PDF).
- `_banco/pesquisa_drive_antigo/resumo_por_banca.csv` — tabela da seção 3.
- Scripts em `ferramentas_nuvem/fabrica/pesquisa_drive_antigo/`.
"""
open('docs/fabrica/PESQUISA_DRIVE_ANTIGO.md','w').write(out)
T.to_csv('_banco/pesquisa_drive_antigo/resumo_por_banca.csv',encoding='utf-8-sig')
R.drop(columns=['EX','grp','ok_agora'],errors='ignore').to_csv('_banco/pesquisa_drive_antigo/provas_drive_antigo.csv',index=False,encoding='utf-8-sig')
print(tot.to_string()); print(top.to_string()); print(len(out))
