# Prompt para o Lovable — simulado lento (02/12/2026)

Cole no Lovable (projeto "O Mapa Twenty Seven"). Peça o RESUMO antes de aplicar (regra do Matheus).

---
O "Fazer simulado" (Praticar) demora e dá "Não foi possível carregar as provas completas agora."; ao trocar de modo às vezes dá erro até clicar em "tente de novo". Causa provável: a função `public.provas_completas()` (migração 20261201120000_simulado_dia_pelo_nome.sql) agrupa e conta TODAS as questões com `prova_completa` a cada abertura da tela. A migração 20261130100000 foi pensada para ~550 questões; hoje são ~45 mil questões em ~770 provas, então cada chamada agrega 45 mil linhas com `count(distinct)` e `array_agg(distinct)`, estoura o tempo e segura conexões, deixando o resto da plataforma lento. As fichas não usam essa função, por isso não travam.

Faça, sem mudar o que o aluno vê:
1. Crie uma tabela `public.catalogo_provas` com o mesmo resultado de `provas_completas()` (prova, exame, edicao, ano, dia, cor, total, idiomas, completa), com índice por prova, e RLS só de leitura para usuários logados.
2. Faça `provas_completas()` ler dessa tabela (select simples, sem agrupar), mantendo o mesmo formato de retorno e `security definer`/`auth.uid() is not null`.
3. Crie `public.atualizar_catalogo_provas()` que recalcula a tabela (a consulta atual) e chame no fim da sincronização (função `sincronizar-banco`, botão "Atualizar") e uma vez agora.
4. No app (`src/pages/aluno/Praticar.tsx`, ~linha 224, `carregarProvasCompletas`): guarde o resultado em cache da sessão (ex.: React Query com `staleTime` de 10 min) para não recarregar a cada troca de modo, e no erro faça 1 nova tentativa automática antes de mostrar a mensagem.
5. Confira `explain analyze` de `provas_completas()` depois (meta: menos de 200 ms) e me mostre o antes/depois e o resumo das mudanças ANTES de aplicar. Não altere permissões/RLS de outras tabelas.
